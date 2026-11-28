# Windows hosts file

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
https://cdn.jsdelivr.com/gh/MdMarufHossen71/dns-blocklists@main/dist/hosts/balanced.txt
```

## Steps

1. Download the list.
2. Append it to the hosts file (run as administrator):

```powershell
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/hosts/balanced.txt" -OutFile "$env:TEMP\dns-blocklists-hosts.txt"
Add-Content -Path "$env:SystemRoot\System32\drivers\etc\hosts" -Value (Get-Content "$env:TEMP\dns-blocklists-hosts.txt")
ipconfig /flushdns
```

3. Flush the DNS cache:

```powershell
ipconfig /flushdns
```

## Verify

- Query a known blocked domain, e.g. `doubleclick.com` should no longer resolve.

## Allowlist

- Remove or comment the line for the domain and flush the cache again.

## Limitations

- IPv4 only; no wildcards; large lists can slow the DNS Client service.
- Do not replace the hosts file; keep `localhost` and existing entries.
- DoH in browsers bypasses the hosts file entirely.

## Next guides

- [Linux hosts file](hosts-linux.md)
- [Back to the installation index](README.md).
