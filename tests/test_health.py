"""Tests for published (CDN) blocklist URL checks."""

from __future__ import annotations

import hashlib
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import MagicMock, patch

from dnsblocks.health import iter_published_files, run_published_checks


@contextmanager
def _ctx(response: MagicMock) -> Iterator[MagicMock]:
    yield response


def _response(status: int = 200, body: bytes = b"||ads.tracker.test^\n") -> MagicMock:
    response = MagicMock()
    response.status_code = status
    response.headers = {"Content-Type": "text/plain"}
    response.iter_content.return_value = iter([body])
    return response


def test_iter_published_files_excludes_metadata(tmp_path: Path, mini_project) -> None:
    root = mini_project.root
    output_dir = root / mini_project.project.build.output_dir
    (output_dir / "adguard").mkdir(parents=True, exist_ok=True)
    (output_dir / "adguard" / "balanced.txt").write_bytes(b"||ads.tracker.test^\n")
    (output_dir / "README.md").write_text("readme", encoding="utf-8")
    (output_dir / "SHA256SUMS").write_text("sums", encoding="utf-8")

    files = iter_published_files(root, mini_project.project.build.output_dir)

    paths = [path.name for path in files]
    assert "balanced.txt" in paths
    assert "README.md" not in paths
    assert "SHA256SUMS" not in paths


def test_run_published_checks_ok(tmp_path: Path, mini_project) -> None:
    root = mini_project.root
    output_dir = root / mini_project.project.build.output_dir
    (output_dir / "adguard").mkdir(parents=True, exist_ok=True)
    body = b"||ads.tracker.test^\n"
    target = output_dir / "adguard" / "balanced.txt"
    target.write_bytes(body)

    with patch("dnsblocks.health.requests.get") as get:
        get.return_value = _ctx(_response(200, body=body))
        results = run_published_checks(mini_project, timeout=5.0)

    assert results
    item = next(item for item in results if item.path == "dist/adguard/balanced.txt")
    assert item.ok is True
    assert item.status_code == 200
    assert item.error == ""
    assert item.remote_sha256 == hashlib.sha256(body).hexdigest()


def test_run_published_checks_hash_mismatch(tmp_path: Path, mini_project) -> None:
    root = mini_project.root
    output_dir = root / mini_project.project.build.output_dir
    (output_dir / "adguard").mkdir(parents=True, exist_ok=True)
    target = output_dir / "adguard" / "balanced.txt"
    target.write_bytes(b"||ads.tracker.test^\n")

    with patch("dnsblocks.health.requests.get") as get:
        get.return_value = _ctx(_response(200, body=b"different content\n"))
        results = run_published_checks(mini_project, timeout=5.0)

    item = next(item for item in results if item.path == "dist/adguard/balanced.txt")
    assert item.ok is False
    assert item.error == "content hash mismatch"


def test_run_published_checks_http_error(tmp_path: Path, mini_project) -> None:
    root = mini_project.root
    output_dir = root / mini_project.project.build.output_dir
    (output_dir / "adguard").mkdir(parents=True, exist_ok=True)
    target = output_dir / "adguard" / "balanced.txt"
    target.write_bytes(b"||ads.tracker.test^\n")

    with patch("dnsblocks.health.requests.get") as get:
        get.return_value = _ctx(_response(404))
        results = run_published_checks(mini_project, timeout=5.0)

    item = next(item for item in results if item.path == "dist/adguard/balanced.txt")
    assert item.ok is False
    assert item.error == "HTTP 404"
