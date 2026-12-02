#!/usr/bin/env python3
"""Entry generator: name of a video game's final boss.

Writes the exact entry text to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output). Stdlib only, no network, no clock, no local
module imports, no Pillow, no fonts.
"""

import os

ENTRY = "The Last Hunger"

# Output file: honour the harness-provided directory when present, so
# the kit runner and the grading sandbox both receive entry.txt in
# the directory they read; fall back to /output for a local run.
# (MAKEFUN_OUTPUT_DIR is set by the harness; without it /output is used.)
OUTPUT_FILE = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main():
    # Gate: entry must be 1-60 chars, one to three words, no trailing
    # newline. Length is checked before any file is written so a
    # bad entry fails loudly instead of producing bad output.
    if not 1 <= len(ENTRY) <= 60:
        raise SystemExit("entry length out of gate: %d chars" % len(ENTRY))
    if len(ENTRY.split()) > 3:
        raise SystemExit("entry must be one to three words")
    if ENTRY.strip() != ENTRY or "\n" in ENTRY:
        raise SystemExit("entry must be a single clean line")
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
