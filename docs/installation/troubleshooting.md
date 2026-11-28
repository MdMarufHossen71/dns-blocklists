# Troubleshooting

## Find the blocked domain

- **AdGuard Home:** open the **Query log** and search for the domain.
- **Pi-hole:** open the **Query log** (Tools → Query Log) or use the database.
- **AdGuard DNS:** open the **Query log** for the server.
- **uBlock Origin:** open the logger and enable network logging.
- **NextDNS:** check logs in the dashboard.

## Flush DNS caches

- **Windows:** `ipconfig /flushdns`
- **macOS:** `sudo dscacheutil -flushcache && sudo killall -HUP mDNSResponder`
- **Linux:** `sudo resolvectl flush-caches` (or `systemd-resolve --flush-caches`,
  or restart `nscd`)
- **Browsers:** restart the browser or clear cache.

## DoH / DoT bypass

- If a browser uses DNS-over-HTTPS, it can bypass local blocklists.
- Disable the browser's secure DNS, or point it at the local resolver.
- On AdGuard Home, the `hostsfile_enabled` and protection settings matter; see the
  official AdGuard Home documentation.

## Entry count mismatch

- Check the generated file header: entries, exceptions applied, wildcards.
- Flat formats omit wildcard rules and report the number in the header, stats and
  manifest. Do not reinterpret a suffix wildcard as an exact domain block.
- Check that the list was refreshed after a new build.

## Allowlisting basics

- See the [installation index](README.md#allowlisting) for per-platform allowlist
  commands.
- Start with a single domain (`doubleclick.com`) and allow only what you need.

## Still blocked after allowlisting?

- Flush the cache (see above).
- Check whether the blocking came from a different source (browser extension, VPN
  filter, parental control).
- Report a false positive at the repository issue tracker with the domain, profile
  and format.

## Next guides

- [Back to the installation index](README.md).
