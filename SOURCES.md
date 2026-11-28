# Source and license audit

This document records every upstream source in `config/sources.yaml`: what it is,
its declared license, whether its terms permit redistribution, and whether it is
enabled. The machine-readable registry is authoritative for builds;
`config/sources.yaml` is the source of truth for every field below.

Audit date: **2026-11-28**. The audit checked each documented endpoint, the
repository or site's license statement, and whether the published data can be
represented as DNS domain rules. It is a good-faith engineering and licensing
review, **not legal advice**. Licenses and upstream terms can change; open an
issue if a statement here is out of date.

## Summary

| Metric | Count |
| --- | ---: |
| Audited sources | 70 |
| Enabled | 63 |
| Disabled | 7 |
| Enabled and used in at least one published output | 60 |
| Profiles | 7 |
| Specialised opt-in outputs | 22 |
| Regional outputs | 6 |
| Generated data files | 85 |

The three enabled sources not used in any published output are intentional:

- `oisd_small` and `onehosts_lite` are lower tiers of exclusive groups. Everything
  uses `oisd_big` and `onehosts_xtra`; the smaller tiers stay available for custom
  selection but are never stacked with the broader tier.
- `hagezi_referral_whitelist` is an **allowlist**, not a blocklist. It stays
  available for opt-in/custom use and is never emitted as blocking data.

All four HaGeZi tiers are used: Normal by Lite, Pro by Balanced, Pro++ by Pro
and Family, and Ultimate by Ultimate and Everything. The exclusive-group rule
prevents a single profile from stacking more than one tier, not use of the tiers
overall.

## Family (Strict) composition

`family` is the only curated profile that includes opt-in specialised sources.
It is not recommended and is never included in Balanced, Pro, Ultimate, Security
or Everything. Its composition is:

| Category | Sources |
| --- | --- |
| Ads / popups | `hagezi_pro_plus`, `peter_lowe`, `adguard_popup_hosts` |
| Security | `phishing_filter`, `phishing_army`, `urlhaus`, `scamblocklist`, `shadowwhisperer_malware`, `dandelion_antimalware`, `ublock_badware`, `stalkerware`, `nocoin` |
| Adult / NSFW | `hagezi_nsfw`, `steven_black_porn` |
| Gambling | `hagezi_gambling_mini` |
| Dating | `shadowwhisperer_dating` |
| SafeSearch | `hagezi_nosafesearch` |
| Bypass | `hagezi_doh_vpn_bypass`, `hagezi_urlshortener` |

The adult sources are also published as `specialized-adult-nsfw` in AdGuard and
domains formats. They are not part of any general-purpose output.

### Adult-anime audit

DNS filtering is domain-level, so the profile cannot distinguish an adult anime
page from a general anime page on the same domain. The audit therefore:

- uses adult-specific upstream lists rather than blocking the word "anime";
- keeps mainstream anime services and safe reference sites in
  `config/allowlist.txt`;
- removes reviewed non-adult anime domains from the adult sources in
  `config/source-exceptions.yaml`;
- verifies that adult-anime domains such as `hanime.tv`, `nhentai.net`,
  `e-hentai.org`, `rule34.xxx` and `hentaihaven.com` are present in the Family
  output and that mainstream services such as Crunchyroll, HIDIVE, AniList,
  MyAnimeList, Netflix, Hulu and Disney+ are absent.

Known trade-offs: `dmm.co.jp` and `dlsite.com` are blocked because they host
substantial adult content, even though they also carry general content. DNS
cannot block only the adult sections. General anime streaming sites that appear
in adult lists are removed from those lists when reviewed, but Family is not a
piracy filter and does not guarantee that every general anime site is reachable.

The audit is best-effort. New adult domains appear continuously; report missed
or incorrectly blocked domains with the issue template.

## Status legend

| Status | Meaning |
| --- | --- |
| `Enabled` | Included in one or more general-purpose outputs. |
| `Enabled (opt-in)` | Enabled in the registry, but only used by an explicitly selected specialised output or custom selection. Never included in Balanced, Pro, Ultimate, Security or Everything. |
| `Enabled (Family)` | Used only by the opt-in Family profile. Never included in Balanced, Pro, Ultimate, Security or Everything. |
| `Enabled (Family, adult-nsfw)` | Used only by the opt-in Family profile and the `specialized-adult-nsfw` output. Never included in Balanced, Pro, Ultimate, Security or Everything. |
| `Enabled (opt-in; Family)` | Used by an opt-in specialised output and by the opt-in Family profile. Never included in Balanced, Pro, Ultimate, Security or Everything. |
| `Enabled (allowlist)` | Exception data only. Never emitted as a block rule. |
| `Disabled` | Kept in the registry for transparency, but never fetched for a published build. The reason is listed below. |

`redistribution` values:

- `allowed` — the license or explicit permission permits redistribution with
  attribution and license retention.
- `restricted-noncommercial` — redistribution is limited to non-commercial use
  and is incompatible with this repository's GPL-3.0-only outputs. Disabled.
- `unknown` — no clear license or redistribution grant. Disabled.
- `unverified` — the source or its terms could not be verified. Disabled.

## Complete registry

| ID | Source | License | Redistribution | Category | Scope | Status |
| --- | --- | --- | --- | --- | --- | --- |
| `adguard_dns_filter` | AdGuard DNS Filter | GPL-3.0-only | allowed | general | global | Enabled |
| `adguard_popup_hosts` | AdGuard DNS Popup Hosts Filter | GPL-3.0-only | allowed | general | global | Enabled |
| `awavenue` | AWAvenue Ads Rule | GPL-3.0-only | allowed | general | china | Enabled |
| `peter_lowe` | Peter Lowe's Ad and Tracking Server List | Custom-permission | allowed | general | global | Enabled |
| `onehosts_lite` | 1Hosts Lite | MPL-2.0 | allowed | general | global | Enabled |
| `onehosts_xtra` | 1Hosts Xtra | MPL-2.0 | allowed | general | global | Enabled |
| `dan_pollock` | Dan Pollock's List | Custom-noncommercial | restricted-noncommercial | general | global | **Disabled** |
| `hagezi_normal` | HaGeZi Normal | GPL-3.0-only | allowed | general | global | Enabled |
| `hagezi_pro` | HaGeZi Pro | GPL-3.0-only | allowed | general | global | Enabled |
| `hagezi_pro_plus` | HaGeZi Pro++ | GPL-3.0-only | allowed | general | global | Enabled |
| `hagezi_ultimate` | HaGeZi Ultimate | GPL-3.0-only | allowed | general | global | Enabled |
| `oisd_small` | OISD Small | GPL-3.0-only | allowed | general | global | Enabled |
| `oisd_big` | OISD Big | GPL-3.0-only | allowed | general | global | Enabled |
| `shadowwhisperer_tracking` | ShadowWhisperer's Tracking List | Unlicense | allowed | general | global | Enabled (opt-in) |
| `steven_black` | Steven Black's Unified Hosts List | MIT | allowed | general | global | Enabled |
| `adrules_china` | AdRules DNS List (China) | 0BSD | allowed | regional | china | Enabled |
| `anti_ad_china` | anti-AD (China) | MIT | allowed | regional | china | Enabled |
| `hufilter` | Hufilter (Hungary) | CC-BY-4.0 | allowed | regional | hungary | Enabled |
| `abpindo` | ABPindo (Indonesia) | GPL-3.0-or-later OR CC-BY-SA-3.0 | allowed | regional | indonesia | Enabled |
| `persianblocker` | PersianBlocker (Iran) | AGPL-3.0-only | allowed | regional | iran | Enabled |
| `easylist_hebrew` | EasyList Hebrew (Israel) | Unknown | unknown | regional | israel | **Disabled** |
| `filterslist_ko` | filterslist-KO (Korea) | GPL-3.0-only | allowed | regional | korea | Enabled |
| `youslist` | YousList (Korea) | CC-BY-4.0 | allowed | regional | korea | Enabled |
| `easylist_lithuania` | EasyList Lithuania | GPL-3.0-only | allowed | regional | lithuania | Enabled |
| `macedonian` | Macedonian Pi-hole Blocklist | Custom-permission | allowed | regional | macedonia | Enabled |
| `dandelion_nordic` | Dandelion Sprout Nordic Filters | Dandelicence-1.4 | allowed | regional | nordic | Enabled |
| `cert_polska` | CERT Polska Malicious Domains | Unknown | unverified | security | poland | **Disabled** |
| `polish_pihole` | Polish Pi-hole Filters | CC-BY-NC-SA-4.0 | restricted-noncommercial | regional | poland | **Disabled** |
| `frellwit_swedish` | Frellwit's Swedish Hosts File | GPL-3.0-only | allowed | regional | sweden | Enabled |
| `turk_adlist` | turk-adlist | CC-BY-SA-3.0 | allowed | regional | turkey | Enabled |
| `turkish_ad_hosts` | Turkish Ad Hosts | GPL-3.0-only | allowed | regional | turkey | Enabled |
| `abpvn` | ABPVN (Vietnam) | GPL-3.0-only | allowed | regional | vietnam | Enabled |
| `phishing_filter` | Phishing URL Blocklist (AdGuard Home) | MIT | allowed | security | global | Enabled |
| `dandelion_antimalware` | Dandelion Sprout Anti-Malware | Dandelicence-1.4 | allowed | security | global | Enabled |
| `hagezi_badware_hoster` | HaGeZi Badware Hoster | GPL-3.0-only | allowed | security | global | Enabled |
| `hagezi_dns_rebind` | HaGeZi DNS Rebind Protection | GPL-3.0-only | allowed | security | global | **Disabled** |
| `hagezi_dyndns` | HaGeZi DynDNS | GPL-3.0-only | allowed | security | global | Enabled (opt-in) |
| `hagezi_doh_vpn_bypass` | HaGeZi DoH/VPN/TOR/Proxy Bypass | GPL-3.0-only | allowed | security | global | Enabled (opt-in; Family) |
| `hagezi_spam_tlds` | HaGeZi World's Most Abused TLDs | GPL-3.0-only | allowed | security | global | Enabled (opt-in) |
| `hagezi_tif` | HaGeZi Threat Intelligence Feeds | GPL-3.0-only | allowed | security | global | Enabled |
| `hagezi_urlshortener` | HaGeZi URL Shortener Blocklist | GPL-3.0-only | allowed | security | global | Enabled (opt-in; Family) |
| `hagezi_nosafesearch` | HaGeZi SafeSearch Not Supported | GPL-3.0-only | allowed | specialized | global | Enabled (Family) |
| `nocoin` | NoCoin | MIT | allowed | security | global | Enabled |
| `phishing_army` | Phishing Army | Custom-open-access | allowed | security | global | Enabled |
| `scamblocklist` | Scam Blocklist by DurableNapkin | MIT | allowed | security | global | Enabled |
| `shadowwhisperer_malware` | ShadowWhisperer's Malware List | Unlicense | allowed | security | global | Enabled |
| `stalkerware` | Stalkerware Indicators | CC-BY-4.0 | allowed | security | global | Enabled |
| `hacked_malware_sites` | The Big List of Hacked Malware Web Sites | MIT | restricted-noncommercial | security | global | **Disabled** |
| `ublock_badware` | uBlock Origin Badware Risks | GPL-3.0-only | allowed | security | global | Enabled |
| `urlhaus` | URLhaus Malicious URL Blocklist (AdGuard Home) | MIT | allowed | security | global | Enabled |
| `dandelion_notifications` | Dandelion Sprout Anti Push Notifications | Dandelicence-1.4 | allowed | specialized | global | Enabled (opt-in) |
| `dandelion_game_console` | Dandelion Sprout Game Console Adblock List | Dandelicence-1.4 | allowed | specialized | global | Enabled (opt-in) |
| `hagezi_referral_whitelist` | HaGeZi Referral Allowlist | GPL-3.0-only | allowed | specialized | global | Enabled (allowlist, opt-in) |
| `hagezi_anti_piracy` | HaGeZi Anti-Piracy | GPL-3.0-only | allowed | specialized | global | Enabled (opt-in) |
| `hagezi_native_apple` | HaGeZi Apple Native Tracker | GPL-3.0-only | allowed | specialized | global | Enabled (opt-in) |
| `hagezi_gambling` | HaGeZi Gambling | GPL-3.0-only | allowed | specialized | global | Enabled (opt-in) |
| `hagezi_gambling_mini` | HaGeZi Gambling mini | GPL-3.0-only | allowed | specialized | global | Enabled (Family) |
| `hagezi_nsfw` | HaGeZi NSFW | GPL-3.0-only | allowed | specialized | global | Enabled (Family, adult-nsfw) |
| `steven_black_porn` | StevenBlack Porn Extension | MIT | allowed | specialized | global | Enabled (Family, adult-nsfw) |
| `hagezi_native_huawei` | HaGeZi Huawei Native Tracker | GPL-3.0-only | allowed | specialized | global | Enabled (opt-in) |
| `hagezi_native_lgwebos` | HaGeZi LG webOS Native Tracker | GPL-3.0-only | allowed | specialized | global | Enabled (opt-in) |
| `hagezi_native_oppo_realme` | HaGeZi OPPO and Realme Native Tracker | GPL-3.0-only | allowed | specialized | global | Enabled (opt-in) |
| `hagezi_native_samsung` | HaGeZi Samsung Native Tracker | GPL-3.0-only | allowed | specialized | global | Enabled (opt-in) |
| `hagezi_native_vivo` | HaGeZi Vivo Native Tracker | GPL-3.0-only | allowed | specialized | global | Enabled (opt-in) |
| `hagezi_native_winoffice` | HaGeZi Windows and Office Native Tracker | GPL-3.0-only | allowed | specialized | global | Enabled (opt-in) |
| `hagezi_native_xiaomi` | HaGeZi Xiaomi Native Tracker | GPL-3.0-only | allowed | specialized | global | Enabled (opt-in) |
| `no_google` | No Google | Unlicense | allowed | specialized | global | Enabled (opt-in) |
| `smart_tv` | Perflyst and Dandelion Sprout Smart TV Blocklist | MIT | allowed | specialized | global | Enabled (opt-in) |
| `shadowwhisperer_dating` | ShadowWhisperer's Dating List | Unlicense | allowed | specialized | global | Enabled (opt-in; Family) |
| `ukrainian_security_filter` | Ukrainian Security Filter | Unknown | unverified | regional | ukraine | **Disabled** |

## Disabled sources

| ID | Reason |
| --- | --- |
| `dan_pollock` | The distributed file permits copying and distribution for **non-commercial use only**. That is not compatible with publishing the combined data under GPL-3.0-only. Kept in the registry for transparency; never fetched for a published build. |
| `easylist_hebrew` | No license file or explicit redistribution grant could be found. Publishing the data without permission would be unsafe. |
| `polish_pihole` | CC-BY-NC-SA-4.0 is non-commercial and share-alike; incompatible with this repository's GPL-3.0-only outputs. |
| `cert_polska` | The endpoint repeatedly timed out during the audit and no explicit redistribution license was found. Disabled until availability and terms can be verified. |
| `hacked_malware_sites` | The repository has an MIT `LICENSE.md`, but the distributed hosts file header restricts copying and distribution to non-commercial use. The more specific restriction is honoured. |
| `ukrainian_security_filter` | The documented repository and raw endpoint returned HTTP 404 during the audit. No verified endpoint or license; disabled rather than inventing a URL. |
| `hagezi_dns_rebind` | The list is implemented with regular expressions that match DNS **answers**. A domain-set compiler cannot preserve that behaviour, so including it would silently change its meaning. Users who need it should apply the upstream list directly in a DNS server that supports regex rules. |

## Licensing and attribution notes

These are the sources where a simple "MIT" or "GPL" label is not the whole
story. Preserve these notes when redistributing.

### AdRules DNS List (`adrules_china`)

The repository code is 0BSD, but the published list states that it inherits
licenses from its upstreams, including GPL-3.0 and CC-BY-SA-4.0. Attribution and
share-alike obligations for those upstreams remain. The generated file header
credits the AdRules project and carries its license string; downstream users
should also review the upstream list's own notice.

### ABPindo (`abpindo`)

Dual-licensed **GPL-3.0-or-later OR CC-BY-SA-3.0**. This repository's GPL-3.0
output is compatible with the GPL option; attribution and the license notice are
retained. The AdGuard Home subset is small.

### Peter Lowe's list (`peter_lowe`)

No formal OSI license is declared. The author explicitly permits combining the
list with other lists and publishing it on the web, with attribution. The source
is enabled with `Custom-permission` and credited in every output header. It is
kept out of the everyday curated profiles to limit the number of independent
aggregators; Family opts in because it is an aggressive profile.

### Macedonian Pi-hole Blocklist (`macedonian`)

The README grants permission to freely use, copy and redistribute the list in any
manner. The originally documented `hostlist.txt` path returns HTTP 404; the
maintained path is `hosts.txt`, which is the URL in the registry.

### Phishing Army (`phishing_army`)

The project grants open access to its generated feeds but cannot grant rights
over its independent upstream providers. Upstream attribution is retained in this
document and in output headers. Commercial users must review the upstream terms
themselves.

### Dandelion Sprout lists (`dandelion_*`)

The **Dandelicence 1.4** permits redistribution and commercial use with
attribution and license retention. The generated header credits Dandelion Sprout
and names the license. The anti-malware list contains AdGuard-specific
wildcard/regex rules; only rules that can be represented safely are retained.

### YousList (`youslist`)

The repository does not ship a conventional `LICENSE` file; the README declares
**CC-BY-4.0**. This audit records that README declaration rather than inferring a
different license.

### HaGeZi lists (`hagezi_*`)

GPL-3.0-only. Several categories are opt-in because of their breakage risk, not
because of licensing: `hagezi_dyndns`, `hagezi_doh_vpn_bypass`,
`hagezi_spam_tlds`, `hagezi_urlshortener`, `hagezi_gambling`,
`hagezi_gambling_mini`, `hagezi_nsfw`, `hagezi_nosafesearch`,
`hagezi_anti_piracy`, the native tracker lists and the referral allowlist.
Family opts in to the adult, gambling mini, SafeSearch, DoH/VPN and URL-shortener
lists. `hagezi_spam_tlds` uses whole-suffix wildcard rules; they are preserved in
AdGuard output and omitted from flat formats by design.

### ShadowWhisperer lists

Released under the **Unlicense**. The tracking and dating lists are opt-in
because of category/breakage risk. Dating is used by the opt-in Family profile
and the `specialized-dating` output; it is not part of Balanced, Pro, Ultimate,
Security or Everything.

### StevenBlack hosts (`steven_black`, `steven_black_porn`)

The repository is **MIT**-licensed. The porn-only variant is a merged collection
of MIT-licensed upstream hosts data, including adult-specific upstreams. The
repository README notes that content issues belong to the contributing upstream;
attribution and the MIT notice are retained. The porn extension is used only by
Family and `specialized-adult-nsfw`.

### AdGuard filters (`adguard_*`)

GPL-3.0-only. The popup hosts list uses
`$dnsrewrite=ad-block.dns.adguard.com`, AdGuard's own sinkhole target. The parser
treats only known sinkhole rewrites as blocks; arbitrary redirects remain
unsupported.

### `hagezi_referral_whitelist`

This is an **allowlist** (`role: allowlist`) and is never auto-selected. It
represents domains that upstream recommends allowing from referral/affiliate
blocking. It must not be converted into block rules.

## Format and endpoint notes

- `adguard_popup_hosts` and `phishing_filter`/`urlhaus` are AdGuard Home
  distributions. Their `$dnsrewrite` and AdGuard-specific options are handled
  conservatively; unsupported options are counted and skipped.
- `stalkerware` publishes a domains-only file; it is parsed as a domain list,
  not as hosts.
- `adrules_china` is fetched from the project's built DNS list, not from a
  generated GitHub HTML page.
- `macedonian` uses the corrected `hosts.txt` path (see above).
- Sources whose rules are regex-only or cosmetic-only are not invented into
  domain blocks. Their parse statistics and unsupported samples are recorded in
  `reports/sources.json`.
- No URL in this repository was guessed or substituted. Disabled sources remain
  disabled when their endpoint or license could not be verified.

## Adding or changing a source

1. Add exactly one registry entry in `config/sources.yaml` with every required
   field, including license URL, attribution and a realistic `min_entries`.
2. Verify the URL and license manually. A 200 response is not a license.
3. Download a sample and run the build with the source in a custom output first.
4. Run `dnsblocks validate --require-dist` and inspect
   `reports/sources.json` for parse errors and unsupported samples.
5. If the source is non-commercial, share-alike-only in a conflicting way, or
   unlicensed, register it as disabled with the reason. Do not publish it.
6. Update this document and the tests that assert registry counts.

This audit is not a substitute for legal review. If you believe a source is
misattributed or should not be redistributed, open an issue and it will be
removed or disabled while the claim is investigated.
