"""Fetcher reliability tests: retries, timeouts, cache fallback and staleness."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Iterator
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import MagicMock, patch

import requests

from dnsblocks.config import BuildConfig
from dnsblocks.fetcher import (
    FetchBatch,
    Fetcher,
    FetchResult,
    check_source_health,
    validate_url_shape,
)

LIST_URL = "https://example.org/ads.txt"
LIST_BODY = b"||ads.tracker.test^\n||safe.tracker.test^\n"
LIST_SHA256 = hashlib.sha256(LIST_BODY).hexdigest()


@contextmanager
def _ctx(response: MagicMock) -> Iterator[MagicMock]:
    yield response


def _response(
    status: int = 200,
    body: bytes = LIST_BODY,
    headers: dict[str, str] | None = None,
    url: str = LIST_URL,
) -> MagicMock:
    response = MagicMock()
    response.status_code = status
    response.headers = dict(headers or {})
    response.url = url
    response.iter_content.return_value = iter([body])
    return response


def _ok(
    status: int = 200, body: bytes = LIST_BODY, headers: dict[str, str] | None = None, url: str = LIST_URL
):
    return lambda *args, **kwargs: _ctx(_response(status, body, headers, url))


def _fetcher(
    root: Path,
    *,
    retries: int = 2,
    backoff: float = 0.01,
    max_download_mb: int = 200,
    max_staleness_days: int = 14,
) -> Fetcher:
    build = BuildConfig(
        retries=retries,
        retry_backoff_seconds=backoff,
        max_download_mb=max_download_mb,
        max_workers=1,
        request_delay_seconds=0.0,
        default_max_staleness_days=max_staleness_days,
    )
    fetcher = Fetcher(build, root)
    fetcher.session = MagicMock()
    return fetcher


def _iso(days_ago: float = 0.0) -> str:
    moment = datetime.now(timezone.utc) - timedelta(days=days_ago)
    return moment.replace(microsecond=0).isoformat()


def _seed_cache(root: Path, source_id: str, body: bytes, fetched_at: str) -> None:
    directory = root / ".cache" / "sources"
    directory.mkdir(parents=True, exist_ok=True)
    cache_file = directory / f"{source_id}.txt"
    cache_file.write_bytes(body)
    meta = {
        "source_id": source_id,
        "url": LIST_URL,
        "fetched_at": fetched_at,
        "sha256": hashlib.sha256(body).hexdigest(),
        "size_bytes": len(body),
        "http_status": 200,
        "content_type": "text/plain",
        "etag": "",
        "last_modified": "",
        "final_url": LIST_URL,
    }
    cache_file.with_suffix(".json").write_text(json.dumps(meta) + "\n", encoding="utf-8")


def test_download_success_returns_fresh(tmp_path: Path, source_factory) -> None:
    fetcher = _fetcher(tmp_path)
    source = source_factory()
    fetcher.session.get.side_effect = _ok(200)

    result = fetcher.fetch(source)

    assert result.status == "fresh"
    assert result.ok
    assert result.source_id == source.id
    assert result.http_status == 200
    assert result.sha256 == LIST_SHA256
    assert result.size_bytes == len(LIST_BODY)
    assert result.path is not None
    assert result.path.read_bytes() == LIST_BODY
    assert result.final_url == LIST_URL
    assert result.error == ""


def test_fetch_failure_on_client_error_does_not_retry(tmp_path: Path, source_factory) -> None:
    fetcher = _fetcher(tmp_path)
    source = source_factory()
    fetcher.session.get.side_effect = _ok(404)

    result = fetcher.fetch(source)

    assert result.status == "failed"
    assert result.error == "HTTP 404"
    assert not result.ok
    assert fetcher.session.get.call_count == 1


def test_fetch_retries_on_server_error_then_succeeds(tmp_path: Path, source_factory) -> None:
    fetcher = _fetcher(tmp_path)
    source = source_factory()
    responses: list = [_ctx(_response(503)), _ctx(_response(200))]
    fetcher.session.get.side_effect = lambda *args, **kwargs: responses.pop(0)

    with patch("dnsblocks.fetcher.time.sleep") as sleep:
        result = fetcher.fetch(source)

    assert result.status == "fresh"
    assert fetcher.session.get.call_count == 2
    sleep.assert_called_once()


def test_fetch_gives_up_after_retry_exhaustion(tmp_path: Path, source_factory) -> None:
    fetcher = _fetcher(tmp_path)
    source = source_factory()
    fetcher.session.get.side_effect = lambda *args, **kwargs: _ctx(_response(500))

    result = fetcher.fetch(source)

    assert result.status == "failed"
    assert result.error == "HTTP 500"
    assert fetcher.session.get.call_count == 3


def test_fetch_retries_on_timeout_then_succeeds(tmp_path: Path, source_factory) -> None:
    fetcher = _fetcher(tmp_path)
    source = source_factory()
    calls = {"count": 0}

    def _sequence(*args, **kwargs):
        calls["count"] += 1
        if calls["count"] <= 2:
            raise requests.exceptions.Timeout("timed out")
        return _ctx(_response(200))

    fetcher.session.get.side_effect = _sequence

    with patch("dnsblocks.fetcher.time.sleep") as sleep:
        result = fetcher.fetch(source)

    assert result.status == "fresh"
    assert fetcher.session.get.call_count == 3
    assert sleep.call_count == 2


def test_fetch_connection_error_falls_back_to_cached_copy(tmp_path: Path, source_factory) -> None:
    fetcher = _fetcher(tmp_path)
    source = source_factory()
    _seed_cache(tmp_path, source.id, LIST_BODY, _iso())
    fetcher.session.get.side_effect = requests.exceptions.ConnectionError("connection reset")

    with patch("dnsblocks.fetcher.time.sleep") as sleep:
        result = fetcher.fetch(source)

    assert result.status == "cached"
    assert result.ok
    assert result.sha256 == LIST_SHA256
    assert result.cache_age_seconds is not None
    assert fetcher.session.get.call_count == 3
    sleep.assert_called()
    assert result.stale is False


def test_fetch_os_error_breaks_without_retry(tmp_path: Path, source_factory) -> None:
    fetcher = _fetcher(tmp_path)
    source = source_factory()
    fetcher.session.get.side_effect = OSError("no route to host")

    result = fetcher.fetch(source)

    assert result.status == "failed"
    assert result.error == "OSError: no route to host"
    assert fetcher.session.get.call_count == 1


def test_fetch_rejects_html_response(tmp_path: Path, source_factory) -> None:
    fetcher = _fetcher(tmp_path)
    source = source_factory()
    fetcher.session.get.side_effect = _ok(200, body=b"<!doctype html><html><body>hi</body></html>")

    result = fetcher.fetch(source)

    assert result.status == "failed"
    assert "HTML" in result.error


def test_fetch_rejects_empty_body(tmp_path: Path, source_factory) -> None:
    fetcher = _fetcher(tmp_path)
    source = source_factory()
    fetcher.session.get.side_effect = _ok(200, body=b"")

    result = fetcher.fetch(source)

    assert result.status == "failed"
    assert result.error == "empty response body"


def test_fetch_rejects_oversized_download(tmp_path: Path, source_factory) -> None:
    fetcher = _fetcher(tmp_path, max_download_mb=1)
    source = source_factory()
    fetcher.session.get.side_effect = _ok(200, headers={"Content-Length": str(2 * 1024 * 1024)})

    result = fetcher.fetch(source)

    assert result.status == "failed"
    assert "exceeds" in result.error
    assert fetcher.session.get.call_count == 1


def test_fetch_detects_redirect_loop(tmp_path: Path, source_factory) -> None:
    fetcher = _fetcher(tmp_path)
    source = source_factory()
    fetcher.session.get.side_effect = _ok(302, body=b"")

    result = fetcher.fetch(source)

    assert result.status == "failed"
    assert result.error == "too many redirects (HTTP 302)"


def test_fetch_offline_mode_uses_cached_copy(tmp_path: Path, source_factory) -> None:
    fetcher = _fetcher(tmp_path)
    source = source_factory()
    _seed_cache(tmp_path, source.id, LIST_BODY, _iso())

    result = fetcher.fetch(source, offline=True)

    assert result.status == "cached"
    assert result.ok
    assert result.path is not None
    assert result.path.read_bytes() == LIST_BODY


def test_promote_copies_fresh_fetch_to_cache(tmp_path: Path, source_factory) -> None:
    fetcher = _fetcher(tmp_path)
    source = source_factory()
    fetcher.session.get.side_effect = _ok(200)
    batch = FetchBatch(incoming_dir=fetcher.incoming_dir)
    batch.results[source.id] = fetcher.fetch(source)

    fetcher.promote(batch, {source.id: source})

    cached = fetcher.fetch(source, offline=True)
    assert cached.status == "cached"
    assert cached.ok
    assert cached.sha256 == LIST_SHA256


def test_cached_copy_marked_stale_when_over_limit(tmp_path: Path, source_factory) -> None:
    fetcher = _fetcher(tmp_path, max_staleness_days=0)
    source = source_factory()
    _seed_cache(tmp_path, source.id, LIST_BODY, _iso(days_ago=2.0))

    result = fetcher.fetch(source, offline=True)

    assert result.status == "cached"
    assert result.cache_age_days is not None
    assert result.cache_age_days > 0
    assert result.stale is True


def test_cached_copy_not_stale_within_limit(tmp_path: Path, source_factory) -> None:
    fetcher = _fetcher(tmp_path, max_staleness_days=14)
    source = source_factory()
    _seed_cache(tmp_path, source.id, LIST_BODY, _iso())

    result = fetcher.fetch(source, offline=True)

    assert result.status == "cached"
    assert result.stale is False


def test_fetch_result_as_dict_includes_stale() -> None:
    result = FetchResult(source_id="test_source", status="cached", stale=True)
    assert result.as_dict()["stale"] is True


def test_health_check_ok(source_factory) -> None:
    source = source_factory()
    with patch("dnsblocks.fetcher.requests.head") as head:
        head.return_value = _response(200, headers={"Content-Type": "text/plain"})
        result = check_source_health(source, timeout=5.0, user_agent="test-agent")

    assert result.ok
    assert result.status_code == 200
    assert result.content_type == "text/plain"
    assert result.checked_at


def test_health_check_falls_back_to_get_on_head_failure(source_factory) -> None:
    source = source_factory()
    with (
        patch("dnsblocks.fetcher.requests.head") as head,
        patch("dnsblocks.fetcher.requests.get") as get,
    ):
        head.return_value = _response(405)
        get.return_value = _response(200)
        result = check_source_health(source, timeout=5.0, user_agent="test-agent")

    assert result.ok
    get.assert_called_once()


def test_health_check_reports_timeout(source_factory) -> None:
    source = source_factory()
    with patch("dnsblocks.fetcher.requests.head") as head:
        head.side_effect = requests.exceptions.ConnectTimeout("boom")
        result = check_source_health(source, timeout=5.0, user_agent="test-agent")

    assert result.ok is False
    assert "ConnectTimeout" in result.error


def test_health_check_reports_http_error(source_factory) -> None:
    source = source_factory()
    with (
        patch("dnsblocks.fetcher.requests.head") as head,
        patch("dnsblocks.fetcher.requests.get") as get,
    ):
        head.return_value = _response(404)
        get.return_value = _response(404)
        result = check_source_health(source, timeout=5.0, user_agent="test-agent")

    assert result.ok is False
    assert result.error == "HTTP 404"


def test_validate_url_shape_rejects_bad_scheme() -> None:
    assert validate_url_shape("ftp://example.org/list.txt") == "URL scheme must be http(s)"


def test_validate_url_shape_rejects_credentials() -> None:
    assert validate_url_shape("https://user:pass@example.org/list.txt") == "URL must not contain credentials"
