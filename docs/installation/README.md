# Installation and setup

Step-by-step guides for using these blocklists with DNS resolvers, browsers and
operating systems.

> **Start with Balanced.** It is the recommended everyday profile. Change to a
> stronger profile only after reading its warning and testing on a few clients.
> See [Profiles](../../README.md#profiles) for risk levels and current entry
> counts.

## Choose your platform

| If you use... | Read... | Format |
| --- | --- | --- |
| AdGuard Home | [AdGuard Home](adguard-home.md) | `adguard` |
| Pi-hole | [Pi-hole](pi-hole.md) | `pihole` |
| Private AdGuard DNS | [AdGuard DNS](adguard-dns.md) | `adguard` (limited) |
| NextDNS | [NextDNS](nextdns.md) | built-in categories |
| uBlock Origin | [uBlock Origin](ublock-origin.md) | `hosts` or `adguard` |
| dnsmasq | [dnsmasq](dnsmasq.md) | `dnsmasq` |
| Unbound | [Unbound](unbound.md) | `rpz` |
| BIND | [BIND RPZ](bind-rpz.md) | `rpz` |
| Windows hosts file | [Windows hosts](hosts-windows.md) | `hosts` |
| Linux hosts file | [Linux hosts](hosts-linux.md) | `hosts` |
| A router | [Router-level DNS](router.md) | indirect |

## Compatibility at a glance

| Platform | Support | Recommended profile | Notes |
| --- | --- | --- | --- |
| AdGuard Home | Full | Balanced | No fixed rule limit; hardware-bound. Preserves exceptions. |
| Pi-hole v6 | Full | Balanced or Pro | Use `pihole`, not `adguard`. Only simple ABP syntax is supported. |
| AdGuard DNS | Limited | No full profile | Personal 1K, Team 5K, Enterprise 100K total filtering rules. |
| NextDNS | Not supported | Built-in categories | Custom blocklist URLs cannot be imported. |
| uBlock Origin | Browser only | Lite or Balanced | Large lists increase memory and startup time. |
| dnsmasq | Full | Balanced or Pro | Flat format; no per-domain exceptions. |
| Unbound / BIND | Full | Balanced or Pro | RPZ; large zones need memory and reload time. |
| Windows / Linux hosts | Limited | Lite | Performance-sensitive; no wildcards or exceptions. |
| Router | Indirect | Point to a resolver | Most routers cannot import a list URL. |

## Pick a profile

| Profile | Risk | Best for | Avoid when |
| --- | --- | --- | --- |
| **Lite** | low | Old routers, small devices, minimal breakage | You need broad ad and scam coverage |
| **Balanced** | low | Almost everyone; the default | You need extra categories such as adult or gambling |
| **Pro** | medium | More ads, trackers and malware coverage | You want the smallest possible list |
| **Family (Strict)** | high | Adult/NSFW, gambling and dating filtering | You need a low-breakage everyday list |
| **Ultimate** | high | Advanced users with capable hardware | You use AdGuard DNS, uBO or a hosts file |
| **Security** | high | Running alongside another profile | You expect it to replace an ad-blocking profile |
| **Everything** | high | Testing and maximum coverage | You use a platform with size or rule limits |

Family is opt-in and aggressive. It can break search, social, video, VPN, short
links and some apps. Read the [Family warning](../../README.md#family-strict)
before deploying it.

## Copyable URLs

The URL pattern is:

```text
https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/<format>/<profile>.<extension>
```

| Format | Extension | Used by |
| --- | --- | --- |
| `adguard` | `.txt` | AdGuard Home, AdGuard DNS, AdGuard apps, uBlock Origin |
| `domains` | `.txt` | Generic domain consumers, Pi-hole |
| `hosts` | `.txt` | uBlock Origin, hosts files |
| `pihole` | `.txt` | Pi-hole |
| `dnsmasq` | `.txt` | dnsmasq |
| `rpz` | `.zone` | Unbound, BIND |

Profile and format availability:

| Profile | `adguard` | `domains` | `hosts` | `pihole` | `dnsmasq` | `rpz` |
| --- | --- | --- | --- | --- | --- | --- |
| `lite` | yes | yes | yes | yes | yes | yes |
| `balanced` | yes | yes | yes | yes | yes | yes |
| `pro` | yes | yes | yes | yes | yes | yes |
| `family` | yes | yes | yes | yes | yes | yes |
| `ultimate` | yes | yes | - | - | - | - |
| `security` | yes | yes | - | - | - | - |
| `everything` | yes | yes | - | - | - | - |

Balanced URLs for the most common formats:

| Use case | URL |
| --- | --- |
| AdGuard Home, AdGuard apps | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/adguard/balanced.txt` |
| Pi-hole | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/pihole/balanced.txt` |
| uBlock Origin, hosts file | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/hosts/balanced.txt` |
| dnsmasq | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/dnsmasq/balanced.txt` |
| Unbound, BIND | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/rpz/balanced.zone` |

The same files are available through jsDelivr:

```text
https://cdn.jsdelivr.net/gh/MdMarufHossen71/dns-blocklists@main/dist/adguard/balanced.txt
```

`@main` always resolves to the latest published build. Pin a commit hash instead
if you need an immutable list:

```text
https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/<commit>/dist/adguard/balanced.txt
https://cdn.jsdelivr.net/gh/MdMarufHossen71/dns-blocklists@<commit>/dist/adguard/balanced.txt
```

## Common mistakes

- **Do not add the same profile in several formats at once.** They contain the
  same domains. Pick the format that matches your platform.
- **Do not paste a list URL into NextDNS.** NextDNS does not support custom
  blocklist URLs. Use its built-in categories or a local resolver.
- **Do not use a full profile with AdGuard DNS.** Balanced alone is about 256K
  rules; the Enterprise limit is 100K total filtering rules.
- **Do not use `adguard` with Pi-hole.** Pi-hole supports only a small ABP
  subset. Use the `pihole` format.
- **Do not load Family, Ultimate or Everything into uBlock Origin or a hosts
  file.** They are too large for a browser or the OS hosts path.
- **Do not replace your system hosts file.** Append the list and keep the
  existing `localhost` entries.
- **Do not assume DNS filtering survives browser DoH.** If a browser uses its
  own DNS-over-HTTPS resolver, it can bypass your local blocklist. Disable DoH
  or block it at the network level.

## Allowlisting

| Platform | How to allow a domain |
| --- | --- |
| AdGuard Home | Add `@@||example.com^` under **Filters -> Custom filtering rules** |
| Pi-hole | `pihole allow example.com`, or the **Domains -> Allowlist** page in the web UI (v6) / **Whitelist** (v5) |
| AdGuard DNS | Add `@@||example.com^` under **Servers -> User rules** |
| NextDNS | Add the domain under **Allowlist** in the dashboard |
| uBlock Origin | Use the power button for the site, or add `@@||example.com^` under **My filters** |
| dnsmasq | Remove the domain from the downloaded list or use a more specific local override |
| Unbound / BIND | Add an RPZ passthru rule with `CNAME rpz-passthru.` in a whitelist zone |
| hosts file | Remove the line and flush the DNS cache |

See [Troubleshooting](troubleshooting.md) for finding the exact blocked domain
and flushing caches.

## Guides

- [AdGuard Home](adguard-home.md) - self-hosted DNS with full list support.
- [Pi-hole](pi-hole.md) - network-wide blocking with the `pihole` format.
- [AdGuard DNS](adguard-dns.md) - plan limits and the right way to use it.
- [NextDNS](nextdns.md) - why custom URLs do not work and what to use instead.
- [uBlock Origin](ublock-origin.md) - browser-only filtering with size limits.
- [dnsmasq](dnsmasq.md) - `local=/domain/` configuration and updates.
- [Unbound](unbound.md) - RPZ with the `respip` module.
- [BIND RPZ](bind-rpz.md) - `response-policy` zone configuration.
- [Windows hosts](hosts-windows.md) - appending the list safely.
- [Linux hosts](hosts-linux.md) - `/etc/hosts` and cache flushing.
- [Router-level DNS](router.md) - pointing the whole network at a resolver.
- [Troubleshooting](troubleshooting.md) - broken sites, stale lists and DoH.

## Tested with

Each guide lists the versions it was checked against where applicable, and notes
the menus and labels it was written for. Labels change between releases; if a label
does not match, use the closest matching option and open an issue with the platform
and version.

## See also

- [Main README](../../README.md)
- [Source and license audit](../../SOURCES.md)
- [False-positive candidates](../../reports/false-positive-candidates.md)
- [Report an issue](https://github.com/MdMarufHossen71/dns-blocklists/issues)
