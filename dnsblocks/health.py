"""Source URL health checks."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path

import requests

from .config import Config, Source
from .fetcher import HealthResult, _sha256_file, check_source_health
from .statistics import iso, utc_now, write_json


def run_health_checks(
    config: Config,
    *,
    sources: list[Source] | None = None,
    timeout: float = 20.0,
    max_workers: int = 6,
) -> list[HealthResult]:
    from concurrent.futures import ThreadPoolExecutor, as_completed

    selected = sources or [source for source in config.registry if source.enabled]
    if not selected:
        return []
    results: list[HealthResult] = []
    with ThreadPoolExecutor(max_workers=max(1, min(max_workers, len(selected)))) as pool:
        futures = {
            pool.submit(
                check_source_health,
                source,
                timeout=timeout,
                user_agent=config.project.user_agent,
            ): source
            for source in selected
        }
        for future in as_completed(futures):
            source = futures[future]
            try:
                results.append(future.result())
            except Exception as exc:
                results.append(
                    HealthResult(
                        source_id=source.id,
                        url=source.url,
                        ok=False,
                        error=f"{type(exc).__name__}: {exc}",
                        checked_at=iso(utc_now()),
                    )
                )
    order = {source.id: index for index, source in enumerate(config.registry)}
    results.sort(key=lambda item: order.get(item.source_id, 9999))
    return results


def health_report(
    config: Config,
    results: list[HealthResult],
    *,
    include_disabled: bool = False,
) -> dict[str, object]:
    result_by_id = {item.source_id: item for item in results}
    rows: list[dict[str, object]] = []
    summary = {"ok": 0, "failed": 0, "disabled": 0, "skipped": 0}
    for source in config.registry:
        result = result_by_id.get(source.id)
        if result is None:
            status = "skipped" if source.enabled else "disabled"
        else:
            status = "ok" if result.ok else "failed"
        if status not in summary:
            summary[status] = 0
        summary[status] += 1
        if not source.enabled and not include_disabled and result is None:
            continue
        rows.append(
            {
                "id": source.id,
                "name": source.name,
                "url": source.url,
                "enabled": source.enabled,
                "critical": source.critical,
                "license": source.license,
                "category": source.category,
                "region": source.region,
                "status": status,
                "http_status": result.status_code if result else None,
                "elapsed_ms": result.elapsed_ms if result else None,
                "content_type": result.content_type if result else "",
                "last_modified": result.last_modified if result else "",
                "final_url": result.final_url if result else "",
                "error": result.error if result else "",
                "checked_at": result.checked_at if result else "",
            }
        )
    return {
        "schema_version": 1,
        "generated_at": iso(utc_now()),
        "check_type": "http",
        "summary": summary,
        "sources": rows,
    }


def write_health_report(config: Config, report: dict[str, object]) -> Path:
    path = config.reports_dir / "source-health.json"
    write_json(path, report)
    return path


def load_existing_health(config: Config) -> dict[str, object] | None:
    path = config.reports_dir / "source-health.json"
    if not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


@dataclass
class PublishedCheckResult:
    """Result of checking one published blocklist URL against its local file."""

    path: str
    url: str
    ok: bool = False
    status_code: int | None = None
    local_sha256: str = ""
    remote_sha256: str | None = None
    content_type: str = ""
    error: str = ""
    checked_at: str = ""


def iter_published_files(root: Path, output_dir: str) -> list[Path]:
    """Return the generated blocklist files under ``output_dir`` (excluding metadata)."""
    directory = root / output_dir
    found: list[Path] = []
    if not directory.is_dir():
        return found
    for path in sorted(directory.rglob("*")):
        if not path.is_file():
            continue
        if path.name in {"README.md", "SHA256SUMS"}:
            continue
        found.append(path)
    return found


def _check_published_file(config: Config, path: Path, timeout: float) -> PublishedCheckResult:
    relative = path.relative_to(config.root).as_posix()
    url = config.project.raw_url(relative)
    local_sha = _sha256_file(path)
    result = PublishedCheckResult(path=relative, url=url, local_sha256=local_sha, checked_at=iso(utc_now()))
    try:
        digest = hashlib.sha256()
        size = 0
        with requests.get(url, timeout=timeout, allow_redirects=True, stream=True) as response:
            result.status_code = response.status_code
            result.content_type = str(response.headers.get("Content-Type") or "")
            if response.status_code != 200:
                result.error = f"HTTP {response.status_code}"
                return result
            for chunk in response.iter_content(chunk_size=256 * 1024):
                if not chunk:
                    continue
                digest.update(chunk)
                size += len(chunk)
        result.remote_sha256 = digest.hexdigest()
    except requests.exceptions.RequestException as exc:
        result.error = f"{type(exc).__name__}: {exc}"
        return result
    except OSError as exc:
        result.error = f"{type(exc).__name__}: {exc}"
        return result
    if result.remote_sha256 != local_sha:
        result.error = "content hash mismatch"
        return result
    result.ok = True
    return result


def run_published_checks(
    config: Config,
    *,
    timeout: float = 20.0,
    max_workers: int = 6,
) -> list[PublishedCheckResult]:
    """Check every published blocklist URL for reachability and content hash."""
    from concurrent.futures import ThreadPoolExecutor, as_completed

    files = iter_published_files(config.root, config.output_dir)
    if not files:
        return []
    results: list[PublishedCheckResult] = []
    with ThreadPoolExecutor(max_workers=max(1, min(max_workers, len(files)))) as pool:
        futures = {pool.submit(_check_published_file, config, path, timeout): path for path in files}
        for future in as_completed(futures):
            try:
                results.append(future.result())
            except Exception as exc:  # defensive: one file must not kill the run
                path = futures[future]
                results.append(
                    PublishedCheckResult(
                        path=path.relative_to(config.root).as_posix(),
                        url=config.project.raw_url(path.relative_to(config.root).as_posix()),
                        local_sha256=_sha256_file(path),
                        error=f"{type(exc).__name__}: {exc}",
                        checked_at=iso(utc_now()),
                    )
                )
    order = {path.relative_to(config.root).as_posix(): index for index, path in enumerate(files)}
    results.sort(key=lambda item: order.get(item.path, 9999))
    return results
