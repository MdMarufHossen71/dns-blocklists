"""Configuration loading and validation.

The registry and profile files are the source of truth.  This module is
deliberately strict: a typo in a source ID or a profile that selects two
alternative tiers must fail before any network request is made.
"""

from __future__ import annotations

import hashlib
import os
import re
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import yaml

SUPPORTED_FORMATS = ("adblock", "hosts", "domains", "rpz", "dnsmasq", "auto")
OUTPUT_FORMATS = ("adguard", "domains", "hosts", "pihole", "dnsmasq", "rpz")
CATEGORIES = ("general", "regional", "security", "specialized")
ROLES = ("blocklist", "allowlist")
REDISTRIBUTION = ("allowed", "restricted-noncommercial", "unknown", "unverified")
RISKS = ("low", "medium", "high")
SOURCE_ID_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{1,63}$")


class ConfigError(ValueError):
    """Raised when a configuration file is invalid."""


@dataclass(frozen=True)
class BuildConfig:
    max_workers: int = 6
    connect_timeout_seconds: int = 15
    read_timeout_seconds: int = 120
    retries: int = 3
    retry_backoff_seconds: float = 3.0
    request_delay_seconds: float = 0.35
    max_download_mb: int = 200
    default_max_staleness_days: int = 14
    suspicious_shrink_ratio: float = 0.5
    min_profile_entries: int = 1000
    max_profile_drop_percent: float = 40.0
    cache_dir: str = ".cache"
    output_dir: str = "dist"
    reports_dir: str = "reports"
    preserve_wildcard_rules: bool = True
    check_licenses: bool = True


@dataclass(frozen=True)
class ProjectConfig:
    root: Path
    name: str
    title: str
    owner: str
    repo: str
    branch: str
    description: str
    license: str
    license_url: str
    contact_url: str
    user_agent: str
    build: BuildConfig
    url_templates: dict[str, str] = field(default_factory=dict)

    @property
    def slug(self) -> str:
        if self.owner and self.repo:
            return f"{self.owner}/{self.repo}"
        return self.repo or self.name

    @property
    def is_public_url_configured(self) -> bool:
        return bool(self.owner and self.repo)

    def url(self, kind: str, **values: Any) -> str:
        template = self.url_templates.get(kind)
        if not template:
            raise ConfigError(f"Unknown URL template: {kind}")
        params = {
            "owner": self.owner,
            "repo": self.repo,
            "branch": self.branch,
            **values,
        }
        try:
            return template.format(**params)
        except KeyError as exc:
            raise ConfigError(f"URL template {kind!r} needs {exc}") from exc

    def raw_url(self, path: str) -> str:
        if not self.is_public_url_configured:
            return path
        return self.url("raw", path=path)

    def github_url(self) -> str:
        if not self.is_public_url_configured:
            return ""
        return self.url("github")

    def jsdelivr_url(self, path: str) -> str:
        if not self.is_public_url_configured:
            return path
        return self.url("jsdelivr", path=path)


@dataclass(frozen=True)
class Source:
    id: str
    name: str
    url: str
    homepage: str
    license: str
    license_url: str
    copyright: str
    attribution: str
    format: str
    category: str
    region: str
    risk: str
    enabled: bool
    role: str
    redistribution: str
    update_frequency: str
    specialized: tuple[str, ...] = ()
    exclusive_group: str | None = None
    group_rank: int | None = None
    critical: bool = False
    min_entries: int = 1
    max_staleness_days: int | None = None
    shrink_ratio: float | None = None
    allow_tld_suffix: bool = False
    notes: str = ""

    @classmethod
    def from_mapping(cls, raw: dict[str, Any]) -> Source:
        missing = [key for key in ("id", "name", "url", "homepage", "license", "format") if not raw.get(key)]
        if missing:
            raise ConfigError(f"Source is missing required fields {missing}: {raw.get('id', '<unknown>')}")

        source_id = str(raw["id"])
        if not SOURCE_ID_RE.match(source_id):
            raise ConfigError(f"Invalid source id {source_id!r}; use lowercase letters, digits, '-' or '_'")

        url = str(raw["url"])
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            raise ConfigError(f"Source {source_id}: URL must be absolute http(s), got {url!r}")

        fmt = str(raw["format"]).lower()
        if fmt not in SUPPORTED_FORMATS:
            raise ConfigError(f"Source {source_id}: unsupported format {fmt!r}")

        category = str(raw.get("category", "general")).lower()
        if category not in CATEGORIES:
            raise ConfigError(f"Source {source_id}: invalid category {category!r}")

        role = str(raw.get("role", "blocklist")).lower()
        if role not in ROLES:
            raise ConfigError(f"Source {source_id}: invalid role {role!r}")

        redistribution = str(raw.get("redistribution", "allowed")).lower()
        if redistribution not in REDISTRIBUTION:
            raise ConfigError(f"Source {source_id}: invalid redistribution value {redistribution!r}")

        risk = str(raw.get("risk", "medium")).lower()
        if risk not in RISKS:
            raise ConfigError(f"Source {source_id}: invalid risk {risk!r}")

        enabled = bool(raw.get("enabled", True))
        license_name = str(raw.get("license", "Unknown"))
        if (
            enabled
            and redistribution == "allowed"
            and license_name.strip().lower() in {"unknown", "unverified", ""}
        ):
            raise ConfigError(
                f"Source {source_id}: enabled/redistributable source has no verified license. "
                "Disable it or mark redistribution as unknown/unverified."
            )

        group = raw.get("exclusive_group")
        rank = raw.get("group_rank")
        if group is not None:
            if not str(group).strip():
                raise ConfigError(f"Source {source_id}: empty exclusive_group")
            if rank is None:
                raise ConfigError(f"Source {source_id}: exclusive_group requires group_rank")
            try:
                rank = int(rank)
            except (TypeError, ValueError) as exc:
                raise ConfigError(f"Source {source_id}: group_rank must be an integer") from exc
        elif rank is not None:
            raise ConfigError(f"Source {source_id}: group_rank without exclusive_group")

        specialized_raw = raw.get("specialized") or []
        if isinstance(specialized_raw, str):
            specialized_raw = [specialized_raw]
        if not isinstance(specialized_raw, list):
            raise ConfigError(f"Source {source_id}: specialized must be a list")

        min_entries = int(raw.get("min_entries", 1))
        if min_entries < 0:
            raise ConfigError(f"Source {source_id}: min_entries cannot be negative")

        max_staleness = raw.get("max_staleness_days")
        if max_staleness is not None:
            max_staleness = int(max_staleness)
            if max_staleness < 0:
                raise ConfigError(f"Source {source_id}: max_staleness_days cannot be negative")

        shrink_ratio = raw.get("shrink_ratio")
        if shrink_ratio is not None:
            shrink_ratio = float(shrink_ratio)
            if not (0 < shrink_ratio <= 1):
                raise ConfigError(f"Source {source_id}: shrink_ratio must be in (0, 1]")

        return cls(
            id=source_id,
            name=str(raw["name"]),
            url=url,
            homepage=str(raw["homepage"]),
            license=license_name,
            license_url=str(raw.get("license_url") or raw["homepage"]),
            copyright=str(raw.get("copyright", "Unknown")),
            attribution=str(raw.get("attribution", raw["name"])),
            format=fmt,
            category=category,
            region=str(raw.get("region", "global")).lower(),
            risk=risk,
            enabled=enabled,
            role=role,
            redistribution=redistribution,
            update_frequency=str(raw.get("update_frequency", "unknown")),
            specialized=tuple(str(item) for item in specialized_raw),
            exclusive_group=str(group) if group is not None else None,
            group_rank=rank,
            critical=bool(raw.get("critical", False)),
            min_entries=min_entries,
            max_staleness_days=max_staleness,
            shrink_ratio=shrink_ratio,
            allow_tld_suffix=bool(raw.get("allow_tld_suffix", False)),
            notes=str(raw.get("notes", "")).strip(),
        )

    @property
    def is_redistributable(self) -> bool:
        return self.redistribution == "allowed"

    @property
    def can_be_selected(self) -> bool:
        return self.enabled and self.is_redistributable


@dataclass(frozen=True)
class Profile:
    id: str
    label: str
    description: str
    warning: str
    risk: str
    recommended: bool
    min_entries: int
    sources: tuple[str, ...]
    mode: str = "curated"
    allow_specialized: bool = False

    @classmethod
    def from_mapping(cls, profile_id: str, raw: dict[str, Any]) -> Profile:
        sources = raw.get("sources") or []
        if not isinstance(sources, list):
            raise ConfigError(f"Profile {profile_id}: sources must be a list")
        risk = str(raw.get("risk", "medium")).lower()
        if risk not in RISKS:
            raise ConfigError(f"Profile {profile_id}: invalid risk {risk!r}")
        allow_specialized = bool(raw.get("allow_specialized", False))
        if allow_specialized:
            if bool(raw.get("recommended", False)):
                raise ConfigError(f"Profile {profile_id}: allow_specialized profiles cannot be recommended")
            if str(raw.get("mode", "curated")) != "curated":
                raise ConfigError(f"Profile {profile_id}: allow_specialized requires mode: curated")
            if risk != "high":
                raise ConfigError(f"Profile {profile_id}: allow_specialized profiles must use risk: high")
        return cls(
            id=profile_id,
            label=str(raw.get("label", profile_id.title())),
            description=str(raw.get("description", "")).strip(),
            warning=str(raw.get("warning", "")).strip(),
            risk=risk,
            recommended=bool(raw.get("recommended", False)),
            min_entries=int(raw.get("min_entries", 0)),
            sources=tuple(str(item) for item in sources),
            mode=str(raw.get("mode", "curated")),
            allow_specialized=allow_specialized,
        )


@dataclass(frozen=True)
class OutputGroup:
    id: str
    label: str
    description: str
    risk: str
    sources: tuple[str, ...]
    enabled: bool = True
    reason: str = ""
    formats: tuple[str, ...] = ()

    @classmethod
    def from_mapping(cls, output_id: str, raw: dict[str, Any]) -> OutputGroup:
        sources = raw.get("sources") or []
        if not isinstance(sources, list):
            raise ConfigError(f"Output {output_id}: sources must be a list")
        formats = raw.get("formats") or []
        if not isinstance(formats, list):
            raise ConfigError(f"Output {output_id}: formats must be a list")
        for fmt in formats:
            if fmt not in OUTPUT_FORMATS:
                raise ConfigError(f"Output {output_id}: unsupported output format {fmt!r}")
        risk = str(raw.get("risk", "medium")).lower()
        if risk not in RISKS:
            raise ConfigError(f"Output {output_id}: invalid risk {risk!r}")
        return cls(
            id=output_id,
            label=str(raw.get("label", output_id)),
            description=str(raw.get("description", "")).strip(),
            risk=risk,
            sources=tuple(str(item) for item in sources),
            enabled=bool(raw.get("enabled", True)),
            reason=str(raw.get("reason", "")).strip(),
            formats=tuple(str(item) for item in formats),
        )


@dataclass(frozen=True)
class ProfilesConfig:
    default_profile: str
    profiles: dict[str, Profile]
    modes: dict[str, str]
    format_support: dict[str, tuple[str, ...]]
    specialized_outputs: dict[str, OutputGroup]
    regional_outputs: dict[str, OutputGroup]
    specialized_formats: tuple[str, ...]
    regional_formats: tuple[str, ...]
    include_wildcards_in_adguard: bool

    @classmethod
    def from_mapping(cls, raw: dict[str, Any]) -> ProfilesConfig:
        profiles_raw = raw.get("profiles") or {}
        if not isinstance(profiles_raw, dict) or not profiles_raw:
            raise ConfigError("profiles.yaml: at least one profile is required")
        profiles = {key: Profile.from_mapping(key, value) for key, value in profiles_raw.items()}

        default = str(raw.get("default_profile", "balanced"))
        if default not in profiles:
            raise ConfigError(f"profiles.yaml: default_profile {default!r} does not exist")

        format_support_raw = raw.get("format_support") or {}
        if not isinstance(format_support_raw, dict):
            raise ConfigError("profiles.yaml: format_support must be a mapping")
        format_support: dict[str, tuple[str, ...]] = {}
        for fmt, names in format_support_raw.items():
            if fmt not in OUTPUT_FORMATS:
                raise ConfigError(f"profiles.yaml: unsupported format in format_support: {fmt!r}")
            if not isinstance(names, list):
                raise ConfigError(f"profiles.yaml: format_support[{fmt}] must be a list")
            unknown = [name for name in names if name not in profiles]
            if unknown:
                raise ConfigError(
                    f"profiles.yaml: format_support[{fmt}] references unknown profiles {unknown}"
                )
            format_support[fmt] = tuple(str(name) for name in names)

        specialized_raw = raw.get("specialized_outputs") or {}
        regional_raw = raw.get("regional_outputs") or {}
        if not isinstance(specialized_raw, dict) or not isinstance(regional_raw, dict):
            raise ConfigError("profiles.yaml: specialized_outputs and regional_outputs must be mappings")

        specialized = {key: OutputGroup.from_mapping(key, value) for key, value in specialized_raw.items()}
        regional = {key: OutputGroup.from_mapping(key, value) for key, value in regional_raw.items()}

        outputs = raw.get("outputs") or {}
        specialized_formats = tuple(outputs.get("specialized_formats") or ("adguard",))
        regional_formats = tuple(outputs.get("regional_formats") or ("adguard",))
        for fmt in (*specialized_formats, *regional_formats):
            if fmt not in OUTPUT_FORMATS:
                raise ConfigError(f"profiles.yaml: unsupported output format {fmt!r}")

        modes = raw.get("modes") or {}
        if not isinstance(modes, dict):
            raise ConfigError("profiles.yaml: modes must be a mapping")

        return cls(
            default_profile=default,
            profiles=profiles,
            modes={str(k): str(v) for k, v in modes.items()},
            format_support=format_support,
            specialized_outputs=specialized,
            regional_outputs=regional,
            specialized_formats=specialized_formats,
            regional_formats=regional_formats,
            include_wildcards_in_adguard=bool(outputs.get("include_wildcards_in_adguard", True)),
        )


class Registry:
    """Validated source registry with tier-group helpers."""

    def __init__(self, sources: Iterable[Source]):
        self._sources: dict[str, Source] = {}
        for source in sources:
            if source.id in self._sources:
                raise ConfigError(f"Duplicate source id: {source.id}")
            self._sources[source.id] = source
        self._groups: dict[str, list[Source]] = {}
        for source in self._sources.values():
            if source.exclusive_group:
                self._groups.setdefault(source.exclusive_group, []).append(source)
        for group, members in self._groups.items():
            if len(members) < 2:
                raise ConfigError(f"Exclusive group {group!r} needs at least two members")
            ranks = [member.group_rank for member in members]
            if len(set(ranks)) != len(ranks):
                raise ConfigError(f"Exclusive group {group!r} has duplicate group_rank values")

    def __iter__(self):
        return iter(self._sources.values())

    def __len__(self) -> int:
        return len(self._sources)

    def __contains__(self, source_id: str) -> bool:
        return source_id in self._sources

    def get(self, source_id: str) -> Source:
        try:
            return self._sources[source_id]
        except KeyError as exc:
            raise ConfigError(f"Unknown source id: {source_id}") from exc

    @property
    def sources(self) -> dict[str, Source]:
        return dict(self._sources)

    @property
    def groups(self) -> dict[str, list[Source]]:
        return {
            key: sorted(value, key=lambda item: item.group_rank or 0) for key, value in self._groups.items()
        }

    def enabled_blocklists(self) -> list[Source]:
        return [source for source in self._sources.values() if source.enabled and source.role == "blocklist"]

    def enabled_allowlists(self) -> list[Source]:
        return [source for source in self._sources.values() if source.enabled and source.role == "allowlist"]

    def validate_selection(self, source_ids: Iterable[str], context: str) -> None:
        ids = list(source_ids)
        unknown = sorted(set(ids) - set(self._sources))
        if unknown:
            raise ConfigError(f"{context}: unknown source ids {unknown}")
        seen_groups: dict[str, Source] = {}
        for source_id in ids:
            source = self._sources[source_id]
            if not source.enabled:
                raise ConfigError(f"{context}: source {source_id!r} is disabled ({source.redistribution})")
            if not source.is_redistributable:
                raise ConfigError(
                    f"{context}: source {source_id!r} cannot be redistributed ({source.redistribution})"
                )
            group = source.exclusive_group
            if group:
                previous = seen_groups.get(group)
                if previous and previous.id != source.id:
                    raise ConfigError(
                        f"{context}: selects two sources from exclusive group {group!r}: "
                        f"{previous.id} and {source.id}. Pick exactly one tier."
                    )
                seen_groups[group] = source


@dataclass(frozen=True)
class Config:
    project: ProjectConfig
    registry: Registry
    profiles: ProfilesConfig
    root: Path

    @property
    def sources_path(self) -> Path:
        return self.root / "config" / "sources.yaml"

    @property
    def profiles_path(self) -> Path:
        return self.root / "config" / "profiles.yaml"

    @property
    def cache_dir(self) -> Path:
        return self.root / self.project.build.cache_dir

    @property
    def output_dir(self) -> Path:
        return self.root / self.project.build.output_dir

    @property
    def reports_dir(self) -> Path:
        return self.root / self.project.build.reports_dir

    @property
    def config_dir(self) -> Path:
        return self.root / "config"

    def config_files(self) -> list[Path]:
        names = [
            "project.yaml",
            "sources.yaml",
            "profiles.yaml",
            "allowlist.txt",
            "denylist.txt",
            "protected-domains.txt",
            "public-suffixes.txt",
            "source-exceptions.yaml",
        ]
        return [self.config_dir / name for name in names if (self.config_dir / name).exists()]

    def config_hash(self) -> str:
        digest = hashlib.sha256()
        for path in self.config_files():
            digest.update(path.name.encode("utf-8"))
            digest.update(b"\0")
            digest.update(path.read_bytes())
            digest.update(b"\0")
        return digest.hexdigest()


def _read_yaml(path: Path) -> dict[str, Any]:
    try:
        with path.open("r", encoding="utf-8") as handle:
            data = yaml.safe_load(handle)
    except FileNotFoundError as exc:
        raise ConfigError(f"Missing configuration file: {path}") from exc
    except yaml.YAMLError as exc:
        raise ConfigError(f"Invalid YAML in {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ConfigError(f"{path} must contain a YAML mapping")
    return data


def find_root(start: Path | None = None) -> Path:
    """Find the project root containing config/project.yaml."""
    current = (start or Path.cwd()).resolve()
    for candidate in [current, *current.parents]:
        if (candidate / "config" / "project.yaml").is_file():
            return candidate
    package_root = Path(__file__).resolve().parent.parent
    if (package_root / "config" / "project.yaml").is_file():
        return package_root
    raise ConfigError("Could not locate config/project.yaml; run from the repository root or pass --root")


def load_config(root: Path | None = None, environ: dict[str, str] | None = None) -> Config:
    root = (root or find_root()).resolve()
    env = dict(os.environ if environ is None else environ)
    project_raw = _read_yaml(root / "config" / "project.yaml")
    project_data = dict(project_raw.get("project") or {})
    build_data = dict(project_raw.get("build") or {})
    url_templates = dict(project_raw.get("urls") or {})

    owner = str(project_data.get("owner", "")).strip()
    repo = str(project_data.get("repo", "")).strip()
    # Environment overrides make forks and renamed repositories work without
    # editing committed configuration.
    if env.get("GITHUB_REPOSITORY") and "/" in env["GITHUB_REPOSITORY"]:
        gh_owner, gh_repo = env["GITHUB_REPOSITORY"].split("/", 1)
        owner = env.get("DNSBLOCKS_OWNER", gh_owner).strip()
        repo = env.get("DNSBLOCKS_REPO", gh_repo).strip()
    owner = env.get("DNSBLOCKS_OWNER", owner).strip()
    repo = env.get("DNSBLOCKS_REPO", repo).strip()

    build = BuildConfig(
        max_workers=int(build_data.get("max_workers", 6)),
        connect_timeout_seconds=int(build_data.get("connect_timeout_seconds", 15)),
        read_timeout_seconds=int(build_data.get("read_timeout_seconds", 120)),
        retries=int(build_data.get("retries", 3)),
        retry_backoff_seconds=float(build_data.get("retry_backoff_seconds", 3)),
        request_delay_seconds=float(build_data.get("request_delay_seconds", 0.35)),
        max_download_mb=int(build_data.get("max_download_mb", 200)),
        default_max_staleness_days=int(build_data.get("default_max_staleness_days", 14)),
        suspicious_shrink_ratio=float(build_data.get("suspicious_shrink_ratio", 0.5)),
        min_profile_entries=int(build_data.get("min_profile_entries", 1000)),
        max_profile_drop_percent=float(build_data.get("max_profile_drop_percent", 40)),
        cache_dir=str(build_data.get("cache_dir", ".cache")),
        output_dir=str(build_data.get("output_dir", "dist")),
        reports_dir=str(build_data.get("reports_dir", "reports")),
        preserve_wildcard_rules=bool(build_data.get("preserve_wildcard_rules", True)),
        check_licenses=bool(build_data.get("check_licenses", True)),
    )
    if build.max_workers < 1 or build.max_workers > 32:
        raise ConfigError("build.max_workers must be between 1 and 32")
    if build.retries < 0 or build.retries > 10:
        raise ConfigError("build.retries must be between 0 and 10")
    if not (0 < build.suspicious_shrink_ratio <= 1):
        raise ConfigError("build.suspicious_shrink_ratio must be in (0, 1]")
    if not (0 <= build.max_profile_drop_percent <= 100):
        raise ConfigError("build.max_profile_drop_percent must be between 0 and 100")

    project = ProjectConfig(
        root=root,
        name=str(project_data.get("name", "dns-blocklists")),
        title=str(project_data.get("title", "dns-blocklists")),
        owner=owner,
        repo=repo,
        branch=str(project_data.get("default_branch", "main")),
        description=str(project_data.get("description", "")).strip(),
        license=str(project_data.get("license", "GPL-3.0-only")),
        license_url=str(project_data.get("license_url", "")),
        contact_url=str(project_data.get("contact_url", "")),
        user_agent=str(project_data.get("user_agent", "dns-blocklists/1.0")),
        build=build,
        url_templates=url_templates,
    )

    sources_raw = _read_yaml(root / "config" / "sources.yaml").get("sources")
    if not isinstance(sources_raw, list) or not sources_raw:
        raise ConfigError("config/sources.yaml must contain a non-empty 'sources' list")
    registry = Registry(Source.from_mapping(item) for item in sources_raw)

    profiles = ProfilesConfig.from_mapping(_read_yaml(root / "config" / "profiles.yaml"))

    # Cross-file validation.
    all_ids = set(registry.sources)
    for profile in profiles.profiles.values():
        registry.validate_selection(profile.sources, f"profile {profile.id}")
        if profile.mode not in ("curated", "security", "everything", "custom"):
            raise ConfigError(f"profile {profile.id}: invalid mode {profile.mode!r}")
        if profile.id != "everything" and not profile.sources:
            raise ConfigError(f"profile {profile.id}: curated profile has no sources")
    for kind, outputs in (
        ("specialized", profiles.specialized_outputs),
        ("regional", profiles.regional_outputs),
    ):
        for output in outputs.values():
            unknown = sorted(set(output.sources) - all_ids)
            if unknown:
                raise ConfigError(f"{kind} output {output.id}: unknown sources {unknown}")
            if output.enabled:
                registry.validate_selection(output.sources, f"{kind} output {output.id}")

    recommended = [profile.id for profile in profiles.profiles.values() if profile.recommended]
    if len(recommended) > 1:
        raise ConfigError(f"profiles.yaml: more than one recommended profile: {recommended}")

    return Config(project=project, registry=registry, profiles=profiles, root=root)


def source_selection_hash(source_ids: Iterable[str], mode: str) -> str:
    payload = mode + "\n" + "\n".join(sorted(source_ids))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
