"""Deterministic set operations, overlap analysis and conflict detection."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from itertools import chain, combinations

from .normalizer import iter_suffixes


def merge_blocks(block_sets: Iterable[set[str]]) -> set[str]:
    merged: set[str] = set()
    for blocks in block_sets:
        merged.update(blocks)
    return merged


def merge_allows(allow_sets: Iterable[set[str]]) -> set[str]:
    merged: set[str] = set()
    for allows in allow_sets:
        merged.update(allows)
    return merged


def merge_wildcards(
    wildcards_list: Iterable[Mapping[str, tuple[str, ...]]],
) -> dict[str, tuple[str, ...]]:
    merged: dict[str, set[str]] = {}
    for wildcards in wildcards_list:
        for suffix, exceptions in wildcards.items():
            merged.setdefault(suffix, set()).update(exceptions)
    return {suffix: tuple(sorted(exceptions)) for suffix, exceptions in sorted(merged.items())}


@dataclass(frozen=True)
class SourceOverlap:
    source_id: str
    entries: int
    unique: int
    shared_with_any: int

    def as_dict(self) -> dict[str, object]:
        return {
            "source_id": self.source_id,
            "entries": self.entries,
            "unique": self.unique,
            "shared_with_any": self.shared_with_any,
        }


@dataclass
class OverlapSummary:
    union_entries: int
    sum_entries: int
    duplicate_entries: int
    sources: list[SourceOverlap]
    multiplicity: dict[str, int]

    def as_dict(self) -> dict[str, object]:
        return {
            "union_entries": self.union_entries,
            "sum_source_entries": self.sum_entries,
            "duplicate_entries": self.duplicate_entries,
            "duplicate_ratio": round(self.duplicate_entries / self.sum_entries, 4) if self.sum_entries else 0,
            "sources": [item.as_dict() for item in self.sources],
            "multiplicity_histogram": self.multiplicity,
        }


def overlap_summary(block_sets: Mapping[str, set[str]]) -> OverlapSummary:
    """Compute union, duplicate, multiplicity and per-source exclusive counts.

    A sorted concatenation of all source sets is used instead of a
    domain -> counter dictionary.  For multi-million-entry unions this keeps
    memory bounded while still producing exact multiplicity data.
    """
    union_count = len(merge_blocks(block_sets.values()))
    sum_entries = sum(len(value) for value in block_sets.values())
    flat = list(chain.from_iterable(block_sets.values()))
    flat.sort()
    shared: set[str] = set()
    multiplicity: dict[str, int] = {}
    run = 0
    previous = ""
    for domain in flat:
        if run and domain != previous:
            multiplicity[str(run)] = multiplicity.get(str(run), 0) + 1
            if run > 1:
                shared.add(previous)
            run = 0
        previous = domain
        run += 1
    if run:
        multiplicity[str(run)] = multiplicity.get(str(run), 0) + 1
        if run > 1:
            shared.add(previous)
    del flat
    sources: list[SourceOverlap] = []
    for source_id, blocks in sorted(block_sets.items()):
        unique = len(blocks - shared)
        sources.append(
            SourceOverlap(
                source_id=source_id,
                entries=len(blocks),
                unique=unique,
                shared_with_any=len(blocks) - unique,
            )
        )
    return OverlapSummary(
        union_entries=union_count,
        sum_entries=sum_entries,
        duplicate_entries=max(0, sum_entries - union_count),
        sources=sources,
        multiplicity=multiplicity,
    )


def pairwise_overlap(
    block_sets: Mapping[str, set[str]],
    source_ids: Iterable[str],
    *,
    min_entries: int = 1,
) -> list[dict[str, object]]:
    ids = sorted(set(source_ids))
    rows: list[dict[str, object]] = []
    for left_id, right_id in combinations(ids, 2):
        left = block_sets.get(left_id)
        right = block_sets.get(right_id)
        if left is None or right is None or not left or not right:
            continue
        intersection = len(left & right)
        if intersection < min_entries:
            continue
        union = len(left) + len(right) - intersection
        rows.append(
            {
                "left": left_id,
                "right": right_id,
                "left_entries": len(left),
                "right_entries": len(right),
                "intersection": intersection,
                "jaccard": round(intersection / union, 4) if union else 0.0,
                "overlap_of_smaller": round(intersection / min(len(left), len(right)), 4),
            }
        )
    rows.sort(key=lambda row: (-int(row["intersection"]), str(row["left"]), str(row["right"])))
    return rows


@dataclass
class Conflict:
    allowed: str
    kind: str  # project_allow | source_allow
    conflicting_rule: str
    blocking_sources: list[str]
    covered_allowed_rules: list[str]

    def as_dict(self) -> dict[str, object]:
        return {
            "allowed": self.allowed,
            "kind": self.kind,
            "conflicting_block": self.conflicting_rule,
            "blocking_sources": list(self.blocking_sources),
            "allows_covering_block": list(self.covered_allowed_rules),
        }


def find_conflicts(
    block_sets: Mapping[str, set[str]],
    allows: Iterable[str],
    *,
    kind: str = "source_allow",
    limit: int = 5000,
) -> list[Conflict]:
    """Find allow rules that are contradicted by an equal or parent block rule.

    A source exception only removes that source's own contribution.  When
    another source blocks the same name or a parent suffix, the exception still
    wins at runtime (AdGuard) or removes the whole subtree (flat formats).  The
    report makes that trade-off visible.
    """
    union = merge_blocks(block_sets.values())
    allow_set = set(allows)
    conflicts: list[Conflict] = []
    for allowed in sorted(allow_set):
        for suffix in iter_suffixes(allowed):
            if suffix not in union:
                continue
            blocking = [source_id for source_id, blocks in sorted(block_sets.items()) if suffix in blocks]
            if not blocking:
                continue
            covered = [item for item in iter_suffixes(suffix) if item in allow_set]
            conflicts.append(
                Conflict(
                    allowed=allowed,
                    kind=kind,
                    conflicting_rule=suffix,
                    blocking_sources=blocking,
                    covered_allowed_rules=covered,
                )
            )
            if len(conflicts) >= limit:
                return conflicts
            # The most specific block rule determines the outcome; reporting
            # every less-specific ancestor as a separate conflict is noise.
            break
    return conflicts


def first_owner_attribution(
    ordered_sources: Iterable[str],
    block_sets: Mapping[str, set[str]],
) -> dict[str, int]:
    """Count entries attributed to the first source that contributes them.

    The order must be stable (config order is used by the compiler).
    """
    seen: set[str] = set()
    result: dict[str, int] = {}
    for source_id in ordered_sources:
        blocks = block_sets.get(source_id)
        if not blocks:
            result[source_id] = 0
            continue
        new = blocks - seen
        result[source_id] = len(new)
        seen |= new
    return result


def suffix_relation_summary(block_sets: Mapping[str, set[str]]) -> dict[str, int]:
    """Count parent/child relations inside the union (diagnostic only).

    A parent block makes a child block redundant.  These counts help explain why
    the rule count can be larger than the number of independently effective
    entries, but they are never used to silently delete rules.
    """
    union = merge_blocks(block_sets.values())
    redundant_children = 0
    # Walking every domain's suffixes on multi-million sets is expensive, so
    # only check domains that have at least three labels (the only case where a
    # parent can be a separate registrable domain).
    for domain in union:
        if domain.count(".") < 2:
            continue
        current = domain
        while "." in current:
            current = current.split(".", 1)[1]
            if current in union:
                redundant_children += 1
                break
    return {"domains_with_blocked_ancestor": redundant_children}
