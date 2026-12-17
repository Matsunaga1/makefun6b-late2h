# Two hours late, but the excuse arrived fashionably on time.
from pathlib import Path

ENTRY_TEXT = "Sorry I'm two hours late: my train stopped for a lost toddler, I helped find her mum, then discovered my own stop had been two stations behind me all along."


def emit_entry() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit_entry()
