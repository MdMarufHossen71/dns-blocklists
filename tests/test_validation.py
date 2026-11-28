"""Repository and generated-output validation tests."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from dnsblocks.config import load_config
from dnsblocks.validation import (
    Issue,
    _resolve_inside,
    validate_config,
    validate_dist,
)

ROOT = Path(__file__).resolve().parent.parent

_MD_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def _markdown_files(root: Path) -> list[Path]:
    found: list[Path] = []
    for entry in sorted(root.iterdir(), key=lambda item: item.name):
        if entry.name.startswith("."):
            continue
        if entry.is_dir():
            found.extend(_markdown_files(entry))
        elif entry.suffix.lower() == ".md":
            found.append(entry)
    return found


def _markdown_relative_links(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    targets: list[str] = []
    for match in _MD_LINK.finditer(text):
        target = match.group(1).strip()
        if target.startswith(("http://", "https://")):
            continue
        if "#" in target:
            target = target.split("#", 1)[0]
        if not target:
            continue
        targets.append(target)
    return targets


def test_markdown_relative_links_resolve() -> None:
    broken: list[str] = []
    for markdown in _markdown_files(ROOT):
        for target in _markdown_relative_links(markdown):
            resolved = (markdown.parent / target).resolve()
            if not resolved.exists():
                broken.append(f"{markdown}: {target}")
    assert broken == []


def test_issue_text_includes_location() -> None:
    issue = Issue(level="error", code="test-code", message="broken", path="dist/x.txt")
    assert issue.as_text() == "ERROR: test-code: broken [dist/x.txt]"


def test_safe_path_resolution(tmp_path: Path) -> None:
    inside = _resolve_inside(tmp_path, "adguard/list.txt")
    assert inside == (tmp_path / "adguard" / "list.txt").resolve()


@pytest.mark.parametrize("relative", ["../escape.txt", "nested/../../escape.txt"])
def test_path_escape_is_rejected(tmp_path: Path, relative: str) -> None:
    with pytest.raises(ValueError):
        _resolve_inside(tmp_path, relative)


def test_missing_manifest_is_an_error_when_required(mini_project) -> None:
    issues = validate_dist(mini_project, require_dist=True)
    missing = [issue for issue in issues if issue.code == "missing-manifest"]
    assert missing
    assert missing[0].level == "error"


def test_validate_config_has_no_errors() -> None:
    config = load_config(ROOT)
    issues = validate_config(config)
    assert [issue.as_text() for issue in issues if issue.level == "error"] == []
