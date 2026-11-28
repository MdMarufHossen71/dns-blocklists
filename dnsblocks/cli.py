"""Command-line interface for dns-blocklists."""

from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path

from . import __version__
from .compiler import BuildError, BuildOptions, Compiler
from .config import Config, ConfigError, load_config
from .deduplicator import overlap_summary, pairwise_overlap
from .fetcher import Fetcher
from .health import (
    health_report,
    load_existing_health,
    run_health_checks,
    run_published_checks,
    write_health_report,
)
from .parsers import parse_source_file
from .validation import validate_config, validate_dist

LOG = logging.getLogger(__name__)


def _configure_logging(verbose: int) -> None:
    level = logging.WARNING
    if verbose == 1:
        level = logging.INFO
    elif verbose >= 2:
        level = logging.DEBUG
    logging.basicConfig(
        level=level,
        format="%(asctime)s %(levelname)-7s %(name)s: %(message)s",
        datefmt="%H:%M:%S",
        stream=sys.stderr,
    )


def _flatten(values: list[str] | None) -> list[str]:
    if not values:
        return []
    result: list[str] = []
    for value in values:
        result.extend(part.strip() for part in value.split(",") if part.strip())
    return result


def _human_size(size: int) -> str:
    value = float(size)
    for unit in ("B", "KiB", "MiB", "GiB"):
        if value < 1024 or unit == "GiB":
            return f"{value:.1f} {unit}" if unit != "B" else f"{int(value)} B"
        value /= 1024
    return f"{value:.1f} GiB"


def cmd_build(config: Config, args: argparse.Namespace) -> int:
    formats = _flatten(args.format)
    profiles = _flatten(args.profile)
    sources = _flatten(args.source)
    if args.all and (profiles or sources or args.mode != "curated"):
        print("error: --all cannot be combined with --profile, --source or --mode", file=sys.stderr)
        return 2
    if args.all and formats:
        print("error: --all always builds the formats declared in config/profiles.yaml", file=sys.stderr)
        return 2
    if args.mode == "custom":
        if not sources:
            print("error: --mode custom requires at least one --source", file=sys.stderr)
            return 2
        if profiles:
            print("error: --profile cannot be used with --mode custom", file=sys.stderr)
            return 2
    elif sources:
        print("error: --source is only valid with --mode custom", file=sys.stderr)
        return 2
    elif not args.all and not profiles:
        print("error: choose --all, --profile <name>, or --mode custom --source <id>", file=sys.stderr)
        return 2

    options = BuildOptions(
        all_outputs=args.all,
        profiles=tuple(profiles),
        formats=tuple(formats),
        mode=args.mode,
        sources=tuple(sources),
        name=args.name,
        offline=args.offline,
        allow_shrink=args.allow_shrink,
        dry_run=args.dry_run,
    )
    try:
        compiler = Compiler(config, options)
        result = compiler.build()
    except BuildError as exc:
        print("BUILD FAILED — the previous dist/ and cache were left untouched.", file=sys.stderr)
        for error in exc.errors:
            print(f"  error: {error}", file=sys.stderr)
        for warning in exc.warnings[:10]:
            print(f"  warning: {warning}", file=sys.stderr)
        print(
            f"Failure details: {config.reports_dir / 'build-failure.md'}",
            file=sys.stderr,
        )
        return 1
    except ConfigError as exc:
        print(f"configuration error: {exc}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("interrupted", file=sys.stderr)
        return 130
    except Exception as exc:  # pragma: no cover - unexpected build environment failure
        LOG.exception("Unexpected build failure")
        print(f"unexpected error: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1

    total_entries = sum(record.entries for record in result.outputs)
    total_size = sum(record.size_bytes for record in result.outputs)
    prefix = "Dry run complete" if args.dry_run else "Build complete"
    print(
        f"{prefix}: {len(result.outputs)} files, {total_entries:,} blocking entries, {_human_size(total_size)}"
    )
    print(f"Timestamp: {result.build_timestamp}")
    print(f"Duration: {result.duration_seconds:.1f}s")
    if result.published:
        print(f"Published: {config.output_dir}")
        print(f"Reports:   {config.reports_dir}")
    else:
        print(f"Staged:    {result.dist_staging} (not published)")
        print(f"Reports:   {result.reports_staging} (not published)")
    if result.warnings:
        print(f"Warnings: {len(result.warnings)} (see reports/build-report.md)")
        for warning in result.warnings[:5]:
            print(f"  - {warning}")
    if args.offline:
        print("Offline mode used cached sources only.")
    return 0


def cmd_validate(config: Config, args: argparse.Namespace) -> int:
    issues = validate_config(config)
    if not args.no_dist:
        issues.extend(validate_dist(config, require_dist=args.require_dist, content=not args.no_content))
    errors = [issue for issue in issues if issue.level == "error"]
    warnings = [issue for issue in issues if issue.level == "warning"]
    if args.json:
        print(
            json.dumps(
                {
                    "ok": not errors and not (args.strict and warnings),
                    "errors": [issue.__dict__ for issue in errors],
                    "warnings": [issue.__dict__ for issue in warnings],
                },
                indent=2,
            )
        )
    else:
        for issue in errors:
            print(issue.as_text())
        for issue in warnings[:100]:
            print(issue.as_text())
        if len(warnings) > 100:
            print(f"warning: {len(warnings) - 100} more warning(s) suppressed")
        print(
            f"Validation: {len(errors)} error(s), {len(warnings)} warning(s)"
            + (" (strict)" if args.strict else "")
        )
    if errors:
        return 1
    if args.strict and warnings:
        return 1
    return 0


def cmd_health(config: Config, args: argparse.Namespace) -> int:
    selected_ids = _flatten(args.source)
    if args.offline:
        existing = load_existing_health(config)
        if existing is None:
            print(f"error: no health report at {config.reports_dir / 'source-health.json'}", file=sys.stderr)
            return 1
        if args.json:
            print(json.dumps(existing, indent=2))
        else:
            summary = existing.get("summary") or {}
            print("Existing health report (--offline):", json.dumps(summary, sort_keys=True))
        return 0

    if args.all:
        sources = list(config.registry)
    elif selected_ids:
        sources = []
        for source_id in selected_ids:
            try:
                sources.append(config.registry.get(source_id))
            except ConfigError as exc:
                print(f"error: {exc}", file=sys.stderr)
                return 2
    else:
        sources = [source for source in config.registry if source.enabled]
    results = run_health_checks(
        config,
        sources=sources,
        timeout=args.timeout,
        max_workers=args.workers,
    )
    report = health_report(config, results, include_disabled=args.all or bool(selected_ids))
    path = write_health_report(config, report)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"{'STATUS':8s} {'HTTP':5s} {'ms':>7s}  SOURCE")
        for row in report["sources"]:
            http = str(row.get("http_status") or "-")
            elapsed = str(row.get("elapsed_ms") if row.get("elapsed_ms") is not None else "-")
            print(f"{str(row['status']):8s} {http:5s} {elapsed:>7s}  {row['id']}")
        summary = report["summary"]
        print(
            f"Health: {summary.get('ok', 0)} ok, {summary.get('failed', 0)} failed, "
            f"{summary.get('disabled', 0)} disabled"
        )
        print(f"Report: {path}")
    failed_enabled = [
        row for row in report["sources"] if row.get("status") == "failed" and row.get("enabled")
    ]
    if failed_enabled and not args.allow_failures:
        print(f"error: {len(failed_enabled)} enabled source(s) failed the health check", file=sys.stderr)
        return 1
    return 0


def cmd_cdn(config: Config, args: argparse.Namespace) -> int:
    if not config.is_public_url_configured:
        print(
            "error: project.owner and project.repo must be configured to build published URLs",
            file=sys.stderr,
        )
        return 2
    results = run_published_checks(config, timeout=args.timeout, workers=args.workers)
    if args.json:
        print(
            json.dumps(
                [
                    {
                        "path": item.path,
                        "url": item.url,
                        "ok": item.ok,
                        "status_code": item.status_code,
                        "content_type": item.content_type,
                        "local_sha256": item.local_sha256,
                        "remote_sha256": item.remote_sha256,
                        "error": item.error,
                        "checked_at": item.checked_at,
                    }
                    for item in results
                ],
                indent=2,
            )
        )
    else:
        print(f"{'STATUS':8s} {'HTTP':5s}  PATH")
        for item in results:
            http = str(item.status_code or "-")
            status = "ok" if item.ok else f"FAIL ({item.error})"
            print(f"{status:8s} {http:5s}  {item.path}")
        ok_count = sum(1 for item in results if item.ok)
        failed_count = len(results) - ok_count
        print(f"CDN: {ok_count} ok, {failed_count} failed of {len(results)} checked")
    failed = [item for item in results if not item.ok]
    if failed:
        print(f"error: {len(failed)} published URL(s) failed the CDN check", file=sys.stderr)
        return 1
    return 0


def cmd_stats(config: Config, args: argparse.Namespace) -> int:
    stats_path = config.reports_dir / "stats.json"
    if stats_path.is_file():
        try:
            stats = json.loads(stats_path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            print(f"error: cannot read {stats_path}: {exc}", file=sys.stderr)
            return 1
    else:
        manifest_path = config.output_dir / "manifest.json"
        if not manifest_path.is_file():
            print("error: no reports/stats.json and no dist/manifest.json", file=sys.stderr)
            return 1
        try:
            stats = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            print(f"error: cannot read {manifest_path}: {exc}", file=sys.stderr)
            return 1
        stats.setdefault("counts", {})
        stats["counts"].setdefault("outputs", len(stats.get("outputs") or []))
    if args.json:
        print(json.dumps(stats, indent=2))
        return 0
    counts = stats.get("counts") or {}
    print(f"Project:        {stats.get('project') or config.project.name}")
    print(f"Repository:     {stats.get('repository') or config.project.slug}")
    print(f"Build timestamp:{stats.get('build_timestamp')}")
    print(f"Outputs:        {counts.get('outputs', len(stats.get('outputs') or []))}")
    print(f"Total entries:  {int(counts.get('total_output_entries') or 0):,}")
    try:
        size = int(counts.get("total_output_bytes") or 0)
        print(f"Total size:     {_human_size(size)}")
    except (TypeError, ValueError):
        pass
    print(
        "Sources:        "
        f"{counts.get('sources_used', '?')} used / {counts.get('sources_enabled', '?')} enabled / "
        f"{counts.get('sources_total', '?')} total"
    )
    print(
        f"Fresh/cached:   {counts.get('sources_fresh', 0)} fresh / {counts.get('sources_cached', 0)} cached"
    )
    outputs = [row for row in (stats.get("outputs") or []) if isinstance(row, dict)]
    if outputs:
        print()
        print(f"{'PROFILE/OUTPUT':28s} {'FORMAT':10s} {'ENTRIES':>10s} {'SIZE':>10s}")
        for row in sorted(
            outputs, key=lambda item: (str(item.get("kind")), str(item.get("id")), str(item.get("format")))
        ):
            if row.get("kind") != "profile" or row.get("format") != "adguard":
                continue
            print(
                f"{str(row.get('id'))[:28]:28s} {str(row.get('format')):10s} "
                f"{int(row.get('entries') or 0):>10,d} {_human_size(int(row.get('size_bytes') or 0)):>10s}"
            )
    warnings = (stats.get("guards") or {}).get("warnings") if isinstance(stats.get("guards"), dict) else []
    if warnings:
        print(f"\nWarnings: {len(warnings)} (see reports/build-report.md)")
    return 0


def cmd_compare_sources(config: Config, args: argparse.Namespace) -> int:
    ids = _flatten(args.sources)
    if not ids and not args.all:
        print("error: provide source IDs or --all", file=sys.stderr)
        return 2
    fetcher = Fetcher(config.project.build, config.root)
    if args.all:
        available: list[tuple[int, str]] = []
        for source in config.registry:
            path = fetcher.cache_path(source.id)
            if path.is_file():
                available.append((path.stat().st_size, source.id))
        available.sort(reverse=True)
        limit = args.max_sources
        ids = [source_id for _, source_id in available[:limit]]
        if not ids:
            print("error: no cached sources; run a build first", file=sys.stderr)
            return 1
        print(f"Comparing the {len(ids)} largest cached sources (of {len(available)} available).")
    else:
        ids = list(dict.fromkeys(ids))
    missing = [source_id for source_id in ids if not fetcher.cache_path(source_id).is_file()]
    if missing:
        print(f"error: no cached copy for {', '.join(missing)}; run a build first", file=sys.stderr)
        return 1
    block_sets: dict[str, set[str]] = {}
    for source_id in ids:
        source = config.registry.get(source_id)
        path = fetcher.cache_path(source_id)
        parsed = parse_source_file(path, source, DomainPolicyAdapter(config))
        block_sets[source_id] = parsed.block
        print(
            f"{source_id:32s} {len(parsed.block):9,d} block  {len(parsed.allow):6,d} allow  "
            f"{len(parsed.wildcards):4,d} wildcard"
        )
    summary = overlap_summary(block_sets)
    print(
        f"\nUnion: {summary.union_entries:,}  sum: {summary.sum_entries:,}  "
        f"duplicate entries: {summary.duplicate_entries:,}"
    )
    rows = pairwise_overlap(block_sets, ids, min_entries=args.min_overlap)
    rows.sort(key=lambda item: (-int(item["intersection"]), str(item["left"]), str(item["right"])))
    if args.json:
        print(
            json.dumps(
                {
                    "sources": {
                        source_id: {
                            "block": len(block_sets[source_id]),
                        }
                        for source_id in ids
                    },
                    "overlap": summary.as_dict(),
                    "pairwise": rows[: args.top],
                },
                indent=2,
            )
        )
        return 0
    if not rows:
        print("No pairwise overlap above the threshold.")
        return 0
    print(f"\n{'LEFT':30s} {'RIGHT':30s} {'INTERSECTION':>12s} {'OF SMALLER':>10s}")
    for row in rows[: args.top]:
        print(
            f"{str(row['left'])[:30]:30s} {str(row['right'])[:30]:30s} "
            f"{int(row['intersection']):>12,d} {float(row['overlap_of_smaller']) * 100:>9.1f}%"
        )
    return 0


class DomainPolicyAdapter:
    """Small lazy adapter so compare-sources does not reload policy logic twice."""

    def __new__(cls, config: Config):  # type: ignore[misc]
        from .validator import DomainPolicy

        return DomainPolicy.load(
            config.config_dir / "protected-domains.txt",
            config.config_dir / "public-suffixes.txt",
        )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dnsblocks",
        description="Curated, normalized and validated DNS blocklist aggregation.",
        epilog=(
            "Exit codes: 0 success; 1 build/validation/health failure; "
            "2 configuration or usage error; 130 interrupted."
        ),
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument(
        "--root",
        type=Path,
        default=None,
        help="project root containing config/project.yaml (default: search upwards)",
    )
    parser.add_argument("-v", "--verbose", action="count", default=0, help="increase log verbosity")
    sub = parser.add_subparsers(dest="command", required=True)

    build = sub.add_parser("build", help="fetch sources, compile lists and publish dist/")
    build.add_argument(
        "--all", action="store_true", help="build all profiles, specialized and regional outputs"
    )
    build.add_argument(
        "--profile", action="append", default=[], help="profile to build (repeatable or comma-separated)"
    )
    build.add_argument(
        "--format",
        action="append",
        default=[],
        help="output format (repeatable or comma-separated); defaults to all supported formats",
    )
    build.add_argument(
        "--mode", choices=("curated", "custom"), default="curated", help="source selection mode"
    )
    build.add_argument(
        "--source", action="append", default=[], help="source ID for --mode custom (repeatable)"
    )
    build.add_argument("--name", default="custom", help="name for a custom output")
    build.add_argument("--offline", action="store_true", help="use the last-known-good cache only")
    build.add_argument(
        "--allow-shrink",
        action="store_true",
        help="bypass shrink guards after manually reviewing an upstream drop (dangerous)",
    )
    build.add_argument(
        "--dry-run", action="store_true", help="build into .build/ without publishing dist/ or cache"
    )
    build.set_defaults(func=cmd_build)

    validate = sub.add_parser("validate", help="validate configuration, reports and generated dist/")
    validate.add_argument("--strict", action="store_true", help="treat warnings as errors")
    validate.add_argument("--no-dist", action="store_true", help="skip generated output validation")
    validate.add_argument("--no-content", action="store_true", help="check hashes but skip full rule parsing")
    validate.add_argument("--require-dist", action="store_true", help="fail when dist/ has not been built")
    validate.add_argument("--json", action="store_true", help="emit machine-readable results")
    validate.set_defaults(func=cmd_validate)

    health = sub.add_parser("health", help="check upstream source availability")
    health.add_argument("--all", action="store_true", help="include disabled sources")
    health.add_argument("--source", action="append", default=[], help="check only these source IDs")
    health.add_argument("--timeout", type=float, default=20.0, help="per-request timeout in seconds")
    health.add_argument("--workers", type=int, default=6, help="parallel health checks")
    health.add_argument(
        "--offline", action="store_true", help="print the last health report without network access"
    )
    health.add_argument(
        "--allow-failures", action="store_true", help="always exit 0 after reporting failures"
    )
    health.add_argument("--json", action="store_true", help="emit machine-readable results")
    health.set_defaults(func=cmd_health)

    cdn = sub.add_parser("cdn", help="check published blocklist URLs for reachability and content hash")
    cdn.add_argument("--timeout", type=float, default=20.0, help="per-request timeout in seconds")
    cdn.add_argument("--workers", type=int, default=6, help="parallel checks")
    cdn.add_argument("--json", action="store_true", help="emit machine-readable results")
    cdn.set_defaults(func=cmd_cdn)

    stats = sub.add_parser("stats", help="show build statistics")
    stats.add_argument("--json", action="store_true", help="print the full stats document")
    stats.set_defaults(func=cmd_stats)

    compare = sub.add_parser("compare-sources", help="compare cached sources for overlap")
    compare.add_argument("sources", nargs="*", help="source IDs to compare")
    compare.add_argument("--all", action="store_true", help="compare the largest cached sources")
    compare.add_argument("--max-sources", type=int, default=25, help="maximum sources for --all")
    compare.add_argument("--top", type=int, default=25, help="number of pairwise rows to print")
    compare.add_argument("--min-overlap", type=int, default=1, help="minimum intersection to report")
    compare.add_argument("--json", action="store_true", help="emit machine-readable results")
    compare.set_defaults(func=cmd_compare_sources)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    _configure_logging(args.verbose)
    try:
        config = load_config(args.root)
    except ConfigError as exc:
        print(f"configuration error: {exc}", file=sys.stderr)
        return 2
    try:
        return int(args.func(config, args) or 0)
    except KeyboardInterrupt:
        print("interrupted", file=sys.stderr)
        return 130
    except ConfigError as exc:
        print(f"configuration error: {exc}", file=sys.stderr)
        return 2
    except BrokenPipeError:
        return 0
    except Exception as exc:  # pragma: no cover - last-resort CLI guard
        LOG.exception("Unexpected CLI failure")
        print(f"unexpected error: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
