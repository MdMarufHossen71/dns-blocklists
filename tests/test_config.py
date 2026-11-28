"""Configuration, source registry and profile selection tests."""

from __future__ import annotations

from pathlib import Path

import pytest

from dnsblocks.compiler import BuildOptions, Compiler
from dnsblocks.config import (
    ConfigError,
    Profile,
    Source,
    load_config,
    source_selection_hash,
)
from dnsblocks.exceptions import load_rule_file, load_source_exceptions
from dnsblocks.validation import validate_config
from dnsblocks.validator import DomainPolicy

ROOT = Path(__file__).resolve().parent.parent


def test_real_registry_is_complete_and_audited() -> None:
    config = load_config(ROOT)
    assert len(config.registry) == 70
    assert sum(1 for source in config.registry if source.enabled) == 63
    assert len(config.profiles.profiles) == 7
    assert config.profiles.default_profile == "balanced"
    urls = [source.url for source in config.registry]
    assert len(urls) == len(set(urls))
    for source in config.registry:
        assert source.license_url, source.id
        assert source.homepage.startswith("https://"), source.id
        if source.enabled:
            assert source.license.lower() not in {"", "unknown", "unverified"}, source.id
            assert source.is_redistributable, source.id


def test_real_config_validates_without_errors() -> None:
    config = load_config(ROOT)
    issues = validate_config(config)
    errors = [issue for issue in issues if issue.level == "error"]
    assert errors == []


def test_exclusive_groups_cannot_mix_tiers() -> None:
    config = load_config(ROOT)
    with pytest.raises(ConfigError):
        config.registry.validate_selection(["hagezi_normal", "hagezi_pro"], "test")
    with pytest.raises(ConfigError):
        config.registry.validate_selection(["oisd_small", "oisd_big"], "test")
    with pytest.raises(ConfigError):
        config.registry.validate_selection(["onehosts_lite", "onehosts_xtra"], "test")


def test_disabled_sources_cannot_be_selected() -> None:
    config = load_config(ROOT)
    with pytest.raises(ConfigError):
        config.registry.validate_selection(["dan_pollock"], "test")


def test_everything_selects_the_broadest_group_member_and_excludes_specialized() -> None:
    config = load_config(ROOT)
    compiler = Compiler(config, BuildOptions(all_outputs=True))
    ids = set(compiler._everything_source_ids())
    assert "hagezi_ultimate" in ids
    assert "hagezi_normal" not in ids
    assert "hagezi_pro" not in ids
    assert "hagezi_pro_plus" not in ids
    assert "oisd_big" in ids
    assert "oisd_small" not in ids
    assert "onehosts_xtra" in ids
    assert "onehosts_lite" not in ids
    assert "hagezi_spam_tlds" not in ids
    assert "shadowwhisperer_tracking" not in ids
    assert "hagezi_referral_whitelist" not in ids
    assert "dan_pollock" not in ids


def test_family_profile_is_opt_in_and_isolated() -> None:
    config = load_config(ROOT)
    family = config.profiles.profiles["family"]
    assert family.allow_specialized is True
    assert family.recommended is False
    assert family.risk == "high"
    assert {"hagezi_nsfw", "steven_black_porn"} <= set(family.sources)
    assert "hagezi_gambling_mini" in family.sources
    assert "hagezi_nosafesearch" in family.sources

    for name in ("lite", "balanced", "pro", "ultimate", "security", "everything"):
        profile = config.profiles.profiles[name]
        assert profile.allow_specialized is False
        assert "hagezi_nsfw" not in profile.sources
        assert "steven_black_porn" not in profile.sources
        assert "hagezi_gambling_mini" not in profile.sources
        assert "hagezi_nosafesearch" not in profile.sources


def test_family_is_built_in_all_six_formats() -> None:
    config = load_config(ROOT)
    compiler = Compiler(config, BuildOptions(profiles=("family",)))
    spec = compiler.select_outputs()[0]
    assert spec.id == "family"
    assert spec.formats == ("adguard", "domains", "hosts", "pihole", "dnsmasq", "rpz")


def test_everything_never_includes_opt_in_sources() -> None:
    config = load_config(ROOT)
    compiler = Compiler(config, BuildOptions(all_outputs=True))
    ids = set(compiler._everything_source_ids())
    for source_id in (
        "hagezi_nsfw",
        "steven_black_porn",
        "hagezi_gambling_mini",
        "shadowwhisperer_dating",
        "hagezi_nosafesearch",
        "hagezi_doh_vpn_bypass",
        "hagezi_urlshortener",
    ):
        assert source_id not in ids


def test_adult_nsfw_output_is_enabled_and_uses_vetted_sources() -> None:
    config = load_config(ROOT)
    output = config.profiles.specialized_outputs["adult-nsfw"]
    assert output.enabled is True
    assert set(output.sources) == {"hagezi_nsfw", "steven_black_porn"}
    assert output.risk == "high"


def test_allow_specialized_profile_guardrails() -> None:
    base = {
        "label": "Test",
        "description": "Test",
        "warning": "Test",
        "risk": "high",
        "recommended": False,
        "min_entries": 1,
        "sources": ["hagezi_nsfw"],
        "allow_specialized": True,
    }
    assert Profile.from_mapping("test", base).allow_specialized is True
    with pytest.raises(ConfigError):
        Profile.from_mapping("test", {**base, "recommended": True})
    with pytest.raises(ConfigError):
        Profile.from_mapping("test", {**base, "risk": "medium"})
    with pytest.raises(ConfigError):
        Profile.from_mapping("test", {**base, "mode": "everything"})


def test_mainstream_anime_allowlist_and_adult_source_exceptions() -> None:
    config = load_config(ROOT)
    policy = DomainPolicy.load(
        config.config_dir / "protected-domains.txt",
        config.config_dir / "public-suffixes.txt",
    )
    allowlist = load_rule_file(config.config_dir / "allowlist.txt", policy, kind="allowlist")
    assert {
        "crunchyroll.com",
        "hidive.com",
        "anilist.co",
        "myanimelist.net",
        "sakugabooru.com",
    } <= allowlist.domains

    exceptions = load_source_exceptions(
        config.config_dir / "source-exceptions.yaml",
        config.registry,
        policy,
    )
    assert "anime-pictures.net" in exceptions.allow_for("hagezi_nsfw")
    assert "sakugabooru.com" in exceptions.allow_for("hagezi_nsfw")
    assert "e926.net" in exceptions.allow_for("hagezi_nsfw")
    assert "e926.net" in exceptions.allow_for("steven_black_porn")
    assert "anime1.me" in exceptions.allow_for("hagezi_nsfw")


def test_ultimate_and_security_only_use_universal_formats() -> None:
    config = load_config(ROOT)
    compiler = Compiler(config, BuildOptions(profiles=("ultimate", "security")))
    specs = {spec.id: spec for spec in compiler.select_outputs()}
    assert specs["ultimate"].formats == ("adguard", "domains")
    assert specs["security"].formats == ("adguard", "domains")


def test_all_profiles_are_built_with_declared_formats() -> None:
    config = load_config(ROOT)
    compiler = Compiler(config, BuildOptions(all_outputs=True))
    specs = {spec.id: spec for spec in compiler.select_outputs()}
    assert set(specs) >= {"lite", "balanced", "pro", "family", "ultimate", "security", "everything"}
    assert specs["lite"].formats == (
        "adguard",
        "domains",
        "hosts",
        "pihole",
        "dnsmasq",
        "rpz",
    )
    assert specs["family"].formats == (
        "adguard",
        "domains",
        "hosts",
        "pihole",
        "dnsmasq",
        "rpz",
    )
    specialized = [spec for spec in specs.values() if spec.kind == "specialized"]
    regional = [spec for spec in specs.values() if spec.kind == "regional"]
    assert specialized
    assert regional
    assert all(set(spec.formats) <= {"adguard", "domains"} for spec in specialized)
    assert all(set(spec.formats) <= {"adguard", "domains"} for spec in regional)


def test_requested_unsupported_format_is_rejected() -> None:
    config = load_config(ROOT)
    compiler = Compiler(config, BuildOptions(profiles=("ultimate",), formats=("hosts",)))
    with pytest.raises(ConfigError):
        compiler.select_outputs()


def test_unknown_profile_is_rejected() -> None:
    config = load_config(ROOT)
    compiler = Compiler(config, BuildOptions(profiles=("missing",)))
    with pytest.raises(ConfigError):
        compiler.select_outputs()


def test_custom_mode_requires_sources() -> None:
    config = load_config(ROOT)
    compiler = Compiler(config, BuildOptions(mode="custom"))
    with pytest.raises(ConfigError):
        compiler.select_outputs()


def test_custom_mode_creates_safe_id() -> None:
    config = load_config(ROOT)
    compiler = Compiler(
        config,
        BuildOptions(mode="custom", sources=("hagezi_pro",), name="My Custom List!"),
    )
    specs = compiler.select_outputs()
    assert specs[0].id == "custom-my-custom-list"
    assert specs[0].formats == ("adguard", "domains")


def test_project_urls_include_paths() -> None:
    config = load_config(ROOT)
    assert config.project.raw_url("dist/x.txt").endswith("/main/dist/x.txt")
    assert config.project.jsdelivr_url("dist/x.txt").endswith("@main/dist/x.txt")


def test_environment_can_override_repository(monkeypatch, tmp_path: Path) -> None:
    # load_config uses the explicit environ mapping instead of os.environ.
    config = load_config(
        ROOT,
        environ={"DNSBLOCKS_OWNER": "fork", "DNSBLOCKS_REPO": "renamed"},
    )
    assert config.project.slug == "fork/renamed"


def test_github_repository_environment_is_supported() -> None:
    config = load_config(ROOT, environ={"GITHUB_REPOSITORY": "actions/fork"})
    assert config.project.slug == "actions/fork"


def test_source_selection_hash_is_order_independent() -> None:
    assert source_selection_hash(["b", "a"], "profile") == source_selection_hash(["a", "b"], "profile")
    assert source_selection_hash(["a"], "profile") != source_selection_hash(["a"], "custom")


def test_missing_config_is_reported(tmp_path: Path) -> None:
    with pytest.raises(ConfigError):
        load_config(tmp_path)


def test_source_from_mapping_requires_absolute_url() -> None:
    with pytest.raises(ConfigError):
        Source.from_mapping(
            {
                "id": "bad",
                "name": "Bad",
                "url": "relative/path.txt",
                "homepage": "https://example.org",
                "license": "MIT",
                "format": "domains",
            }
        )
