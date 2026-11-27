"""Report, manifest, health and atomic-write helpers."""

from __future__ import annotations

import json
from pathlib import Path

from dnsblocks.fetcher import HealthResult
from dnsblocks.health import health_report
from dnsblocks.statistics import (
    OutputRecord,
    build_health_report,
    build_provenance,
    build_stats,
    manifest_data,
    render_build_report,
    sha256sums_text,
    write_json,
    write_text,
)


def make_record(**overrides) -> OutputRecord:
    data = {
        "id": "small",
        "kind": "profile",
        "label": "Small",
        "format": "adguard",
        "path": "adguard/small.txt",
        "entries": 2,
        "wildcards": 1,
        "allows": 1,
        "size_bytes": 123,
        "sha256": "a" * 64,
        "sources": ["test_ads"],
    }
    data.update(overrides)
    return OutputRecord(**data)


def test_write_json_is_atomic_and_utf8(tmp_path: Path) -> None:
    path = tmp_path / "nested" / "data.json"
    write_json(path, {"name": "caf\u00e9"})
    assert json.loads(path.read_text(encoding="utf-8"))["name"] == "caf\u00e9"
    assert not (tmp_path / "nested" / "data.json.tmp").exists()


def test_write_text_is_atomic_and_lf(tmp_path: Path) -> None:
    path = tmp_path / "nested" / "file.txt"
    write_text(path, "a\nb\n")
    assert path.read_bytes() == b"a\nb\n"
    assert not (tmp_path / "nested" / "file.txt.tmp").exists()


def test_sha256sums_are_sorted() -> None:
    text = sha256sums_text(
        [
            make_record(path="z.txt"),
            make_record(path="a.txt", sha256="b" * 64),
        ]
    )
    assert text.splitlines() == [f"{'b' * 64}  a.txt", f"{'a' * 64}  z.txt"]


def test_build_stats_counts_and_disclaimer() -> None:
    stats = build_stats(
        project_name="test",
        repository="tester/test",
        build_timestamp="2026-01-01T00:00:00+00:00",
        duration_seconds=1.25,
        config_hash="config",
        content_fingerprint="fingerprint",
        source_counts={"sources_used": 1},
        outputs=[make_record()],
        guards={"rows": []},
        wildcard_omissions=3,
    )
    assert stats["counts"]["outputs"] == 1
    assert stats["counts"]["total_output_entries"] == 2
    assert stats["counts"]["wildcard_rules_omitted_from_flat_formats"] == 3
    assert "false positives" in stats["disclaimer"].lower()


def test_manifest_is_sorted_and_contains_hashes() -> None:
    manifest = manifest_data(
        project_name="test",
        repository="tester/test",
        build_timestamp="2026-01-01T00:00:00+00:00",
        config_hash="config",
        content_fingerprint="fingerprint",
        outputs=[make_record(path="z.txt", id="z"), make_record(path="a.txt", id="a")],
        license_name="GPL-3.0-only",
    )
    assert [row["path"] for row in manifest["outputs"]] == ["a.txt", "z.txt"]
    assert manifest["schema_version"] == 1
    assert manifest["disclaimer"]


def test_provenance_explains_attribution_model() -> None:
    provenance = build_provenance({"small": {"sources": ["one"], "effective_entries": 5}})
    assert provenance["schema_version"] == 1
    assert "ownership model" in provenance["description"]
    assert provenance["outputs"]["small"]["sources"] == ["one"]


def test_build_report_warns_on_failure() -> None:
    text = render_build_report(
        build_timestamp="2026-01-01T00:00:00+00:00",
        duration_seconds=0,
        outputs=[],
        source_rows=[],
        warnings=[],
        errors=["test error"],
        guard_rows=[],
        license_notes=["note"],
    )
    assert "BUILD FAILED" in text
    assert "test error" in text
    assert "not a claim" in text


def test_health_report_summaries() -> None:
    report = health_report(
        _FakeConfig(),
        [
            HealthResult(source_id="one", url="https://example.org/one", ok=True, status_code=200),
            HealthResult(source_id="two", url="https://example.org/two", ok=False, error="HTTP 404"),
        ],
    )
    assert report["summary"]["ok"] == 1
    assert report["summary"]["failed"] == 1
    assert report["summary"]["disabled"] == 1
    row = next(item for item in report["sources"] if item["id"] == "two")
    assert row["error"] == "HTTP 404"


def test_build_health_report_counts_statuses() -> None:
    rows = [
        {"id": "one", "status": "fresh", "enabled": True},
        {"id": "two", "status": "cached", "enabled": True},
        {"id": "three", "status": "failed", "enabled": True},
        {"id": "four", "status": "disabled", "enabled": False},
    ]
    report = build_health_report(generated_at="2026-01-01T00:00:00+00:00", sources=rows, check_type="build")
    assert report["summary"]["fresh"] == 1
    assert report["summary"]["cached"] == 1
    assert report["summary"]["failed"] == 1
    assert report["summary"]["disabled"] == 1
    assert report["check_type"] == "build"


class _FakeSource:
    def __init__(self, source_id: str, *, enabled: bool = True) -> None:
        self.id = source_id
        self.name = source_id.title()
        self.url = f"https://example.org/{source_id}"
        self.enabled = enabled
        self.critical = False
        self.license = "MIT"
        self.category = "general"
        self.region = "global"


class _FakeRegistry:
    def __init__(self, sources: list[_FakeSource]) -> None:
        self._sources = sources

    def __iter__(self):
        return iter(self._sources)


class _FakeConfig:
    registry = _FakeRegistry(
        [
            _FakeSource("one"),
            _FakeSource("two"),
            _FakeSource("three", enabled=False),
        ]
    )
    reports_dir = Path(".")
