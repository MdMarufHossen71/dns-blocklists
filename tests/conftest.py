"""Shared pytest fixtures."""

from __future__ import annotations

from pathlib import Path

import pytest

from dnsblocks.config import Config, Source
from dnsblocks.validator import DomainPolicy
from tests.helpers import make_project


@pytest.fixture
def policy() -> DomainPolicy:
    return DomainPolicy(
        exact_protected={"example.com", "localhost"},
        suffix_protected={"example.com", "localhost"},
        public_suffixes={"co.uk"},
    )


@pytest.fixture
def source_factory():
    def make(**overrides) -> Source:
        data = {
            "id": "test_source",
            "name": "Test Source",
            "url": "https://example.org/list.txt",
            "homepage": "https://example.org/",
            "license": "MIT",
            "license_url": "https://example.org/license",
            "copyright": "Test Authors",
            "attribution": "Test Source",
            "format": "adblock",
            "category": "general",
            "region": "global",
            "risk": "medium",
            "enabled": True,
            "role": "blocklist",
            "redistribution": "allowed",
            "update_frequency": "daily",
            "specialized": (),
            "exclusive_group": None,
            "group_rank": None,
            "critical": False,
            "min_entries": 1,
            "max_staleness_days": None,
            "shrink_ratio": None,
            "allow_tld_suffix": False,
            "notes": "",
        }
        data.update(overrides)
        return Source(**data)

    return make


@pytest.fixture
def mini_project(tmp_path: Path) -> Config:
    return make_project(tmp_path / "project")
