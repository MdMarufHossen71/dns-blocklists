# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.0] - 2026-11-28

### Added
- Installation and setup guides under `docs/installation/` (AdGuard Home, Pi-hole,
  AdGuard DNS, NextDNS, uBlock Origin, dnsmasq, Unbound, BIND RPZ, Windows/Linux
  hosts, router, troubleshooting, compatibility matrix and profile chooser).
- Family opt-in profile with 19 sources and all six formats.
- Fetcher reliability tests (`tests/test_fetcher.py`) and cache staleness flag.
- CDN check command (`dnsblocks cdn`) verifying published URLs and content hashes.
- Python 3.13 to the CI test matrix.
- Repository size plan (`docs/repository-size.md`).
- False-positive triage workflow in `CONTRIBUTING.md`.
- Markdown relative-link checker test.
- Badges, changelog and versioned-release documentation in the README.

### Changed
- README installation section trimmed to a short guide table plus a Balanced
  quick reference, linking to `docs/installation/`.
- Fetcher retry loop now resets the per-attempt error state so a successful
  retry after a failure or timeout no longer reports the stale error.
- CONTRIBUTING development note now reflects the CI matrix (3.10, 3.12, 3.13).

### Fixed
- Fetcher previously could report failure after a successful retry because
  `last_error` was carried across attempts.
