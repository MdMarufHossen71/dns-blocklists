"""End-to-end compiler and CLI tests with an offline fixture cache."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from dnsblocks.cli import main
from dnsblocks.compiler import BuildError, BuildOptions, Compiler
from dnsblocks.config import load_config
from dnsblocks.statistics import write_json
from dnsblocks.validation import validate_dist
from tests.helpers import ADS_TEXT, HOSTS_TEXT, make_project


def build(mini_project, **options):
    compiler = Compiler(mini_project, BuildOptions(**options))
    return compiler.build()


@pytest.fixture
def built(mini_project):
    result = build(mini_project, profiles=("small",), offline=True)
    return mini_project, result


def test_offline_build_publishes_every_format(built) -> None:
    config, result = built
    assert result.published
    assert {record.format for record in result.outputs} == {
        "adguard",
        "domains",
        "hosts",
        "pihole",
        "dnsmasq",
        "rpz",
    }
    for record in result.outputs:
        assert (config.output_dir / record.path).is_file()
    assert (config.output_dir / "manifest.json").is_file()
    assert (config.output_dir / "SHA256SUMS").is_file()
    assert (config.output_dir / "README.md").is_file()
    assert (config.reports_dir / "stats.json").is_file()
    assert (config.reports_dir / "sources.json").is_file()
    assert (config.reports_dir / "source-health.json").is_file()
    assert (config.reports_dir / "provenance.json").is_file()
    assert (config.reports_dir / "overlap.json").is_file()
    assert (config.reports_dir / "conflicts.json").is_file()
    assert (config.reports_dir / "false-positive-candidates.json").is_file()
    assert (config.reports_dir / "false-positive-candidates.md").is_file()
    assert (config.reports_dir / "build-report.md").is_file()


def test_generated_output_respects_exceptions_and_wildcards(built) -> None:
    config, _ = built
    adguard = (config.output_dir / "adguard" / "small.txt").read_text(encoding="utf-8")
    domains = (config.output_dir / "domains" / "small.txt").read_text(encoding="utf-8")
    assert "||ads.tracker.test^" in adguard
    assert "@@||safe.tracker.test^" in adguard
    assert "||*.wild.test^$denyallow=ok.wild.test" in adguard
    assert "||tracker.test^" in adguard
    assert "||tracker2.test^" in adguard
    assert "||example.com^" not in adguard
    assert "||localhost^" not in adguard
    # Flat formats cannot express the per-domain exception, so the parent block
    # is removed with the whole covered subtree.
    assert "ads.tracker.test" not in domains
    assert "safe.tracker.test" not in domains
    assert "tracker.test" not in domains
    assert "tracker2.test" in domains
    assert "*.wild.test" not in domains


def test_protected_domains_are_reported_as_filtered(built) -> None:
    config, _ = built
    sources = json.loads((config.reports_dir / "sources.json").read_text(encoding="utf-8"))
    assert sum(row["protected"] for row in sources["sources"]) >= 1
    ads_row = next(row for row in sources["sources"] if row["id"] == "test_ads")
    assert ads_row["protected"] == 1
    manifest = json.loads((config.output_dir / "manifest.json").read_text(encoding="utf-8"))
    assert all(row["entries"] >= 1 for row in manifest["outputs"])


def test_provenance_counts_exact_and_wildcard_rules(built) -> None:
    config, _ = built
    provenance = json.loads((config.reports_dir / "provenance.json").read_text(encoding="utf-8"))
    small = provenance["outputs"]["small"]
    assert small["source_entries"]["test_ads"] == 4
    assert small["unique_contribution"]["test_ads"] == 4
    assert small["source_entries"]["test_hosts"] == 2
    assert small["duplicate_entries"] == 0


def test_build_is_deterministic_and_reuses_the_timestamp(built) -> None:
    config, first = built
    first_payload = (config.output_dir / "adguard" / "small.txt").read_bytes()
    second = build(config, profiles=("small",), offline=True)
    assert second.build_timestamp == first.build_timestamp
    assert second.content_fingerprint == first.content_fingerprint
    assert (config.output_dir / "adguard" / "small.txt").read_bytes() == first_payload


def test_generated_dist_validates(built) -> None:
    config, _ = built
    issues = validate_dist(config, require_dist=True)
    assert [issue.as_text() for issue in issues if issue.level == "error"] == []


def test_source_failure_does_not_replace_previous_dist(tmp_path: Path) -> None:
    root = tmp_path / "project"
    config = make_project(root, ads_text="! no usable rules\n")
    config.output_dir.mkdir(parents=True, exist_ok=True)
    sentinel = config.output_dir / "sentinel.txt"
    sentinel.write_text("previous good build\n", encoding="utf-8")

    compiler = Compiler(config, BuildOptions(profiles=("small",), offline=True))
    with pytest.raises(BuildError) as excinfo:
        compiler.build()
    assert any("parsed zero usable entries" in error for error in excinfo.value.errors)
    assert sentinel.read_text(encoding="utf-8") == "previous good build\n"
    assert (config.reports_dir / "build-failure.md").is_file()
    assert (config.reports_dir / "failed-sources.json").is_file()


def test_output_drop_guard_requires_explicit_override(tmp_path: Path) -> None:
    root = tmp_path / "project"
    config = make_project(root)
    first = build(config, profiles=("small",), offline=True)
    assert first.published

    stats_path = config.reports_dir / "stats.json"
    fake_stats = json.loads(stats_path.read_text(encoding="utf-8"))
    fake_stats["outputs"] = [{"id": "small", "entries": 10000}]
    fake_stats["build_timestamp"] = "2026-01-01T00:00:00+00:00"
    fake_stats["content_fingerprint"] = "previous"
    write_json(stats_path, fake_stats)

    compiler = Compiler(config, BuildOptions(profiles=("small",), offline=True))
    with pytest.raises(BuildError) as excinfo:
        compiler.build()
    assert any("dropped from 10000" in error for error in excinfo.value.errors)

    override = Compiler(
        config,
        BuildOptions(profiles=("small",), offline=True, allow_shrink=True),
    ).build()
    assert override.published
    assert not (config.reports_dir / "build-failure.md").exists()


def test_cli_build_stats_and_validate_exit_codes(mini_project, capsys) -> None:
    root = str(mini_project.root)
    assert main(["--root", root, "build", "--profile", "small", "--offline"]) == 0
    assert main(["--root", root, "stats"]) == 0
    assert main(["--root", root, "validate", "--require-dist"]) == 0
    captured = capsys.readouterr()
    assert "Build complete" in captured.out
    assert "Validation: 0 error(s)" in captured.out


def test_cli_usage_errors_return_two(mini_project, capsys) -> None:
    root = str(mini_project.root)
    assert main(["--root", root, "build"]) == 2
    assert main(["--root", root, "build", "--all", "--format", "domains"]) == 2
    assert main(["--root", root, "build", "--profile", "small", "--format", "nope"]) == 2
    assert main(["--root", root, "build", "--mode", "custom"]) == 2
    captured = capsys.readouterr()
    assert "configuration error" in captured.err or "error:" in captured.err


def test_custom_mode_build(tmp_path: Path) -> None:
    config = make_project(tmp_path / "project")
    compiler = Compiler(
        config,
        BuildOptions(
            mode="custom",
            sources=("test_ads",),
            name="Only Ads",
            formats=("adguard", "domains"),
            offline=True,
        ),
    )
    result = compiler.build()
    assert result.published
    assert (config.output_dir / "adguard" / "custom-only-ads.txt").is_file()
    assert not (config.output_dir / "hosts" / "custom-only-ads.txt").exists()


def test_build_without_previous_baseline_is_allowed(tmp_path: Path) -> None:
    config = make_project(tmp_path / "project")
    assert not (config.reports_dir / "stats.json").exists()
    result = build(config, profiles=("small",), offline=True)
    assert result.published


def test_allowlist_and_denylist_are_applied(tmp_path: Path) -> None:
    config = make_project(tmp_path / "project")
    (config.config_dir / "allowlist.txt").write_text("tracker2.test\n", encoding="utf-8")
    (config.config_dir / "denylist.txt").write_text("forced.test\n", encoding="utf-8")
    config = load_config(config.root)
    compiler = Compiler(config, BuildOptions(profiles=("small",), offline=True))
    result = compiler.build()
    assert result.published
    adguard = (config.output_dir / "adguard" / "small.txt").read_text(encoding="utf-8")
    assert "@@||tracker2.test^" in adguard
    assert "||forced.test^" in adguard


def test_empty_source_text_fails_cleanly(tmp_path: Path) -> None:
    config = make_project(tmp_path / "project", ads_text="", hosts_text="")
    compiler = Compiler(config, BuildOptions(profiles=("small",), offline=True))
    with pytest.raises(BuildError):
        compiler.build()


def test_ads_and_hosts_fixture_texts_are_stable() -> None:
    assert "||ads.tracker.test^" in ADS_TEXT
    assert "0.0.0.0 tracker.test" in HOSTS_TEXT
