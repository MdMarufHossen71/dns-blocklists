# Linux hosts file

The `hosts` format is IPv4-only and is meant to be appended to an existing hosts
file or consumed by a hosts-based blocker.

## Compatibility

| Item | Value |
| --- | --- |
| Format | `hosts` (`0.0.0.0 domain`) |
| Support | Limited |
| Covers | IPv4 only; AAAA queries are not covered |
| Recommended profile | Lite |

## Copyable URL

```text
https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/hosts/balanced.txt
```

The same files are available through jsDelivr:

```text
https://cdn.jsdelivr.net/gh/MdMarufHossen71/dns-blocklists@main/dist/hosts/balanced.txt
```

## Steps

1. Download the list to a temporary file.
2. Append it to `/etc/hosts` (root):

```bash
curl -fsSL https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/hosts/balanced.txt -o /tmp/dns-blocklists-hosts.txt
cat /tmp/dns-blocklists-hosts.txt >> /etc/hosts
```

3. Flush the DNS cache:

```bash
sudo resolvectl flush-caches
# or, on older systems:
# sudo systemd-resolve --flush-caches
# sudo systemctl restart nscd
```

## Verify

- Query a known blocked domain and confirm it no longer resolves.

## Allowlist

- Remove or comment the line and flush the cache again.

## Limitations

- IPv4 only; no wildcards; large lists can slow resolution.
- DoH in browsers bypasses the hosts file entirely.

## Next guides

- [Windows hosts file](hosts-windows.md)
- [Back to the installation index](README.md).
