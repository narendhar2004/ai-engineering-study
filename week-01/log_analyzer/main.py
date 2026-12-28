import logging
from pathlib import Path
from log_analyzer.parser import LogEntry, MalformedLogError, load_log_lines, parse_log_line
from log_analyzer.reporter import build_report, save_report

logger = logging.getLogger(__name__)

def main() -> None:
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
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
    parsed_entries: list[LogEntry] = []
    skipped_count = 0

    for line_num, line in enumerate(raw_lines, start=1):
        try:
            entry = parse_log_line(line)
            parsed_entries.append(entry)
        except MalformedLogError as err:
            skipped_count += 1
            logger.warning("Skipping non-empty line %d: %s", line_num, err)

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


