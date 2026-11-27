"""False-positive review and provenance tests."""

from __future__ import annotations

from pathlib import Path

from dnsblocks.provenance import (
    find_false_positive_candidates,
    load_popular_domains,
    render_false_positive_report,
)


def test_load_popular_domains_skips_comments_and_invalid(tmp_path: Path) -> None:
    path = tmp_path / "popular.txt"
    path.write_text(
        "# comment\nexample.com\nexample.com # duplicate\nnot a domain\nhttps://bad.test\n",
        encoding="utf-8",
    )
    assert load_popular_domains(path) == {"example.com"}


def test_false_positive_candidates_cover_all_relations() -> None:
    blocks = {
        "example.com",
        "ads.example.com",
        "example.net",
        "files.example.org",
    }
    popular = {"example.com", "example.org", "example.net", "deep.example.net"}
    report = find_false_positive_candidates(
        blocks,
        popular,
        wildcards={"example.org": ()},
        block_sets={"one": {"example.net"}, "two": {"files.example.org"}},
        limit=50,
    )
    counts = report["counts"]
    assert counts["exact_popular_domain"] == 2  # example.com and example.net
    assert counts["subdomain_of_popular"] == 2  # ads.example.com and files.example.org
    assert counts["blocked_ancestor_of_popular"] == 1  # example.net blocks deep.example.net
    assert counts["wildcard_covers_popular"] == 1  # example.org
    assert report["candidates"]
    assert "Manual review only" in report["note"]


def test_candidate_limit_is_respected() -> None:
    blocks = {f"sub{index}.example.com" for index in range(30)}
    report = find_false_positive_candidates(blocks, {"example.com"}, limit=5)
    assert report["total_candidates"] >= 5
    assert len(report["candidates"]) == 5


def test_render_false_positive_report_is_markdown() -> None:
    report = find_false_positive_candidates({"ads.example.com"}, {"example.com"})
    text = render_false_positive_report({"small": report})
    assert "# False-positive review candidates" in text
    assert "manual" in text.lower() or "review" in text.lower()
    assert "## small" in text
    assert "ads.example.com" in text


def test_empty_report_renders() -> None:
    text = render_false_positive_report({})
    assert "No outputs were generated" in text
