"""Repository and generated-output validation."""

from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

from .compiler import BuildOptions, Compiler
from .config import OUTPUT_FORMATS, Config, ConfigError
from .exceptions import load_rule_file, load_source_exceptions
from .normalizer import NormalizationError, normalize_domain
from .statistics import SCHEMA_VERSION
from .validator import DomainPolicy

HEADER_RE = re.compile(r"^(?:!|#|;) (.*)$")
ENTRIES_RE = re.compile(r"^(?:!|#|;) Entries: (\d+)", re.MULTILINE)
WILDCARDS_RE = re.compile(r"^(?:!|#|;) Wildcard suffix rules: (\d+)", re.MULTILINE)


@dataclass
class Issue:
    level: str  # error | warning
    code: str
    message: str
    path: str = ""

    def as_text(self) -> str:
        location = f" [{self.path}]" if self.path else ""
        return f"{self.level.upper()}: {self.code}: {self.message}{location}"


def _issue(issues: list[Issue], level: str, code: str, message: str, path: str = "") -> None:
    issues.append(Issue(level=level, code=code, message=message, path=path))


def validate_config(config: Config) -> list[Issue]:
    issues: list[Issue] = []
    registry = config.registry
    seen_urls: dict[str, str] = {}
    for source in registry:
        if source.url in seen_urls:
            _issue(
                issues,
                "error",
                "duplicate-source-url",
                f"{source.id} and {seen_urls[source.url]} use the same URL",
            )
        seen_urls[source.url] = source.id
        if source.enabled and source.role == "blocklist" and source.category == "specialized":
            pass  # specialized sources are expected; they must only appear in specialized outputs
        if source.enabled and not source.license_url:
            _issue(issues, "error", "missing-license-url", f"{source.id} has no license URL")
        if not source.enabled and not source.notes:
            _issue(issues, "warning", "disabled-without-reason", f"{source.id} is disabled without notes")
        if source.role == "allowlist" and source.enabled and not source.specialized:
            _issue(
                issues,
                "warning",
                "allowlist-not-marked-specialized",
                f"{source.id} is an allowlist; mark it specialized/opt-in",
            )
        if source.exclusive_group and source.group_rank is None:
            _issue(issues, "error", "missing-group-rank", f"{source.id} has no group_rank")

    if len(registry) < 2:
        _issue(issues, "error", "registry-too-small", "source registry is unexpectedly small")

    profiles = config.profiles
    for profile in profiles.profiles.values():
        formats = [fmt for fmt in OUTPUT_FORMATS if profile.id in profiles.format_support.get(fmt, ())]
        if not formats:
            _issue(issues, "error", "profile-without-format", f"profile {profile.id} has no output format")
        if profile.id != "everything" and not profile.sources:
            _issue(issues, "error", "empty-profile", f"profile {profile.id} has no sources")
        for source_id in profile.sources:
            source = registry.get(source_id)
            if not source.enabled:
                _issue(
                    issues,
                    "error",
                    "disabled-source-in-profile",
                    f"{profile.id} selects disabled {source_id}",
                )
            if source.role != "blocklist":
                _issue(
                    issues,
                    "warning",
                    "allowlist-in-profile",
                    f"{profile.id} selects {source_id} as a main source",
                )
            if (source.category == "specialized" or source.specialized) and not profile.allow_specialized:
                _issue(
                    issues,
                    "error",
                    "specialized-in-main-profile",
                    f"{profile.id} selects opt-in source {source_id}",
                )
    recommended = [profile.id for profile in profiles.profiles.values() if profile.recommended]
    if len(recommended) != 1:
        _issue(
            issues,
            "error",
            "recommended-count",
            f"expected exactly one recommended profile, found {recommended}",
        )

    try:
        compiler = Compiler(config, BuildOptions(all_outputs=True))
        specs = compiler.select_outputs()
    except ConfigError as exc:
        _issue(issues, "error", "output-selection", str(exc))
        specs = []
    except Exception as exc:  # pragma: no cover - defensive
        _issue(issues, "error", "output-selection", f"{type(exc).__name__}: {exc}")
        specs = []

    covered = {source_id for spec in specs for source_id in spec.source_ids}
    known = {source.id for source in registry}
    unknown = covered - known
    if unknown:
        _issue(
            issues, "error", "unknown-output-source", f"outputs reference unknown sources: {sorted(unknown)}"
        )
    for source in registry:
        if source.enabled and source.role == "blocklist" and source.id not in covered:
            if source.exclusive_group:
                # A lower tier of an exclusive group is expected to be unused
                # when the broader tier represents the group in Everything.
                group_members = registry.groups.get(source.exclusive_group, [])
                if any(member.id in covered for member in group_members):
                    continue
            _issue(
                issues,
                "warning",
                "unused-enabled-source",
                f"{source.id} is enabled but not included in any output",
            )
    for spec in specs:
        spec_profile = profiles.profiles.get(spec.id) if spec.kind == "profile" else None
        for source_id in spec.source_ids:
            source = registry.get(source_id)
            if (
                spec.kind == "profile"
                and (source.category == "specialized" or source.specialized)
                and source.role != "allowlist"
                and not (spec_profile and spec_profile.allow_specialized)
            ):
                _issue(
                    issues,
                    "error",
                    "specialized-in-main-output",
                    f"{spec.id} includes opt-in source {source_id}",
                )
            if not source.enabled:
                _issue(issues, "error", "disabled-in-output", f"{spec.id} includes disabled {source_id}")
            if not source.is_redistributable:
                _issue(
                    issues,
                    "error",
                    "non-redistributable-in-output",
                    f"{spec.id} includes {source_id} ({source.redistribution})",
                )

    policy = DomainPolicy.load(
        config.config_dir / "protected-domains.txt",
        config.config_dir / "public-suffixes.txt",
    )
    allowlist = load_rule_file(config.config_dir / "allowlist.txt", policy, kind="allowlist")
    if allowlist.invalid:
        for row in allowlist.invalid[:10]:
            _issue(issues, "error", "invalid-allowlist", f"{row.get('text')!r}: {row.get('reason')}")
    if allowlist.protected:
        _issue(
            issues,
            "warning",
            "protected-in-allowlist",
            f"{len(allowlist.protected)} protected names in allowlist were ignored",
        )
    denylist = load_rule_file(config.config_dir / "denylist.txt", policy, kind="denylist")
    if denylist.invalid:
        for row in denylist.invalid[:10]:
            _issue(issues, "error", "invalid-denylist", f"{row.get('text')!r}: {row.get('reason')}")
    if denylist.protected:
        _issue(
            issues,
            "error",
            "protected-in-denylist",
            f"denylist attempts to block protected names: {denylist.protected[:10]}",
        )
    exceptions = load_source_exceptions(config.config_dir / "source-exceptions.yaml", registry, policy)
    for row in exceptions.invalid[:10]:
        _issue(issues, "error", "invalid-source-exception", str(row))
    for row in exceptions.protected[:10]:
        _issue(issues, "warning", "protected-source-exception", str(row))

    for name in ("LICENSE", "README.md", "SOURCES.md", "CONTRIBUTING.md", "SECURITY.md"):
        if not (config.root / name).is_file():
            _issue(issues, "warning", "missing-document", f"{name} is missing")

    return issues


def _resolve_inside(base: Path, relative: str) -> Path:
    candidate = (base / relative).resolve()
    base_resolved = base.resolve()
    if base_resolved not in candidate.parents and candidate != base_resolved:
        raise ValueError(f"path escapes the output directory: {relative}")
    return candidate


def _header_and_body(path: Path) -> tuple[list[str], Iterable[str]]:
    header: list[str] = []
    consumed = 0
    with path.open("r", encoding="utf-8", errors="replace", newline="") as handle:
        for line in handle:
            consumed += 1
            stripped = line.rstrip("\r\n")
            header.append(stripped)
            if stripped in ("! " + "=" * 78, "# " + "=" * 78, "; " + "=" * 78) and len(header) > 1:
                break
    return header, _iter_after(path, consumed)


def _iter_after(path: Path, skip: int) -> Iterable[str]:
    with path.open("r", encoding="utf-8", errors="replace", newline="") as handle:
        for _ in range(skip):
            next(handle, None)
        for line in handle:
            yield line.rstrip("\r\n")


def _hash_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_dist(config: Config, *, require_dist: bool = False, content: bool = True) -> list[Issue]:
    issues: list[Issue] = []
    dist = config.output_dir
    manifest_path = dist / "manifest.json"
    if not manifest_path.is_file():
        _issue(
            issues,
            "error" if require_dist else "warning",
            "missing-manifest",
            "dist/manifest.json is missing; run a build first",
        )
        return issues
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        _issue(issues, "error", "invalid-manifest", f"cannot read manifest: {exc}")
        return issues
    if not isinstance(manifest, dict) or manifest.get("schema_version") != SCHEMA_VERSION:
        _issue(issues, "error", "manifest-schema", "manifest has an unsupported schema")
        return issues
    outputs = manifest.get("outputs")
    if not isinstance(outputs, list) or not outputs:
        _issue(issues, "error", "manifest-outputs", "manifest has no outputs")
        return issues
    policy = DomainPolicy.load(
        config.config_dir / "protected-domains.txt",
        config.config_dir / "public-suffixes.txt",
    )
    seen_paths: set[str] = set()
    for row in outputs:
        if not isinstance(row, dict):
            _issue(issues, "error", "manifest-row", "manifest contains a non-object output row")
            continue
        relative = str(row.get("path") or "")
        if not relative or relative in seen_paths:
            _issue(issues, "error", "manifest-path", f"invalid or duplicate path {relative!r}")
            continue
        seen_paths.add(relative)
        try:
            path = _resolve_inside(dist, relative)
        except ValueError as exc:
            _issue(issues, "error", "unsafe-path", str(exc), relative)
            continue
        if not path.is_file():
            _issue(issues, "error", "missing-output", "file is missing", relative)
            continue
        expected_size = row.get("size_bytes")
        if isinstance(expected_size, int) and path.stat().st_size != expected_size:
            _issue(
                issues,
                "error",
                "size-mismatch",
                f"expected {expected_size} bytes, found {path.stat().st_size}",
                relative,
            )
        if content:
            digest = _hash_file(path)
            if digest != row.get("sha256"):
                _issue(issues, "error", "sha-mismatch", "SHA-256 does not match manifest", relative)
        fmt = str(row.get("format") or "")
        if fmt not in OUTPUT_FORMATS:
            _issue(issues, "error", "unknown-format", f"unknown format {fmt!r}", relative)
            continue
        _validate_header_and_body(path, relative, fmt, row, policy, issues, content=content)

    sums_path = dist / "SHA256SUMS"
    if not sums_path.is_file():
        _issue(issues, "error", "missing-sha256sums", "dist/SHA256SUMS is missing")
    else:
        expected = {
            str(row.get("path")): str(row.get("sha256"))
            for row in outputs
            if isinstance(row, dict) and row.get("path")
        }
        seen: set[str] = set()
        for line_no, line in enumerate(sums_path.read_text(encoding="utf-8").splitlines(), start=1):
            if not line.strip():
                continue
            parts = line.split(None, 1)
            if len(parts) != 2:
                _issue(issues, "error", "invalid-sha256sums", f"line {line_no} is malformed", "SHA256SUMS")
                continue
            digest, name = parts[0], parts[1].strip()
            seen.add(name)
            if expected.get(name) != digest:
                _issue(
                    issues,
                    "error",
                    "sha256sums-mismatch",
                    f"checksum for {name} does not match manifest",
                    "SHA256SUMS",
                )
        missing = set(expected) - seen
        if missing:
            _issue(
                issues,
                "error",
                "sha256sums-incomplete",
                f"missing files: {sorted(missing)[:10]}",
                "SHA256SUMS",
            )

    if not (dist / "README.md").is_file():
        _issue(issues, "warning", "missing-dist-readme", "dist/README.md is missing")
    stats_path = config.reports_dir / "stats.json"
    if stats_path.is_file():
        try:
            stats = json.loads(stats_path.read_text(encoding="utf-8"))
            stats_outputs = {
                (row.get("path"), row.get("sha256"))
                for row in stats.get("outputs", [])
                if isinstance(row, dict)
            }
            manifest_outputs = {
                (row.get("path"), row.get("sha256")) for row in outputs if isinstance(row, dict)
            }
            if stats_outputs != manifest_outputs:
                _issue(issues, "warning", "stats-manifest-mismatch", "stats.json and manifest.json disagree")
        except (OSError, ValueError):
            _issue(issues, "warning", "invalid-stats", "reports/stats.json is unreadable")
    return issues


def _validate_header_and_body(
    path: Path,
    relative: str,
    fmt: str,
    row: dict[str, object],
    policy: DomainPolicy,
    issues: list[Issue],
    *,
    content: bool,
) -> None:
    header, body = _header_and_body(path)
    text = "\n".join(header)
    for token in ("Generated:", "Entries:", "License", "DISCLAIMER", "Upstream attribution"):
        if token not in text:
            _issue(issues, "error", "header-missing", f"header lacks {token!r}", relative)
    match = ENTRIES_RE.search(text)
    expected_entries = row.get("entries")
    wildcard_match = WILDCARDS_RE.search(text)
    header_wildcards = int(wildcard_match.group(1)) if wildcard_match else 0
    if match and isinstance(expected_entries, int):
        header_entries = int(match.group(1))
        expected_header_entries = expected_entries
        if fmt == "adguard":
            expected_header_entries = expected_entries - int(row.get("wildcards") or 0)
        if header_entries != expected_header_entries:
            _issue(
                issues,
                "error",
                "header-count-mismatch",
                f"header says {header_entries}, manifest implies {expected_header_entries}",
                relative,
            )
    if (
        isinstance(row.get("wildcards"), int)
        and fmt == "adguard"
        and header_wildcards != row.get("wildcards")
    ):
        _issue(
            issues,
            "error",
            "header-wildcard-mismatch",
            f"header says {header_wildcards} wildcards, manifest says {row.get('wildcards')}",
            relative,
        )
    if not content:
        return
    counts = {"block": 0, "allow": 0, "wildcard": 0, "data": 0}
    previous = ""
    phase = 0
    for line_no, raw in enumerate(body, start=1):
        # Indented lines in a zone file are SOA continuations, not records.
        if fmt == "rpz" and raw[:1].isspace() and raw.strip():
            continue
        line = raw.strip()
        if fmt == "adguard" and line.startswith("@@||"):
            counts["allow"] += 1
            continue
        if not line or line.startswith(("#", "!", ";", "$TTL", "@", ")", "(")):
            continue
        if fmt == "adguard":
            if not line.startswith("||"):
                _issue(issues, "error", "adguard-syntax", f"line {line_no}: {line[:120]!r}", relative)
                continue
            rule = line[2:]
            body_rule = rule.split("$", 1)[0].rstrip("^")
            if body_rule.startswith("*.") and "*" in body_rule:
                counts["wildcard"] += 1
                suffix = body_rule[2:]
                if suffix.count(".") == 0:
                    validation = policy.validate_tld_suffix(suffix)
                else:
                    try:
                        normalized = normalize_domain(suffix)
                    except NormalizationError as exc:
                        _issue(issues, "error", "wildcard-invalid", str(exc), relative)
                        continue
                    validation = policy.validate_domain(normalized)
                if not validation.ok:
                    _issue(
                        issues,
                        "error",
                        "wildcard-protected",
                        f"{suffix}: {validation.reason}",
                        relative,
                    )
                continue
            counts["block"] += 1
            try:
                domain = normalize_domain(body_rule)
            except NormalizationError as exc:
                _issue(issues, "error", "invalid-domain", f"line {line_no}: {exc}", relative)
                continue
            validation = policy.validate_domain(domain)
            if not validation.ok:
                _issue(issues, "error", "protected-domain", f"{domain}: {validation.reason}", relative)
            if phase == 0:
                if domain <= previous:
                    _issue(issues, "error", "unsorted-or-duplicate", f"line {line_no}: {domain}", relative)
                previous = domain
            else:
                previous = domain
                phase = 0
            continue
        if fmt in ("domains", "pihole"):
            counts["data"] += 1
            try:
                domain = normalize_domain(line)
            except NormalizationError as exc:
                _issue(issues, "error", "invalid-domain", f"line {line_no}: {exc}", relative)
                continue
            validation = policy.validate_domain(domain)
            if not validation.ok:
                _issue(issues, "error", "protected-domain", f"{domain}: {validation.reason}", relative)
            if domain <= previous:
                _issue(issues, "error", "unsorted-or-duplicate", f"line {line_no}: {domain}", relative)
            previous = domain
            continue
        if fmt == "hosts":
            parts = line.split()
            if len(parts) != 2 or parts[0] not in ("0.0.0.0", "127.0.0.1", "::1"):
                _issue(issues, "error", "hosts-syntax", f"line {line_no}: {line[:120]!r}", relative)
                continue
            counts["data"] += 1
            try:
                domain = normalize_domain(parts[1])
            except NormalizationError as exc:
                _issue(issues, "error", "invalid-domain", f"line {line_no}: {exc}", relative)
                continue
            validation = policy.validate_domain(domain)
            if not validation.ok:
                _issue(issues, "error", "protected-domain", f"{domain}: {validation.reason}", relative)
            if domain <= previous:
                _issue(issues, "error", "unsorted-or-duplicate", f"line {line_no}: {domain}", relative)
            previous = domain
            continue
        if fmt == "dnsmasq":
            if not (line.startswith("local=/") and line.endswith("/")):
                _issue(issues, "error", "dnsmasq-syntax", f"line {line_no}: {line[:120]!r}", relative)
                continue
            counts["data"] += 1
            try:
                domain = normalize_domain(line[len("local=/") : -1])
            except NormalizationError as exc:
                _issue(issues, "error", "invalid-domain", f"line {line_no}: {exc}", relative)
                continue
            validation = policy.validate_domain(domain)
            if not validation.ok:
                _issue(issues, "error", "protected-domain", f"{domain}: {validation.reason}", relative)
            if domain <= previous:
                _issue(issues, "error", "unsorted-or-duplicate", f"line {line_no}: {domain}", relative)
            previous = domain
            continue
        if fmt == "rpz":
            parts = line.split()
            if len(parts) != 3 or parts[1].upper() != "CNAME" or parts[2] not in (".", "rpz-passthru."):
                _issue(issues, "error", "rpz-syntax", f"line {line_no}: {line[:120]!r}", relative)
                continue
            if parts[2] == "rpz-passthru.":
                _issue(
                    issues,
                    "error",
                    "rpz-allow",
                    "allow rules must not appear in compiled RPZ output",
                    relative,
                )
                continue
            counts["data"] += 1
            try:
                domain = normalize_domain(parts[0])
            except NormalizationError as exc:
                _issue(issues, "error", "invalid-domain", f"line {line_no}: {exc}", relative)
                continue
            validation = policy.validate_domain(domain)
            if not validation.ok:
                _issue(issues, "error", "protected-domain", f"{domain}: {validation.reason}", relative)
            if domain <= previous:
                _issue(issues, "error", "unsorted-or-duplicate", f"line {line_no}: {domain}", relative)
            previous = domain
    actual = counts["wildcard"] + counts["block"] if fmt == "adguard" else counts["data"]
    if isinstance(row.get("entries"), int) and actual != row.get("entries"):
        _issue(
            issues,
            "error",
            "content-count-mismatch",
            f"counted {actual} blocking rules, manifest says {row.get('entries')}",
            relative,
        )
    if isinstance(row.get("allows"), int) and fmt == "adguard" and counts["allow"] != row.get("allows"):
        _issue(
            issues,
            "error",
            "allow-count-mismatch",
            f"counted {counts['allow']} allow rules, manifest says {row.get('allows')}",
            relative,
        )
