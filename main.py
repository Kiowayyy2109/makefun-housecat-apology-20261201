#!/usr/bin/env python3
"""Entry for make.fun's 'Sincerely, Not Sorry: A Housecat's One-Sentence
Apology' bounty ($2 WTA). One sentence, 1-200 chars, from the cat's point of
view: an apology for knocking a full cup of coffee onto the keyboard that is
not really an apology at all. Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys

ENTRY = (
    "Sorry your keyboard drowned, but you left a full cup of coffee steaming "
    "on the warm desk I own, and everything brim-full within paw's reach gets "
    "spill-tested \u2014 congratulations, yours passed."
)

MAX_CHARS = 200


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"entry length {len(ENTRY)} outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return verify(path)


def verify(path: str) -> int:
    """Read the written file back and assert it is byte-identical to ENTRY
    and inside the 1..MAX_CHARS gate, so a truncated or re-encoded write can
    never slip through as the submitted entry."""
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY:
        print("read-back mismatch: file content differs from ENTRY", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(f"read-back length {len(written)} outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if written.count(".") != 1 or not written.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    print("read-back verified: byte-identical, one sentence, in gate")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
