"""Source URL health checks."""

from __future__ import annotations

import json
from pathlib import Path

from .config import Config, Source
from .fetcher import HealthResult, check_source_health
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
