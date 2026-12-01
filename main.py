"""Placard from 3026: museum wall card for a 2026 television remote.

Writes one deadpan sentence to /output/entry.txt (see resolver below).
Stdlib only; no network, no secrets, no input files.
"""
import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "Television remote control, 2026: a black plastic wand carrying "
    "forty-seven buttons, of which the household used four, pointed at "
    "the screen from the sofa and, when the picture failed to change, "
    "shaken, struck against the palm, and blamed."
)


def resolve_output_path():
    """Return the entry.txt path, honouring ENTRY_OUT (file or dir),
    then MAKEFUN_OUTPUT_DIR, then /output/entry.txt, then cwd."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        candidate = Path(entry_out)
        if candidate.suffix == ".txt" or candidate.is_file():
            return candidate
        if candidate.is_dir() or not candidate.suffix:
            return candidate / "entry.txt"
        return candidate
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def write_entry(path):
    """Write ENTRY_TEXT to path, creating parent directories as needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT, encoding="utf-8")
    return path


def validate_entry():
    """Self-check: one sentence, 1-280 chars, non-whitespace, UTF-8."""
    text = ENTRY_TEXT
    assert text.strip(), "entry is empty or whitespace only"
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    text.encode("utf-8")
    return len(text)


def main():
    length = validate_entry()
    try:
        path = resolve_output_path()
    except Exception:
        path = Path.cwd() / "entry.txt"
    try:
        written = write_entry(path)
    except OSError:
        written = write_entry(Path.cwd() / "entry.txt")
    print(f"wrote {length} chars to {written}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
