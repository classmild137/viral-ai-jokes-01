#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to /output/entry.txt.

The joke is a fixed, hand-written line: deterministic output, no network,
no randomness, no external data. The program validates the line against the
gate (UTF-8, 1-280 characters, a single line, not only whitespace) before
writing it, so a broken line can never reach the judge.
"""

import os
import sys

# The entry: one original one-line joke, written for this bounty.
# Premise: an AI asked to be more human. Twist: it copies the most
# recognisably human habits — leaving messages on read, blaming the Wi-Fi.
JOKE = "I asked my AI assistant to be more human, so now it leaves me on read and blames the Wi-Fi."

MAX_CHARS = 280


def validate(text: str) -> None:
    """Enforce the gate: 1-280 chars, one line, not only whitespace."""
    if not text or text != text.strip():
        raise ValueError("joke must be non-empty with no leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"joke is {len(text)} chars, over the {MAX_CHARS} cap")
    text.encode("utf-8")  # raises if not valid UTF-8 text


def main() -> int:
    validate(JOKE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the joke, no trailing newline: the file is the entry.
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(JOKE)
    print(f"wrote {len(JOKE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
