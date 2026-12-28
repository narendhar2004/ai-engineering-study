import logging
from dataclasses import dataclass
from pathlib import Path

logger = logging.getLogger(__name__)
VALID_LEVELS = {"INFO", "WARNING", "ERROR", "DEBUG"}

@dataclass(frozen=True)
class LogEntry:
    timestamp: str
    level: str
    message: str

class MalformedLogError(ValueError):
    """Raised when a log line dosen't match the expected format."""

def load_log_lines(file_path: Path) -> list[str]:
    try:
        with file_path.open("r", encoding="utf-8") as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        logger.warning("File not found: %s", file_path)
        return []

def parse_log_line(line: str) -> LogEntry:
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

    return LogEntry(timestamp=timestamp, level=level, message=message)

