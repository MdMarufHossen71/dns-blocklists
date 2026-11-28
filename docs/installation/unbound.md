# Unbound

Unbound is a recursive resolver that can consume the `rpz` format.

## Compatibility

| Item | Value |
| --- | --- |
| Format | `rpz` |
| Support | Full (requires RPZ module support) |
| Recommended profile | Lite, Balanced, Pro or Family |

## Copyable URL

```text
https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/rpz/balanced.zone
```

The same files are available through jsDelivr:

```text
https://cdn.jsdelivr.net/gh/MdMarufHossen71/dns-blocklists@main/dist/rpz/balanced.zone
```

## Zone file notes

- Each `rpz/<profile>.zone` file is a DNS zone file with an SOA record and
  relative owner names.
- The serial number is derived from the build timestamp, so a new build is a valid
  zone transfer.

## Steps

1. Place the zone file where Unbound can read it, for example
   `/etc/unbound/rpz/balanced.zone`.
2. Configure Unbound to load the zone and answer queries from it. The required
   parts are the RPZ module and the `rpz:` clause:

```yaml
module-config: "rpz validator iterator"
rpz:
  zonefile: "/etc/unbound/rpz/balanced.zone"
```

3. Restart or reload Unbound:

```bash
sudo unbound-control reload
```

## Verify

- Check that Unbound loads the zone without errors.
- Query a blocked test domain and confirm the expected answer.

## Limitations

- RPZ support needs a recent Unbound build.
- Large zones need memory and reload time.
- Flat formats cannot express per-domain exceptions; the RPZ zone already has the
  compile-time exceptions applied.

## Next guides

- [BIND RPZ](bind-rpz.md)
- [Back to the installation index](README.md).
