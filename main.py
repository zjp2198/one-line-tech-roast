#!/usr/bin/env python3
"""One-Line Tech Roast: write a single roast line to entry.txt.

The roast is fixed text, so every run writes the same bytes. No
randomness, no network, no clock, stdlib only. The entry is written
straight to the output file with a plain write: no temp file, no rename,
nothing removed, and the output directory itself is never touched.
"""

import os
import sys

ROAST = "My AI cited its sources: itself, itself, and itself \u2014 peer-reviewed."

MAX_CHARS = 160


def validate_line(line: str) -> None:
    """Guard the competition gate: 1-160 chars, exactly one line."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"roast must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or line != line.strip():
        raise ValueError("roast must be exactly one line, no leading/trailing space")


def write_entry(line: str, out_dir: str) -> str:
    """Write the line straight to entry.txt; return the path written.

    Plain write, no temp file, no rename, nothing removed. The output
    directory itself is never chmodded, removed or renamed.
    """
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return target


def main() -> int:
    try:
        validate_line(ROAST)
    except ValueError as exc:
        print(f"error: invalid entry line: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        write_entry(ROAST, out_dir)
    except OSError as exc:
        print(f"error: cannot write entry: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
