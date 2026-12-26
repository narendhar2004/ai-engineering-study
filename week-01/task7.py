import json
from pathlib import Path

VALID_LEVELS = {"INFO", "WARNING", "ERROR", "DEBUG"}


class MalformedLogError(ValueError):
    """Raised when a log line doesn't match the expected format."""


def load_log_lines(file_path: Path) -> list[str]:
    try:
        with file_path.open("r", encoding="utf-8") as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        print(f"[WARNING] File not found: {file_path}")
        return []


def parse_log_line(line: str) -> dict[str, str]:
    parts = [part.strip() for part in line.split("|")]
    if len(parts) != 3:
        raise MalformedLogError(
            f"Expected 3 parts separated by '|', got {len(parts)}: {line!r}"
        )

    timestamp, level, message = parts
    level = level.upper()

    if level not in VALID_LEVELS:
        raise MalformedLogError(
            f"Invalid log level {level!r} (expected one of {sorted(VALID_LEVELS)}): {line!r}"
        )

    return {
        "timestamp": timestamp,
        "level": level,
        "message": message,
    }


def build_report(entries: list[dict[str, str]], skipped_lines: int = 0) -> dict:
    level_counts: dict[str, int] = {}
    errors: list[dict[str, str]] = []

    for entry in entries:
        level = entry["level"]
        level_counts[level] = level_counts.get(level, 0) + 1

        if level == "ERROR":
            errors.append(entry)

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


def main() -> None:
    base_dir = Path(__file__).parent
    sample_log_path = base_dir / "sample.log"
    report_path = base_dir / "report.json"

    sample_content = """\
2026-12-26 10:00:00 | INFO | Application started

2026-12-26 10:01:15 | WARNING | Disk space running low
This is a completely malformed line without pipes
2026-12-26 10:02:00 | ERROR | Database connection timed out
2026-12-26 10:02:00 | ERROR | Retry failed: connection refused
2026-12-26 10:03:45 | CRITICAL | Invalid level example
2026-12-26 10:05:00 | INFO | Health check passed
"""
    with sample_log_path.open("w", encoding="utf-8") as file:
        file.write(sample_content)

    raw_lines = load_log_lines(sample_log_path)
    parsed_entries: list[dict[str, str]] = []
    skipped_count = 0

    for line_num, line in enumerate(raw_lines, start=1):
        try:
            entry = parse_log_line(line)
            parsed_entries.append(entry)
        except MalformedLogError as err:
            skipped_count += 1
            print(f"[SKIPPED] Non-empty line {line_num}: {err}")

    report = build_report(parsed_entries, skipped_lines=skipped_count)
    save_report(report, output_path=report_path)

    print("\n--- Log Report Summary ---")
    print(f"Valid entries : {report['total_valid_entries']}")
    print(f"Skipped lines : {report['skipped_lines']}")
    print(f"Level counts  : {report['level_counts']}")
    print(f"Errors logged : {len(report['errors'])}")
    print(f"Report saved to: {report_path.resolve()}")


if __name__ == "__main__":
    main()
