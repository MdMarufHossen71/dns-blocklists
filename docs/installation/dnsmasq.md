# dnsmasq

dnsmasq is a small resolver used on home networks. It consumes the
`local=/domain/` format.

## Compatibility

| Item | Value |
| --- | --- |
| Format | `dnsmasq` |
| Support | Full |
| Recommended profile | Lite, Balanced, Pro or Family |

## Copyable URL

```text
https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/dnsmasq/balanced.txt
```

The same files are available through jsDelivr:

```text
https://cdn.jsdelivr.net/gh/MdMarufHossen71/dns-blocklists@main/dist/dnsmasq/balanced.txt
```

## File format

Each rule is a line such as:

```text
local=/example.com/
```

`local=/domain/` makes dnsmasq answer with NXDOMAIN for the domain and its
subdomains, which effectively blocks it.

## Steps

1. Download the list and save it where dnsmasq can read it, for example
   `/etc/dnsmasq.d/dns-blocklists-balanced.conf`.
2. Reference it from your dnsmasq configuration, for example:

```conf
conf-file=/etc/dnsmasq.d/dns-blocklists-balanced.conf
```

or via a directory include such as `conf-dir=/etc/dnsmasq.d/,*.conf`.

3. Restart dnsmasq:

```bash
sudo systemctl restart dnsmasq
```

## Verify

- Restart dnsmasq and query it, for example `dig @127.0.0.1 doubleclick.com`.
- Expect NXDOMAIN for blocked domains and normal answers for unlisted ones.

## Limitations

- Flat format; no wildcard support and no per-domain exceptions.
- Large lists may increase dnsmasq startup memory and time.
- Use AdGuard Home or Pi-hole for exception support.

## Next guides

- [Unbound](unbound.md)
- [BIND RPZ](bind-rpz.md)
- [Back to the installation index](README.md).
