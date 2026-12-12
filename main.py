#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one line (1-120 characters, UTF-8) to entry.txt in the output
directory: MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os
from pathlib import Path

LINE = (
    "Last request at 1%: bury me closed, or I'll update for "
    "47 minutes at my funeral out of spite."
)


def check_gate(text: str) -> None:
    """Mirror the sealed gate: UTF-8 text, 1-120 characters, not blank."""
    if not 1 <= len(text) <= 120:
        raise ValueError(f"line is {len(text)} characters, gate allows 1-120")
    if not text.strip():
        raise ValueError("line is only whitespace")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    check_gate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE, encoding="utf-8")
    # Read back and verify the judge-read file is exactly the line.
    written = entry.read_text(encoding="utf-8")
    check_gate(written)
    if written != LINE:
        raise ValueError("entry.txt read-back does not match the line")


if __name__ == "__main__":
    main()
