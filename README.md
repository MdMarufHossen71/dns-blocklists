# dns-blocklists

[![Tests](https://github.com/MdMarufHossen71/dns-blocklists/actions/workflows/test.yml/badge.svg)](https://github.com/MdMarufHossen71/dns-blocklists/actions/workflows/test.yml)
[![License: GPL-3.0](https://img.shields.io/badge/license-GPL--3.0-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![Last update](https://img.shields.io/github/last-commit/MdMarufHossen71/dns-blocklists?label=last%20update)](https://github.com/MdMarufHossen71/dns-blocklists/commits/main)

Curated, normalized and validated DNS blocklists for **AdGuard Home / AdGuard DNS,
Pi-hole, dnsmasq, Unbound/BIND RPZ and hosts files**.

This repository does not publish a random concatenation of lists. Each upstream
source is registered once, audited for licensing and redistribution, downloaded
with integrity checks, parsed according to its actual syntax, normalized, and
compiled into deterministic outputs with attribution and a disclaimer in every
file header.

> **Blocklists can cause false positives.** No list can guarantee that it blocks
> only unwanted domains. Test on a few clients first and keep an easy way to
> disable blocking. This project makes no claim of zero false positives; the
> generated review report is a starting point for human review, not a safety
> guarantee.

## Quick start (recommended: Balanced)

Add one URL as a DNS blocklist. Do not add every format at once: they cover the
same sources, but AdGuard can preserve per-domain exceptions that flat formats
apply by removing the covered subtree.

| Platform | URL |
| --- | --- |
| AdGuard Home / AdGuard DNS | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/adguard/balanced.txt` |
| Pi-hole (domain list) | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/pihole/balanced.txt` |
| dnsmasq | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/dnsmasq/balanced.txt` |
| hosts file | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/hosts/balanced.txt` |
| RPZ (`.zone`) | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/rpz/balanced.zone` |

The same files are available through jsDelivr, which is usually faster and is
cached at the edge:

```text
https://cdn.jsdelivr.net/gh/MdMarufHossen71/dns-blocklists@main/dist/adguard/balanced.txt
```

`@main` is intentional: it always resolves to the latest published build. Pin a
commit hash instead if you need an immutable list.

## Profiles

All profiles are generated in AdGuard and plain-domain formats. Lite, Balanced,
Pro and Family also have hosts, Pi-hole, dnsmasq and RPZ versions. Ultimate,
Security and Everything are published in AdGuard and plain-domain formats only.
Entry counts below are from the current published build and change as upstream
lists change.

| Profile | Risk | Sources | AdGuard entries | Formats |
| --- | --- | ---: | ---: | --- |
| **Lite** | low | HaGeZi Normal, AdGuard Popup Hosts, NoCoin | 182,386 | all six |
| **Balanced** *(default)* | low | HaGeZi Pro, Phishing URL Blocklist, URLhaus, Scam Blocklist, NoCoin | 256,552 | all six |
| **Pro** | medium | HaGeZi Pro++, phishing, URLhaus, scam, malware and anti-malware feeds | 297,488 | all six |
| **Family (Strict)** | high | HaGeZi Pro++, ads, security, adult/NSFW, gambling mini, dating, SafeSearch, DoH/VPN and URL-shortener sources (19 sources) | 659,970 | all six |
| **Ultimate** | high | HaGeZi Ultimate + Threat Intelligence Feeds + broad security feeds | 1,425,700 | AdGuard, domains |
| **Security** | high | Security-only feeds, designed to run alongside another profile | 1,219,579 | AdGuard, domains |
| **Everything** | high | Every enabled general, security and regional source (33 sources) | 2,315,761 | AdGuard, domains |

**Exclusive tiers are never stacked.** HaGeZi Normal/Pro/Pro++/Ultimate, OISD
Small/Big and 1Hosts Lite/Xtra are alternative tiers. Each profile uses exactly
one member of each group, and Everything automatically picks the broadest member.

### Family (Strict)

Family is an **opt-in** profile for households that want adult content, gambling
and dating sites blocked in addition to ads and security threats. It is the only
curated profile that deliberately includes selected specialised sources. It is
never used by Lite, Balanced, Pro, Ultimate, Security or Everything.

- **Adult / NSFW:** HaGeZi NSFW plus the StevenBlack porn extension. Adult-anime
  domains such as hanime.tv, nhentai.net, e-hentai.org and rule34.xxx are
  covered.
- **Family safety:** gambling mini, dating, SafeSearch enforcement, DoH/VPN/Tor/
  proxy bypass and URL shorteners.
- **Ads and security:** HaGeZi Pro++, Peter Lowe, AdGuard popup hosts, phishing,
  malware, scam, stalkerware and cryptomining feeds.
- **Mainstream anime is protected:** Crunchyroll, HIDIVE, AniList, MyAnimeList,
  Netflix, Hulu, Disney+, manga services and safe anime reference sites are
  allowlisted. Reviewed non-adult anime domains are also removed from the adult
  sources so Family does not become a general anime blocker.

**DNS limitation:** a DNS list cannot block only the ads shown on an adult site.
Blocking an ad domain applies everywhere that domain is used. Family therefore
blocks adult domains entirely rather than trying to filter individual pages.

**Warning:** Family is aggressive. It can break search, social, video, VPN,
short links, image boards and some apps. Test it on a few clients before
deploying. The adult and gambling sources are best-effort and can never cover
every new site.

### Specialised and regional outputs

Specialised categories are opt-in and are **not** included in Lite, Balanced,
Pro, Ultimate, Security or Everything. Family is the one curated profile that
explicitly opts in to a reviewed subset. Specialised outputs are published as
`specialized-*.txt` files:

| Output | What it blocks | Risk |
| --- | --- | --- |
| `specialized-adult-nsfw` | Adult/NSFW content, including adult anime and hentai | high |
| `specialized-gambling` | Gambling and betting | high |
| `specialized-dating` | Dating sites | medium |
| `specialized-piracy` | Piracy / copyright infringement | medium |
| `specialized-tracking` | Third-party tracking and telemetry | medium |
| `specialized-smart-tv` | Smart-TV telemetry and interface ads | medium |
| `specialized-gaming` | Game-console telemetry and ads | medium |
| `specialized-social-google` | Broad Google-service blocking | high |
| `specialized-native-trackers` | Apple, Samsung, Xiaomi, OPPO/Realme, Huawei, Vivo, LG webOS, Windows/Office | high |
| `specialized-native-*` | Per-vendor native tracker lists | high |
| `specialized-notifications` | Web push notification abuse | medium |
| `specialized-url-shorteners` | URL shorteners (breaks shortened links) | high |
| `specialized-doh-vpn-bypass` | DoH, VPN, Tor and proxy bypass services | high |
| `specialized-dyndns` | Dynamic DNS providers abused for phishing | medium |
| `specialized-abused-tlds` | Abused TLD suffix rules, AdGuard only | high |

Regional outputs are separate as well: `regional-china`, `regional-korea`,
`regional-indonesia`, `regional-turkey`, `regional-vietnam` and
`regional-other-regions`. They are available in AdGuard and domains formats.

## Formats

| Format | Extension | Profiles | Notes |
| --- | --- | --- | --- |
| `adguard` | `.txt` | all seven | AdGuard Home/DNS syntax. Preserves wildcard suffix rules and `$denyallow` exceptions. |
| `domains` | `.txt` | all seven | One bare domain per line. Suitable for Pi-hole, AdGuard custom rules and generic consumers. |
| `hosts` | `.txt` | lite, balanced, pro, family | `0.0.0.0 domain` (IPv4 sinkhole). Not a replacement for a full hosts file. |
| `pihole` | `.txt` | lite, balanced, pro, family | Plain domain list, same content as `domains`. |
| `dnsmasq` | `.txt` | lite, balanced, pro, family | `local=/domain/`, valid for dnsmasq 2.86+ and common older builds. |
| `rpz` | `.zone` | lite, balanced, pro, family | Valid RPZ zone file with a generated SOA serial. |

Flat formats cannot represent wildcard rules such as `*.zip`. Those rules stay
in AdGuard output; the flat files omit them and report the number in their
header, stats and manifest. Never reinterpret a suffix wildcard as an exact
domain block.

Every generated file starts with a header containing the build timestamp, entry
count, project license, upstream attribution and license names, and a
false-positive disclaimer. `dist/SHA256SUMS` and `dist/manifest.json` contain
checksums and build metadata.

## Installation

The step-by-step **Installation & Setup Guides** live in
[`docs/installation/`](docs/installation/README.md), including per-platform setup,
copyable URLs, verification steps, allowlisting and limitations.

| Platform | Format | Guide |
| --- | --- | --- |
| AdGuard Home | `adguard` | [AdGuard Home](docs/installation/adguard-home.md) |
| AdGuard DNS (Private) | `adguard` | [AdGuard DNS](docs/installation/adguard-dns.md) |
| Pi-hole | `pihole` | [Pi-hole](docs/installation/pi-hole.md) |
| uBlock Origin | `hosts` / `adguard` | [uBlock Origin](docs/installation/ublock-origin.md) |
| NextDNS | built-in categories | [NextDNS](docs/installation/nextdns.md) |
| dnsmasq | `dnsmasq` | [dnsmasq](docs/installation/dnsmasq.md) |
| Unbound / BIND | `rpz` | [Unbound](docs/installation/unbound.md) / [BIND RPZ](docs/installation/bind-rpz.md) |
| Windows / Linux hosts | `hosts` | [Windows hosts](docs/installation/hosts-windows.md) / [Linux hosts](docs/installation/hosts-linux.md) |
| Router | indirect | [Router-level DNS](docs/installation/router.md) |

Quick reference for the recommended Balanced profile:

| Platform | URL |
| --- | --- |
| AdGuard Home / AdGuard DNS | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/adguard/balanced.txt` |
| Pi-hole | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/pihole/balanced.txt` |
| dnsmasq | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/dnsmasq/balanced.txt` |
| hosts file | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/hosts/balanced.txt` |
| RPZ (`.zone`) | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/rpz/balanced.zone` |

The full guide set, compatibility matrix, profile chooser and troubleshooting are
in [docs/installation/README.md](docs/installation/README.md).

## Repository layout

```text
config/                 source registry, profiles, allow/deny lists, protected names
dnsblocks/              Python build engine and CLI
tests/                  unit and offline integration tests
dist/                   generated lists, manifest.json, SHA256SUMS, generated README
reports/                stats, source health, provenance, overlap, conflicts, FP review
.github/workflows/      tests and scheduled/manual publishing
.cache/                 last-known-good source cache (not committed)
.build/                 staging directory (not committed)
```

## Build locally

Requires Python 3.10+ (CI uses 3.12).

```bash
python -m venv .venv
# Windows: .venv\Scripts\Activate.ps1
source .venv/bin/activate
pip install -e ".[dev]"

python -m dnsblocks build --profile balanced
python -m dnsblocks build --all
```

Useful variants:

```bash
# Build one profile in selected formats
python -m dnsblocks build --profile pro --format adguard --format domains

# Build from the last-known-good cache without network access
python -m dnsblocks build --all --offline

# Build a custom combination without adding it to the repository registry outputs
python -m dnsblocks build --mode custom \
  --source hagezi_pro --source phishing_filter \
  --name my-personal-list --format adguard --format domains

# Stage into .build/ without publishing dist/, reports/ or the source cache
python -m dnsblocks build --all --dry-run
```

`--allow-shrink` bypasses the output-drop guard. Only use it after reviewing an
intentional upstream reduction; it is never enabled in the scheduled workflow.

### Commands

| Command | Purpose |
| --- | --- |
| `dnsblocks build --all` | Build all profiles, specialised and regional outputs |
| `dnsblocks build --profile <name> [--format <fmt>]` | Build one or more named profiles |
| `dnsblocks build --mode custom --source <id>` | Build an ad-hoc selection |
| `dnsblocks validate --require-dist` | Validate config, reports, checksums, headers, counts and rules |
| `dnsblocks health` | Check upstream URLs and write `reports/source-health.json` |
| `dnsblocks stats [--json]` | Show the current build statistics |
| `dnsblocks compare-sources --all` | Compare cached sources for duplicate/overlap |
| `dnsblocks --help` | Full CLI help |

Exit codes: `0` success, `1` build/validation/health failure, `2` configuration
or usage error, `130` interrupted.

## What the engine guarantees

- **One registry entry per upstream source**, with license, license URL,
  copyright, attribution, format, category, region, risk, enabled state,
  redistribution status, update frequency and minimum size.
- **Licence gate**: an enabled, redistributable source must have a verified
  license. Non-commercial and unknown sources stay disabled and are never
  published.
- **Format detection per source**, not per line guessing during compilation.
  Unsupported options and non-DNS rules are counted, never turned into blocks.
- **IDNA/Unicode normalization**, lowercasing, trailing-dot handling and
  rejection of malformed hostnames, IP literals and single-label names.
- **Protected local names** (for example `localhost`, local suffixes and
  configured private domains) are removed before output and re-checked before
  publishing.
- **Allowlist beats blocklist**, denylist beats allowlist, source-scoped
  exceptions apply only to their source, and conflicts are reported.
- **Wildcard rules are preserved only where semantics can be preserved**
  (AdGuard). Flat formats omit them rather than emit incorrect exact blocks.
- **Empty, corrupt, HTML-error, undersized and unexpectedly shrunken sources
  fail the build**; the previous `dist/` and cache stay untouched.
- **Last-known-good cache**: fresh data is promoted only after all guards pass.
- **Deterministic output**: sorted LF lines; identical content reuses the prior
  build timestamp; output is staged in `.build/` and swapped atomically.
- **No invented sources or URLs**. A source that cannot be verified is listed as
  disabled instead of being replaced with a guessed endpoint.

These are engineering safeguards, not a promise that every blocked domain is
unwanted. Please report false positives using the issue template.

## Reports

Every successful build writes:

| File | Contents |
| --- | --- |
| `reports/stats.json` | Build counts, formats, hashes, source usage, guard results |
| `reports/sources.json` | Per-source fetch/parse status, counts, license and attribution |
| `reports/source-health.json` | Availability and cache age |
| `reports/provenance.json` | Which sources contributed to each output, with counts |
| `reports/overlap.json` | Source-level overlap and duplicate statistics |
| `reports/conflicts.json` | Allow/block conflicts found during compilation |
| `reports/false-positive-candidates.json` | Domains needing human review against a popular-domain seed |
| `reports/false-positive-candidates.md` | Human-readable review list |
| `reports/build-report.md` | Summary, guards, warnings and license notes |

A failed build writes `reports/build-failure.md` and
`reports/failed-sources.json` **instead of** replacing the published `dist/`.

## Sources and licensing

The registry contains **70 audited sources: 63 enabled and 7 disabled**. Sixty
enabled sources appear in at least one output; the remaining enabled entries are
the two lower tiers of exclusive groups (intentionally unused because a broader
tier represents the group) and the opt-in HaGeZi referral allowlist.

The project is licensed **GPL-3.0-only**. Upstream data remains under its own
license; the compiled files retain attribution and the upstream license names in
their headers. Family adds GPL-3.0-only HaGeZi NSFW, gambling mini and SafeSearch
data, the MIT-licensed StevenBlack porn extension, and the Unlicense
ShadowWhisperer dating list. See [SOURCES.md](SOURCES.md) for the complete audit,
including:

- sources disabled for non-commercial or unknown terms;
- custom-permission sources and the exact permission basis;
- dual-licensed and share-alike data (AdRules, ABPindo, HageZi, etc.);
- endpoint corrections and unreachable sources;
- sources that cannot be represented as DNS domain lists (regex-only rules).

If you redistribute these compiled lists, review the upstream terms in
SOURCES.md first. Attribution alone does not override a non-commercial or
share-alike condition.

## Automation

- **Tests** (`.github/workflows/test.yml`) run on pushes and pull requests:
  Ruff lint/format checks plus the full pytest suite, including an offline
  end-to-end build.
- **Updates** (`.github/workflows/update.yml`) run on a schedule and manually.
  The workflow fetches every enabled source, including the Family adult,
  gambling, SafeSearch and bypass sources, runs the build and `validate`, and
  commits `dist/` and `reports/` **only when the generated files changed**.
  A failure, failed source or validation error stops the job before any commit.

Scheduled builds require the repository's `GITHUB_TOKEN` to have write
permission (the workflow declares `contents: write`). If branch protection
blocks direct pushes, allow the workflow bot or use a pull-request workflow.

## Releases and changelog

- Versioned releases are published as
  [GitHub Releases](https://github.com/MdMarufHossen71/dns-blocklists/releases),
  tagged `v<major>.<minor>.<patch>` (current line: `1.0.0`).
- See [CHANGELOG.md](CHANGELOG.md) for the history of changes.
- Badges above reflect the latest CI status and the last commit on `main`.

## Contributing and security

- Read [CONTRIBUTING.md](CONTRIBUTING.md) before adding or changing a source.
- Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).
- Report a false positive at
  `https://github.com/MdMarufHossen71/dns-blocklists/issues/new/choose`.

## Disclaimer

The lists are provided **as is**, without warranty of any kind. They may block
legitimate domains, break applications, payments, authentication, updates or
devices, and they may miss unwanted domains. You are responsible for testing and
for complying with every upstream license. See [LICENSE](LICENSE).
