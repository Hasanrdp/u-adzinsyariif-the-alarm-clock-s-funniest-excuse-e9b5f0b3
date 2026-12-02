#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry program.

Writes one line, the excuse the alarm clock itself gives for failing to
wake its owner, to /output/entry.txt. The line is deterministic: the exact
text, its character count, its byte count and its SHA-256 are pinned below,
and the program verifies the output against all three before it prints
anything, so a changed output can never slip through silently.

Gate: /output/entry.txt must be UTF-8 text of 1 to 100 characters, not only
white space. This entry is 77 characters, one line, no trailing newline.
"""

import hashlib
import os
import sys

ENTRY = "I did ring \u2014 you just negotiated me down to a lullaby and went back to sleep."

EXPECTED_CHARS = 77
EXPECTED_BYTES = 79
EXPECTED_SHA256 = "d5d32ae43c549af6f3ce5143a57384cab6a9fd69d09ddb0670c853a598221927"

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    data = ENTRY.encode("utf-8")
    if len(ENTRY) != EXPECTED_CHARS:
        print(f"FAIL: entry is {len(ENTRY)} chars, expected {EXPECTED_CHARS}", file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print(f"FAIL: entry is {len(data)} bytes, expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"FAIL: sha256 {digest}, expected {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    if "\n" in ENTRY or ENTRY.strip() == "":
        print("FAIL: entry must be a single non-blank line", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)

    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        print("FAIL: /output/entry.txt does not match the pinned bytes", file=sys.stderr)
        return 1

    print(ENTRY)
    print(f"chars={len(ENTRY)} bytes={len(data)} sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

