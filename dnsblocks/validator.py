"""Hostname policy validation and protected-domain enforcement."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from .normalizer import (
    MAX_DOMAIN_LENGTH,
    MAX_LABEL_LENGTH,
    NormalizationError,
    is_ip_literal,
    iter_suffixes,
    normalize_domain,
    normalize_tld_suffix,
)

_LABEL_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$")

# Never block these TLDs even when processing an explicit TLD-wildcard source.
# Country-code TLDs are not all protected because legitimate abuse-focused lists
# (opt-in only) intentionally cover some of them; the core infrastructure TLDs
# below would cause catastrophic breakage.
PROTECTED_TLDS = frozenset(
    {
        "arpa",
        "com",
        "edu",
        "gov",
        "int",
        "mil",
        "net",
        "org",
        "alt",
        "corp",
        "example",
        "home",
        "internal",
        "intranet",
        "invalid",
        "lan",
        "local",
        "localhost",
        "onion",
        "private",
        "test",
    }
)


@dataclass(frozen=True)
class ValidationResult:
    ok: bool
    reason: str = "ok"
    detail: str = ""

    def __bool__(self) -> bool:
        return self.ok


@dataclass
class DomainPolicy:
    """Protected names, public suffixes and hostname validation."""

    exact_protected: set[str] = field(default_factory=set)
    suffix_protected: set[str] = field(default_factory=set)
    public_suffixes: set[str] = field(default_factory=set)

    @classmethod
    def load(cls, protected_path: Path, public_suffix_path: Path | None = None) -> DomainPolicy:
        policy = cls()
        policy._load_patterns(protected_path)
        if public_suffix_path and public_suffix_path.is_file():
            for line in _iter_rule_lines(public_suffix_path):
                try:
                    suffix = normalize_domain(line, allow_single_label=False)
                except NormalizationError:
                    continue
                policy.public_suffixes.add(suffix)
        return policy

    def _load_patterns(self, path: Path) -> None:
        for raw in _iter_rule_lines(path):
            value = raw.strip()
            if not value:
                continue
            if value.startswith("*."):
                suffix = value[2:].strip().lower().rstrip(".")
                if suffix:
                    self.suffix_protected.add(suffix)
                continue
            domain = value.lower().rstrip(".")
            if domain:
                self.exact_protected.add(domain)
                # Protection of a named domain includes its subdomains.  This is
                # intentional for local infrastructure and reserved domains.
                self.suffix_protected.add(domain)

    def is_protected(self, domain: str) -> bool:
        if domain in self.exact_protected:
            return True
        return any(suffix in self.suffix_protected for suffix in iter_suffixes(domain))

    def is_public_suffix(self, domain: str) -> bool:
        return domain in self.public_suffixes

    def validate_domain(
        self,
        domain: str,
        *,
        allow_single_label: bool = False,
        allow_tld: bool = False,
    ) -> ValidationResult:
        """Validate an already-normalized ASCII hostname."""
        if not domain:
            return ValidationResult(False, "empty")
        if len(domain) > MAX_DOMAIN_LENGTH:
            return ValidationResult(False, "domain_too_long")
        if is_ip_literal(domain):
            return ValidationResult(False, "ip_address")
        if domain in self.exact_protected:
            return ValidationResult(False, "protected_domain", domain)
        if any(suffix in self.suffix_protected for suffix in iter_suffixes(domain)):
            return ValidationResult(False, "protected_suffix", domain)
        if domain in self.public_suffixes:
            return ValidationResult(False, "public_suffix", domain)

        labels = domain.split(".")
        if any(not label or len(label) > MAX_LABEL_LENGTH for label in labels):
            return ValidationResult(False, "invalid_syntax")
        for label in labels:
            if not _LABEL_RE.match(label):
                return ValidationResult(False, "invalid_syntax", label)
        if len(labels) == 1:
            if allow_tld:
                if domain in PROTECTED_TLDS or self.is_protected(domain):
                    return ValidationResult(False, "protected_tld", domain)
                return ValidationResult(True)
            if not allow_single_label:
                return ValidationResult(False, "single_label", domain)
            return ValidationResult(True)
        if labels[-1].isdigit() or labels[-1][0].isdigit():
            return ValidationResult(False, "invalid_tld", domain)
        return ValidationResult(True)

    def validate_tld_suffix(self, suffix: str) -> ValidationResult:
        try:
            normalized = normalize_tld_suffix(suffix)
        except NormalizationError as exc:
            return ValidationResult(False, exc.reason, suffix)
        if normalized in PROTECTED_TLDS:
            return ValidationResult(False, "protected_tld", normalized)
        if self.is_protected(normalized):
            return ValidationResult(False, "protected_tld", normalized)
        return ValidationResult(True)

    def normalized_or_error(
        self,
        value: str,
        *,
        allow_single_label: bool = False,
    ) -> tuple[str | None, str]:
        try:
            name = normalize_domain(value, allow_single_label=allow_single_label)
        except NormalizationError as exc:
            return None, exc.reason
        result = self.validate_domain(name, allow_single_label=allow_single_label)
        if not result.ok:
            return None, result.reason
        return name, "ok"


def _iter_rule_lines(path: Path):
    if not path.is_file():
        return
    with path.open("r", encoding="utf-8-sig", errors="replace") as handle:
        for line in handle:
            text = line.strip()
            if not text or text.startswith("#") or text.startswith("!") or text.startswith(";"):
                continue
            yield text.split("#", 1)[0].strip()
