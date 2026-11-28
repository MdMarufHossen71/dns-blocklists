# Pi-hole

Pi-hole is the network-wide resolver for the home lab. It consumes plain domain
lists, so the `adguard` format is **not** valid here.

## Compatibility

| Item | Value |
| --- | --- |
| Format | `pihole` (plain domains, same content as `domains`) |
| Support | Full on Pi-hole v6 and later; plain Adblock Plus subset on older versions |
| ABP subset | `||domain^` and `@@||domain^`; modifiers, wildcards and URL rules are invalid and skipped |
| Recommended profile | Lite, Balanced, Pro or Family |

## Copyable URLs

| Profile | URL |
| --- | --- |
| Balanced | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/pihole/balanced.txt` |
| Lite | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/pihole/lite.txt` |
| Pro | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/pihole/pro.txt` |
| Family | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/pihole/family.txt` |

The same files are available through jsDelivr:

```text
https://cdn.jsdelivr.net/gh/MdMarufHossen71/dns-blocklists@main/dist/pihole/balanced.txt
```

## Steps (Pi-hole v6)

1. Open the **Lists** page in the Pi-hole web interface (v6) or **Settings →
   Adlists** (v5).
2. Add a new list with the raw URL above and set the type to **Blocklist**.
3. Run **Tools → Update gravity** or the CLI command:

```bash
pihole -g
```

4. Wait for the gravity update to finish and check the list status.

## Steps (Pi-hole v5)

1. Open **Settings → Adlists**.
2. Add the raw URL as a blocklist.
3. Run **Tools → Update gravity** or `pihole -g`.

## Verify

- Check that the list shows the expected entry count (Balanced: 256,552).
- Check the query log for the blocked test domain (`doubleclick.com`).

## Allowlist

- CLI: `pihole allow example.com`
- Web UI: **Domains → Allowlist** (v6) or **Whitelist** (v5).

## Limitations

- Pi-hole accepts plain domains, which is exactly what the `pihole` format emits.
- No wildcard support; flat lists cannot express per-domain exceptions. The
  generated `pihole` output already has the compile-time exceptions applied.
- Not for use with the `adguard` format.
