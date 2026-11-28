# Contributing

Thanks for helping improve these DNS blocklists. Contributions can be bug
reports, false-positive reports, source suggestions, documentation fixes or code
changes.

## Before you start

- **False positives:** use the false-positive issue form and include the exact
  domain, the list/profile, and what breaks. Do not open a pull request that
  removes a domain from `dist/` by hand; fix the source selection, allowlist or
  source-scoped exception so the next build is reproducible.
- **New sources:** open a source-request issue before implementing. A source must
  have a stable URL, a clear license that permits redistribution, an attribution
  string and a realistic minimum size. Non-commercial, unknown-license and
  unverified sources are registered as disabled, never published.
- **Security issues:** follow [SECURITY.md](SECURITY.md), not the public issue
  tracker.

## False-positive triage workflow

1. File the report with the false-positive issue template and keep the blocked
   domain, the affected output and the impact reproducible.
2. Triage with labels such as `false-positive`, `needs-review`, `allowlisted`
   or `rejected`.
3. For an allowlist decision, edit `config/allowlist.txt` (global) or add a
   source-scoped exception in `config/source-exceptions.yaml`. Never remove an
   entry from `dist/` by hand; the next build must pick the change up from the
   configuration.
4. Re-run the local checks (`ruff`, `pytest`, `validate`) and open a pull request
   that changes configuration or sources, not generated files.
5. Close the loop on the issue and refresh `reports/false-positive-candidates.md`
   when the candidate data changed.

Notes:

- Blocklists are opt-in. The `family` profile is a deliberate strict selection,
  and allowlisting stays inside that opt-in surface.
- Adult sources are opt-in only and are never mixed into other profiles.

## Development setup

Requires Python 3.10+; CI uses 3.10, 3.12 and 3.13.

```bash
python -m venv .venv
# Windows: .venv\Scripts\Activate.ps1
source .venv/bin/activate
pip install -e ".[dev]"
```

Run the checks before every pull request:

```bash
python -m ruff format .
python -m ruff check .
python -m pytest
python -m dnsblocks validate --no-dist
```

The test suite includes an offline end-to-end build from tiny fixtures. It does
not need network access and must stay fast.

## Project conventions

- Keep the engine dependency-light: `requests`, `PyYAML` and `idna` only.
- Preserve determinism: sorted output, LF line endings, stable timestamps when
  content is unchanged.
- Never weaken a guard to make a build pass. Fix the source, the registry entry or
  the parser instead.
- Never invent a URL, license or source. If an endpoint cannot be verified,
  register the source as disabled with the reason.
- Do not commit `.cache/`, `.build/` or downloaded upstream data.
- `dist/` and `reports/` are generated. Do not hand-edit them; a workflow or a
  local build regenerates them.
- Every generated file must retain upstream attribution and the disclaimer in its
  header.

## Adding a source

1. Add one entry to `config/sources.yaml`. All required fields must be present:
   `id`, `name`, `url`, `homepage`, `license`, `license_url`, `copyright`,
   `attribution`, `format`, `category`, `region`, `risk`, `enabled`, `role`,
   `redistribution`, `update_frequency`, `min_entries` and `notes`.
2. Verify the upstream license yourself and record the exact license string and
   URL. A working download is not a redistribution license.
3. Download a sample and inspect it. Choose the declared `format` based on the
   real file, not the project's description.
4. Try the source in a custom output first:

   ```bash
   python -m dnsblocks build --mode custom --source <id> --name test-source
   ```

5. Inspect `reports/sources.json` for parse errors, unsupported samples and
   protected domains. If the source is mostly regex, cosmetic or URL rules, it may
   not be representable as a DNS domain list.
6. Add it to a profile or specialised output only if its risk and category are
   appropriate. Specialised sources are opt-in and must never enter a main
   profile or Everything.
7. Update `SOURCES.md` and any tests that assert registry counts.
8. Run the full commands above, then `python -m dnsblocks build --all --offline`
   if you have a warm cache, followed by `python -m dnsblocks validate
   --require-dist`.

### Disabling a source

Set `enabled: false`, set `redistribution` to the accurate value and explain why
in `notes`. Do not delete the entry: keeping it documents the audit decision and
prevents someone from re-adding the same unlicensed source. Update `SOURCES.md`.

## Changing output formats or profiles

- Formats are part of the public contract. Do not silently change the meaning of
  an existing line.
- Hosts output is IPv4-only. Pi-hole and domains output is one bare domain per
  line. dnsmasq uses `local=/domain/`. RPZ must remain a valid zone with an SOA.
- Flat formats cannot express wildcard suffixes. Keep those rules in AdGuard and
  report omissions; never convert `*.example` into `example`.
- Exclusive groups (HaGeZi, OISD, 1Hosts) must not be stacked in one profile.
- Update `config/profiles.yaml`, `README.md`, the relevant tests and the format
  documentation together.

## Tests

Add tests for:

- every parser rule class you change (block, allow, wildcard, unsupported,
  invalid, protected);
- normalization/IDNA edge cases;
- allow/deny/exception precedence and conflicts;
- output rendering and deterministic ordering;
- failure guards: empty source, HTML error page, undersized source, unexpected
  shrink, missing cache;
- the full offline build and `validate_dist` when output logic changes.

Use small synthetic fixtures, not live network calls. Tests must not depend on
upstream availability.

## Pull request checklist

- [ ] `ruff format --check .` and `ruff check .` pass.
- [ ] `pytest` passes.
- [ ] `dnsblocks validate --no-dist` reports no errors.
- [ ] A full build was run if outputs changed; `dist/` is reproducible.
- [ ] New/changed source has a verified license and attribution.
- [ ] `SOURCES.md` and `README.md` are updated when counts or behavior change.
- [ ] No generated files, caches or secrets are committed.
- [ ] The change does not claim zero false positives or guaranteed safety.

## Commit messages

Use a short imperative subject, optionally with a scope:

```text
parser: treat AdGuard sinkhole rewrites as blocks
sources: disable non-commercial Polish list
docs: document RPZ serial behavior
```

## Questions

Open a discussion or a regular issue for design questions. Please keep reports
specific and reproducible.
