#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes exactly one line of text (124 characters, no trailing newline)
to /output/entry.txt (or the output path resolved below).
Standard library only.
"""

import os
import sys

LINE = "She keeps twelve branches named final, three named final-final, and production still runs on the one called test-do-not-use."


def validate_entry(text):
    """Reject entries that cannot be graded as a single line of text.

    The entry must be 1-180 characters, UTF-8 encodable, and not
    whitespace-only. Raises SystemExit with a clear message otherwise.
    """
    if not isinstance(text, str):
        raise SystemExit("entry must be a string")
    if not 1 <= len(text) <= 180:
        raise SystemExit("entry must be 1-180 characters, got %d" % len(text))
    if not text.strip():
        raise SystemExit("entry must not be whitespace-only")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        raise SystemExit("entry must be UTF-8 encodable")
    return text


def resolve_output_path():
    if os.environ.get("ENTRY_OUTPUT"):
        return os.environ["ENTRY_OUTPUT"]
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return os.path.join(value, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    validate_entry(LINE)
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
