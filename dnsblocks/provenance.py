"""Provenance helpers and manual false-positive review candidates.

Nothing in this module changes blocking behaviour.  Popular domains are used
only to prioritise human review; being popular is not evidence of safety.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

from .normalizer import NormalizationError, iter_suffixes, normalize_domain


@dataclass
class Candidate:
    blocked: str
    popular: str
    relation: str  # exact | subdomain | ancestor | wildcard
    sources: list[str]

    def as_dict(self) -> dict[str, object]:
        return {
            "blocked": self.blocked,
            "popular": self.popular,
            "relation": self.relation,
            "sources": list(self.sources),
        }


def load_popular_domains(path: Path) -> set[str]:
    domains: set[str] = set()
    if not path.is_file():
        return domains
    with path.open("r", encoding="utf-8-sig", errors="replace") as handle:
        for line in handle:
            text = line.strip()
            if not text or text.startswith("#"):
                continue
            text = text.split("#", 1)[0].strip()
            try:
                domains.add(normalize_domain(text))
            except NormalizationError:
                continue
    return domains


def find_false_positive_candidates(
    blocks: set[str],
    popular: set[str],
    *,
    wildcards: Mapping[str, tuple[str, ...]] | None = None,
    block_sets: Mapping[str, set[str]] | None = None,
    limit: int = 500,
) -> dict[str, object]:
    """Find blocked names that overlap popular legitimate services.

    Reports are capped.  ``candidates`` contains detailed samples, while the
    counters remain exact.
    """
    exact = 0
    subdomains = 0
    ancestors = 0
    wildcard_hits = 0
    by_popular: dict[str, int] = {}
    samples: list[Candidate] = []
    seen: set[tuple[str, str, str]] = set()

    def add(blocked: str, pop: str, relation: str) -> None:
        key = (blocked, pop, relation)
        if key in seen:
            return
        seen.add(key)
        if len(samples) >= limit:
            return
        sources: list[str] = []
        if block_sets:
            sources = [source_id for source_id, entries in sorted(block_sets.items()) if blocked in entries]
        samples.append(Candidate(blocked=blocked, popular=pop, relation=relation, sources=sources))

    for domain in blocks:
        if domain in popular:
            exact += 1
            by_popular[domain] = by_popular.get(domain, 0) + 1
            add(domain, domain, "exact")
            continue
        for suffix in iter_suffixes(domain):
            if suffix == domain:
                continue
            if suffix in popular:
                subdomains += 1
                by_popular[suffix] = by_popular.get(suffix, 0) + 1
                add(domain, suffix, "subdomain")
                break

    for pop in popular:
        for suffix in iter_suffixes(pop):
            if suffix == pop:
                continue
            if suffix in blocks:
                ancestors += 1
                by_popular[suffix] = by_popular.get(suffix, 0) + 1
                add(suffix, pop, "ancestor")
                break

    for suffix in sorted((wildcards or {}).keys()):
        for pop in popular:
            if pop == suffix or pop.endswith("." + suffix):
                wildcard_hits += 1
                by_popular[suffix] = by_popular.get(suffix, 0) + 1
                add(f"*.{suffix}", pop, "wildcard")

    top_popular = sorted(by_popular.items(), key=lambda item: (-item[1], item[0]))[:50]
    return {
        "total_candidates": exact + subdomains + ancestors + wildcard_hits,
        "counts": {
            "exact_popular_domain": exact,
            "subdomain_of_popular": subdomains,
            "blocked_ancestor_of_popular": ancestors,
            "wildcard_covers_popular": wildcard_hits,
        },
        "top_popular_domains": [{"domain": name, "candidates": count} for name, count in top_popular],
        "candidates": [candidate.as_dict() for candidate in samples],
        "note": (
            "Manual review only. Popularity is not proof that a domain is safe, "
            "and blocking some of these names may be intentional. Do not turn "
            "this report into an automatic allowlist."
        ),
    }


def render_false_positive_report(outputs: Mapping[str, Mapping[str, object]]) -> str:
    lines = [
        "# False-positive review candidates",
        "",
        "This report lists blocked domains that overlap with a curated list of",
        "popular legitimate services. It is a **prioritisation aid for human",
        "review**, not proof that a block is wrong and never an automatic",
        "allowlist. Some entries may be intentionally blocked, and many real",
        "false positives involve services that are not in the popular-domain",
        "seed list at all.",
        "",
        "If a candidate is a genuine false positive, report it with the domain,",
        "the affected output and a short reproduction. Add a reviewed override",
        "to `config/allowlist.txt` or a source-scoped exception in",
        "`config/source-exceptions.yaml`.",
        "",
    ]
    if not outputs:
        lines.append("No outputs were generated in this build.")
        return "\n".join(lines) + "\n"
    for output_id, report in outputs.items():
        counts = report.get("counts") or {}
        lines.append(f"## {output_id}")
        lines.append("")
        lines.append(f"- Candidates: {report.get('total_candidates', 0)}")
        for key, value in counts.items():  # type: ignore[union-attr]
            lines.append(f"- {key.replace('_', ' ')}: {value}")
        top = report.get("top_popular_domains") or []
        if top:
            lines.append("")
            lines.append("Most affected popular domains:")
            lines.append("")
            lines.append("| Popular domain | Candidates |")
            lines.append("| --- | ---: |")
            for item in top[:20]:  # type: ignore[union-attr]
                lines.append(f"| `{item['domain']}` | {item['candidates']} |")
        samples = report.get("candidates") or []
        if samples:
            lines.append("")
            lines.append("Sample candidates:")
            lines.append("")
            lines.append("| Blocked | Popular | Relation | Sources |")
            lines.append("| --- | --- | --- | --- |")
            for item in samples[:40]:  # type: ignore[union-attr]
                sources = ", ".join(item.get("sources") or []) or "—"
                lines.append(
                    f"| `{item['blocked']}` | `{item['popular']}` | {item['relation']} | {sources} |"
                )
        lines.append("")
    return "\n".join(lines) + "\n"
