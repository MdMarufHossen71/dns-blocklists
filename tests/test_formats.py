"""Renderer tests for every supported output format."""

from __future__ import annotations

import pytest

from dnsblocks.formats import (
    FORMAT_EXTENSIONS,
    FormatContext,
    count_data_lines,
    render_adguard_body,
    render_body,
    render_header,
    render_output,
    render_rpz_header,
)


def make_context(config, *, entry_count: int = 2, wildcards: int = 1) -> FormatContext:
    return FormatContext(
        project=config.project,
        profile_id="small",
        title="Small",
        description="A small test profile.",
        risk="low",
        timestamp="2026-11-26T04:49:46+00:00",
        sources=tuple(config.registry),
        entry_count=entry_count,
        wildcard_count=wildcards,
        exception_count=1,
    )


def test_adguard_body_is_sorted_and_preserves_wildcards() -> None:
    body = render_adguard_body(
        {"z.test", "a.test"},
        {"wild.test": ("ok.wild.test",)},
        {"safe.test"},
    )
    assert body == ("||a.test^\n||z.test^\n||*.wild.test^$denyallow=ok.wild.test\n@@||safe.test^\n")


def test_flat_bodies_are_sorted_and_omit_wildcards() -> None:
    blocks = {"z.test", "a.test"}
    wildcards = {"wild.test": ()}
    allows = {"safe.test"}
    assert render_body("domains", blocks, wildcards, allows) == "a.test\nz.test\n"
    assert render_body("pihole", blocks, wildcards, allows) == "a.test\nz.test\n"
    assert render_body("hosts", blocks, wildcards, allows) == ("0.0.0.0 a.test\n0.0.0.0 z.test\n")
    assert render_body("dnsmasq", blocks, wildcards, allows) == ("local=/a.test/\nlocal=/z.test/\n")
    assert render_body("rpz", blocks, wildcards, allows) == ("a.test CNAME .\nz.test CNAME .\n")


@pytest.mark.parametrize(
    ("fmt", "prefix"),
    [
        ("adguard", "! "),
        ("domains", "# "),
        ("hosts", "# "),
        ("pihole", "# "),
        ("dnsmasq", "# "),
        ("rpz", "; "),
    ],
)
def test_headers_include_attribution_and_disclaimer(mini_project, fmt: str, prefix: str) -> None:
    context = make_context(mini_project)
    header = render_header(fmt, context)
    assert header.startswith(prefix + "=" * 78)
    assert "Generated: 2026-11-26 04:49 UTC" in header
    assert "Entries: 2 domain rules" in header
    assert "Upstream attribution and licenses:" in header
    assert "Test Ads | License: MIT" in header
    assert "DISCLAIMER:" in header
    assert "No list can guarantee" in header.replace("\n" + prefix + " ", " ")
    assert header.endswith("\n")


def test_adguard_header_reports_exceptions_and_wildcards(mini_project) -> None:
    context = make_context(mini_project)
    header = render_header("adguard", context)
    assert "Wildcard suffix rules: 1" in header
    assert "Exceptions emitted: 1" in header
    assert "omitted from this flat format" not in header


def test_flat_header_reports_omitted_wildcards(mini_project) -> None:
    context = make_context(mini_project)
    header = render_header("domains", context)
    assert "Wildcard suffix rules: 1 (omitted from this flat format)" in header
    assert "Exceptions applied: 1" in header


def test_rpz_zone_header(mini_project) -> None:
    context = make_context(mini_project)
    text = render_output("rpz", context, {"a.test"}, {}, set())
    assert "$TTL 300" in text
    assert "@ IN SOA localhost. hostmaster.localhost. (" in text
    assert "2611260449 ; serial" in text
    assert "a.test CNAME ." in text
    assert FORMAT_EXTENSIONS["rpz"] == ".zone"


def test_render_output_is_deterministic(mini_project) -> None:
    context = make_context(mini_project)
    blocks = {"b.test", "a.test"}
    first = render_output("adguard", context, blocks, {"wild.test": ()}, {"safe.test"})
    second = render_output("adguard", context, blocks, {"wild.test": ()}, {"safe.test"})
    assert first == second
    assert first.endswith("\n")


def test_count_data_lines() -> None:
    assert count_data_lines("adguard", {"a.test"}, {"wild.test": ()}, {"safe.test"}) == 3
    assert count_data_lines("domains", {"a.test"}, {"wild.test": ()}, {"safe.test"}) == 1


def test_unknown_format_is_rejected(mini_project) -> None:
    with pytest.raises(ValueError):
        render_header("not-a-format", make_context(mini_project))
    with pytest.raises(ValueError):
        render_body("not-a-format", set(), {}, set())


def test_rpz_header_serial_is_stable() -> None:
    first = render_rpz_header("2026-11-26T04:49:46+00:00")
    second = render_rpz_header("2026-11-26T04:49:46+00:00")
    assert first == second
    assert "2611260449 ; serial" in first
