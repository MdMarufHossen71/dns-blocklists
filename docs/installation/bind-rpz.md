# BIND RPZ

BIND is the DNS server that can consume the `rpz` format as a Response Policy
Zone.

## Compatibility

| Item | Value |
| --- | --- |
| Format | `rpz` |
| Support | Full (BIND RPZ / response-policy support) |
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
- The serial number is derived from the build timestamp.

## Steps

1. Place the zone file where BIND can read it, for example
   `/etc/bind/rpz/balanced.zone`.
2. Reference it from the BIND resolver configuration through the
   `response-policy` clause and load the zone:

```bind
zone "rpz" {
    type master;
    file "/etc/bind/rpz/balanced.zone";
};

response-policy {
    zone "rpz";
};
```

3. Reload BIND:

```bash
sudo rndc reload
```

## Verify

- Check the zone and policy load without errors.
- Query a blocked test domain and confirm the expected answer.

## Limitations

- RPZ support needs a recent BIND version.
- Large zones need memory and reload time.

## Next guides

- [Unbound](unbound.md)
- [Back to the installation index](README.md).
