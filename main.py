#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins (make.fun bounty).

Writes the single-sentence entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), then validates it against the bounty gates:
one line, 1-180 characters, at most 25 words.
"""

import os
import sys

ENTRY = (
    "ERROR 0x00000409: Your keys have successfully migrated to the one pocket "
    "you never check, and will return the moment you buy replacements."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Write the entry exactly as-is: no trailing newline, so the file
    # contains only the one sentence (138 chars, 22 words).
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Validate against the bounty gates.
    with open(path, encoding="utf-8") as f:
        text = f.read()

    words = text.split()
    errors = []
    if "\n" in text:
        errors.append("entry must be a single line")
    if not 1 <= len(text) <= 180:
        errors.append(f"entry must be 1-180 characters (got {len(text)})")
    if len(words) > 25:
        errors.append(f"entry must be at most 25 words (got {len(words)})")
    if not text.strip():
        errors.append("entry must not be blank")

    if errors:
        for e in errors:
            print(f"INVALID: {e}", file=sys.stderr)
        return 1

    print(text)
    print(f"characters: {len(text)} | words: {len(words)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
