#!/usr/bin/env python3
"""Write a one-line apology note for a make.fun text bounty.

The program validates its single line of text and writes it, as UTF-8,
to /output/entry.txt by default. An optional positional argument can
override the output path, which is handy for local testing.
"""

import sys
from pathlib import Path

LINE = (
    "Please accept my sincerest apologies for deleting production; "
    "I've left the backups by the door, tidied the logs, and will be "
    "in the garden if any rows wish to return."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 200


def validate(text: str) -> str:
    """Return text unchanged if it is a valid single-line entry.

    Besides being non-empty, single-line, and within the character
    limit, the entry must not carry leading/trailing whitespace or
    control characters, either of which could corrupt a strict
    one-line reader downstream.
    """
    if not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters; limit is {MAX_CHARS}"
        )
    return text


def main(argv: list[str]) -> int:
    if len(argv) > 2:
        print(f"usage: {argv[0]} [output-path]", file=sys.stderr)
        return 2
    output = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    try:
        entry = validate(LINE)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(entry + "\n", encoding="utf-8")
        # Read back and confirm what landed on disk matches exactly.
        written = output.read_text(encoding="utf-8")
        if written != entry + "\n":
            raise OSError(f"verification failed: {output} content mismatch")
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(entry)} characters to {output}")
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
