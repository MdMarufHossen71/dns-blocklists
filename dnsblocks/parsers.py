"""Format-aware parsers for upstream filter lists.

Every line is classified before it can influence a DNS output.  Recognized but
unrepresentable rules (cosmetic filters, regexes, URL rules, browser actions,
unsafe wildcards) are counted and sampled rather than being silently rewritten
into a broader domain block.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path

from .config import Source
from .normalizer import NormalizationError, is_ip_literal, normalize_domain
from .validator import DomainPolicy

_BLOCK_IPS = frozenset(
    {
        "0.0.0.0",
        "127.0.0.1",
        "::",
        "::1",
        "0:0:0:0:0:0:0:0",
        "0:0:0:0:0:0:0:1",
    }
)

_IP_FIRST_RE = re.compile(r"^\s*(?:\d{1,3}(?:\.\d{1,3}){3}|[0-9a-fA-F:]{2,}(?:%[\w.-]+)?)\s+\S")
_COSMETIC_MARKERS = ("##", "#@#", "#?#", "#$#", "#%#", "#@?#", "#@$#", "$$", "+js(")
_KNOWN_BENIGN_OPTIONS = frozenset(
    {
        "third-party",
        "~third-party",
        "first-party",
        "~first-party",
        "important",
        "all",
    }
)
_UNREPRESENTABLE_OPTIONS = frozenset(
    {
        "doc",
        "document",
        "removeparam",
        "csp",
        "redirect",
        "redirect-rule",
        "permissions",
        "header",
        "urltransform",
        "replace",
        "html",
        "inline-script",
        "inline-font",
        "webrtc",
        "object",
        "popup",
        "generichide",
        "elemhide",
        "specifichide",
        "genericblock",
        "badfilter",
        "match-case",
        "method",
        "domain",
        "from",
        "to",
        "client",
        "ctag",
        "app",
        "network",
        "dnstype",
        "strict-block",
        "elemhide-emulation",
    }
)
# ``$dnsrewrite=`` is only a blocking rule when it rewrites the answer to an
# address that cannot serve content. AdGuard's own DNS filters use
# ``ad-block.dns.adguard.com``; the other values are conventional sinkholes.
_DNSREWRITE_BLOCK_TARGETS = frozenset(
    {
        "ad-block.dns.adguard.com",
        "0.0.0.0",
        "127.0.0.1",
        "::",
        "::1",
        "nxdomain",
    }
)
_UNSUPPORTED_REASON = "non_dns_rule"


class RuleKind(str, Enum):
    BLOCK = "block"
    ALLOW = "allow"
    WILDCARD = "wildcard"
    IP = "ip"
    URL = "url"
    REGEX = "regex"
    COSMETIC = "cosmetic"
    UNSUPPORTED = "unsupported"
    INVALID = "invalid"
    PROTECTED = "protected"
    COMMENT = "comment"
    BLANK = "blank"


@dataclass(frozen=True)
class Rule:
    kind: RuleKind
    raw: str
    line_no: int
    value: str | None = None
    reason: str = ""
    exceptions: tuple[str, ...] = ()

    @property
    def is_domain_rule(self) -> bool:
        return self.kind in (RuleKind.BLOCK, RuleKind.ALLOW, RuleKind.PROTECTED)


@dataclass
class ParseStats:
    lines_total: int = 0
    comments: int = 0
    blank: int = 0
    block: int = 0
    allow: int = 0
    wildcard: int = 0
    ip: int = 0
    url: int = 0
    regex: int = 0
    cosmetic: int = 0
    unsupported: int = 0
    invalid: int = 0
    protected: int = 0
    duplicates: int = 0
    wildcard_exceptions: int = 0
    invalid_samples: list[dict[str, object]] = field(default_factory=list)
    unsupported_samples: list[dict[str, object]] = field(default_factory=list)
    protected_samples: list[dict[str, object]] = field(default_factory=list)

    def as_dict(self) -> dict[str, object]:
        return {
            "lines_total": self.lines_total,
            "comments": self.comments,
            "blank": self.blank,
            "block": self.block,
            "allow": self.allow,
            "wildcards": self.wildcard,
            "ip_rules": self.ip,
            "url_rules": self.url,
            "regex_rules": self.regex,
            "cosmetic_rules": self.cosmetic,
            "unsupported": self.unsupported,
            "invalid": self.invalid,
            "protected": self.protected,
            "duplicates": self.duplicates,
            "wildcard_exceptions": self.wildcard_exceptions,
            "invalid_samples": list(self.invalid_samples),
            "unsupported_samples": list(self.unsupported_samples),
            "protected_samples": list(self.protected_samples),
        }


@dataclass
class ParseResult:
    source_id: str
    block: set[str] = field(default_factory=set)
    allow: set[str] = field(default_factory=set)
    wildcards: dict[str, tuple[str, ...]] = field(default_factory=dict)
    stats: ParseStats = field(default_factory=ParseStats)

    @property
    def useful_entries(self) -> int:
        return len(self.block) + len(self.allow) + len(self.wildcards)

    def apply_exceptions(self, allow: Iterable[str], deny: Iterable[str]) -> dict[str, int]:
        """Apply source-scoped curation exceptions.

        ``allow`` removes only from this source; ``deny`` adds only to this
        source.  Neither becomes a global allow/deny rule.
        """
        removed = 0
        added = 0
        for domain in allow:
            if domain in self.block:
                self.block.discard(domain)
                removed += 1
        for domain in deny:
            if domain not in self.block:
                self.block.add(domain)
                added += 1
        return {"removed": removed, "added": added}


def _sample(store: list[dict[str, object]], line_no: int, text: str, reason: str) -> None:
    if len(store) >= 10:
        return
    store.append({"line": line_no, "text": text[:180], "reason": reason[:120]})


def _is_comment(s: str) -> bool:
    return (
        s.startswith("!")
        or s.startswith(";")
        or s.startswith("//")
        or (s.startswith("[") and s.endswith("]"))
        or (s.startswith("#") and not _is_cosmetic(s))
    )


def _is_cosmetic(s: str) -> bool:
    return any(marker in s for marker in _COSMETIC_MARKERS)


def _strip_inline_comment(s: str) -> str:
    if "#" in s:
        s = s.split("#", 1)[0]
    return s.strip()


def _looks_like_hosts(s: str) -> bool:
    return bool(_IP_FIRST_RE.match(s))


def _split_options(raw: str) -> tuple[str, str]:
    if "$" not in raw:
        return raw, ""
    host, _, options = raw.partition("$")
    return host, options


def _option_names(options: str) -> list[str]:
    names = []
    for part in options.split(","):
        part = part.strip()
        if not part:
            continue
        name = part.split("=", 1)[0].strip().lower()
        names.append(name)
    return names


def _denyallow(options: str) -> tuple[list[str], bool]:
    """Return denyallow values and whether the modifier was present."""
    for part in options.split(","):
        part = part.strip()
        if part.lower().startswith("denyallow="):
            value = part.split("=", 1)[1]
            return [item.strip() for item in value.split("|") if item.strip()], True
    return [], False


def _dnsrewrite_is_blocking(options: str) -> bool:
    """Return whether every ``dnsrewrite`` value is a known sinkhole target.

    Any arbitrary rewrite (for example to a real CDN address) is a redirect,
    not a block, and must stay unsupported rather than silently over-blocking.
    """
    values: list[str] = []
    for part in options.split(","):
        name, separator, value = part.strip().partition("=")
        if not separator or name.strip().lower() != "dnsrewrite":
            continue
        values.append(value.strip().lower().rstrip("."))
    return bool(values) and all(value in _DNSREWRITE_BLOCK_TARGETS for value in values)


class LineClassifier:
    def __init__(self, source: Source, policy: DomainPolicy):
        self.source = source
        self.policy = policy

    # -- public API ---------------------------------------------------------
    def classify(self, line: str, fmt: str, line_no: int) -> list[Rule]:
        s = line.strip().lstrip("\ufeff")
        if not s:
            return [Rule(RuleKind.BLANK, line, line_no)]
        if _is_cosmetic(s):
            return [Rule(RuleKind.COSMETIC, line, line_no, reason="cosmetic_filter")]
        if _is_comment(s):
            return [Rule(RuleKind.COMMENT, line, line_no)]

        if fmt == "hosts":
            return self._hosts(s, line, line_no)
        if fmt == "domains":
            return self._domains(s, line, line_no)
        if fmt == "dnsmasq":
            return self._dnsmasq(s, line, line_no)
        if fmt == "rpz":
            return self._rpz(s, line, line_no)
        if fmt == "auto":
            return self._auto(s, line, line_no)
        return self._adblock(s, line, line_no)

    # -- format handlers ----------------------------------------------------
    def _auto(self, s: str, raw: str, line_no: int) -> list[Rule]:
        if s.startswith(("address=", "local=", "server=")):
            return self._dnsmasq(s, raw, line_no)
        if _looks_like_hosts(s):
            return self._hosts(s, raw, line_no)
        if re.match(r"^\S+\s+(?:CNAME|A|AAAA)\s+", s):
            return self._rpz(s, raw, line_no)
        if s.startswith(("@@", "||", "|", "/")):
            return self._adblock(s, raw, line_no)
        return self._domains(s, raw, line_no)

    def _adblock(self, s: str, raw: str, line_no: int) -> list[Rule]:
        if "://" in s or s.startswith("|http") or s.startswith("|https"):
            return [Rule(RuleKind.URL, raw, line_no, reason="url_rule")]
        if s.startswith("/") and s.endswith("/"):
            return [Rule(RuleKind.REGEX, raw, line_no, reason="regex_rule")]
        if _looks_like_hosts(s):
            return self._hosts(s, raw, line_no)

        allow = False
        body = s
        if body.startswith("@@"):
            allow = True
            body = body[2:]
        if body.startswith("||"):
            body = body[2:]
        elif body.startswith("|"):
            return [Rule(RuleKind.URL, raw, line_no, reason="url_rule")]

        host_part, options = _split_options(body)
        host_part = host_part.strip()
        if not host_part:
            return [Rule(RuleKind.INVALID, raw, line_no, reason="empty_rule")]
        if "/" in host_part:
            return [Rule(RuleKind.URL, raw, line_no, reason="url_rule")]
        if host_part.endswith("^"):
            host_part = host_part[:-1]
        if not host_part:
            return [Rule(RuleKind.INVALID, raw, line_no, reason="empty_host")]

        option_names = _option_names(options)
        bad_options = [name for name in option_names if name.lstrip("~") in _UNREPRESENTABLE_OPTIONS]
        if bad_options:
            return [
                Rule(
                    RuleKind.UNSUPPORTED,
                    raw,
                    line_no,
                    reason=f"unsupported_option:{bad_options[0]}",
                )
            ]
        if any(name.lstrip("~") == "dnsrewrite" for name in option_names) and not _dnsrewrite_is_blocking(
            options
        ):
            return [
                Rule(
                    RuleKind.UNSUPPORTED,
                    raw,
                    line_no,
                    reason="unsupported_option:dnsrewrite",
                )
            ]
        unknown = [
            name
            for name in option_names
            if name.lstrip("~") not in _KNOWN_BENIGN_OPTIONS
            and name.lstrip("~") not in ("denyallow", "dnsrewrite")
        ]
        if unknown:
            return [
                Rule(
                    RuleKind.UNSUPPORTED,
                    raw,
                    line_no,
                    reason=f"unknown_option:{unknown[0]}",
                )
            ]

        deny_values, has_denyallow = _denyallow(options)

        if "*" in host_part or "?" in host_part:
            if not host_part.startswith("*.") or host_part.count("*") != 1:
                return [Rule(RuleKind.UNSUPPORTED, raw, line_no, reason="wildcard_rule")]
            suffix_raw = host_part[2:].strip()
            if not suffix_raw or "*" in suffix_raw or "?" in suffix_raw:
                return [Rule(RuleKind.UNSUPPORTED, raw, line_no, reason="wildcard_rule")]
            if allow:
                return [Rule(RuleKind.UNSUPPORTED, raw, line_no, reason="wildcard_allow_rule")]
            suffix, reason = self._normalize_suffix(suffix_raw)
            if suffix is None:
                kind = RuleKind.PROTECTED if reason.startswith("protected") else RuleKind.UNSUPPORTED
                return [Rule(kind, raw, line_no, reason=reason)]
            exceptions = self._normalize_exceptions(deny_values, raw, line_no)
            return [Rule(RuleKind.WILDCARD, raw, line_no, value=suffix, exceptions=exceptions)]
        if has_denyallow:
            # denyallow only narrows a wildcard rule.  Applying it to an exact
            # domain rule would be a semantic invention.
            return [Rule(RuleKind.UNSUPPORTED, raw, line_no, reason="misplaced_denyallow")]

        if ":" in host_part:
            return [Rule(RuleKind.IP, raw, line_no, reason="ip_literal")]

        return [self._domain_rule(host_part, allow, raw, line_no)]

    def _hosts(self, s: str, raw: str, line_no: int) -> list[Rule]:
        text = _strip_inline_comment(s)
        if not text:
            return [Rule(RuleKind.COMMENT, raw, line_no)]
        parts = text.split()
        if len(parts) < 2:
            return [Rule(RuleKind.INVALID, raw, line_no, reason="hosts_line_without_hostname")]
        address = parts[0]
        if not is_ip_literal(address):
            return [Rule(RuleKind.INVALID, raw, line_no, reason="hosts_line_without_ip")]
        if address.lower() not in _BLOCK_IPS:
            return [Rule(RuleKind.IP, raw, line_no, reason="non_blocking_ip")]
        rules: list[Rule] = []
        for hostname in parts[1:]:
            if hostname.startswith("#"):
                break
            rules.append(self._domain_rule(hostname, False, raw, line_no))
        return rules or [Rule(RuleKind.INVALID, raw, line_no, reason="hosts_line_without_hostname")]

    def _domains(self, s: str, raw: str, line_no: int) -> list[Rule]:
        if s.startswith(("@@", "||", "|")) or ("$" in s and s.startswith("||")):
            return self._adblock(s, raw, line_no)
        if _looks_like_hosts(s):
            return self._hosts(s, raw, line_no)
        text = _strip_inline_comment(s)
        if not text:
            return [Rule(RuleKind.COMMENT, raw, line_no)]
        if "/" in text:
            return [Rule(RuleKind.URL, raw, line_no, reason="url_rule")]
        if text.startswith("/") and text.endswith("/"):
            return [Rule(RuleKind.REGEX, raw, line_no, reason="regex_rule")]
        parts = text.split()
        if len(parts) > 1:
            return [Rule(RuleKind.INVALID, raw, line_no, reason="multiple_tokens")]
        value = parts[0]
        if "*" in value or "?" in value:
            if value.startswith("*.") and value.count("*") == 1:
                suffix, reason = self._normalize_suffix(value[2:])
                if suffix is None:
                    kind = RuleKind.PROTECTED if reason.startswith("protected") else RuleKind.UNSUPPORTED
                    return [Rule(kind, raw, line_no, reason=reason)]
                return [Rule(RuleKind.WILDCARD, raw, line_no, value=suffix)]
            return [Rule(RuleKind.UNSUPPORTED, raw, line_no, reason="wildcard_rule")]
        if value.endswith("^"):
            value = value[:-1]
        return [self._domain_rule(value, False, raw, line_no)]

    def _dnsmasq(self, s: str, raw: str, line_no: int) -> list[Rule]:
        # Do not strip an inline '#': dnsmasq uses address=/domain/# as a
        # meaningful NXDOMAIN target, so treating it as a comment changes the
        # rule's semantics.
        text = s.strip()
        if not text:
            return [Rule(RuleKind.COMMENT, raw, line_no)]
        if "=" not in text:
            return [Rule(RuleKind.UNSUPPORTED, raw, line_no, reason="dnsmasq_unknown_directive")]
        directive, value = text.split("=", 1)
        directive = directive.strip().lower()
        if directive == "server":
            return [Rule(RuleKind.UNSUPPORTED, raw, line_no, reason="dnsmasq_server_directive")]
        if directive not in ("address", "local"):
            return [Rule(RuleKind.UNSUPPORTED, raw, line_no, reason="dnsmasq_unknown_directive")]
        if not value.startswith("/"):
            return [Rule(RuleKind.UNSUPPORTED, raw, line_no, reason="dnsmasq_unsupported_syntax")]
        pieces = value.split("/")
        # address=/a.com/b.com/0.0.0.0 -> ['', 'a.com', 'b.com', '0.0.0.0']
        if len(pieces) < 3:
            return [Rule(RuleKind.INVALID, raw, line_no, reason="dnsmasq_missing_target")]
        if directive == "local":
            domain_parts = pieces[1:-1] if pieces[-1] == "" else pieces[1:]
        else:
            domain_parts = pieces[1:-1]
            target = pieces[-1].strip()
            if target not in _BLOCK_IPS:
                if target == "#":
                    return [Rule(RuleKind.UNSUPPORTED, raw, line_no, reason="dnsmasq_hash_target")]
                return [Rule(RuleKind.IP, raw, line_no, reason="non_blocking_ip")]
        if not domain_parts or any(not part.strip() for part in domain_parts):
            return [Rule(RuleKind.INVALID, raw, line_no, reason="dnsmasq_missing_domain")]
        rules: list[Rule] = []
        for domain in domain_parts:
            domain = domain.strip()
            if domain in ("#", "*", ""):
                rules.append(Rule(RuleKind.UNSUPPORTED, raw, line_no, reason="wildcard_rule"))
                continue
            rules.append(self._domain_rule(domain, False, raw, line_no))
        return rules

    def _rpz(self, s: str, raw: str, line_no: int) -> list[Rule]:
        text = s.strip()
        if not text or text.startswith((";", "#", "$TTL", "$ORIGIN")):
            return [Rule(RuleKind.COMMENT if text else RuleKind.BLANK, raw, line_no)]
        if text.startswith("@") or text.startswith("(") or text.startswith(")"):
            return [Rule(RuleKind.COMMENT, raw, line_no)]
        parts = text.split()
        if len(parts) < 3:
            return [Rule(RuleKind.UNSUPPORTED, raw, line_no, reason="rpz_record")]
        owner, rrtype = parts[0], parts[1].upper()
        target_raw = parts[2].lower()
        # The RPZ root sentinel is "."; stripping the trailing dot would turn
        # it into an empty string and make the rule look unsupported.
        target = "." if target_raw == "." else target_raw.rstrip(".")
        if rrtype == "SOA" or rrtype == "NS":
            return [Rule(RuleKind.COMMENT, raw, line_no)]
        if rrtype not in ("CNAME", "A", "AAAA"):
            return [Rule(RuleKind.UNSUPPORTED, raw, line_no, reason="rpz_record")]
        if owner.startswith("*."):
            suffix, reason = self._normalize_suffix(owner[2:])
            if suffix is None:
                kind = RuleKind.PROTECTED if reason.startswith("protected") else RuleKind.UNSUPPORTED
                return [Rule(kind, raw, line_no, reason=reason)]
            if rrtype == "CNAME" and target in ("rpz-passthru", "*"):
                return [Rule(RuleKind.UNSUPPORTED, raw, line_no, reason="rpz_wildcard_allow")]
            return [Rule(RuleKind.WILDCARD, raw, line_no, value=suffix)]
        applicable = (
            (rrtype == "CNAME" and target in (".", "rpz-drop", "rpz-nxdomain"))
            or (rrtype == "A" and target == "0.0.0.0")
            or (rrtype == "AAAA" and target == "::")
        )
        if rrtype == "CNAME" and target in ("rpz-passthru", "*"):
            return [self._domain_rule(owner, True, raw, line_no)]
        if not applicable:
            return [Rule(RuleKind.UNSUPPORTED, raw, line_no, reason="rpz_policy")]
        return [self._domain_rule(owner, False, raw, line_no)]

    # -- helpers ------------------------------------------------------------
    def _normalize_suffix(self, value: str) -> tuple[str | None, str]:
        try:
            suffix = normalize_domain(value, allow_single_label=True, allow_tld=True)
        except NormalizationError as exc:
            return None, exc.reason
        if "." not in suffix:
            if not self.source.allow_tld_suffix:
                return None, "wildcard_tld_not_allowed"
            result = self.policy.validate_tld_suffix(suffix)
            if not result.ok:
                return None, result.reason
            return suffix, "ok"
        result = self.policy.validate_domain(suffix)
        if not result.ok:
            return None, result.reason
        return suffix, "ok"

    def _normalize_exceptions(self, values: Iterable[str], raw: str, line_no: int) -> tuple[str, ...]:
        normalized: list[str] = []
        for value in values:
            try:
                domain = normalize_domain(value)
            except NormalizationError:
                continue
            result = self.policy.validate_domain(domain)
            if result.ok and domain not in normalized:
                normalized.append(domain)
        return tuple(sorted(normalized))

    def _domain_rule(self, value: str, allow: bool, raw: str, line_no: int) -> Rule:
        try:
            domain = normalize_domain(value)
        except NormalizationError as exc:
            return Rule(RuleKind.INVALID, raw, line_no, reason=exc.reason)
        result = self.policy.validate_domain(domain)
        if not result.ok:
            kind = RuleKind.PROTECTED if result.reason.startswith("protected") else RuleKind.INVALID
            return Rule(kind, raw, line_no, value=domain, reason=result.reason)
        return Rule(RuleKind.ALLOW if allow else RuleKind.BLOCK, raw, line_no, value=domain)


def parse_source_file(path: Path, source: Source, policy: DomainPolicy) -> ParseResult:
    result = ParseResult(source_id=source.id)
    classifier = LineClassifier(source, policy)
    fmt = source.format
    with path.open("r", encoding="utf-8-sig", errors="replace", newline=None) as handle:
        for line_no, raw_line in enumerate(handle, start=1):
            line = raw_line.rstrip("\r\n")
            result.stats.lines_total += 1
            rules = classifier.classify(line, fmt, line_no)
            for rule in rules:
                _apply_rule(result, rule, line)
    return result


def _apply_rule(result: ParseResult, rule: Rule, line: str) -> None:
    stats = result.stats
    if rule.kind is RuleKind.BLANK:
        stats.blank += 1
        return
    if rule.kind is RuleKind.COMMENT:
        stats.comments += 1
        return
    if rule.kind is RuleKind.COSMETIC:
        stats.cosmetic += 1
        _sample(stats.unsupported_samples, rule.line_no, line, rule.reason or "cosmetic_filter")
        return
    if rule.kind is RuleKind.IP:
        stats.ip += 1
        _sample(stats.unsupported_samples, rule.line_no, line, rule.reason or "ip_rule")
        return
    if rule.kind is RuleKind.URL:
        stats.url += 1
        _sample(stats.unsupported_samples, rule.line_no, line, rule.reason or "url_rule")
        return
    if rule.kind is RuleKind.REGEX:
        stats.regex += 1
        _sample(stats.unsupported_samples, rule.line_no, line, rule.reason or "regex_rule")
        return
    if rule.kind is RuleKind.UNSUPPORTED:
        stats.unsupported += 1
        _sample(stats.unsupported_samples, rule.line_no, line, rule.reason or _UNSUPPORTED_REASON)
        return
    if rule.kind is RuleKind.INVALID:
        stats.invalid += 1
        _sample(stats.invalid_samples, rule.line_no, line, rule.reason or "invalid")
        return
    if rule.kind is RuleKind.PROTECTED:
        stats.protected += 1
        _sample(stats.protected_samples, rule.line_no, line, rule.reason or "protected")
        return
    if rule.kind is RuleKind.WILDCARD:
        assert rule.value is not None
        if rule.value in result.wildcards:
            stats.duplicates += 1
            previous = set(result.wildcards[rule.value])
            previous.update(rule.exceptions)
            result.wildcards[rule.value] = tuple(sorted(previous))
        else:
            result.wildcards[rule.value] = rule.exceptions
            stats.wildcard += 1
            stats.wildcard_exceptions += len(rule.exceptions)
        return
    if rule.kind is RuleKind.ALLOW:
        assert rule.value is not None
        if rule.value in result.allow:
            stats.duplicates += 1
        else:
            result.allow.add(rule.value)
            stats.allow += 1
        return
    if rule.kind is RuleKind.BLOCK:
        assert rule.value is not None
        if rule.value in result.block:
            stats.duplicates += 1
        else:
            result.block.add(rule.value)
            stats.block += 1
        return
    raise AssertionError(f"Unhandled rule kind: {rule.kind}")


def parse_lines(lines: Iterable[str], source: Source, policy: DomainPolicy) -> ParseResult:
    """Parse an in-memory iterable (used by tests and validation)."""
    result = ParseResult(source_id=source.id)
    classifier = LineClassifier(source, policy)
    for line_no, line in enumerate(lines, start=1):
        result.stats.lines_total += 1
        for rule in classifier.classify(line, source.format, line_no):
            _apply_rule(result, rule, line)
    return result
