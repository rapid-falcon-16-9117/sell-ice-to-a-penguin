"""Sell ice to a penguin in one line.

Writes the final one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).
"""

import os
import sys

LINE = (
    "This cube was cut at 4 a.m., numbered 47 of 50, and delivered by "
    "the penguin who quit his job to sell ice to penguins — he's our "
    "best customer."
)

MIN_CHARS = 1
MAX_CHARS = 199


def main() -> int:
    text = LINE
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"line is {len(text)} characters, must be "
            f"{MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    with open(path, "r", encoding="utf-8") as fh:
        saved = fh.read()
    if saved != text:
        print("round-trip check failed: saved entry differs", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
