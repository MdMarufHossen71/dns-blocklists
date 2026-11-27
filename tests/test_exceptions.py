"""Allow/deny resolution, source exceptions and conflict reporting."""

from __future__ import annotations

from pathlib import Path

import pytest

from dnsblocks.config import ConfigError, Registry, Source
from dnsblocks.deduplicator import (
    find_conflicts,
    first_owner_attribution,
    merge_allows,
    merge_blocks,
    merge_wildcards,
    overlap_summary,
    pairwise_overlap,
    suffix_relation_summary,
)
from dnsblocks.exceptions import (
    filter_protected,
    load_rule_file,
    load_source_exceptions,
    merge_denylist,
    resolve_exceptions,
)
from dnsblocks.validator import DomainPolicy


def test_merge_helpers() -> None:
    assert merge_blocks([{"a.test"}, {"b.test", "a.test"}]) == {"a.test", "b.test"}
    assert merge_allows([{"a.test"}, {"b.test"}]) == {"a.test", "b.test"}
    assert merge_wildcards(
        [
            {"wild.test": ("one.wild.test",)},
            {"wild.test": ("two.wild.test",), "other.test": ()},
        ]
    ) == {
        "other.test": (),
        "wild.test": ("one.wild.test", "two.wild.test"),
    }


def test_overlap_summary_is_exact() -> None:
    summary = overlap_summary(
        {
            "left": {"one.test", "two.test", "shared.test"},
            "right": {"shared.test", "four.test"},
        }
    )
    assert summary.union_entries == 4
    assert summary.sum_entries == 5
    assert summary.duplicate_entries == 1
    assert summary.multiplicity == {"1": 3, "2": 1}
    by_id = {item.source_id: item for item in summary.sources}
    assert by_id["left"].unique == 2
    assert by_id["right"].unique == 1
    assert by_id["left"].shared_with_any == 1


def test_pairwise_overlap_and_threshold() -> None:
    sets = {
        "a": {"one.test", "two.test", "shared.test"},
        "b": {"shared.test", "other.test"},
        "c": {"unrelated.test"},
    }
    rows = pairwise_overlap(sets, ["a", "b", "c"], min_entries=1)
    assert len(rows) == 1
    assert rows[0]["left"] == "a"
    assert rows[0]["right"] == "b"
    assert rows[0]["intersection"] == 1
    assert rows[0]["overlap_of_smaller"] == 0.5
    assert pairwise_overlap(sets, ["a", "b"], min_entries=2) == []


def test_first_owner_attribution_follows_order() -> None:
    attribution = first_owner_attribution(
        ["first", "second", "empty"],
        {
            "first": {"a.test", "shared.test"},
            "second": {"shared.test", "b.test"},
            "empty": set(),
        },
    )
    assert attribution == {"first": 2, "second": 1, "empty": 0}


def test_conflict_detection_finds_parent_and_equal_rules() -> None:
    conflicts = find_conflicts(
        {"one": {"ads.test"}, "two": {"safe.ads.test"}},
        {"safe.ads.test", "ads.test"},
        kind="source_allow",
    )
    by_allowed = {item.allowed: item for item in conflicts}
    assert by_allowed["ads.test"].conflicting_rule == "ads.test"
    assert by_allowed["ads.test"].blocking_sources == ["one"]
    assert by_allowed["safe.ads.test"].conflicting_rule == "safe.ads.test"


def test_suffix_relation_summary() -> None:
    assert suffix_relation_summary({"a": {"example.test", "ads.example.test", "other.test"}}) == {
        "domains_with_blocked_ancestor": 1
    }


def test_resolve_exceptions_keeps_adguard_rules_and_removes_flat_subtrees() -> None:
    blocks = {"ads.example.test", "safe.example.test", "example.test", "unrelated.test"}
    allows = {"safe.example.test"}
    result = resolve_exceptions(blocks, allows)
    assert result.adguard_blocks == blocks - allows
    assert result.allows == allows
    assert result.flat_blocks == {"unrelated.test"}
    assert result.removed_by_allow == 1
    assert result.ancestor_conflicts
    assert result.ancestor_conflicts[0]["allowed"] == "safe.example.test"
    assert result.ancestor_conflicts[0]["blocked_ancestors"] == ["example.test"]


def test_denylist_wins_and_removes_conflicting_allows() -> None:
    blocks = {"ads.test"}
    allows = {"safe.ads.test", "unrelated.test"}
    added, removed = merge_denylist(blocks, allows, {"blocked.test", "safe.ads.test"}, {"localhost"})
    assert "blocked.test" in blocks
    assert "safe.ads.test" in blocks
    assert allows == {"unrelated.test"}
    assert added == 2
    assert removed == 1


def test_denylist_refuses_protected_domains() -> None:
    blocks: set[str] = set()
    allows: set[str] = set()
    added, removed = merge_denylist(blocks, allows, {"localhost"}, {"localhost"})
    assert blocks == set()
    assert added == 0
    assert removed == 0


def test_filter_protected_removes_exact_and_subdomains(policy: DomainPolicy) -> None:
    blocks = {"example.com", "ads.example.com", "unrelated.test"}
    removed = filter_protected(blocks, policy)
    assert set(removed) == {"example.com", "ads.example.com"}
    assert blocks == {"unrelated.test"}


def test_load_rule_file_handles_comments_duplicates_and_protected(
    tmp_path: Path, policy: DomainPolicy
) -> None:
    path = tmp_path / "allowlist.txt"
    path.write_text(
        "# comment\n@@||allowed.test^\nallowed.test\nlocalhost\nexample.com\nbad host\n",
        encoding="utf-8",
    )
    result = load_rule_file(path, policy, kind="allowlist")
    assert result.domains == {"allowed.test"}
    assert result.duplicates == 1
    assert set(result.protected) == {"localhost", "example.com"}
    assert len(result.invalid) == 1


def test_load_source_exceptions(tmp_path: Path, policy: DomainPolicy, source_factory) -> None:
    registry = Registry([source_factory(id="test_source")])
    path = tmp_path / "source-exceptions.yaml"
    path.write_text(
        """
sources:
  test_source:
    allow:
      - allowed.test
      - localhost
      - bad host
    deny:
      - forced.test
""",
        encoding="utf-8",
    )
    result = load_source_exceptions(path, registry, policy)
    assert result.allow_for("test_source") == {"allowed.test"}
    assert result.deny_for("test_source") == {"forced.test"}
    assert result.protected
    assert result.invalid


def test_source_exceptions_are_scoped_and_apply(tmp_path: Path, policy: DomainPolicy, source_factory) -> None:
    registry = Registry([source_factory(id="test_source")])
    path = tmp_path / "source-exceptions.yaml"
    path.write_text(
        "sources:\n  test_source:\n    allow: [allowed.test]\n    deny: [forced.test]\n",
        encoding="utf-8",
    )
    exceptions = load_source_exceptions(path, registry, policy)
    blocks = {"allowed.test", "kept.test"}
    stats = exceptions.apply("test_source", blocks)
    assert blocks == {"kept.test", "forced.test"}
    assert stats == {"removed": 1, "added": 1}


def test_unknown_source_in_exceptions_is_rejected(
    tmp_path: Path, policy: DomainPolicy, source_factory
) -> None:
    path = tmp_path / "source-exceptions.yaml"
    path.write_text("sources:\n  missing:\n    allow: [x.test]\n", encoding="utf-8")
    with pytest.raises(ConfigError):
        load_source_exceptions(path, Registry([source_factory()]), policy)


def test_source_dataclass_rejects_bad_redistribution() -> None:
    from dnsblocks.config import Source

    with pytest.raises(ConfigError):
        Source.from_mapping(
            {
                "id": "bad",
                "name": "Bad",
                "url": "https://example.org/list.txt",
                "homepage": "https://example.org/",
                "license": "MIT",
                "format": "domains",
                "redistribution": "not-a-value",
            }
        )


def test_registry_rejects_duplicate_ids(source_factory) -> None:
    with pytest.raises(ConfigError):
        Registry([source_factory(id="same"), source_factory(id="same")])


def test_registry_rejects_duplicate_group_ranks(source_factory) -> None:
    with pytest.raises(ConfigError):
        Registry(
            [
                source_factory(id="one", exclusive_group="tier", group_rank=1),
                source_factory(id="two", exclusive_group="tier", group_rank=1),
            ]
        )


def test_source_requires_license_for_redistribution() -> None:
    from dnsblocks.config import Source

    with pytest.raises(ConfigError):
        Source.from_mapping(
            {
                "id": "no_license",
                "name": "No License",
                "url": "https://example.org/list.txt",
                "homepage": "https://example.org/",
                "license": "Unknown",
                "format": "domains",
                "enabled": True,
                "redistribution": "allowed",
            }
        )


def test_allowlist_wins_over_equal_block() -> None:
    blocks = {"ads.test", "tracker.test"}
    allows = {"ads.test"}
    result = resolve_exceptions(blocks, allows)
    assert result.flat_blocks == {"tracker.test"}
    assert "ads.test" not in result.adguard_blocks
    assert result.allows == {"ads.test"}


def test_wildcard_merge_is_deterministic_and_sorted() -> None:
    merged = merge_wildcards(
        [
            {"z.test": ("b.z.test", "a.z.test")},
            {"a.test": ()},
        ]
    )
    assert list(merged) == ["a.test", "z.test"]
    assert merged["z.test"] == ("a.z.test", "b.z.test")


def test_source_exception_type_accepts_empty_registry(tmp_path: Path, policy: DomainPolicy) -> None:
    path = tmp_path / "empty.yaml"
    path.write_text("sources: {}\n", encoding="utf-8")
    result = load_source_exceptions(path, Registry([]), policy)
    assert result.allow == {}
    assert result.deny == {}


def test_source_factory_creates_valid_source(source_factory) -> None:
    source: Source = source_factory()
    assert source.is_redistributable
    assert source.can_be_selected
