# AdGuard DNS (Private)

This guide is for **AdGuard DNS** — the hosted/private AdGuard DNS product — and
is separate from [AdGuard Home](adguard-home.md). The two products are different
and must not be mixed up.

## Compatibility

| Item | Value |
| --- | --- |
| Format | `adguard` accepted as a custom blocklist |
| Support | Limited by plan rule limits |
| Plan limits (total filtering rules) | Starter (free): 100, Personal: 1,000, Team: 5,000, Enterprise: 100,000 |
| Custom blocklist over limit | Disabled automatically; remove other lists or upgrade the plan |
| Recommended profile | None of the published profiles fit; use built-in lists and small custom lists |

## Copyable URL

```text
https://raw.githubusercontent.com/MdMarufHossen71/dns-blocklists/main/dist/adguard/balanced.txt
```

## Steps

1. Open the AdGuard DNS dashboard.
2. Go to **Servers** and select the server you want to use.
3. Open the **Blocklists** tab.
4. In the **Custom** section, click **Add custom blocklist**.
5. Enter a name, the list URL and an optional description, then **Add**.
6. Wait for the list to be synced and enabled.

## Important limits

- AdGuard states that every subscription plan has a limit on the **total number
  of filtering rules**: Personal — 1K, Team — 5K, Enterprise — 100K.
- The published profiles are far larger than any of these limits:
  - Balanced: 256,552 entries (exceeds the Enterprise limit)
  - Pro: 297,488 entries (exceeds the Enterprise limit)
  - Family: 659,970 entries (exceeds the Enterprise limit)
  - Ultimate: 1,425,700 entries, Security: 1,219,579, Everything: 2,315,761 (all exceed)
- Because of that, **do not add full profiles from this repository to AdGuard
  DNS**. The list will be disabled automatically because it exceeds the plan
  limit.

## Alternatives

- Use AdGuard DNS built-in blocklists that fit the plan.
- Use small specialized lists that fit the limit (for example
  `specialized-doh-vpn-bypass`, ~16,649 entries) — but note that built-in lists
  also consume the total.
- For full coverage, run self-hosted AdGuard Home or Pi-hole and point clients at
  it (see [AdGuard Home](adguard-home.md) and [Pi-hole](pi-hole.md)).

## Allowlist

User rules go under **Servers → <server> → User rules**:

```text
@@||example.com^
```

## Next guides

- [AdGuard Home](adguard-home.md) — the self-hosted resolver with full list support.
- [Back to the installation index](README.md).
