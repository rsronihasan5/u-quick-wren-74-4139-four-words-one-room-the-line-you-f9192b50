#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line (<=140 chars) to /output/entry.txt: a sentence of direct
speech a person said out loud in a room and immediately regretted, with one
sentence of context before it. Stdlib only, no network, no input files.
"""

import os
import sys

ENTRY = (
    'The teacher asked who threw the paper plane. '
    '"It was me, and I\'d do it again \u2014 wait, no, sorry, I mean\u2014"'
)


def main() -> int:
    # Self-check the competition gate before writing: entry.txt must be
    # UTF-8 text of 1-140 characters, not only whitespace.
    if not (1 <= len(ENTRY) <= 140):
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-140")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Verify what landed on disk matches the entry byte for byte.
    with open(path, "rb") as fh:
        if fh.read() != data:
            raise SystemExit("entry.txt does not match the entry")
    return 0


if __name__ == "__main__":
    sys.exit(main())
