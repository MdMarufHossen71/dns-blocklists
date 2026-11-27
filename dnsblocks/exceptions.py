"""Allowlist, denylist, source exceptions and conflict resolution."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from .config import ConfigError, Registry
from .normalizer import (
    NormalizationError,
    first_suffix_match,
    is_subdomain_or_equal,
    normalize_domain,
)
from .validator import DomainPolicy


@dataclass
class RuleFile:
    label: str
    domains: set[str] = field(default_factory=set)
    invalid: list[dict[str, str]] = field(default_factory=list)
    protected: list[str] = field(default_factory=list)
    duplicates: int = 0

    @property
    def size(self) -> int:
        return len(self.domains)


@dataclass
class SourceExceptions:
    allow: dict[str, set[str]] = field(default_factory=dict)
    deny: dict[str, set[str]] = field(default_factory=dict)
    invalid: list[dict[str, str]] = field(default_factory=list)
    protected: list[dict[str, str]] = field(default_factory=list)

    def allow_for(self, source_id: str) -> set[str]:
        return self.allow.get(source_id, set())

    def deny_for(self, source_id: str) -> set[str]:
        return self.deny.get(source_id, set())

    def apply(self, source_id: str, block: set[str]) -> dict[str, int]:
        allow = self.allow_for(source_id)
        deny = self.deny_for(source_id)
        removed = len(block & allow)
        block.difference_update(allow)
        before = len(block)
        block.update(deny)
        return {"removed": removed, "added": len(block) - before}


@dataclass
class ExceptionResolution:
    flat_blocks: set[str]
    adguard_blocks: set[str]
    allows: set[str]
    removed_by_allow: int
    ancestor_conflicts: list[dict[str, object]]
    deny_allows_removed: int


def _clean_rule_line(line: str) -> str:
    text = line.strip().lstrip("\ufeff")
    if not text or text.startswith(("#", "!", ";", "//", "[")):
        return ""
    if "#" in text:
        text = text.split("#", 1)[0].strip()
    if not text:
        return ""
    if text.startswith("@@"):
        text = text[2:]
    if text.startswith("||"):
        text = text[2:]
    elif text.startswith("|"):
        return ""
    if text.endswith("^"):
        text = text[:-1]
    if text.startswith("*."):
        text = text[2:]
    text = text.strip().rstrip(".")
    if any(char in text for char in "/*?$:[]\\|^"):
        return ""
    return text


def _normalize_rule_domain(value: str, policy: DomainPolicy) -> tuple[str | None, str]:
    """Normalize an allow/deny rule.

    Single-label names are accepted only when the policy protects them. This
    keeps ``localhost`` visible as a protected name while preventing a rule such
    as ``com`` from silently allowing or denying an entire TLD.
    """
    try:
        domain = normalize_domain(value)
    except NormalizationError as exc:
        if exc.reason != "single_label":
            return None, exc.reason
        try:
            domain = normalize_domain(value, allow_single_label=True)
        except NormalizationError as second:
            return None, second.reason
        validation = policy.validate_domain(domain, allow_single_label=True)
        if validation.reason.startswith("protected"):
            return domain, validation.reason
        return None, "single_label_not_allowed"
    validation = policy.validate_domain(domain)
    if not validation.ok:
        return domain, validation.reason
    return domain, "ok"


def load_rule_file(path: Path, policy: DomainPolicy, *, kind: str) -> RuleFile:
    result = RuleFile(label=kind)
    if not path.is_file():
        return result
    with path.open("r", encoding="utf-8-sig", errors="replace") as handle:
        for line_no, raw in enumerate(handle, start=1):
            cleaned = _clean_rule_line(raw)
            if not cleaned:
                continue
            domain, reason = _normalize_rule_domain(cleaned, policy)
            if domain is None:
                if len(result.invalid) < 20:
                    result.invalid.append({"line": str(line_no), "text": raw.strip()[:160], "reason": reason})
                continue
            if reason.startswith("protected"):
                if domain not in result.protected:
                    result.protected.append(domain)
                continue
            if reason != "ok":
                if len(result.invalid) < 20:
                    result.invalid.append({"line": str(line_no), "text": raw.strip()[:160], "reason": reason})
                continue
            if domain in result.domains:
                result.duplicates += 1
            else:
                result.domains.add(domain)
    return result


def load_source_exceptions(
    path: Path,
    registry: Registry,
    policy: DomainPolicy,
) -> SourceExceptions:
    result = SourceExceptions()
    if not path.is_file():
        return result
    try:
        with path.open("r", encoding="utf-8") as handle:
            data = yaml.safe_load(handle) or {}
    except yaml.YAMLError as exc:
        raise ConfigError(f"Invalid YAML in {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ConfigError(f"{path} must contain a mapping")
    sources = data.get("sources") or {}
    if not isinstance(sources, dict):
        raise ConfigError(f"{path}: 'sources' must be a mapping")
    for source_id, rules in sources.items():
        if source_id not in registry:
            raise ConfigError(f"{path}: unknown source id {source_id!r}")
        if not isinstance(rules, dict):
            raise ConfigError(f"{path}: source {source_id!r} must map to allow/deny lists")
        for kind in ("allow", "deny"):
            values = rules.get(kind) or []
            if not isinstance(values, list):
                raise ConfigError(f"{path}: {source_id}.{kind} must be a list")
            target = result.allow if kind == "allow" else result.deny
            target.setdefault(source_id, set())
            for raw in values:
                domain, reason = _normalize_rule_domain(str(raw), policy)
                if domain is None:
                    result.invalid.append({"source": source_id, "value": str(raw), "reason": reason})
                    continue
                if reason.startswith("protected"):
                    result.protected.append({"source": source_id, "value": domain, "reason": reason})
                    continue
                if reason != "ok":
                    result.invalid.append({"source": source_id, "value": domain, "reason": reason})
                    continue
                target[source_id].add(domain)
    return result


def merge_denylist(
    blocks: set[str],
    allows: set[str],
    deny: Iterable[str],
    protected: Iterable[str],
) -> tuple[int, int]:
    """Apply the project denylist.  Deny wins over allow.

    Returns ``(added, allows_removed)``.  Protected domains are filtered by the
    caller; this function still refuses to add them if present.
    """
    protected_set = set(protected)
    added = 0
    allows_removed = 0
    for domain in deny:
        if domain in protected_set:
            continue
        if domain not in blocks:
            blocks.add(domain)
            added += 1
        # A more specific allow rule would otherwise win in AdGuard output.
        # Remove both ancestor and descendant allows covering the denied name.
        conflicting = {
            allow
            for allow in allows
            if is_subdomain_or_equal(allow, domain) or is_subdomain_or_equal(domain, allow)
        }
        if conflicting:
            allows.difference_update(conflicting)
            allows_removed += len(conflicting)
    return added, allows_removed


def _match_removed(domain: str, removed_suffixes: set[str]) -> str | None:
    return first_suffix_match(domain, removed_suffixes)


def resolve_exceptions(blocks: set[str], allows: set[str]) -> ExceptionResolution:
    """Resolve allow rules for flat and AdGuard outputs.

    - AdGuard output keeps parent block rules and emits explicit @@ exceptions;
      AdGuard matches the more specific exception.
    - Flat formats cannot express exceptions.  An allowed subtree is removed,
      and a blocked ancestor of an allowed domain is unblocked too, because
      otherwise the exception would be ineffective.  Every such cascade is
      reported.
    """
    adguard_blocks: set[str] = set()
    removed_by_allow = 0
    for domain in blocks:
        if first_suffix_match(domain, allows) is not None:
            removed_by_allow += 1
        else:
            adguard_blocks.add(domain)

    blocked_ancestors: set[str] = set()
    for allowed in allows:
        current = allowed
        while "." in current:
            current = current.split(".", 1)[1]
            if current in blocks:
                blocked_ancestors.add(current)

    removed_suffixes = set(allows) | blocked_ancestors
    flat_blocks: set[str] = set()
    removed_by: dict[str, int] = {}
    for domain in blocks:
        matched = _match_removed(domain, removed_suffixes)
        if matched is None:
            flat_blocks.add(domain)
        else:
            removed_by[matched] = removed_by.get(matched, 0) + 1

    conflicts: list[dict[str, object]] = []
    for allowed in sorted(allows):
        ancestors = []
        current = allowed
        while "." in current:
            current = current.split(".", 1)[1]
            if current in blocked_ancestors:
                ancestors.append(current)
        if ancestors:
            conflicts.append(
                {
                    "allowed": allowed,
                    "blocked_ancestors": ancestors,
                    "cascade_removed": sum(removed_by.get(item, 0) for item in ancestors),
                }
            )

    return ExceptionResolution(
        flat_blocks=flat_blocks,
        adguard_blocks=adguard_blocks,
        allows=set(allows),
        removed_by_allow=removed_by_allow,
        ancestor_conflicts=conflicts,
        deny_allows_removed=0,
    )


def filter_protected(blocks: set[str], policy: DomainPolicy) -> list[str]:
    removed = [domain for domain in blocks if policy.is_protected(domain)]
    for domain in removed:
        blocks.discard(domain)
    return removed
