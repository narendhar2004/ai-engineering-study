import json
from pathlib import Path

NOTES_FILE = Path(__file__).parent/"notes.json"

def load_notes(path: Path) -> list[str]:

    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"[WARNING] File not found: {path}")
        return []
    except json.JSONDecodeError:
        print(f"[WARNING] Corrupted JSON in {path}; starting fresh.")
        return []

def save_notes(path: Path, notes: list[str]) -> None:
    with path.open("w", encoding="utf-8") as file:
        json.dump(notes, file, indent=2)

def main():
    notes = load_notes(NOTES_FILE)
    new_note = input("Enter a new note: ").strip()
    if new_note: 
        notes.append(new_note)
        save_notes(NOTES_FILE, notes)
    print("Saved notes:")
    for num, text in enumerate(notes, start = 1):
        print(f"{num}. {text}")
    
if __name__  ==  "__main__":
    main()

