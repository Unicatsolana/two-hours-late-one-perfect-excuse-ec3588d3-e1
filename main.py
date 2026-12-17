#!/usr/bin/env python3
"""Write the two-hours-late excuse entry to entry.txt.

Usage: python3 main.py [output_dir]
Writes entry.txt into output_dir (default: /output), creating it if needed.
The entry is validated as a single line of at most 180 characters and
at most 25 words, rejecting newline, tab, and other control characters.
"""

import sys
import unicodedata
from pathlib import Path

ENTRY = (
    "Sorry boss, just woke up. My alarm went off in a dream where I was "
    "defusing a bomb. I snoozed the bomb. Running."
)

MAX_WORDS = 25
MAX_CHARS = 180


def validate_entry(text: str) -> None:
    """Raise ValueError if text breaks the entry constraints."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "\t" in text:
        raise ValueError("entry must not contain tab characters")
    for char in text:
        if unicodedata.category(char) == "Cc":
            raise ValueError(
                f"entry must not contain control characters: {char!r}"
            )
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters; limit is {MAX_CHARS}")
    word_count = len(text.split())
    if word_count > MAX_WORDS:
        raise ValueError(f"entry is {word_count} words; limit is {MAX_WORDS}")
    text.encode("utf-8")


def write_entry(output_dir: Path, text: str) -> Path:
    """Validate text and write it as entry.txt inside output_dir."""
    validate_entry(text)
    if output_dir.exists() and not output_dir.is_dir():
        raise ValueError(f"output_dir exists but is not a directory: {output_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes((text + "\n").encode("utf-8"))
    return output_path


def main(argv: list[str]) -> int:
    """Parse the optional output directory argument and write the entry."""
    if len(argv) > 1:
        print(
            "FAIL: too many arguments; usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2
    if argv and not argv[0].strip():
        print(
            "FAIL: output_dir must not be empty or blank; "
            "usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2

    output_dir = Path(argv[0]) if argv else Path("/output")
    try:
        output_path = write_entry(output_dir, ENTRY)
    except (ValueError, OSError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print(
        f"wrote {output_path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
