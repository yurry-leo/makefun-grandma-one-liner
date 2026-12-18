#!/usr/bin/env python3
"""Grandma's Funniest One-Liner.

Writes one text from grandma to /output/entry.txt.
Gate: at most 120 characters.
"""

import os
import sys

# Grandma logic, airtight in three beats: she Googled herself,
# got 0 results, and therefore is legally a ghost. The reversal
# is that death changes nothing — Sunday visits and cookies are
# still mandatory, now rebranded as a haunting.
MESSAGE = (
    "Honey, I Googled myself, found 0 results, so I'm legally a "
    "ghost now — bring cookies to my haunting Sunday."
)


def output_path() -> str:
    """Where the entry goes: /output/entry.txt, overridable for local tests."""
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 120, f"entry is {len(line)} chars, gate allows 120"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
