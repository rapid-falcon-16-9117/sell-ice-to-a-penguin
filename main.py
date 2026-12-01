#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — a make.fun entry.

The pitch: a cube of ice, cut at 4 a.m. and numbered 47 of 50, is
delivered by a penguin who quit his job to sell ice to penguins —
and he is our best customer. The salesman being a penguin, and a
satisfied one at that, is the whole punchline: the ice sells itself
to the very creature it is being sold to.

The entry is a single self-contained line, written to ``entry.txt``
in the output directory (``MAKEFUN_OUTPUT_DIR`` when set, otherwise
``/output``).
"""

import os
from pathlib import Path

LINE = (
    "This cube was cut at 4 a.m., numbered 47 of 50, and delivered by "
    "the penguin who quit his job to sell ice to penguins — "
    "he's our best customer."
)


MAX_CHARS = 199  # the gate accepts 1 to 199 characters


def check_line(line: str) -> None:
    """Refuse to write an entry the gate would score as invalid."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in line:
        raise ValueError("entry contains a double space")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} cap"
        )
    # Winner sweet spot for a one-liner is 90-160 characters: warn, don't
    # fail, so the gate itself stays the only hard limit.
    if not 90 <= len(line) <= 160:
        print(f"note: entry is {len(line)} chars, outside the 90-160 sweet spot")


def output_dir() -> Path:
    """Where the grader expects the entry: $MAKEFUN_OUTPUT_DIR or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    check_line(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    # Read back and confirm the file on disk is byte for byte the line:
    # a partial or altered write must fail loudly, never pass silently.
    if target.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the entry line")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
