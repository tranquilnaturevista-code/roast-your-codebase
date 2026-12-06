#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase -- entry program.

Writes a single hand-written roast sentence to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing). The roast names three
specific, recognisable flaws in one breath: a file whose name admits
the previous "final" versions failed, a 2019 TODO still labelled
temporary, and a test suite that mocks away everything except the one
bug it exists to catch. Deadpan inventory, no filler, no second
sentence -- the list itself is the indictment.
"""

import os
import sys

ENTRY = (
    "Our codebase keeps utils_final_FINAL2.py, a 2019 TODO still marked "
    "temporary, and tests that mock everything except the bug they were "
    "hired to catch."
)

MIN_CHARS = 1
MAX_CHARS = 180


def validate(text):
    """Return a list of gate violations; empty means the entry passes."""
    problems = []
    if not text.strip():
        problems.append("entry is blank")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "entry is %d characters; gate allows %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        problems.append("entry contains control characters")
    return problems


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print("gate: %s" % problem, file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY or validate(written):
        print("gate: entry.txt on disk does not match the entry", file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (path, len(written), len(written.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
