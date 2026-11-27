"""Build orchestration.

The compiler is intentionally conservative: a build either produces every
requested output from validated sources or it publishes nothing.  Previous
outputs, reports and the last-known-good cache stay in place on failure.
"""

from __future__ import annotations

import hashlib
import logging
import os
import re
import shutil
import time
from collections.abc import Iterable
from dataclasses import dataclass, field, replace
from datetime import datetime
from pathlib import Path

from .config import (
    OUTPUT_FORMATS,
    Config,
    ConfigError,
    Source,
    source_selection_hash,
)
from .deduplicator import (
    find_conflicts,
    first_owner_attribution,
    merge_allows,
    merge_blocks,
    merge_wildcards,
    overlap_summary,
)
from .exceptions import (
    ExceptionResolution,
    filter_protected,
    load_rule_file,
    load_source_exceptions,
    merge_denylist,
    resolve_exceptions,
)
from .fetcher import FetchBatch, Fetcher, FetchResult
from .formats import (
    FORMAT_EXTENSIONS,
    FormatContext,
    render_output,
)
from .parsers import ParseResult, parse_source_file
from .provenance import find_false_positive_candidates, load_popular_domains, render_false_positive_report
from .statistics import (
    OutputRecord,
    build_health_report,
    build_provenance,
    build_stats,
    iso,
    manifest_data,
    render_build_report,
    sha256sums_text,
    utc_now,
    write_json,
    write_text,
)
from .validator import DomainPolicy

LOG = logging.getLogger(__name__)

FORMAT_ORDER = ("adguard", "domains", "hosts", "pihole", "dnsmasq", "rpz")
KIND_ORDER = {"profile": 0, "specialized": 1, "regional": 2, "custom": 3}
SAFE_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")
BUILD_ENGINE_VERSION = "2"


class BuildError(RuntimeError):
    def __init__(
        self,
        errors: Iterable[str],
        *,
        warnings: Iterable[str] = (),
        source_rows: list[dict[str, object]] | None = None,
        guard_rows: list[dict[str, object]] | None = None,
        outputs: list[OutputRecord] | None = None,
    ):
        self.errors = list(errors)
        self.warnings = list(warnings)
        self.source_rows = source_rows or []
        self.guard_rows = guard_rows or []
        self.outputs = outputs or []
        super().__init__("; ".join(self.errors) or "build failed")


@dataclass
class BuildOptions:
    all_outputs: bool = False
    profiles: tuple[str, ...] = ()
    formats: tuple[str, ...] = ()
    mode: str = "curated"
    sources: tuple[str, ...] = ()
    name: str = "custom"
    offline: bool = False
    allow_shrink: bool = False
    dry_run: bool = False


@dataclass
class OutputSpec:
    id: str
    kind: str
    label: str
    description: str
    warning: str
    risk: str
    source_ids: tuple[str, ...]
    formats: tuple[str, ...]
    min_entries: int = 1

    @property
    def sort_key(self) -> tuple[int, str]:
        return (KIND_ORDER.get(self.kind, 9), self.id)

    def path_for(self, fmt: str) -> str:
        return f"{fmt}/{self.id}{FORMAT_EXTENSIONS[fmt]}"


@dataclass
class SourceRun:
    source: Source
    fetch: FetchResult
    parse: ParseResult | None = None
    status: str = "fresh"
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    cache_used: bool = False
    exception_stats: dict[str, int] = field(default_factory=dict)
    previous_entries: int | None = None
    change_percent: float | None = None

    @property
    def entries(self) -> int:
        return self.parse.useful_entries if self.parse else 0

    @property
    def ok(self) -> bool:
        return self.parse is not None and not self.errors


@dataclass
class Assembly:
    spec: OutputSpec
    block_sets: dict[str, set[str]]
    wildcard_sets: dict[str, set[str]]
    blocks_adguard: set[str]
    blocks_flat: set[str]
    wildcards: dict[str, tuple[str, ...]]
    allows: set[str]
    attribution: dict[str, int]
    resolution: ExceptionResolution
    protected_removed: list[str]
    denylist_added: int
    denylist_removed_allows: int
    effective_entries: int
    union_entries: int

    def source_ids(self) -> tuple[str, ...]:
        return tuple(self.block_sets)


@dataclass
class RenderedFile:
    spec: OutputSpec
    fmt: str
    path: str
    text: str
    entries: int
    wildcards: int
    allows: int


@dataclass
class BuildResult:
    build_timestamp: str
    content_fingerprint: str
    duration_seconds: float
    outputs: list[OutputRecord]
    warnings: list[str]
    source_rows: list[dict[str, object]]
    stats: dict[str, object]
    published: bool
    dist_staging: Path
    reports_staging: Path


class Compiler:
    def __init__(self, config: Config, options: BuildOptions):
        self.config = config
        self.options = options
        self.root = config.root
        self.build_config = config.project.build
        self.staging_root = self.root / ".build"
        self.dist_staging = self.staging_root / "dist"
        self.reports_staging = self.staging_root / "reports"
        self.fetcher = Fetcher(self.build_config, self.root)
        self.policy = DomainPolicy.load(
            self.root / "config" / "protected-domains.txt",
            self.root / "config" / "public-suffixes.txt",
        )
        self.allowlist = load_rule_file(self.root / "config" / "allowlist.txt", self.policy, kind="allowlist")
        self.denylist = load_rule_file(self.root / "config" / "denylist.txt", self.policy, kind="denylist")
        self.source_exceptions = load_source_exceptions(
            self.root / "config" / "source-exceptions.yaml", config.registry, self.policy
        )
        self.popular_domains = load_popular_domains(self.root / "config" / "popular-domains.txt")
        self.previous_stats, self.previous_sources, previous_warnings = self._load_previous()
        self.selection_warnings: list[str] = list(previous_warnings)
        self.runs: dict[str, SourceRun] = {}
        self.output_specs: list[OutputSpec] = []
        self.all_rows: list[dict[str, object]] = []
        self.warnings: list[str] = []
        self.guard_rows: list[dict[str, object]] = []

    # -- selection ----------------------------------------------------------
    def _everything_source_ids(self) -> tuple[str, ...]:
        candidates = [
            source
            for source in self.config.registry
            if source.enabled
            and source.is_redistributable
            and source.role == "blocklist"
            and source.category != "specialized"
            and not source.specialized
        ]
        group_winners: dict[str, Source] = {}
        for source in candidates:
            if not source.exclusive_group:
                continue
            current = group_winners.get(source.exclusive_group)
            if current is None or (source.group_rank or 0) > (current.group_rank or 0):
                group_winners[source.exclusive_group] = source
        chosen = [
            source
            for source in candidates
            if not source.exclusive_group or group_winners[source.exclusive_group].id == source.id
        ]
        return tuple(source.id for source in chosen)

    def _profile_source_ids(self, profile_id: str) -> tuple[str, ...]:
        profile = self.config.profiles.profiles[profile_id]
        if profile.mode == "everything":
            ids = self._everything_source_ids()
        elif profile.mode == "security":
            ids = tuple(
                source.id
                for source in self.config.registry
                if source.enabled
                and source.is_redistributable
                and source.role == "blocklist"
                and source.category == "security"
            )
        else:
            ids = profile.sources
        if not ids:
            raise ConfigError(f"Profile {profile_id!r} selected no sources")
        self.config.registry.validate_selection(ids, f"profile {profile_id}")
        return tuple(ids)

    def _requested_formats(self, formats: Iterable[str]) -> tuple[str, ...]:
        requested = {fmt.strip().lower() for fmt in formats if fmt and fmt.strip()}
        unknown = requested - set(OUTPUT_FORMATS)
        if unknown:
            raise ConfigError(f"Unknown output format(s): {sorted(unknown)}")
        canonical = [fmt for fmt in FORMAT_ORDER if fmt in requested]
        return tuple(canonical)

    def _formats_for_profile(self, profile_id: str) -> tuple[str, ...]:
        if self.options.formats:
            requested = self._requested_formats(self.options.formats)
            for fmt in requested:
                supported = self.config.profiles.format_support.get(fmt, ())
                if profile_id not in supported:
                    raise ConfigError(f"Format {fmt!r} is not generated for profile {profile_id!r}")
            return requested
        return tuple(
            fmt for fmt in FORMAT_ORDER if profile_id in self.config.profiles.format_support.get(fmt, ())
        )

    def select_outputs(self) -> list[OutputSpec]:
        specs: list[OutputSpec] = []
        if self.options.mode == "custom":
            if not self.options.sources:
                raise ConfigError("Custom mode requires at least one --source")
            ids = tuple(dict.fromkeys(self.options.sources))
            self.config.registry.validate_selection(ids, "custom output")
            formats = self._requested_formats(self.options.formats or ("adguard", "domains"))
            slug = re.sub(r"[^a-z0-9]+", "-", self.options.name.lower()).strip("-") or "custom"
            if not SAFE_ID_RE.match(slug):
                raise ConfigError(f"Invalid custom output name: {self.options.name!r}")
            specs.append(
                OutputSpec(
                    id=f"custom-{slug}",
                    kind="custom",
                    label=self.options.name,
                    description="Custom source selection.",
                    warning="Custom profiles are not curated and may contain unvetted combinations.",
                    risk="medium",
                    source_ids=ids,
                    formats=formats,
                )
            )
            return specs

        if self.options.profiles:
            names = tuple(
                dict.fromkeys(name.strip().lower() for name in self.options.profiles if name.strip())
            )
            unknown = [name for name in names if name not in self.config.profiles.profiles]
            if unknown:
                raise ConfigError(f"Unknown profile(s): {unknown}")
            for name in names:
                profile = self.config.profiles.profiles[name]
                specs.append(
                    OutputSpec(
                        id=name,
                        kind="profile",
                        label=profile.label,
                        description=profile.description,
                        warning=profile.warning,
                        risk=profile.risk,
                        source_ids=self._profile_source_ids(name),
                        formats=self._formats_for_profile(name),
                        min_entries=max(profile.min_entries, self.build_config.min_profile_entries),
                    )
                )
            return specs

        if not self.options.all_outputs:
            raise ConfigError("Choose --all, --profile <name>, or --mode custom --source <id>")

        for name, profile in self.config.profiles.profiles.items():
            specs.append(
                OutputSpec(
                    id=name,
                    kind="profile",
                    label=profile.label,
                    description=profile.description,
                    warning=profile.warning,
                    risk=profile.risk,
                    source_ids=self._profile_source_ids(name),
                    formats=self._formats_for_profile(name),
                    min_entries=max(profile.min_entries, self.build_config.min_profile_entries),
                )
            )
        for output_id, group in self.config.profiles.specialized_outputs.items():
            if not group.enabled:
                self.selection_warnings.append(
                    f"Skipped specialized output {output_id}: {group.reason or 'disabled'}"
                )
                continue
            formats = tuple(fmt for fmt in (group.formats or self.config.profiles.specialized_formats))
            unknown = set(formats) - set(OUTPUT_FORMATS)
            if unknown:
                raise ConfigError(f"Specialized output {output_id}: unknown formats {sorted(unknown)}")
            specs.append(
                OutputSpec(
                    id=f"specialized-{output_id}",
                    kind="specialized",
                    label=f"{group.label} (specialized)",
                    description=group.description,
                    warning="Specialized list; opt-in only. It is not part of any main profile.",
                    risk=group.risk,
                    source_ids=group.sources,
                    formats=tuple(fmt for fmt in FORMAT_ORDER if fmt in formats),
                )
            )
        for output_id, group in self.config.profiles.regional_outputs.items():
            if not group.enabled:
                self.selection_warnings.append(
                    f"Skipped regional output {output_id}: {group.reason or 'disabled'}"
                )
                continue
            formats = tuple(fmt for fmt in (group.formats or self.config.profiles.regional_formats))
            unknown = set(formats) - set(OUTPUT_FORMATS)
            if unknown:
                raise ConfigError(f"Regional output {output_id}: unknown formats {sorted(unknown)}")
            specs.append(
                OutputSpec(
                    id=f"regional-{output_id}",
                    kind="regional",
                    label=f"{group.label} (regional)",
                    description=group.description,
                    warning="Regional list; opt-in only. It is not part of the curated global profiles.",
                    risk=group.risk,
                    source_ids=group.sources,
                    formats=tuple(fmt for fmt in FORMAT_ORDER if fmt in formats),
                )
            )
        return specs

    # -- previous state -----------------------------------------------------
    def _read_json(self, path: Path) -> dict[str, object]:
        if not path.is_file():
            return {}
        try:
            import json

            data = json.loads(path.read_text(encoding="utf-8"))
            return data if isinstance(data, dict) else {}
        except (OSError, ValueError) as exc:
            self.selection_warnings.append(f"Could not read previous report {path.name}: {exc}")
            return {}

    def _load_previous(self) -> tuple[dict[str, object], dict[str, dict[str, object]], list[str]]:
        warnings: list[str] = []
        stats = self._read_json(self.root / self.build_config.reports_dir / "stats.json")
        sources_report = self._read_json(self.root / self.build_config.reports_dir / "sources.json")
        sources: dict[str, dict[str, object]] = {}
        for row in sources_report.get("sources") or []:  # type: ignore[union-attr]
            if isinstance(row, dict) and row.get("id"):
                sources[str(row["id"])] = row
        if stats and stats.get("schema_version") != 1:
            warnings.append("Previous stats.json has a different schema; change guards reset")
        return stats, sources, warnings

    @property
    def previous_timestamp(self) -> str:
        value = self.previous_stats.get("build_timestamp")
        if not isinstance(value, str):
            return ""
        try:
            datetime.fromisoformat(value)
        except ValueError:
            return ""
        return value

    @property
    def previous_fingerprint(self) -> str:
        value = self.previous_stats.get("content_fingerprint")
        return value if isinstance(value, str) else ""

    def _previous_output_entries(self) -> dict[str, int]:
        result: dict[str, int] = {}
        for row in self.previous_stats.get("outputs") or []:  # type: ignore[union-attr]
            if not isinstance(row, dict):
                continue
            output_id = str(row.get("id") or "")
            entries = row.get("entries")
            if output_id and isinstance(entries, int):
                result[output_id] = max(result.get(output_id, 0), entries)
        return result

    # -- fetching and parsing ----------------------------------------------
    def _required_sources(self, specs: list[OutputSpec]) -> list[Source]:
        ordered: list[str] = []
        for spec in specs:
            for source_id in spec.source_ids:
                if source_id not in ordered:
                    ordered.append(source_id)
        sources: list[Source] = []
        for source_id in ordered:
            source = self.config.registry.get(source_id)
            if not source.enabled:
                raise ConfigError(f"Source {source_id!r} is disabled and cannot be built")
            if not source.is_redistributable:
                raise ConfigError(f"Source {source_id!r} cannot be redistributed ({source.redistribution})")
            if self.build_config.check_licenses and source.license.strip().lower() in (
                "",
                "unknown",
                "unverified",
            ):
                raise ConfigError(f"Source {source_id!r} has no verified license")
            sources.append(source)
        return sources

    def _guard_parse(
        self,
        source: Source,
        fetch: FetchResult,
        parsed: ParseResult,
        *,
        apply_shrink: bool,
        previous_entries: int | None,
    ) -> tuple[list[str], list[str]]:
        errors: list[str] = []
        warnings: list[str] = []
        entries = parsed.useful_entries
        if entries <= 0:
            errors.append("parsed zero usable entries")
        if entries < max(1, source.min_entries):
            errors.append(f"parsed {entries} entries, below documented minimum {source.min_entries}")
        if fetch.status == "cached":
            age = fetch.cache_age_days
            limit = source.max_staleness_days or self.build_config.default_max_staleness_days
            if age is None:
                errors.append("cached copy has no usable timestamp")
            elif age > limit:
                errors.append(f"cached copy is {age:.1f} days old (limit {limit} days)")
        if apply_shrink and previous_entries and previous_entries >= max(source.min_entries, 100):
            ratio = source.shrink_ratio or self.build_config.suspicious_shrink_ratio
            if entries < previous_entries * ratio:
                errors.append(
                    f"entry count dropped from {previous_entries} to {entries} "
                    f"(more than {100 * (1 - ratio):.0f}% loss)"
                )
        if previous_entries and entries > previous_entries * 5 and previous_entries >= 1000:
            warnings.append(f"entry count grew from {previous_entries} to {entries}")
        return errors, warnings

    def _parse_path(self, path: Path, source: Source) -> ParseResult:
        return parse_source_file(path, source, self.policy)

    def _source_run(self, source: Source, batch: FetchBatch) -> SourceRun:
        fetch = batch.results.get(source.id)
        if fetch is None:
            fetch = FetchResult(source_id=source.id, status="failed", error="no fetch result")
        run = SourceRun(source=source, fetch=fetch)
        previous_row = self.previous_sources.get(source.id) or {}
        previous_entries = (
            int(previous_row["entries"]) if isinstance(previous_row.get("entries"), int) else None
        )
        run.previous_entries = previous_entries
        if not fetch.ok:
            run.status = "failed"
            run.errors.append(fetch.error or "source unavailable and no cached copy")
            return run
        assert fetch.path is not None
        try:
            parsed = self._parse_path(fetch.path, source)
        except Exception as exc:  # parsing must never crash the whole build silently
            LOG.exception("Failed to parse %s", source.id)
            run.status = "failed"
            run.errors.append(f"parse error: {type(exc).__name__}: {exc}")
            return run
        errors, warnings = self._guard_parse(
            source,
            fetch,
            parsed,
            apply_shrink=fetch.status == "fresh",
            previous_entries=previous_entries,
        )
        if errors and fetch.status == "fresh":
            LOG.warning(
                "Fresh data for %s rejected (%s); trying last-known-good cache", source.id, "; ".join(errors)
            )
            cached = self.fetcher.fetch(source, offline=True)
            if cached.ok and cached.path is not None:
                try:
                    cached_parsed = self._parse_path(cached.path, source)
                    cached_errors, cached_warnings = self._guard_parse(
                        source,
                        cached,
                        cached_parsed,
                        apply_shrink=False,
                        previous_entries=previous_entries,
                    )
                except Exception as exc:
                    cached_errors = [f"parse error: {type(exc).__name__}: {exc}"]
                    cached_warnings = []
                    cached_parsed = None
                if cached_parsed is not None and not cached_errors:
                    reason = "fresh data rejected: " + "; ".join(errors)
                    cached = replace(cached, error=reason)
                    batch.results[source.id] = cached
                    run.fetch = cached
                    run.parse = cached_parsed
                    run.status = "cached"
                    run.cache_used = True
                    run.warnings.extend(warnings)
                    run.warnings.extend(cached_warnings)
                    run.warnings.append(f"used last-known-good cache; {reason}")
                    run.change_percent = self._change_percent(run.entries, previous_entries)
                    return run
        run.parse = parsed
        run.status = fetch.status
        run.cache_used = fetch.status == "cached"
        run.errors.extend(errors)
        run.warnings.extend(warnings)
        run.change_percent = self._change_percent(run.entries, previous_entries)
        if errors:
            run.status = "failed"
        return run

    @staticmethod
    def _change_percent(current: int, previous: int | None) -> float | None:
        if not previous:
            return None
        return round((current - previous) / previous * 100, 2)

    def _fetch_and_parse(self, sources: list[Source]) -> None:
        LOG.info("Fetching %d sources (offline=%s)", len(sources), self.options.offline)
        batch = self.fetcher.fetch_many(sources, offline=self.options.offline)
        self.fetch_batch = batch
        for source in sources:
            run = self._source_run(source, batch)
            if run.parse is not None and source.role == "blocklist":
                run.exception_stats = self.source_exceptions.apply(source.id, run.parse.block)
            elif run.parse is not None:
                run.exception_stats = {"removed": 0, "added": 0}
            self.runs[source.id] = run
        errors: list[str] = []
        for source in sources:
            run = self.runs[source.id]
            for error in run.errors:
                errors.append(f"{source.id}: {error}")
        self.all_rows = self._build_source_rows()
        self.guard_rows = [
            {
                "guard": "Source availability",
                "result": "PASS" if not errors else "FAIL",
                "detail": (
                    f"{len(batch.fresh)} fresh, {len(batch.cached)} from cache, {len(batch.failed)} failed"
                ),
            },
            {
                "guard": "Source minimum entries",
                "result": "PASS" if not errors else "CHECK",
                "detail": "every selected source met its documented minimum"
                if not errors
                else "one or more sources failed validation",
            },
        ]
        if self.options.allow_shrink:
            self.guard_rows.append(
                {
                    "guard": "Source shrink protection",
                    "result": "BYPASSED",
                    "detail": "--allow-shrink was supplied",
                }
            )
        if errors:
            raise BuildError(
                errors,
                warnings=self._collect_warnings(),
                source_rows=self.all_rows,
                guard_rows=self.guard_rows,
            )

    def _build_source_rows(self) -> list[dict[str, object]]:
        membership: dict[str, list[str]] = {}
        for spec in self.output_specs:
            for source_id in spec.source_ids:
                membership.setdefault(source_id, []).append(spec.id)
        for values in membership.values():
            values.sort()
        rows: list[dict[str, object]] = []
        selected = set(self.runs)
        for source in self.config.registry:
            run = self.runs.get(source.id)
            status = ("not_used" if source.enabled else "disabled") if run is None else run.status
            parse = run.parse if run else None
            fetch = run.fetch if run else None
            errors = list(run.errors) if run else []
            warnings = list(run.warnings) if run else []
            if not source.enabled and not errors:
                warnings.append(f"disabled: {source.redistribution}")
            row: dict[str, object] = {
                "id": source.id,
                "name": source.name,
                "url": source.url,
                "homepage": source.homepage,
                "license": source.license,
                "license_url": source.license_url,
                "copyright": source.copyright,
                "attribution": source.attribution,
                "format": source.format,
                "category": source.category,
                "region": source.region,
                "risk": source.risk,
                "enabled": source.enabled,
                "role": source.role,
                "redistribution": source.redistribution,
                "update_frequency": source.update_frequency,
                "critical": source.critical,
                "specialized": list(source.specialized),
                "exclusive_group": source.exclusive_group,
                "group_rank": source.group_rank,
                "status": status,
                "selected": source.id in selected,
                "outputs": membership.get(source.id, []),
                "error": "; ".join(errors) if errors else (fetch.error if fetch and not fetch.ok else ""),
                "warnings": warnings,
                "fetched_at": fetch.fetched_at if fetch else "",
                "cache_fetched_at": fetch.cache_fetched_at if fetch else "",
                "cache_age_days": round(fetch.cache_age_days, 2)
                if fetch and fetch.cache_age_days is not None
                else None,
                "http_status": fetch.http_status if fetch else None,
                "sha256": fetch.sha256 if fetch else "",
                "size_bytes": fetch.size_bytes if fetch else 0,
                "entries": parse.useful_entries if parse else 0,
                "block": len(parse.block) if parse else 0,
                "allow": len(parse.allow) if parse else 0,
                "wildcards": len(parse.wildcards) if parse else 0,
                "duplicates": parse.stats.duplicates if parse else 0,
                "invalid": parse.stats.invalid if parse else 0,
                "unsupported": parse.stats.unsupported if parse else 0,
                "protected": parse.stats.protected if parse else 0,
                "cosmetic": parse.stats.cosmetic if parse else 0,
                "regex": parse.stats.regex if parse else 0,
                "url_rules": parse.stats.url if parse else 0,
                "ip_rules": parse.stats.ip if parse else 0,
                "exception_removed": run.exception_stats.get("removed", 0) if run else 0,
                "exception_added": run.exception_stats.get("added", 0) if run else 0,
                "previous_entries": run.previous_entries if run else None,
                "change_percent": run.change_percent if run else None,
                "cache_used": run.cache_used if run else False,
            }
            rows.append(row)
        return rows

    def _collect_warnings(self) -> list[str]:
        warnings = list(self.selection_warnings)
        for run in self.runs.values():
            for warning in run.warnings:
                warnings.append(f"{run.source.id}: {warning}")
        deduped: list[str] = []
        for warning in warnings:
            if warning not in deduped:
                deduped.append(warning)
        return deduped

    # -- assembly -----------------------------------------------------------
    def _assemble(self, spec: OutputSpec) -> Assembly:
        runs = [self.runs[source_id] for source_id in spec.source_ids]
        block_sets: dict[str, set[str]] = {}
        block_wildcard_sets: dict[str, set[str]] = {}
        allow_sets: list[set[str]] = []
        wildcard_sets: list[dict[str, tuple[str, ...]]] = []
        for run in runs:
            assert run.parse is not None
            if run.source.role == "blocklist":
                block_sets[run.source.id] = run.parse.block
                block_wildcard_sets[run.source.id] = set(run.parse.wildcards)
            allow_sets.append(run.parse.allow)
            wildcard_sets.append(run.parse.wildcards)
        blocks = merge_blocks(block_sets.values())
        allows = merge_allows(allow_sets)
        allows |= self.allowlist.domains
        wildcards = merge_wildcards(wildcard_sets)
        protected_removed = filter_protected(blocks, self.policy)
        denylist_added, denylist_removed = merge_denylist(
            blocks,
            allows,
            self.denylist.domains,
            self.policy.exact_protected,
        )
        resolution = resolve_exceptions(blocks, allows)
        # Count wildcard suffix rules in provenance too; otherwise a source that
        # only publishes wildcard rules looks as if it contributed nothing.
        exact_attribution = first_owner_attribution(list(block_sets), block_sets)
        wildcard_attribution = first_owner_attribution(list(block_wildcard_sets), block_wildcard_sets)
        attribution = {
            source_id: exact_attribution.get(source_id, 0) + wildcard_attribution.get(source_id, 0)
            for source_id in spec.source_ids
        }
        effective = len(resolution.adguard_blocks) + len(wildcards)
        assembly = Assembly(
            spec=spec,
            block_sets=block_sets,
            wildcard_sets=block_wildcard_sets,
            blocks_adguard=resolution.adguard_blocks,
            blocks_flat=resolution.flat_blocks,
            wildcards=wildcards,
            allows=resolution.allows,
            attribution=attribution,
            resolution=resolution,
            protected_removed=protected_removed,
            denylist_added=denylist_added,
            denylist_removed_allows=denylist_removed,
            effective_entries=effective,
            union_entries=len(blocks),
        )
        if effective < spec.min_entries:
            raise BuildError(
                [
                    f"output {spec.id!r} has {effective} effective entries, "
                    f"below required minimum {spec.min_entries}"
                ],
                warnings=self._collect_warnings(),
                source_rows=self.all_rows,
                guard_rows=self.guard_rows,
            )
        if effective == 0:
            raise BuildError(
                [f"output {spec.id!r} would be empty"],
                warnings=self._collect_warnings(),
                source_rows=self.all_rows,
                guard_rows=self.guard_rows,
            )
        previous_entries = self._previous_output_entries().get(spec.id)
        if (
            previous_entries
            and previous_entries >= 1000
            and not self.options.allow_shrink
            and effective < previous_entries * (1 - self.build_config.max_profile_drop_percent / 100)
        ):
            raise BuildError(
                [
                    f"output {spec.id!r} dropped from {previous_entries} to {effective} entries "
                    f"(limit {self.build_config.max_profile_drop_percent:.0f}%); "
                    "use --allow-shrink only after reviewing the change"
                ],
                warnings=self._collect_warnings(),
                source_rows=self.all_rows,
                guard_rows=self.guard_rows,
            )
        if protected_removed:
            self.warnings.append(
                f"{spec.id}: removed {len(protected_removed)} protected domain(s) during final safety pass"
            )
        if assembly.denylist_added or assembly.denylist_removed_allows:
            self.warnings.append(
                f"{spec.id}: denylist added {assembly.denylist_added} domain(s) and "
                f"removed {assembly.denylist_removed_allows} conflicting allow rule(s)"
            )
        if resolution.ancestor_conflicts:
            self.warnings.append(
                f"{spec.id}: {len(resolution.ancestor_conflicts)} allow rule(s) cover a blocked parent; "
                "flat formats remove the whole blocked subtree"
            )
        return assembly

    # -- rendering ----------------------------------------------------------
    def _format_context(
        self,
        spec: OutputSpec,
        fmt: str,
        assembly: Assembly,
        timestamp: str,
    ) -> FormatContext:
        notes: list[str] = []
        if spec.warning:
            notes.append(spec.warning)
        if fmt == "hosts":
            notes.append("Hosts format is IPv4-only; AAAA (IPv6) queries are not covered by this file.")
        elif fmt == "dnsmasq":
            notes.append(
                "local=/domain/ returns NXDOMAIN for all query types and is supported by all dnsmasq releases."
            )
        elif fmt == "rpz":
            notes.append("Load this file as an RPZ zone; owner names are relative to the RPZ origin.")
        elif fmt == "pihole":
            notes.append("Import as a Pi-hole domain list (one domain per line).")
        if assembly.wildcards and fmt != "adguard":
            notes.append(
                f"{len(assembly.wildcards)} wildcard suffix rule(s) are intentionally omitted from this flat format."
            )
        if assembly.allows and fmt != "adguard":
            notes.append(
                f"{len(assembly.allows)} exception(s) were applied by removing covered domains; "
                "flat formats cannot express per-domain exceptions."
            )
        return FormatContext(
            project=self.config.project,
            profile_id=spec.id,
            title=spec.label,
            description=spec.description,
            risk=spec.risk,
            timestamp=timestamp,
            sources=tuple(self.config.registry.get(source_id) for source_id in spec.source_ids),
            entry_count=len(assembly.blocks_flat if fmt != "adguard" else assembly.blocks_adguard),
            wildcard_count=len(assembly.wildcards),
            exception_count=len(assembly.allows),
            wildcard_omitted=bool(assembly.wildcards and fmt != "adguard"),
            extra_notes=tuple(notes),
        )

    def _render_spec(self, assembly: Assembly, timestamp: str) -> list[RenderedFile]:
        spec = assembly.spec
        rendered: list[RenderedFile] = []
        for fmt in spec.formats:
            context = self._format_context(spec, fmt, assembly, timestamp)
            include_wildcards = fmt == "adguard" and self.config.profiles.include_wildcards_in_adguard
            text = render_output(
                fmt,
                context,
                assembly.blocks_adguard if fmt == "adguard" else assembly.blocks_flat,
                assembly.wildcards,
                assembly.allows,
                include_wildcards=include_wildcards,
            )
            if fmt == "adguard":
                entries = len(assembly.blocks_adguard) + (len(assembly.wildcards) if include_wildcards else 0)
            else:
                entries = len(assembly.blocks_flat)
            rendered.append(
                RenderedFile(
                    spec=spec,
                    fmt=fmt,
                    path=spec.path_for(fmt),
                    text=text,
                    entries=entries,
                    wildcards=len(assembly.wildcards),
                    allows=len(assembly.allows),
                )
            )
        return rendered

    def _engine_hash(self) -> str:
        digest = hashlib.sha256()
        for path in sorted((Path(__file__).parent).glob("*.py")):
            digest.update(path.name.encode("utf-8"))
            digest.update(path.read_bytes())
        digest.update(BUILD_ENGINE_VERSION.encode("ascii"))
        return digest.hexdigest()

    def _content_fingerprint(self, specs: list[OutputSpec], sources: list[Source]) -> str:
        digest = hashlib.sha256()
        digest.update(self._engine_hash().encode("ascii"))
        digest.update(self.config.config_hash().encode("ascii"))
        digest.update(self.config.project.slug.encode("utf-8"))
        for spec in sorted(specs, key=lambda item: item.sort_key):
            digest.update(
                f"{spec.id}\0{spec.kind}\0{','.join(spec.source_ids)}\0{','.join(spec.formats)}\0".encode()
            )
            digest.update(f"{spec.label}\0{spec.description}\0{spec.warning}\0{spec.risk}\0".encode())
            digest.update(f"{source_selection_hash(spec.source_ids, spec.kind)}\0".encode("ascii"))
        for source in sorted(sources, key=lambda item: item.id):
            run = self.runs.get(source.id)
            digest.update(f"{source.id}\0{run.fetch.sha256 if run else ''}\0".encode())
        return digest.hexdigest()

    def _build_timestamp(self, specs: list[OutputSpec], sources: list[Source]) -> tuple[str, str]:
        fingerprint = self._content_fingerprint(specs, sources)
        if fingerprint == self.previous_fingerprint and self.previous_timestamp:
            LOG.info("Generated payload unchanged; reusing build timestamp %s", self.previous_timestamp)
            return fingerprint, self.previous_timestamp
        return fingerprint, iso(utc_now())

    # -- publishing ---------------------------------------------------------
    def _swap_directory(self, stage: Path, target: Path, backup: Path) -> None:
        target.parent.mkdir(parents=True, exist_ok=True)
        if backup.exists():
            shutil.rmtree(backup, ignore_errors=True)
        if target.exists():
            os.replace(target, backup)
        try:
            os.replace(stage, target)
        except OSError:
            if backup.exists() and not target.exists():
                os.replace(backup, target)
            raise
        shutil.rmtree(backup, ignore_errors=True)

    def _prepare_staging(self) -> None:
        if self.dist_staging.exists():
            shutil.rmtree(self.dist_staging)
        self.dist_staging.mkdir(parents=True, exist_ok=True)

    def _write_rendered(self, rendered: Iterable[RenderedFile]) -> list[OutputRecord]:
        records: list[OutputRecord] = []
        for item in rendered:
            destination = self.dist_staging / item.path
            destination.parent.mkdir(parents=True, exist_ok=True)
            payload = item.text.encode("utf-8")
            destination.write_bytes(payload)
            records.append(
                OutputRecord(
                    id=item.spec.id,
                    kind=item.spec.kind,
                    label=item.spec.label,
                    format=item.fmt,
                    path=item.path,
                    entries=item.entries,
                    wildcards=item.wildcards,
                    allows=item.allows,
                    size_bytes=len(payload),
                    sha256=hashlib.sha256(payload).hexdigest(),
                    sources=list(item.spec.source_ids),
                    risk=item.spec.risk,
                    description=item.spec.description,
                )
            )
        return records

    def _write_manifest(self, records: list[OutputRecord], timestamp: str, fingerprint: str) -> None:
        manifest = manifest_data(
            project_name=self.config.project.name,
            repository=self.config.project.slug,
            build_timestamp=timestamp,
            config_hash=self.config.config_hash(),
            content_fingerprint=fingerprint,
            outputs=records,
            license_name=self.config.project.license,
        )
        write_json(self.dist_staging / "manifest.json", manifest)
        write_text(self.dist_staging / "SHA256SUMS", sha256sums_text(records))
        write_text(self.dist_staging / "README.md", self._dist_readme(records, timestamp))

    def _dist_readme(self, records: list[OutputRecord], timestamp: str) -> str:
        project = self.config.project
        lines = [
            "# Generated DNS blocklists",
            "",
            f"Build: `{timestamp}`",
            "",
            "These files are generated automatically. Do not edit them by hand.",
            "Source registry and build tooling live in the main repository:",
            "",
            f"- Repository: {project.github_url()}",
            f"- Report: {project.github_url()}/blob/{project.branch}/reports/stats.json"
            if project.is_public_url_configured
            else "- Repository: (local build)",
            f"- License: {project.license}",
            "",
            "## Available files",
            "",
            "| Output | Format | Entries | File |",
            "| --- | --- | ---: | --- |",
        ]
        for record in sorted(records, key=lambda item: (item.kind, item.id, item.format)):
            raw = project.raw_url(f"dist/{record.path}")
            lines.append(f"| {record.id} | {record.format} | {record.entries:,} | [raw]({raw}) |")
        lines.extend(
            [
                "",
                "## Usage",
                "",
                "- **AdGuard Home / AdGuard DNS:** add the raw URL of an `adguard/*.txt` file as a DNS blocklist.",
                "- **Pi-hole:** add a `pihole/*.txt` raw URL as a domain list, or paste the file contents.",
                "- **dnsmasq:** include a `dnsmasq/*.txt` file from your dnsmasq configuration.",
                "- **hosts:** append a `hosts/*.txt` file to your system hosts file (IPv4 only).",
                "- **RPZ:** load an `rpz/*.zone` file as an RPZ zone in a DNS server that supports RPZ.",
                "",
                "`SHA256SUMS` lists the checksum of every generated data file. `manifest.json`",
                "contains the build metadata, exact source list and per-file hashes.",
                "",
                "## Important",
                "",
                "Blocklists can cause false positives. No list can guarantee that it blocks",
                "only unwanted domains. Review the sources, test on a small number of clients",
                "first, and keep a way to disable blocking if something breaks.",
                "",
                "Every upstream source is credited in the file header and in `SOURCES.md`.",
                "The compilation is distributed under the project license; upstream data",
                "remains subject to the upstream licenses listed in the registry.",
                "",
            ]
        )
        return "\n".join(lines)

    def _write_reports(
        self,
        *,
        timestamp: str,
        fingerprint: str,
        duration: float,
        records: list[OutputRecord],
        provenance_outputs: dict[str, object],
        overlaps: dict[str, object],
        conflicts: dict[str, object],
        fps: dict[str, object],
        pairwise: list[dict[str, object]],
        guard_rows: list[dict[str, object]],
        warnings: list[str],
    ) -> dict[str, object]:
        if self.reports_staging.exists():
            shutil.rmtree(self.reports_staging)
        self.reports_staging.mkdir(parents=True, exist_ok=True)
        source_counts = {
            "sources_total": len(self.config.registry),
            "sources_enabled": sum(1 for source in self.config.registry if source.enabled),
            "sources_used": len(self.runs),
            "sources_fresh": sum(1 for run in self.runs.values() if run.status == "fresh"),
            "sources_cached": sum(1 for run in self.runs.values() if run.status == "cached"),
            "sources_failed": sum(1 for run in self.runs.values() if run.status == "failed"),
            "sources_disabled": sum(1 for source in self.config.registry if not source.enabled),
        }
        wildcard_omissions = sum(
            record.wildcards for record in records if record.format != "adguard" and record.wildcards
        )
        stats = build_stats(
            project_name=self.config.project.name,
            repository=self.config.project.slug,
            build_timestamp=timestamp,
            duration_seconds=duration,
            config_hash=self.config.config_hash(),
            content_fingerprint=fingerprint,
            source_counts=source_counts,
            outputs=records,
            guards={
                "rows": guard_rows,
                "warnings": warnings,
                "allow_shrink": self.options.allow_shrink,
                "offline": self.options.offline,
            },
            wildcard_omissions=wildcard_omissions,
        )
        write_json(self.reports_staging / "stats.json", stats)
        write_json(
            self.reports_staging / "sources.json",
            {
                "schema_version": 1,
                "generated_at": iso(utc_now()),
                "build_timestamp": timestamp,
                "counts": source_counts,
                "sources": self.all_rows,
            },
        )
        health = build_health_report(
            generated_at=iso(utc_now()),
            sources=self.all_rows,
            check_type="build",
        )
        write_json(self.reports_staging / "source-health.json", health)
        write_json(self.reports_staging / "provenance.json", build_provenance(provenance_outputs))
        write_json(
            self.reports_staging / "overlap.json",
            {
                "schema_version": 1,
                "scope": "main profiles only; pairwise pairs are sources that co-occur in a main profile",
                "outputs": overlaps,
                "pairwise": pairwise,
            },
        )
        write_json(
            self.reports_staging / "conflicts.json",
            {
                "schema_version": 1,
                "scope": "main profiles only",
                "outputs": conflicts,
                "project_allowlist": sorted(self.allowlist.domains),
                "project_denylist": sorted(self.denylist.domains),
                "source_exception_files": {
                    "allow": {key: sorted(value) for key, value in self.source_exceptions.allow.items()},
                    "deny": {key: sorted(value) for key, value in self.source_exceptions.deny.items()},
                },
                "source_exception_removals": {
                    source_id: run.exception_stats
                    for source_id, run in self.runs.items()
                    if run.exception_stats.get("removed") or run.exception_stats.get("added")
                },
            },
        )
        write_json(
            self.reports_staging / "false-positive-candidates.json",
            {
                "schema_version": 1,
                "scope": "main profiles only",
                "note": (
                    "Manual review candidates only. Popularity is not proof of safety. "
                    "Never auto-allowlist from this report."
                ),
                "outputs": fps,
            },
        )
        write_text(
            self.reports_staging / "false-positive-candidates.md",
            render_false_positive_report(fps),
        )
        write_text(
            self.reports_staging / "build-report.md",
            render_build_report(
                build_timestamp=timestamp,
                duration_seconds=duration,
                outputs=records,
                source_rows=self.all_rows,
                warnings=warnings,
                errors=[],
                guard_rows=guard_rows,
                license_notes=self._license_notes(),
            ),
        )
        return stats

    def _pairwise_rows(self) -> list[dict[str, object]]:
        pairs: set[tuple[str, str]] = set()
        for spec in self.output_specs:
            # Pairwise intersections are useful for curated profiles.  The
            # Everything profile combines dozens of sources; the full matrix
            # would be quadratic and is not informative enough to justify it.
            if spec.kind != "profile" or len(spec.source_ids) > 15:
                continue
            for index, left in enumerate(spec.source_ids):
                for right in spec.source_ids[index + 1 :]:
                    pairs.add(tuple(sorted((left, right))))
        if not pairs:
            return []
        source_sets = {source_id: run.parse.block for source_id, run in self.runs.items() if run.parse}
        rows: list[dict[str, object]] = []
        for left, right in sorted(pairs):
            if left not in source_sets or right not in source_sets:
                continue
            intersection = len(source_sets[left] & source_sets[right])
            if intersection == 0:
                continue
            union = len(source_sets[left]) + len(source_sets[right]) - intersection
            rows.append(
                {
                    "left": left,
                    "right": right,
                    "intersection": intersection,
                    "jaccard": round(intersection / union, 4) if union else 0.0,
                    "overlap_of_smaller": round(
                        intersection / min(len(source_sets[left]), len(source_sets[right])), 4
                    ),
                }
            )
        rows.sort(key=lambda item: (-int(item["intersection"]), str(item["left"]), str(item["right"])))
        return rows

    def _license_notes(self) -> list[str]:
        notes: list[str] = []
        for source in self.config.registry:
            if not source.enabled:
                if source.redistribution != "allowed":
                    notes.append(
                        f"`{source.id}` is intentionally not redistributed "
                        f"({source.license}; {source.redistribution})."
                    )
                continue
            if source.redistribution != "allowed":
                notes.append(
                    f"`{source.id}` has restricted terms ({source.license}; {source.redistribution}) "
                    "and is excluded from outputs."
                )
            elif source.license.lower().startswith("custom") or "dandelicence" in source.license.lower():
                notes.append(
                    f"`{source.id}` uses a custom permission/license ({source.license}); "
                    "attribution is retained in every output header."
                )
            elif "cc-by" in source.license.lower() or "agpl" in source.license.lower():
                notes.append(
                    f"`{source.id}` uses {source.license}; attribution and share-alike/notice "
                    "conditions are retained in SOURCES.md and output headers."
                )
            elif source.id == "adrules_china":
                notes.append(
                    "`adrules_china` publishes an upstream license notice that includes GPL-3.0 "
                    "and CC-BY-SA-4.0 material; upstream attribution is retained."
                )
        return notes

    def _failure_report(self, error: BuildError) -> None:
        path = self.root / self.build_config.reports_dir / "build-failure.md"
        try:
            write_text(
                path,
                render_build_report(
                    build_timestamp=iso(utc_now()),
                    duration_seconds=0.0,
                    outputs=error.outputs,
                    source_rows=error.source_rows,
                    warnings=error.warnings,
                    errors=error.errors,
                    guard_rows=error.guard_rows,
                    license_notes=self._license_notes(),
                ),
            )
            write_json(
                self.root / self.build_config.reports_dir / "failed-sources.json",
                {
                    "schema_version": 1,
                    "generated_at": iso(utc_now()),
                    "errors": error.errors,
                    "sources": [
                        row for row in error.source_rows if row.get("status") == "failed" or row.get("error")
                    ],
                },
            )
        except OSError as exc:
            LOG.error("Could not write build failure report: %s", exc)

    # -- main ---------------------------------------------------------------
    def build(self) -> BuildResult:
        started = time.monotonic()
        try:
            return self._build(started)
        except BuildError as exc:
            self._failure_report(exc)
            raise
        finally:
            if self.dist_staging.exists() and not self.options.dry_run:
                shutil.rmtree(self.dist_staging, ignore_errors=True)

    def _build(self, started: float) -> BuildResult:
        self.output_specs = self.select_outputs()
        sources = self._required_sources(self.output_specs)
        self._fetch_and_parse(sources)
        fingerprint, timestamp = self._build_timestamp(self.output_specs, sources)
        LOG.info("Build timestamp: %s (fingerprint %s)", timestamp, fingerprint[:12])

        self._prepare_staging()
        records: list[OutputRecord] = []
        provenance_outputs: dict[str, object] = {}
        overlaps: dict[str, object] = {}
        conflicts: dict[str, object] = {}
        fps: dict[str, object] = {}
        previous_entries = self._previous_output_entries()
        for spec in sorted(self.output_specs, key=lambda item: item.sort_key):
            LOG.info("Compiling %s (%s)", spec.id, spec.kind)
            assembly = self._assemble(spec)
            spec_records = self._write_rendered(self._render_spec(assembly, timestamp))
            prior = previous_entries.get(spec.id)
            for record in spec_records:
                record.source_attribution = dict(sorted(assembly.attribution.items()))
                record.drop_from_previous = prior - assembly.effective_entries if prior is not None else None
            records.extend(spec_records)
            provenance_outputs[spec.id] = {
                "format": "all generated formats",
                "sources": list(spec.source_ids),
                "source_entries": {
                    source_id: len(assembly.block_sets.get(source_id, set()))
                    + len(assembly.wildcard_sets.get(source_id, set()))
                    for source_id in spec.source_ids
                },
                "unique_contribution": dict(sorted(assembly.attribution.items())),
                "effective_entries": assembly.effective_entries,
                "duplicate_entries": max(
                    0,
                    sum(len(assembly.block_sets.get(source_id, set())) for source_id in spec.source_ids)
                    - assembly.union_entries,
                )
                + max(
                    0,
                    sum(len(assembly.wildcard_sets.get(source_id, set())) for source_id in spec.source_ids)
                    - len(assembly.wildcards),
                ),
            }
            if spec.kind == "profile":
                summary = overlap_summary(assembly.block_sets)
                overlaps[spec.id] = summary.as_dict()
                merged_source_allows = merge_allows(
                    self.runs[source_id].parse.allow
                    for source_id in spec.source_ids
                    if self.runs[source_id].parse is not None
                )
                project_conflicts = find_conflicts(
                    assembly.block_sets,
                    self.allowlist.domains,
                    kind="project_allow",
                    limit=500,
                )
                source_conflicts = find_conflicts(
                    assembly.block_sets,
                    merged_source_allows,
                    kind="source_allow",
                    limit=500,
                )
                conflicts[spec.id] = {
                    "project_allow_conflicts": [item.as_dict() for item in project_conflicts],
                    "source_allow_conflicts": [item.as_dict() for item in source_conflicts],
                    "project_allow_count": len(project_conflicts),
                    "source_allow_count": len(source_conflicts),
                    "denylist_added": assembly.denylist_added,
                    "denylist_removed_allows": assembly.denylist_removed_allows,
                    "flat_exception_cascades": len(assembly.resolution.ancestor_conflicts),
                }
                fps[spec.id] = find_false_positive_candidates(
                    assembly.blocks_flat,
                    self.popular_domains,
                    wildcards=assembly.wildcards,
                    block_sets=assembly.block_sets,
                    limit=300,
                )
        self._write_manifest(records, timestamp, fingerprint)
        warnings = self._collect_warnings()
        guard_rows = list(self.guard_rows)
        guard_rows.extend(
            [
                {
                    "guard": "Output minimums",
                    "result": "PASS",
                    "detail": f"all {len(records)} files met their minimum entry counts",
                },
                {
                    "guard": "Output drop protection",
                    "result": "BYPASSED" if self.options.allow_shrink else "PASS",
                    "detail": "--allow-shrink supplied"
                    if self.options.allow_shrink
                    else "no output exceeded the configured drop threshold",
                },
                {
                    "guard": "Protected domains",
                    "result": "PASS",
                    "detail": "protected names are filtered before compilation and re-checked before output",
                },
                {
                    "guard": "License gate",
                    "result": "PASS",
                    "detail": "all selected sources are enabled with verified redistribution terms",
                },
                {
                    "guard": "Wildcard handling",
                    "result": "INFO",
                    "detail": (
                        "suffix rules are preserved in AdGuard; flat formats omit them and record the count"
                    ),
                },
            ]
        )
        duration = time.monotonic() - started
        stats = self._write_reports(
            timestamp=timestamp,
            fingerprint=fingerprint,
            duration=duration,
            records=records,
            provenance_outputs=provenance_outputs,
            overlaps=overlaps,
            conflicts=conflicts,
            fps=fps,
            pairwise=self._pairwise_rows(),
            guard_rows=guard_rows,
            warnings=warnings,
        )
        published = False
        if not self.options.dry_run:
            dist_target = self.root / self.build_config.output_dir
            reports_target = self.root / self.build_config.reports_dir
            LOG.info("Publishing %d files to %s", len(records), dist_target)
            self._swap_directory(self.dist_staging, dist_target, self.staging_root / "dist.previous")
            self._swap_directory(self.reports_staging, reports_target, self.staging_root / "reports.previous")
            failure = reports_target / "build-failure.md"
            if failure.exists():
                failure.unlink()
            failed_sources = reports_target / "failed-sources.json"
            if failed_sources.exists():
                failed_sources.unlink()
            try:
                self.fetcher.promote(self.fetch_batch, {source.id: source for source in sources})
            except Exception as exc:  # cache promotion is valuable but not part of the public build
                LOG.warning("Could not promote last-known-good cache: %s", exc)
                warnings.append(f"cache promotion failed: {exc}")
            published = True
        return BuildResult(
            build_timestamp=timestamp,
            content_fingerprint=fingerprint,
            duration_seconds=duration,
            outputs=records,
            warnings=warnings,
            source_rows=self.all_rows,
            stats=stats,
            published=published,
            dist_staging=self.dist_staging,
            reports_staging=self.reports_staging,
        )
