"""Normalization, IDNA and hostname helper tests."""

from __future__ import annotations

import pytest

from dnsblocks.normalizer import (
    NormalizationError,
    first_suffix_match,
    is_ip_literal,
    is_private_or_reserved_ip,
    is_subdomain_or_equal,
    iter_suffixes,
    normalize_domain,
    normalize_tld_suffix,
)


def test_lowercases_and_strips_one_trailing_dot() -> None:
    assert normalize_domain("  Ads.Example.COM. ") == "ads.example.com"


def test_unicode_dot_variants() -> None:
    assert normalize_domain("example\u3002com") == "example.com"
    assert normalize_domain("example\uff0ecom") == "example.com"


def test_idna_encoding() -> None:
    assert normalize_domain("B\u00dcCHER.example") == "xn--bcher-kva.example"


def test_idna_rejects_invalid_labels() -> None:
    with pytest.raises(NormalizationError) as excinfo:
        normalize_domain("\U0001f600.example")
    assert excinfo.value.reason == "idna_encoding_failed"


@pytest.mark.parametrize(
    ("value", "reason"),
    [
        ("", "empty"),
        ("   ", "empty"),
        ("example.com..", "empty_label"),
        (".example.com", "empty_label"),
        ("exa mple.com", "whitespace_or_control_character"),
        ("https://example.com", "forbidden_character"),
        ("example.com/path", "forbidden_character"),
        ("bad_host.example", "invalid_characters"),
        ("-bad.example", "hyphen_at_label_edge"),
        ("bad-.example", "hyphen_at_label_edge"),
        ("192.168.1.1", "ip_address"),
        ("::1", "ip_address"),
        ("singlelabel", "single_label"),
        ("999.1.1.1", "invalid_tld"),
    ],
)
def test_rejects_unsafe_values(value: str, reason: str) -> None:
    with pytest.raises(NormalizationError) as excinfo:
        normalize_domain(value)
    assert excinfo.value.reason == reason


def test_single_label_needs_explicit_permission() -> None:
    assert normalize_domain("localhost", allow_single_label=True) == "localhost"
    with pytest.raises(NormalizationError):
        normalize_domain("localhost")


def test_tld_suffix_helpers() -> None:
    assert normalize_tld_suffix("ZIP") == "zip"
    with pytest.raises(NormalizationError):
        normalize_tld_suffix("two.labels")


def test_label_length_limit() -> None:
    with pytest.raises(NormalizationError) as excinfo:
        normalize_domain("a" * 64 + ".example")
    assert excinfo.value.reason == "label_too_long"


def test_domain_length_limit() -> None:
    value = ".".join(["a" * 60] * 5)
    with pytest.raises(NormalizationError) as excinfo:
        normalize_domain(value)
    assert excinfo.value.reason == "domain_too_long"


def test_suffix_iteration_and_matching() -> None:
    assert list(iter_suffixes("a.b.example.com")) == [
        "a.b.example.com",
        "b.example.com",
        "example.com",
        "com",
    ]
    assert first_suffix_match("a.b.example.com", {"example.com"}) == "example.com"
    assert first_suffix_match("a.b.example.com", {"other.test"}) is None
    assert is_subdomain_or_equal("a.example.com", "example.com")
    assert is_subdomain_or_equal("example.com", "example.com")
    assert not is_subdomain_or_equal("notexample.com", "example.com")


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("0.0.0.0", True),
        ("::1", True),
        ("[::1]", True),
        ("1.2.3.4", True),
        ("example.com", False),
        ("", False),
    ],
)
def test_ip_literal_detection(value: str, expected: bool) -> None:
    assert is_ip_literal(value) is expected


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("10.0.0.1", True),
        ("127.0.0.1", True),
        ("169.254.1.1", True),
        ("224.0.0.1", True),
        ("8.8.8.8", False),
        ("not-an-ip", False),
    ],
)
def test_private_or_reserved_ip(value: str, expected: bool) -> None:
    assert is_private_or_reserved_ip(value) is expected
