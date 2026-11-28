# Repository size plan

## Current state

Generated artifacts are committed to the repository:

- `dist/` — 97 generated blocklist files (adguard, domains, hosts, pihole, dnsmasq, rpz, manifest).
- `reports/` — 9 generated report JSON/Markdown files.

Tracked size is approximately **435 MB** of working-tree content (about **456 MB**
across git blobs). The largest generated files are:

| File | Size |
| --- | ---: |
| `dist/adguard/everything.txt` | 46.52 MB |
| `dist/domains/everything.txt` | 39.88 MB |
| `dist/adguard/ultimate.txt` | 29.52 MB |
| `dist/domains/ultimate.txt` | 25.44 MB |
| `dist/adguard/security.txt` | 24.84 MB |
| `dist/domains/security.txt` | 21.35 MB |
| `dist/dnsmasq/family.txt` | 17.05 MB |
| `dist/hosts/family.txt` | 17.05 MB |
| `dist/rpz/family.zone` | 17.05 MB |
| `dist/adguard/specialized-gambling.txt` | 14.15 MB |

## Options considered

1. **Git LFS** — keep the current raw download URL pattern working
   (`raw.githubusercontent.com/<owner>/<repo>/main/dist/<file>`).
   - Pros: no user-facing URL change; existing copyable URLs keep working.
   - Cons: history migration required; CI must pull LFS objects; storage and
     bandwidth cost; tooling overhead.

2. **GitHub Releases** — move generated artifacts into release assets and point
   published URLs at `https://github.com/<owner>/<repo>/releases/latest/download/<file>`.
   - Pros: repository content drops to source-like size; modern distribution
     channel; release-based versioning.
   - Cons: breaking change for existing copyable URLs; engine needs a new URL
     template/kind for release downloads; migration note and README/docs update.

3. **Keep as-is** — accept the current size.

## Recommendation

Move generated artifacts to **GitHub Releases** as the end state so the git
repository only carries source, configuration and documentation. This keeps the
repository small while preserving distribution through release assets.

Decision owner: repository maintainer.

## Acceptance criteria

- Tracked generated-artifact blobs fall well below the current ~435 MB.
- Published URLs are documented for AdGuard Home, Pi-hole, dnsmasq, hosts and RPZ
  consumers.
- Migration notes cover the URL change for existing users.

## Out of scope

- Changing which sources or profiles are published.
- Altering blocklist content.
