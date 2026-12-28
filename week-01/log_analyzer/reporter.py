import json
import logging
from dataclasses import dataclass, asdict
from pathlib import Path

from log_analyzer.parser import LogEntry

logger = logging.getLogger(__name__)

def build_report(entries: list[LogEntry], skipped_lines: int = 0) -> dict:
    level_counts: dict[str, int] = {}
    errors: list[dict[str, str]] = []

    for entry in entries:
        level = entry.level
        level_counts[level] = level_counts.get(level, 0) + 1

        if level == "ERROR":
            errors.append(asdict(entry))

    return {
        "total_valid_entries": len(entries),
        "skipped_lines": skipped_lines,
        "level_counts": level_counts,
        "errors": errors,
    }

def save_report(report: dict, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=2)
        logger.info("Saved report to %s", output_path.resolve())