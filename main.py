#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — make.fun text bounty entry.

Writes the phone's own one-line complaint to /output/entry.txt, and
self-checks the bounty gate (1-200 characters, not only whitespace)
before writing.
"""

import os
import sys

LINE = (
    "I have 4% battery, 312 unread messages, and you are using me as a "
    "flashlight to find the charger I told you about three hours ago."
)


def main() -> int:
    text = LINE.strip()

    # Self-check 1: the gate — 1 to 200 characters, not only whitespace.
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200 chars"
    assert text.strip(), "entry is only whitespace"

    # Self-check 2: it is one line in the phone's own voice — first
    # person, and a concrete grievance (battery, messages, charger).
    assert "\n" not in text, "entry must be a single line"
    assert text.startswith("I have"), "entry must open in the phone's voice"
    for needle in ("4% battery", "312 unread messages", "charger"):
        assert needle in text, f"phone grievance missing: {needle}"

    # Self-check 3: exactly one sentence, ending in a period, with no
    # link or wallet address smuggled in.
    assert text.endswith(".") and text.count(".") == 1, (
        "entry must be exactly one sentence"
    )
    assert "http" not in text and "0x" not in text, "no links or addresses"

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    # Self-check 4: round-trip — what landed on disk is exactly the line.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "round-trip mismatch: file differs from the line"
    assert written.encode("utf-8"), "entry must be valid UTF-8 text"

    print(f"Wrote {len(text)} chars to {out_path}:")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
