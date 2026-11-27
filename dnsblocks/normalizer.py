"""Domain normalization and low-level hostname helpers.

Normalization is intentionally conservative.  A value that cannot be converted
to a valid DNS hostname is rejected instead of being "repaired" into something
that might block an unrelated domain.
"""

from __future__ import annotations

import ipaddress
import re
import unicodedata
from collections.abc import Iterable, Iterator

import idna

_LABEL_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$")
_ASCII_DOMAIN_RE = re.compile(r"^[a-z0-9.-]+$")
_CONTROL_RE = re.compile(r"[\x00-\x20\x7f]")
_DOT_VARIANTS = str.maketrans({"\u3002": ".", "\uff0e": ".", "\uff61": "."})

MAX_DOMAIN_LENGTH = 253
MAX_LABEL_LENGTH = 63


class NormalizationError(ValueError):
    """Raised when a value cannot be normalized to a valid hostname."""

    def __init__(self, reason: str, value: str = ""):
        self.reason = reason
        self.value = value
        super().__init__(f"{reason}: {value!r}" if value else reason)


def _prepare(value: str) -> str:
    if not isinstance(value, str):
        raise NormalizationError("not_a_string")
    text = unicodedata.normalize("NFC", value.strip())
    if not text:
        raise NormalizationError("empty")
    if _CONTROL_RE.search(text):
        raise NormalizationError("whitespace_or_control_character", value)
    text = text.translate(_DOT_VARIANTS)
    if text.endswith("."):
        text = text[:-1]
    if not text:
        raise NormalizationError("root_domain")
    if text.startswith(".") or ".." in text or text.endswith("."):
        raise NormalizationError("empty_label", value)
    # Detect textual IP addresses before rejecting the characters they use, so
    # the rejection reason is accurate for IPv6 and bracketed literals.
    if is_ip_literal(text):
        raise NormalizationError("ip_address", value)
    if any(char in text for char in "/*?:[]@\\|^$#%"):
        raise NormalizationError("forbidden_character", value)
    return text


def _to_ascii(text: str) -> str:
    if text.isascii():
        return text.lower()
    try:
        encoded = idna.encode(text, uts46=True, std3_rules=True).decode("ascii")
    except (idna.IDNAError, UnicodeError, ValueError) as exc:
        raise NormalizationError("idna_encoding_failed", text) from exc
    return encoded.lower()


def normalize_domain(
    value: str,
    *,
    allow_single_label: bool = False,
    allow_tld: bool = False,
) -> str:
    """Return an ASCII, lowercase, trailing-dot-free hostname.

    ``allow_single_label`` is only used for explicit allow/deny files and
    wildcard TLD parsing.  It never enables single-label blocking by default.
    """
    text = _prepare(value)
    ascii_text = _to_ascii(text)
    if not ascii_text:
        raise NormalizationError("empty")
    if len(ascii_text) > MAX_DOMAIN_LENGTH:
        raise NormalizationError("domain_too_long", value)
    if not _ASCII_DOMAIN_RE.match(ascii_text):
        raise NormalizationError("invalid_characters", value)

    # IP literals are never valid DNS block entries.  Check before label
    # validation because 1.2.3.4 would otherwise look like a hostname.
    if is_ip_literal(ascii_text):
        raise NormalizationError("ip_address", value)

    labels = ascii_text.split(".")
    if any(not label for label in labels):
        raise NormalizationError("empty_label", value)
    for label in labels:
        if len(label) > MAX_LABEL_LENGTH:
            raise NormalizationError("label_too_long", value)
        if not _LABEL_RE.match(label):
            if label.startswith("-") or label.endswith("-"):
                raise NormalizationError("hyphen_at_label_edge", value)
            raise NormalizationError("invalid_label", value)

    if len(labels) == 1:
        if allow_tld:
            if labels[0].isdigit():
                raise NormalizationError("numeric_tld", value)
            return ascii_text
        if not allow_single_label:
            raise NormalizationError("single_label", value)
        return ascii_text

    if labels[-1].isdigit() or labels[-1][0].isdigit():
        raise NormalizationError("invalid_tld", value)
    if ascii_text.startswith("xn--") and "." not in ascii_text:
        raise NormalizationError("single_label", value)
    return ascii_text


def normalize_tld_suffix(value: str) -> str:
    """Normalize a single-label suffix used by explicit TLD wildcard rules."""
    normalized = normalize_domain(value, allow_single_label=True, allow_tld=True)
    if "." in normalized:
        raise NormalizationError("not_a_tld", value)
    return normalized


def is_ip_literal(value: str) -> bool:
    text = value.strip().strip("[]")
    if not text:
        return False
    try:
        ipaddress.ip_address(text)
        return True
    except ValueError:
        return False


def is_private_or_reserved_ip(value: str) -> bool:
    try:
        address = ipaddress.ip_address(value.strip().strip("[]"))
    except ValueError:
        return False
    return bool(
        address.is_private
        or address.is_loopback
        or address.is_link_local
        or address.is_multicast
        or address.is_reserved
        or address.is_unspecified
    )


def label_count(domain: str) -> int:
    return domain.count(".") + 1


def iter_suffixes(domain: str) -> Iterator[str]:
    """Yield the domain and each parent suffix, e.g. a.b.com, b.com, com."""
    current = domain
    while current:
        yield current
        index = current.find(".")
        if index < 0:
            return
        current = current[index + 1 :]


def first_suffix_match(domain: str, suffixes: Iterable[str] | set[str]) -> str | None:
    for suffix in iter_suffixes(domain):
        if suffix in suffixes:
            return suffix
    return None


def is_subdomain_or_equal(child: str, parent: str) -> bool:
    return child == parent or child.endswith("." + parent)


def domains_to_text(domains: Iterable[str]) -> str:
    return "\n".join(sorted(domains))


def dedupe_sorted(domains: Iterable[str]) -> list[str]:
    return sorted(set(domains))
