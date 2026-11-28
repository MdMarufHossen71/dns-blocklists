"""Network fetching with last-known-good caching.

A build never overwrites the cache directly.  Fresh downloads are written to
``.cache/incoming`` and only promoted to ``.cache/sources`` after the whole
build (including every safety guard) has succeeded.  A failed build therefore
leaves the previous good data intact for the next run.
"""

from __future__ import annotations

import hashlib
import json
import logging
import os
import shutil
import time
from collections.abc import Iterable
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests

from .config import BuildConfig, Source

LOG = logging.getLogger(__name__)

# ``datetime.UTC`` was added in Python 3.11. The project supports 3.10, so use
# the equivalent timezone object under a stable local name.
UTC = timezone.utc

CHUNK_SIZE = 256 * 1024
MAX_REDIRECTS = 5


@dataclass
class FetchResult:
    source_id: str
    status: str  # fresh | cached | failed
    fetched_at: str = ""
    sha256: str = ""
    size_bytes: int = 0
    path: Path | None = None
    http_status: int | None = None
    content_type: str = ""
    etag: str = ""
    last_modified: str = ""
    final_url: str = ""
    error: str = ""
    cache_path: Path | None = None
    cache_fetched_at: str = ""
    cache_age_seconds: int | None = None
    stale: bool = False
    revalidated: bool = False

    @property
    def ok(self) -> bool:
        return self.status in ("fresh", "cached")

    @property
    def cache_age_days(self) -> float | None:
        if self.cache_age_seconds is None:
            return None
        return self.cache_age_seconds / 86400

    def as_dict(self) -> dict[str, object]:
        return {
            "source_id": self.source_id,
            "status": self.status,
            "fetched_at": self.fetched_at,
            "sha256": self.sha256,
            "size_bytes": self.size_bytes,
            "http_status": self.http_status,
            "content_type": self.content_type,
            "etag": self.etag,
            "last_modified": self.last_modified,
            "final_url": self.final_url,
            "error": self.error,
            "cache_fetched_at": self.cache_fetched_at,
            "cache_age_seconds": self.cache_age_seconds,
            "stale": self.stale,
            "revalidated": self.revalidated,
        }


@dataclass
class FetchBatch:
    results: dict[str, FetchResult] = field(default_factory=dict)
    incoming_dir: Path | None = None
    warnings: list[str] = field(default_factory=list)

    @property
    def fresh(self) -> list[FetchResult]:
        return [item for item in self.results.values() if item.status == "fresh"]

    @property
    def cached(self) -> list[FetchResult]:
        return [item for item in self.results.values() if item.status == "cached"]

    @property
    def failed(self) -> list[FetchResult]:
        return [item for item in self.results.values() if item.status == "failed"]

    def failed_ids(self) -> list[str]:
        return sorted(item.source_id for item in self.failed)


def utc_now_iso() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def _parse_http_date(value: str | None) -> str:
    if not value:
        return ""
    try:
        return datetime.strptime(value, "%a, %d %b %Y %H:%M:%S %Z").replace(tzinfo=UTC).isoformat()
    except ValueError:
        return value


def _safe_filename(value: str) -> str:
    return "".join(char if char.isalnum() or char in "-_." else "_" for char in value)


class Fetcher:
    def __init__(self, build: BuildConfig, root: Path):
        self.build = build
        self.root = root
        self.cache_dir = root / build.cache_dir
        self.sources_dir = self.cache_dir / "sources"
        self.incoming_dir = self.cache_dir / "incoming"
        self.session = requests.Session()
        self.session.headers.update(
            {
                "User-Agent": "dns-blocklists/1.0 (blocklist aggregation; +https://github.com/MdMarufHossen71/dns-blocklists)",
                "Accept": "text/plain, */*;q=0.5",
            }
        )

    # -- local --------------------------------------------------------------
    def cache_path(self, source_id: str) -> Path:
        return self.sources_dir / f"{_safe_filename(source_id)}.txt"

    def meta_path(self, source_id: str) -> Path:
        return self.sources_dir / f"{_safe_filename(source_id)}.json"

    def incoming_path(self, source_id: str) -> Path:
        return self.incoming_dir / f"{_safe_filename(source_id)}.txt"

    def _read_meta(self, source_id: str) -> dict[str, object]:
        path = self.meta_path(source_id)
        if not path.is_file():
            return {}
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return {}
        return data if isinstance(data, dict) else {}

    def _cached_result(self, source: Source, error: str) -> FetchResult:
        path = self.cache_path(source.id)
        meta = self._read_meta(source.id)
        if not path.is_file() or path.stat().st_size == 0:
            return FetchResult(
                source_id=source.id,
                status="failed",
                error=error,
                cache_path=path if path.exists() else None,
            )
        fetched_at = str(meta.get("fetched_at") or "")
        age_seconds: int | None = None
        if not fetched_at:
            try:
                fetched_at = (
                    datetime.fromtimestamp(path.stat().st_mtime, UTC).replace(microsecond=0).isoformat()
                )
            except OSError:
                fetched_at = ""
        if fetched_at:
            try:
                cached = datetime.fromisoformat(fetched_at)
                if cached.tzinfo is None:
                    cached = cached.replace(tzinfo=UTC)
                age_seconds = max(0, int((datetime.now(UTC) - cached).total_seconds()))
            except ValueError:
                fetched_at = ""
                age_seconds = None
        sha = str(meta.get("sha256") or "")
        if not sha:
            sha = _sha256_file(path)
        # A cached copy older than the per-source or build-wide staleness limit is
        # flagged so callers (compiler, reports) can react instead of silently using
        # stale data.
        limit_days = source.max_staleness_days or self.build.default_max_staleness_days
        stale = age_seconds is not None and (age_seconds / 86400) > limit_days
        return FetchResult(
            source_id=source.id,
            status="cached",
            fetched_at=fetched_at,
            sha256=sha,
            size_bytes=path.stat().st_size,
            path=path,
            cache_path=path,
            cache_fetched_at=fetched_at,
            cache_age_seconds=age_seconds,
            stale=stale,
            error=error,
            http_status=int(meta["http_status"]) if str(meta.get("http_status", "")).isdigit() else None,
            content_type=str(meta.get("content_type") or ""),
            etag=str(meta.get("etag") or ""),
            last_modified=str(meta.get("last_modified") or ""),
            final_url=str(meta.get("final_url") or source.url),
        )

    # -- network ------------------------------------------------------------
    def _download(self, source: Source) -> FetchResult:
        target = self.incoming_path(source.id)
        target.parent.mkdir(parents=True, exist_ok=True)
        max_bytes = self.build.max_download_mb * 1024 * 1024
        attempts = self.build.retries + 1
        last_error = ""
        for attempt in range(1, attempts + 1):
            last_error = ""
            try:
                with self.session.get(
                    source.url,
                    stream=True,
                    timeout=(self.build.connect_timeout_seconds, self.build.read_timeout_seconds),
                    allow_redirects=True,
                ) as response:
                    status = response.status_code
                    if status in (301, 302, 303, 307, 308):
                        last_error = f"too many redirects (HTTP {status})"
                        if attempt < attempts:
                            time.sleep(self.build.retry_backoff_seconds * attempt)
                            continue
                        break
                    if status == 304:
                        return self._cached_result(source, "HTTP 304 without a conditional request")
                    if status == 429 or status >= 500:
                        last_error = f"HTTP {status}"
                        if attempt < attempts:
                            sleep_for = self.build.retry_backoff_seconds * (2 ** (attempt - 1))
                            LOG.warning(
                                "Source %s returned HTTP %s; retrying in %.1fs", source.id, status, sleep_for
                            )
                            time.sleep(sleep_for)
                            continue
                        break
                    if status >= 400:
                        last_error = f"HTTP {status}"
                        break
                    declared = response.headers.get("Content-Length")
                    if declared and declared.isdigit() and int(declared) > max_bytes:
                        last_error = f"download exceeds {self.build.max_download_mb} MiB limit"
                        break
                    digest = hashlib.sha256()
                    size = 0
                    head = b""
                    with target.open("wb") as handle:
                        for chunk in response.iter_content(chunk_size=CHUNK_SIZE):
                            if not chunk:
                                continue
                            head += chunk[:1024]
                            head = head[:1024]
                            size += len(chunk)
                            if size > max_bytes:
                                last_error = f"download exceeds {self.build.max_download_mb} MiB limit"
                                break
                            digest.update(chunk)
                            handle.write(chunk)
                    if last_error:
                        break
                    if size == 0:
                        last_error = "empty response body"
                        break
                    sniff = head.lstrip(b"\xef\xbb\xbf").lstrip().lower()
                    if (
                        sniff.startswith(b"<!doctype html")
                        or sniff.startswith(b"<html")
                        or b"<html" in sniff[:512]
                    ):
                        last_error = "received an HTML page instead of a list"
                        break
                    if b"<title>404" in sniff or b"not found</title>" in sniff:
                        last_error = "received an error page instead of a list"
                        break
                    return FetchResult(
                        source_id=source.id,
                        status="fresh",
                        fetched_at=utc_now_iso(),
                        sha256=digest.hexdigest(),
                        size_bytes=size,
                        path=target,
                        http_status=status,
                        content_type=str(response.headers.get("Content-Type") or ""),
                        etag=str(response.headers.get("ETag") or ""),
                        last_modified=_parse_http_date(response.headers.get("Last-Modified")),
                        final_url=str(response.url or source.url),
                    )
            except requests.exceptions.RequestException as exc:
                last_error = f"{type(exc).__name__}: {exc}"
                if attempt < attempts:
                    sleep_for = self.build.retry_backoff_seconds * (2 ** (attempt - 1))
                    LOG.warning("Source %s fetch failed (%s); retrying in %.1fs", source.id, exc, sleep_for)
                    time.sleep(sleep_for)
                    continue
            except OSError as exc:
                last_error = f"{type(exc).__name__}: {exc}"
                break
        try:
            if target.exists():
                target.unlink()
        except OSError:
            pass
        return self._cached_result(source, last_error or "download failed")

    def fetch(self, source: Source, offline: bool = False) -> FetchResult:
        if offline:
            return self._cached_result(source, "offline mode")
        result = self._download(source)
        if result.status == "failed":
            LOG.warning("Source %s unavailable: %s", source.id, result.error)
        elif result.status == "cached":
            LOG.warning(
                "Source %s using cached copy (%s old): %s",
                source.id,
                f"{result.cache_age_days:.1f}d" if result.cache_age_days is not None else "unknown",
                result.error,
            )
            if result.stale:
                LOG.warning(
                    "Source %s cached copy is stale (age %s days, limit %s days)",
                    source.id,
                    f"{result.cache_age_days:.1f}" if result.cache_age_days is not None else "unknown",
                    self.build.default_max_staleness_days,
                )
        if result.status == "fresh" and self.build.request_delay_seconds > 0:
            time.sleep(self.build.request_delay_seconds)
        return result

    def fetch_many(self, sources: Iterable[Source], offline: bool = False) -> FetchBatch:
        from concurrent.futures import ThreadPoolExecutor, as_completed

        shutil.rmtree(self.incoming_dir, ignore_errors=True)
        self.incoming_dir.mkdir(parents=True, exist_ok=True)
        source_list = list(sources)
        batch = FetchBatch(incoming_dir=self.incoming_dir)
        if not source_list:
            return batch
        workers = max(1, min(self.build.max_workers, len(source_list)))
        with ThreadPoolExecutor(max_workers=workers, thread_name_prefix="fetch") as pool:
            futures = {pool.submit(self.fetch, source, offline): source for source in source_list}
            for future in as_completed(futures):
                source = futures[future]
                try:
                    result = future.result()
                except Exception as exc:  # defensive: one source must not kill the batch
                    LOG.exception("Unexpected error fetching %s", source.id)
                    result = self._cached_result(source, f"unexpected error: {type(exc).__name__}: {exc}")
                batch.results[source.id] = result
                if not result.ok:
                    batch.warnings.append(f"{source.id}: {result.error}")
        return batch

    # -- cache promotion ----------------------------------------------------
    def promote(self, batch: FetchBatch, sources: dict[str, Source]) -> None:
        """Promote fresh downloads to last-known-good cache atomically."""
        self.sources_dir.mkdir(parents=True, exist_ok=True)
        for source_id, result in batch.results.items():
            if result.status != "fresh" or result.path is None:
                continue
            if not result.path.is_file():
                LOG.warning("Incoming file for %s disappeared before cache promotion", source_id)
                continue
            destination = self.cache_path(source_id)
            temporary = destination.with_suffix(".txt.tmp")
            try:
                shutil.copyfile(result.path, temporary)
                os.replace(temporary, destination)
                meta = {
                    "source_id": source_id,
                    "url": sources[source_id].url,
                    "fetched_at": result.fetched_at,
                    "sha256": result.sha256,
                    "size_bytes": destination.stat().st_size,
                    "http_status": result.http_status,
                    "content_type": result.content_type,
                    "etag": result.etag,
                    "last_modified": result.last_modified,
                    "final_url": result.final_url,
                }
                meta_tmp = self.meta_path(source_id).with_suffix(".json.tmp")
                meta_tmp.write_text(
                    json.dumps(meta, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n"
                )
                os.replace(meta_tmp, self.meta_path(source_id))
            except OSError as exc:
                LOG.error("Could not promote cache for %s: %s", source_id, exc)
        shutil.rmtree(self.incoming_dir, ignore_errors=True)


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(CHUNK_SIZE), b""):
            digest.update(chunk)
    return digest.hexdigest()


@dataclass
class HealthResult:
    source_id: str
    url: str
    ok: bool
    status_code: int | None = None
    elapsed_ms: int | None = None
    content_type: str = ""
    last_modified: str = ""
    final_url: str = ""
    error: str = ""
    checked_at: str = ""


def check_source_health(
    source: Source,
    *,
    timeout: float = 20.0,
    user_agent: str = "dns-blocklists/1.0",
) -> HealthResult:
    """Cheap URL check: HEAD, then a one-byte range GET when HEAD is refused."""
    checked_at = utc_now_iso()
    headers = {"User-Agent": user_agent, "Accept": "text/plain, */*;q=0.5"}
    started = time.monotonic()
    try:
        response = requests.head(
            source.url,
            timeout=timeout,
            allow_redirects=True,
            headers=headers,
        )
        if response.status_code in (403, 405, 501) or response.status_code >= 400:
            response.close()
            response = requests.get(
                source.url,
                timeout=timeout,
                allow_redirects=True,
                headers={**headers, "Range": "bytes=0-1023"},
                stream=True,
            )
            response.close()
        elapsed_ms = int((time.monotonic() - started) * 1000)
        ok = 200 <= response.status_code < 400
        return HealthResult(
            source_id=source.id,
            url=source.url,
            ok=ok,
            status_code=response.status_code,
            elapsed_ms=elapsed_ms,
            content_type=str(response.headers.get("Content-Type") or ""),
            last_modified=_parse_http_date(response.headers.get("Last-Modified")),
            final_url=str(response.url or source.url),
            error="" if ok else f"HTTP {response.status_code}",
            checked_at=checked_at,
        )
    except requests.exceptions.RequestException as exc:
        return HealthResult(
            source_id=source.id,
            url=source.url,
            ok=False,
            elapsed_ms=int((time.monotonic() - started) * 1000),
            error=f"{type(exc).__name__}: {exc}",
            checked_at=checked_at,
        )


def validate_url_shape(url: str) -> str:
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https"):
        return "URL scheme must be http(s)"
    if not parsed.netloc:
        return "URL has no host"
    if parsed.username or parsed.password:
        return "URL must not contain credentials"
    return ""
