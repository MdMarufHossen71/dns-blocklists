# uBlock Origin

uBlock Origin is a browser extension, so it filters browser network requests
rather than the whole network at the DNS level.

## Compatibility

| Item | Value |
| --- | --- |
| Format | `hosts` or `adguard` |
| Support | Browser-only; list size matters |
| Recommended profile | Lite or Balanced |
| Not recommended for | Pro, Ultimate, Everything, Family (too large / risk of breakage) |

## Copyable URLs

| Profile | URL |
| --- | --- |
| Balanced | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/hosts/balanced.txt` |
| Lite | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/hosts/lite.txt` |
| Pro | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/hosts/pro.txt` |
| Family | `https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/hosts/family.txt` |

Or use the AdGuard format, which also keeps exceptions:

```text
https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/adguard/balanced.txt
```

## Steps

1. Open the uBlock Origin dashboard.
2. Go to **Filter lists**.
3. Under **Custom**, check **Import**.
4. Paste the list URL and save.
5. Click **Apply changes**, then **Update now**.

## Verify

- Check that the imported list shows the expected filter count (Balanced: 256,552
  network filters).
- Use the logger to confirm the rules are applied.

## Allowlist

- Per-site: use the power button in the uBlock Origin popup.
- Global: add a My filter such as `@@||example.com^`.

## Limitations

- Browser-only. Does not protect apps, DNS-based resolvers or the whole network.
- Large lists increase browser memory and startup time.
- Hosts format: `0.0.0.0 domain` lines are parsed; exceptions are easier with the
  `adguard` format.
- Network-wide blocking should use [AdGuard Home](adguard-home.md), Pi-hole or
  dnsmasq instead.

## Next guides

- [Back to the installation index](README.md).
