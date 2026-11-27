"""Build reports and machine-readable metadata."""

from __future__ import annotations

import json
import os
import platform
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

SCHEMA_VERSION = 1

# ``datetime.UTC`` was added in Python 3.11; keep Python 3.10 support.
UTC = timezone.utc


@dataclass
class OutputRecord:
    id: str
    kind: str  # profile | specialized | regional | custom
    label: str
    format: str
    path: str  # relative to dist/
    entries: int
    wildcards: int
    allows: int
    size_bytes: int
    sha256: str
    sources: list[str]
    source_attribution: dict[str, int] = field(default_factory=dict)
    risk: str = "medium"
    description: str = ""
    drop_from_previous: int | None = None

    def as_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "kind": self.kind,
            "label": self.label,
            "format": self.format,
            "path": self.path,
            "entries": self.entries,
            "wildcards": self.wildcards,
            "allows": self.allows,
            "size_bytes": self.size_bytes,
            "sha256": self.sha256,
            "sources": list(self.sources),
            "source_attribution": dict(sorted(self.source_attribution.items())),
            "risk": self.risk,
            "description": self.description,
            "drop_from_previous": self.drop_from_previous,
        }


def utc_now() -> datetime:
    return datetime.now(UTC).replace(microsecond=0)


def iso(timestamp: datetime | str) -> str:
    if isinstance(timestamp, str):
        return timestamp
    return timestamp.astimezone(UTC).replace(microsecond=0).isoformat()


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(
        json.dumps(data, indent=2, ensure_ascii=False, sort_keys=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    os.replace(temporary, path)


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(text, encoding="utf-8", newline="\n")
    os.replace(temporary, path)


def sha256sums_text(records: Iterable[OutputRecord]) -> str:
    lines = [f"{record.sha256}  {record.path}" for record in sorted(records, key=lambda item: item.path)]
    return "\n".join(lines) + "\n"


def build_stats(
    *,
    project_name: str,
    repository: str,
    build_timestamp: str,
    duration_seconds: float,
    config_hash: str,
    content_fingerprint: str,
    source_counts: Mapping[str, int],
    outputs: list[OutputRecord],
    guards: Mapping[str, object],
    wildcard_omissions: int,
) -> dict[str, object]:
    total_entries = sum(record.entries for record in outputs)
    total_bytes = sum(record.size_bytes for record in outputs)
    return {
        "schema_version": SCHEMA_VERSION,
        "project": project_name,
        "repository": repository,
        "build_timestamp": build_timestamp,
        "duration_seconds": round(duration_seconds, 2),
        "config_hash": config_hash,
        "content_fingerprint": content_fingerprint,
        "python": platform.python_version(),
        "counts": {
            **dict(source_counts),
            "outputs": len(outputs),
            "total_output_entries": total_entries,
            "total_output_bytes": total_bytes,
            "wildcard_rules_omitted_from_flat_formats": wildcard_omissions,
        },
        "outputs": [record.as_dict() for record in outputs],
        "guards": dict(guards),
        "license": "GPL-3.0-only",
        "disclaimer": (
            "Generated blocklists can cause false positives. No guarantee of "
            "completeness or accuracy is made; review before production use."
        ),
    }


def build_health_report(
    *,
    generated_at: str,
    sources: Iterable[Mapping[str, object]],
    check_type: str = "build",
) -> dict[str, object]:
    rows: list[dict[str, object]] = []
    summary = {"fresh": 0, "cached": 0, "failed": 0, "disabled": 0, "not_used": 0}
    for source in sources:
        status = str(source.get("status") or "not_used")
        if status not in summary:
            summary[status] = 0
        summary[status] += 1
        rows.append(
            {
                "id": source.get("id"),
                "name": source.get("name"),
                "url": source.get("url"),
                "enabled": source.get("enabled"),
                "critical": source.get("critical"),
                "status": status,
                "fetched_at": source.get("fetched_at"),
                "cache_age_days": source.get("cache_age_days"),
                "http_status": source.get("http_status"),
                "error": source.get("error"),
            }
        )
    return {
        "schema_version": SCHEMA_VERSION,
        "generated_at": generated_at,
        "check_type": check_type,
        "summary": summary,
        "sources": rows,
    }


def build_provenance(outputs: Mapping[str, Mapping[str, object]]) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "description": (
            "Per-output attribution after deduplication. 'unique_contribution' "
            "counts domains first contributed in registry order; shared domains "
            "are attributed to the earliest source. This is an ownership model, "
            "not a copyright claim: every upstream source is credited in the "
            "output headers and SOURCES.md."
        ),
        "outputs": {output_id: dict(data) for output_id, data in sorted(outputs.items())},
    }


def render_build_report(
    *,
    build_timestamp: str,
    duration_seconds: float,
    outputs: list[OutputRecord],
    source_rows: list[dict[str, object]],
    warnings: list[str],
    errors: list[str],
    guard_rows: list[dict[str, object]],
    license_notes: list[str],
) -> str:
    lines = [
        "# Build report",
        "",
        f"- **Build timestamp:** {build_timestamp}",
        f"- **Duration:** {duration_seconds:.1f}s",
        f"- **Outputs:** {len(outputs)}",
        f"- **Total generated entries:** {sum(item.entries for item in outputs):,}",
        f"- **Total generated size:** {sum(item.size_bytes for item in outputs) / (1024 * 1024):.2f} MiB",
        f"- **Sources used:** {sum(1 for row in source_rows if row.get('status') in ('fresh', 'cached'))}",
        "",
        "## Status",
        "",
    ]
    if errors:
        lines.append("**BUILD FAILED — this report should not have been published.**")
        lines.append("")
        for error in errors:
            lines.append(f"- ERROR: {error}")
    else:
        lines.append("All safety guards passed. The generated files were published atomically.")
    if warnings:
        lines.append("")
        lines.append("### Warnings")
        lines.append("")
        for warning in warnings:
            lines.append(f"- {warning}")
    lines.extend(
        [
            "",
            "## Outputs",
            "",
            "| Output | Format | Entries | Size (MiB) | Sources | File |",
            "| --- | --- | ---: | ---: | ---: | --- |",
        ]
    )
    for item in sorted(outputs, key=lambda record: (record.kind, record.id, record.format)):
        lines.append(
            f"| {item.id} | {item.format} | {item.entries:,} | "
            f"{item.size_bytes / (1024 * 1024):.2f} | {len(item.sources)} | `{item.path}` |"
        )
    lines.extend(
        [
            "",
            "## Sources",
            "",
            "| Source | Status | Entries | Cache age | License |",
            "| --- | --- | ---: | ---: | --- |",
        ]
    )
    for row in sorted(source_rows, key=lambda item: str(item.get("id"))):
        age = row.get("cache_age_days")
        age_text = f"{float(age):.1f}d" if age is not None else "—"
        lines.append(
            f"| `{row.get('id')}` | {row.get('status')} | {int(row.get('entries') or 0):,} | "
            f"{age_text} | {row.get('license')} |"
        )
    lines.extend(
        [
            "",
            "## Safety guards",
            "",
            "| Guard | Result | Detail |",
            "| --- | --- | --- |",
        ]
    )
    for row in guard_rows:
        lines.append(f"| {row.get('guard')} | {row.get('result')} | {row.get('detail')} |")
    if license_notes:
        lines.extend(["", "## Licensing notes", ""])
        for note in license_notes:
            lines.append(f"- {note}")
    lines.extend(
        [
            "",
            "## Notes",
            "",
            "- The build is deterministic: rules are sorted, deduplicated and generated with LF endings.",
            "- The timestamp is reused when the generated payload is unchanged to avoid timestamp-only commits.",
            "- Wildcard suffix rules are preserved only in AdGuard output; flat formats omit them and report the count.",
            "- This report is not a claim that the lists contain zero false positives.",
            "",
        ]
    )
    return "\n".join(lines)


def manifest_data(
    *,
    project_name: str,
    repository: str,
    build_timestamp: str,
    config_hash: str,
    content_fingerprint: str,
    outputs: list[OutputRecord],
    license_name: str,
) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "project": project_name,
        "repository": repository,
        "build_timestamp": build_timestamp,
        "config_hash": config_hash,
        "content_fingerprint": content_fingerprint,
        "license": license_name,
        "disclaimer": (
            "Blocklists can produce false positives. Review and test before use. No warranty is provided."
        ),
        "outputs": [record.as_dict() for record in sorted(outputs, key=lambda item: item.path)],
        "sha256sums": "SHA256SUMS",
    }
