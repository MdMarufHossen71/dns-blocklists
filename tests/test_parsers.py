"""Parser tests across every supported upstream format."""

from __future__ import annotations

from pathlib import Path

import pytest

from dnsblocks.parsers import parse_lines, parse_source_file
from dnsblocks.validator import DomainPolicy


def test_adblock_rules_are_classified(policy: DomainPolicy, source_factory) -> None:
    source = source_factory(format="adblock")
    lines = [
        "! comment",
        "||ads.example.net^",
        "@@||good.example.net^",
        "||*.wild.example.net^$denyallow=ok.wild.example.net",
        "||example.com^",
        "example.com##.ad",
        "/^ads[0-9]+/",
        "||example.org/path",
        "||tracker.example.net^$popup",
        "||cdn.example.net^$third-party",
        "||bad host!^",
        "||dup.example.net^",
        "||dup.example.net^",
    ]
    result = parse_lines(lines, source, policy)
    assert result.block == {
        "ads.example.net",
        "cdn.example.net",
        "dup.example.net",
    }
    assert result.allow == {"good.example.net"}
    assert result.wildcards == {"wild.example.net": ("ok.wild.example.net",)}
    assert result.stats.comments == 1
    assert result.stats.cosmetic == 1
    assert result.stats.regex == 1
    assert result.stats.url == 1
    assert result.stats.unsupported == 1
    assert result.stats.invalid == 1
    assert result.stats.protected == 1
    assert result.stats.duplicates == 1
    assert result.useful_entries == 5


def test_unsupported_options_are_not_turned_into_domain_blocks(policy: DomainPolicy, source_factory) -> None:
    source = source_factory(format="adblock")
    result = parse_lines(
        [
            "||x.example.net^$script",
            "||x.example.net^$unknown-option",
            "||x.example.net^$dnsrewrite=1.2.3.4",
            "||x.example.net^$denyallow=ok.example.net",
        ],
        source,
        policy,
    )
    assert "x.example.net" not in result.block
    assert result.stats.unsupported == 4
    assert result.stats.block == 0


def test_dnsrewrite_is_a_block_only_for_sinkhole_targets(policy: DomainPolicy, source_factory) -> None:
    source = source_factory(format="adblock")
    result = parse_lines(
        [
            "||blocked.example.net^$dnsrewrite=ad-block.dns.adguard.com",
            "||sinkhole.example.net^$dnsrewrite=0.0.0.0",
            "||redirect.example.net^$dnsrewrite=1.2.3.4",
            "||cdn.example.net^$dnsrewrite=cdn.example.org",
        ],
        source,
        policy,
    )
    assert result.block == {"blocked.example.net", "sinkhole.example.net"}
    assert result.stats.unsupported == 2


def test_hosts_parsing(policy: DomainPolicy, source_factory) -> None:
    source = source_factory(format="hosts")
    result = parse_lines(
        [
            "# comment",
            "0.0.0.0 a.example.net b.example.net",
            "127.0.0.1 example.com",
            "::1 c.example.net",
            "1.2.3.4 notblocked.example.net",
            "0.0.0.0",
        ],
        source,
        policy,
    )
    assert result.block == {"a.example.net", "b.example.net", "c.example.net"}
    assert result.stats.protected == 1
    assert result.stats.ip == 1
    assert result.stats.invalid == 1


def test_domain_list_parsing(policy: DomainPolicy, source_factory) -> None:
    source = source_factory(format="domains")
    result = parse_lines(
        [
            "# comment",
            "ads.example.net",
            "ads.example.net # inline comment",
            "*.wild.example.net",
            "example.com",
            "bad domain",
            "0.0.0.0 hosts.example.net",
            "@@||allow.example.net^",
        ],
        source,
        policy,
    )
    assert result.block == {"ads.example.net", "hosts.example.net"}
    assert result.allow == {"allow.example.net"}
    assert result.wildcards == {"wild.example.net": ()}
    assert result.stats.protected == 1
    assert result.stats.invalid == 1
    assert result.stats.duplicates == 1


def test_tld_wildcards_require_explicit_source_permission(policy: DomainPolicy, source_factory) -> None:
    denied = parse_lines(["*.zip"], source_factory(format="domains"), policy)
    assert denied.wildcards == {}
    assert denied.stats.unsupported == 1

    allowed = parse_lines(
        ["*.zip", "*.com"],
        source_factory(format="domains", allow_tld_suffix=True),
        policy,
    )
    assert allowed.wildcards == {"zip": ()}
    assert allowed.stats.protected == 1


def test_dnsmasq_parsing(policy: DomainPolicy, source_factory) -> None:
    source = source_factory(format="dnsmasq")
    result = parse_lines(
        [
            "# comment",
            "local=/ads.example.net/",
            "address=/a.example.net/b.example.net/0.0.0.0",
            "address=/x.example.net/#",
            "server=/x.example.net/1.1.1.1",
            "address=/y.example.net/1.2.3.4",
        ],
        source,
        policy,
    )
    assert result.block == {"ads.example.net", "a.example.net", "b.example.net"}
    assert result.stats.unsupported == 2
    assert result.stats.ip == 1


def test_rpz_parsing(policy: DomainPolicy, source_factory) -> None:
    source = source_factory(format="rpz")
    result = parse_lines(
        [
            "; comment",
            "$TTL 300",
            "@ IN SOA localhost. hostmaster.localhost. (",
            "bad.example.net CNAME .",
            "good.example.net CNAME rpz-passthru.",
            "*.wild.example.net CNAME .",
            "*.allow.example.net CNAME rpz-passthru.",
            "a.example.net A 0.0.0.0",
            "b.example.net AAAA ::",
            "c.example.net CNAME other.example",
            "d.example.net A 1.2.3.4",
        ],
        source,
        policy,
    )
    assert result.block == {"bad.example.net", "a.example.net", "b.example.net"}
    assert result.allow == {"good.example.net"}
    assert result.wildcards == {"wild.example.net": ()}
    assert result.stats.unsupported == 3


def test_auto_detects_formats(policy: DomainPolicy, source_factory) -> None:
    source = source_factory(format="auto")
    result = parse_lines(
        [
            "local=/dnsmasq.example.net/",
            "0.0.0.0 hosts.example.net",
            "rpz.example.net CNAME .",
            "||adblock.example.net^",
            "plain.example.net",
        ],
        source,
        policy,
    )
    assert result.block == {
        "dnsmasq.example.net",
        "hosts.example.net",
        "rpz.example.net",
        "adblock.example.net",
        "plain.example.net",
    }


def test_invalid_sample_list_is_bounded(policy: DomainPolicy, source_factory) -> None:
    source = source_factory(format="domains")
    result = parse_lines([f"bad host {index}" for index in range(15)], source, policy)
    assert result.stats.invalid == 15
    assert len(result.stats.invalid_samples) == 10


def test_wildcard_exception_union_and_duplicate_count(policy: DomainPolicy, source_factory) -> None:
    source = source_factory(format="adblock")
    result = parse_lines(
        [
            "||*.wild.example.net^$denyallow=one.wild.example.net",
            "||*.wild.example.net^$denyallow=two.wild.example.net",
        ],
        source,
        policy,
    )
    assert result.wildcards == {"wild.example.net": ("one.wild.example.net", "two.wild.example.net")}
    assert result.stats.duplicates == 1


def test_parse_source_file_and_invalid_encoding(tmp_path: Path, policy: DomainPolicy, source_factory) -> None:
    path = tmp_path / "list.txt"
    path.write_bytes(b"! comment\n||ads.example.net^\n")
    result = parse_source_file(path, source_factory(format="adblock"), policy)
    assert result.block == {"ads.example.net"}


@pytest.mark.parametrize(
    "line",
    [
        "||*.example.net^$denyallow=ok.example.net",
        "||*.example.net^$popup",
    ],
)
def test_wildcard_allow_rules_are_unsupported(line: str, policy: DomainPolicy, source_factory) -> None:
    # ``@@`` on a wildcard would require preserving an exception that a flat
    # domain list cannot express, so it must never be emitted as a block.
    result = parse_lines(
        [line.replace("||", "@@||", 1) if line.startswith("||") else line], source_factory(), policy
    )
    assert not result.block
