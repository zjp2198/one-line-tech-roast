"""One-Line Tech Roast: write a single roast line to /output/entry.txt.

The roast is fixed text: no randomness, no network, no clock, so the
sandbox runs it twice and gets the same bytes both times. The entry is
written atomically (temp file + rename) so a reader never sees a
half-written line.
"""

import os
import tempfile

ROAST = "My AI cited its sources: itself, itself, and itself \u2014 peer-reviewed."

MAX_CHARS = 160


def resolve_output_dir() -> str:
    """Sandbox output dir, overridable for local testing."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(line: str) -> None:
    """Guard the competition gate: 1-160 chars, exactly one line."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"roast must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or line != line.strip():
        raise SystemExit("roast must be exactly one line, no leading/trailing space")


def write_entry(line: str, out_dir: str) -> str:
    """Write the line atomically; return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(line)
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return target


def main() -> None:
    validate(ROAST)
    write_entry(ROAST, resolve_output_dir())


if __name__ == "__main__":
    main()
