# NextDNS

NextDNS is a hosted DNS service. This project does **not** publish NextDNS-ready
custom blocklist URLs, and users should not try to add them.

## Compatibility

| Item | Value |
| --- | --- |
| Format | Built-in categories only |
| Custom blocklist upload | Not supported (official NextDNS help: custom blocklists/blacklists/whitelists are not supported) |
| Recommended profile | Built-in categories mapped to a project profile |

## Why not use this repository's URLs with NextDNS?

NextDNS does not support the upload of custom blocklists, blacklists or
whitelists. Even if it did, this project's lists are designed as plain
self-hosted DNS lists and the upstream data is compiled by this repository.

Do not paste any `raw.githubusercontent.com` or `cdn.jsdelivr.net` URL from this
project into NextDNS. It will not work.

## What to use instead

- **Ads & trackers:** NextDNS built-in blocklists.
- **Security / malware / phishing:** NextDNS built-in security lists.
- **Family / parental control:** NextDNS Parental Control with adult content,
  gambling, dating and SafeSearch categories.

## Closest equivalent to a project profile

- Lite ≈ built-in ad/tracker lists.
- Balanced ≈ built-in ads & trackers + security lists.
- Pro ≈ stronger built-in coverage.
- Family (Strict) ≈ Parental Control: adult/NSFW, gambling, dating, SafeSearch,
  block bypass methods.

## Alternatives

- Run self-hosted AdGuard Home or Pi-hole with this repository's lists and point
  your devices at it (see [AdGuard Home](adguard-home.md) and
  [Pi-hole](pi-hole.md)).
- If you only need a small custom rule set on NextDNS, use its custom user rules
  (not lists).

## Next guides

- [Back to the installation index](README.md).
