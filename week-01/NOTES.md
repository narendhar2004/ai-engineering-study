# Week 1 Summary — Python Core Part 2

## 1. File Handling & `pathlib`
- Use `Path(__file__).parent / "file.txt"` instead of bare `"file.txt"` so paths don't break when run from a different working directory.
- `path.parent.mkdir(parents=True, exist_ok=True)` safely creates missing folders.
- Always open files with `with path.open(mode, encoding="utf-8") as f:` — guarantees the file closes even if an exception occurs, and prevents Windows `cp1252` Unicode crashes.
- Modes: `"r"` (read), `"w"` (overwrite), `"a"` (append), `"rb"` / `"wb"` (binary: PDFs, images, audio).
- Iterate line-by-line (`for line in f:`) for large files instead of loading everything into RAM.
- For **CSV** on Windows, always pass `newline=""` to `open()` so `csv.writer` doesn't insert blank lines.

## 2. JSON & JSONL
- `json.load(file)` / `json.dump(obj, file, indent=2)` → **files**
- `json.loads(text)` / `json.dumps(obj)` → **strings** (`s` = string)
- Always handle both `FileNotFoundError` (file missing) and `json.JSONDecodeError` (file exists, invalid JSON).
- **JSONL (`.jsonl`):** one JSON object per line — ideal for append-only logs, fine-tuning datasets, and LLM eval traces.

## 3. Exceptions
- Never use bare `except:` — catch specific exceptions (`FileNotFoundError`, `json.JSONDecodeError`, or custom subclasses like `class MalformedLogError(ValueError):`).
- Raise custom exceptions inside parsers/helpers; decide how to recover (skip/log/retry) in the caller.

## 4. `dataclasses`
```python
from dataclasses import asdict, dataclass, field

@dataclass(frozen=True)  # frozen=True = immutable
class Item:
    name: str
    tags: list[str] = field(default_factory=list)  # never use tags: list[str] = []!
```
- Auto-generates `__init__`, `__repr__`, and `__eq__`.
- Access fields with `item.name` instead of fragile dict keys `item["name"]`.
- Use `asdict(item)` before passing to `json.dump()` (JSON doesn't understand custom Python objects directly).

## 5. `logging` & Modules
- Helper modules: `logger = logging.getLogger(__name__)` (never call `basicConfig()` inside helpers).
- Entry point (`main.py`): configure `logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(name)s | %(message)s")` **once**.
- Use lazy formatting (`logger.warning("Line %d: %s", num, err)`), not f-strings.
- Use `if __name__ == "__main__": main()` so importing a module (e.g., for `pytest`) doesn't execute scripts.
- Run package modules with `python -m package.main` from the parent directory of `package/`.
