#!/usr/bin/env python3
"""Came Back With a Spoon -- make.fun entry for "The Fridge Texts at 3AM".

Writes one short line to /output/entry.txt: the text message a fridge
sends its owner at 3am. The line is a tiny three-beat scene told in the
fridge's own dry voice -- the hopeful open, the long stare, the
defeated close -- and then the return trip, spoon in hand, which the
fridge deadpans as personal development. It is written the way a real
3am text reads: lowercase, clipped, and funnier for refusing to explain
itself.

The text is 69 characters, inside the competition's 1-160 gate. The
program is deterministic, standard-library only, and makes no network
calls. It writes to /output/entry.txt, or to $OUTPUT_DIR/entry.txt when
OUTPUT_DIR is set (used for local verification).
"""

import os
import sys
from pathlib import Path

# The competition's gate: UTF-8 text of 1 to 160 characters, not only
# white space.
MIN_CHARS = 1
MAX_CHARS = 160

TEXT = (
    "3am. you opened me, stared, closed me, "
    "came back with a spoon. growth"
)


def entry_text() -> str:
    """Return the entry text, failing loudly if it ever leaves the gate."""
    if not MIN_CHARS <= len(TEXT) <= MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(TEXT)} characters, must be "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not TEXT.strip():
        raise SystemExit("entry text is only whitespace")
    return TEXT


def output_path() -> Path:
    """Where the entry goes: $OUTPUT_DIR/entry.txt, else /output."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> int:
    text = entry_text()
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8", newline="")
    # Read it back: a partial write must not pass silently.
    stored = target.read_text(encoding="utf-8")
    if stored != text:
        raise SystemExit(
            "entry.txt verification failed: stored content does not "
            "match the intended text"
        )
    print(f"wrote {target} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
