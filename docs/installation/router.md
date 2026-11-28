# Router-level DNS

A router can sit in front of any of the resolvers described in this project. The
router itself usually cannot import a URL-based blocklist.

## Compatibility

| Item | Value |
| --- | --- |
| Format | Indirect |
| Support | Depends on router |
| Recommended approach | Point the router at a self-hosted resolver |

## Recommended setup

1. Run AdGuard Home or Pi-hole (see [AdGuard Home](adguard-home.md) and
   [Pi-hole](pi-hole.md)).
2. Set the router's DHCP DNS option to the IP address of the resolver.
3. Restart the router or renew DHCP leases.

## Notes

- Most stock consumer routers only accept manual DNS server addresses.
- Some firmwares (for example Asus Merlin with dnsmasq/AdGuard integration) can
  run lists directly; use those when available.
- If the router supports DNS-over-HTTPS, disable it or point it at the local
  resolver so filtering is not bypassed.

## Next guides

- [Back to the installation index](README.md).
