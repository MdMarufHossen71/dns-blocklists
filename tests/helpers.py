"""Project fixtures used by the integration tests."""

from __future__ import annotations

from pathlib import Path

from dnsblocks.config import Config, load_config

PROJECT_YAML = """
project:
  name: test-blocklists
  title: Test blocklists
  owner: tester
  repo: test-blocklists
  default_branch: main
  description: A test project.
  license: GPL-3.0-only
  license_url: https://example.org/license
  contact_url: https://example.org/contact
  user_agent: test-blocklists/1.0
build:
  max_workers: 1
  connect_timeout_seconds: 2
  read_timeout_seconds: 10
  retries: 0
  retry_backoff_seconds: 0
  request_delay_seconds: 0
  max_download_mb: 5
  default_max_staleness_days: 14
  suspicious_shrink_ratio: 0.5
  min_profile_entries: 1
  max_profile_drop_percent: 40
  cache_dir: .cache
  output_dir: dist
  reports_dir: reports
  preserve_wildcard_rules: true
  check_licenses: true
urls:
  github: https://github.com/{owner}/{repo}
  raw: https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{path}
  jsdelivr: https://cdn.jsdelivr.net/gh/{owner}/{repo}@{branch}/{path}
  issue_new: https://github.com/{owner}/{repo}/issues/new
"""

PROFILES_YAML = """
default_profile: small
profiles:
  small:
    label: Small
    description: A small test profile.
    warning: Test use only.
    risk: low
    recommended: true
    min_entries: 1
    sources: [test_ads, test_hosts]
format_support:
  adguard: [small]
  domains: [small]
  hosts: [small]
  pihole: [small]
  dnsmasq: [small]
  rpz: [small]
specialized_outputs: {}
regional_outputs: {}
outputs:
  specialized_formats: [adguard, domains]
  regional_formats: [adguard, domains]
  include_wildcards_in_adguard: true
"""

SOURCES_YAML = """
sources:
  - id: test_ads
    name: Test Ads
    url: https://example.org/ads.txt
    homepage: https://example.org/ads
    license: MIT
    license_url: https://example.org/ads-license
    copyright: Test Ads Authors
    attribution: Test Ads
    format: adblock
    category: general
    region: global
    risk: low
    enabled: true
    role: blocklist
    redistribution: allowed
    update_frequency: daily
    specialized: []
    critical: false
    min_entries: 1
    notes: Test fixture.
  - id: test_hosts
    name: Test Hosts
    url: https://example.org/hosts.txt
    homepage: https://example.org/hosts
    license: MIT
    license_url: https://example.org/hosts-license
    copyright: Test Hosts Authors
    attribution: Test Hosts
    format: hosts
    category: general
    region: global
    risk: low
    enabled: true
    role: blocklist
    redistribution: allowed
    update_frequency: daily
    specialized: []
    critical: false
    min_entries: 1
    notes: Test fixture.
"""

ADS_TEXT = """! Test advertisement list
||ads.tracker.test^
||safe.tracker.test^
@@||safe.tracker.test^
||*.wild.test^$denyallow=ok.wild.test
||example.com^
||localhost^
||bad host!^
||dup.tracker.test^
||dup.tracker.test^
"""

HOSTS_TEXT = """# Test hosts list
0.0.0.0 tracker.test tracker2.test
127.0.0.1 localhost
1.2.3.4 notblocked.test
"""


def _write(root: Path, relative: str, text: str) -> None:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def make_project(
    root: Path,
    *,
    ads_text: str = ADS_TEXT,
    hosts_text: str = HOSTS_TEXT,
    profiles_yaml: str = PROFILES_YAML,
    protected_domains: str = "# protected\nexample.com\nlocalhost\n",
) -> Config:
    """Create a self-contained project with a warm offline cache."""
    _write(root, "config/project.yaml", PROJECT_YAML)
    _write(root, "config/profiles.yaml", profiles_yaml)
    _write(root, "config/sources.yaml", SOURCES_YAML)
    _write(root, "config/protected-domains.txt", protected_domains)
    _write(root, "config/public-suffixes.txt", "")
    _write(root, "config/allowlist.txt", "")
    _write(root, "config/denylist.txt", "")
    _write(root, "config/source-exceptions.yaml", "sources: {}\n")
    _write(root, "config/popular-domains.txt", "tracker.test\n")
    _write(root, ".cache/sources/test_ads.txt", ads_text)
    _write(root, ".cache/sources/test_hosts.txt", hosts_text)
    return load_config(root)
