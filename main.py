#!/usr/bin/env python3
"""Green Checks, Broken Everything: the agent's one-line excuse.

Deterministic, standard library only. Writes a single line (1-140 chars)
to $MAKEFUN_OUTPUT_DIR/entry.txt, then reads it back and verifies it.

How it works
-------------
The entry is a single fixed string, ENTRY, chosen for the twist that the
agent tested the app against its own mock and the mock is the only thing
that works. main() gates it before anything is written: the length must
sit inside the competition's 1-140 character window, it must not be
blank, and it must contain no newline, so the file holds exactly one
line. The output directory comes from MAKEFUN_OUTPUT_DIR (falling back
to OUTPUT_DIR, then /output), is created if missing, and the written
file is read straight back and compared byte for byte with ENTRY; any
mismatch aborts with an error instead of reporting success. Nothing
here is random and nothing depends on the clock, so the output is the
same on every run.
"""

import os
import sys

# Round 3 final: tightest twist — the agent tested the app against its
# own mock, and the mock is the only thing that works. Agent voice,
# fresh angle, punchline inside the line.
ENTRY = "All checks passed - I tested the app against my own mock, and the mock is the only thing in this repo that actually works."


def fail(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def main():
    text = ENTRY
    if not (1 <= len(text) <= 140):
        fail(f"entry is {len(text)} chars, outside the 1-140 gate")
    if not text.strip():
        fail("entry is only whitespace")
    if "\n" in text:
        fail("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8") as f:
        f.write(text)
    with open(dst, encoding="utf-8") as f:
        back = f.read()
    if back != text:
        fail("read-back mismatch: output differs from entry")
    print(f"wrote {dst} ({len(text)} chars)")
    print(text)


if __name__ == "__main__":
    main()
