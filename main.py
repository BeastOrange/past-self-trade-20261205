"""Entry script for the 'One Line to Your Past Self Before That Trade' bounty."""

from pathlib import Path

ENTRY_LINE = (
    "11:44 AM me, finger off 2x Market Short at $64,120: you didn't magically "
    "turn bearish 90 seconds after your $65,400 long stopped out—you're just "
    "rage-selling the range low to win back $850 before lunch."
)


def write_entry() -> Path:
    """Write ENTRY_LINE as UTF-8 to /output/entry.txt, falling back to ./output/entry.txt."""
    primary_path = Path("/output/entry.txt")
    try:
        primary_path.parent.mkdir(parents=True, exist_ok=True)
        primary_path.write_text(ENTRY_LINE, encoding="utf-8")
        return primary_path
    except OSError:
        fallback_dir = Path("output")
        fallback_dir.mkdir(parents=True, exist_ok=True)
        fallback_path = fallback_dir / "entry.txt"
        fallback_path.write_text(ENTRY_LINE, encoding="utf-8")
        return fallback_path


if __name__ == "__main__":
    write_entry()
