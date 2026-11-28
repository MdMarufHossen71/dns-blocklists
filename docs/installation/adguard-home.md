# AdGuard Home

AdGuard Home is the most complete integration target in this project: it runs
self-hosted, accepts the `adguard` filter format natively, and keeps per-domain
exceptions.

## Compatibility

| Item | Value |
| --- | --- |
| Format | `adguard` |
| Support | Full |
| Fixed rule limit | None (bounded by hardware) |
| Exceptions | Preserved (`||` blocks, `@@` allow) |
| Wildcards | Preserved where the source allows |
| Recommended profile | Lite, Balanced, Pro or Family |

## Copyable URLs

| Profile | URL |
| --- | --- |
| Balanced | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/adguard/balanced.txt` |
| Lite | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/adguard/lite.txt` |
| Pro | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/adguard/pro.txt` |
| Family | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/adguard/family.txt` |

The same files are available through jsDelivr:

```text
https://cdn.jsdelivr.net/gh/MdMarufHossen71/dns-blocklists@main/dist/adguard/balanced.txt
```

## Steps

1. Install AdGuard Home and start it as a service. The web interface listens on
   port 3000 by default, for example `http://127.0.0.1:3000`.
2. Open **Filters → DNS blocklists**.
3. Click **Add blocklist → Add custom list**.
4. Paste the raw URL, give the list a name and save.
5. Wait until the list status is active; click **Refresh** if needed.

## Verify

- Open **Filters → DNS blocklists** and check the list entry count (Balanced:
  256,552 entries).
- Or query the resolver directly, for example `doubleclick.com`, which should be
  blocked.

## Allowlist

Add exceptions under **Filters → Custom filtering rules**:

```text
@@||example.com^
```

## Limitations

- There is no fixed rule limit; the practical ceiling is hardware.
- Very large profiles (Ultimate, Security, Everything, Family) may be slow or
  fail on small hardware.
- Flat formats cannot express wildcards or per-domain exceptions; use the
  `adguard` format for that reason.

## Next guides

- [AdGuard DNS](adguard-dns.md) — the cloud/private DNS product.
- [Pi-hole](pi-hole.md) — network-wide blocking with the plain-domain format.
- [Back to the installation index](README.md).
