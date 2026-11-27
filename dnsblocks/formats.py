"""Output format renderers.

Headers are generated separately from bodies so that a build can decide whether
the payload changed before choosing a timestamp.  Every renderer produces
deterministic output: rules are sorted and duplicate rules are removed.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from .config import ProjectConfig, Source

FORMAT_LABELS = {
    "adguard": "AdGuard / Adblock",
    "domains": "Domains",
    "hosts": "Hosts",
    "pihole": "Pi-hole",
    "dnsmasq": "dnsmasq",
    "rpz": "RPZ",
}

FORMAT_EXTENSIONS = {
    "adguard": ".txt",
    "domains": ".txt",
    "hosts": ".txt",
    "pihole": ".txt",
    "dnsmasq": ".txt",
    "rpz": ".zone",
}

COMMENT_PREFIX = {
    "adguard": "!",
    "domains": "#",
    "hosts": "#",
    "pihole": "#",
    "dnsmasq": "#",
    "rpz": ";",
}

DISCLAIMER = (
    "This list is provided as-is, without warranty of any kind. DNS blocklists "
    "can and do produce false positives that may break websites, applications, "
    "updates, authentication or connected devices. No list can guarantee that "
    "it contains only malicious or unwanted domains. Review the sources and "
    "test before relying on this list, especially in managed or commercial "
    "environments. The maintainers are not affiliated with the upstream "
    "projects and are not responsible for their content."
)


@dataclass(frozen=True)
class FormatContext:
    project: ProjectConfig
    profile_id: str
    title: str
    description: str
    risk: str
    timestamp: str
    sources: tuple[Source, ...]
    entry_count: int
    wildcard_count: int
    exception_count: int
    wildcard_omitted: bool = False
    extra_notes: tuple[str, ...] = ()

    @property
    def timestamp_display(self) -> str:
        try:
            return datetime.fromisoformat(self.timestamp).strftime("%Y-%m-%d %H:%M UTC")
        except ValueError:
            return self.timestamp


def render_header(fmt: str, context: FormatContext) -> str:
    if fmt not in COMMENT_PREFIX:
        raise ValueError(f"Unknown output format: {fmt}")
    prefix = COMMENT_PREFIX[fmt]
    lines: list[str] = []

    def add(text: str = "") -> None:
        lines.append(f"{prefix} {text}".rstrip())

    add("=" * 78)
    add(f"{context.project.name} — {context.title}")
    add(f"Format: {FORMAT_LABELS[fmt]}")
    add(f"Profile: {context.profile_id}")
    add(f"Generated: {context.timestamp_display}")
    add(f"Entries: {context.entry_count} domain rules")
    if context.wildcard_count:
        suffix = " (omitted from this flat format)" if fmt != "adguard" else ""
        add(f"Wildcard suffix rules: {context.wildcard_count}{suffix}")
    if context.exception_count and fmt not in ("adguard",):
        add(f"Exceptions applied: {context.exception_count}")
    elif context.exception_count:
        add(f"Exceptions emitted: {context.exception_count}")
    add(f"Risk level: {context.risk}")
    add(f"Project: {context.project.github_url() or context.project.name}")
    add(f"Project license: {context.project.license}")
    if context.description:
        add(f"About: {context.description}")
    for note in context.extra_notes:
        add(f"Note: {note}")
    add("")
    add("Upstream attribution and licenses:")
    for source in context.sources:
        add(f"  - {source.attribution} | License: {source.license} | {source.homepage}")
    add("")
    add("This file is a normalized compilation. Each upstream list remains the")
    add("work of its respective authors and is used under its own license.")
    add("See SOURCES.md in the project repository for full license details.")
    add("")
    add("DISCLAIMER:")
    for chunk in _wrap(DISCLAIMER, 74):
        add(chunk)
    add("=" * 78)
    return "\n".join(lines) + "\n"


def _wrap(text: str, width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        if not current:
            current = word
        elif len(current) + 1 + len(word) <= width:
            current += " " + word
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def render_domain_body(domains: set[str]) -> str:
    return "".join(f"{domain}\n" for domain in sorted(domains))


def render_adguard_body(
    blocks: set[str],
    wildcards: dict[str, tuple[str, ...]],
    allows: set[str],
    *,
    include_wildcards: bool = True,
) -> str:
    lines = [f"||{domain}^" for domain in sorted(blocks)]
    if include_wildcards:
        for suffix in sorted(wildcards):
            exceptions = wildcards[suffix]
            rule = f"||*.{suffix}^"
            if exceptions:
                rule += "$denyallow=" + "|".join(sorted(exceptions))
            lines.append(rule)
    lines.extend(f"@@||{domain}^" for domain in sorted(allows))
    return "".join(f"{line}\n" for line in lines)


def render_hosts_body(domains: set[str]) -> str:
    return "".join(f"0.0.0.0 {domain}\n" for domain in sorted(domains))


def render_dnsmasq_body(domains: set[str]) -> str:
    # local=/domain/ is supported by every dnsmasq release and returns NXDOMAIN
    # for all query types (unlike address=/domain/0.0.0.0, which only covers A).
    return "".join(f"local=/{domain}/\n" for domain in sorted(domains))


def render_rpz_header(timestamp: str) -> str:
    try:
        stamp = datetime.fromisoformat(timestamp)
    except ValueError:
        stamp = datetime.now()
    serial = int(stamp.strftime("%y%m%d%H%M"))
    return "\n".join(
        [
            "$TTL 300",
            "@ IN SOA localhost. hostmaster.localhost. (",
            f"        {serial} ; serial",
            "        3600      ; refresh",
            "        600       ; retry",
            "        604800    ; expire",
            "        300       ; minimum",
            "        )",
            "@ IN NS localhost.",
            "",
        ]
    )


def render_rpz_body(domains: set[str]) -> str:
    return "".join(f"{domain} CNAME .\n" for domain in sorted(domains))


def render_body(
    fmt: str,
    blocks: set[str],
    wildcards: dict[str, tuple[str, ...]],
    allows: set[str],
    *,
    include_wildcards: bool = True,
) -> str:
    if fmt == "adguard":
        return render_adguard_body(blocks, wildcards, allows, include_wildcards=include_wildcards)
    if fmt in ("domains", "pihole"):
        return render_domain_body(blocks)
    if fmt == "hosts":
        return render_hosts_body(blocks)
    if fmt == "dnsmasq":
        return render_dnsmasq_body(blocks)
    if fmt == "rpz":
        return render_rpz_body(blocks)
    raise ValueError(f"Unknown output format: {fmt}")


def render_output(
    fmt: str,
    context: FormatContext,
    blocks: set[str],
    wildcards: dict[str, tuple[str, ...]],
    allows: set[str],
    *,
    include_wildcards: bool = True,
) -> str:
    """Render a complete file (header + body)."""
    header = render_header(fmt, context)
    body = render_rpz_header(context.timestamp) if fmt == "rpz" else ""
    body += render_body(fmt, blocks, wildcards, allows, include_wildcards=include_wildcards)
    return header + "\n" + body


def count_data_lines(
    fmt: str, blocks: set[str], wildcards: dict[str, tuple[str, ...]], allows: set[str]
) -> int:
    if fmt == "adguard":
        return len(blocks) + len(wildcards) + len(allows)
    return len(blocks)


def source_list_lines(sources: tuple[Source, ...]) -> list[str]:
    return [f"{source.name} ({source.license})" for source in sources]
