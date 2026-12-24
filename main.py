#!/usr/bin/env python3
"""One Sentence: The Text Message You Wish You Had Sent.

A tiny program with one job: write a single unsent text message to
/output/entry.txt.

Candidates considered while drafting:
  - "Your spare charger is still plugged in beside my bed, in case you
    ever need a reason to come back for it."
  - "I still keep your toothbrush in the blue cup by the sink, because
    throwing it away would make us officially over."
  - "Dad, I fixed the leaking tap you showed me and stood there
    waiting to hear you say good job."
  - "I bought two tickets out of habit and sat next to the empty seat
    the whole movie."

The chosen line won because the unsaid thing hides inside an ordinary
morning routine: no declaration, no explanation, just a hand reaching
for a second mug that nobody needs anymore.
"""

import os
import sys
from pathlib import Path

# The whole entry. One sentence, one concrete moment, nothing explained.
# Revised after the first test run: "two mugs" became "your chipped blue
# mug" so the absent person has a specific object, and "quietly" was cut
# because the gesture already says it.
ENTRY = (
    "I still set out your chipped blue mug every morning, "
    "then put it back before the kettle boils."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 240


def validate(text: str) -> None:
    """Enforce the gate's rules before anything touches disk."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no newlines")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters; the limit is {MAX_CHARS}"
        )
    # Exactly one sentence: a single terminal period, at the very end,
    # and no other sentence-ending punctuation sneaking in earlier.
    if not text.endswith("."):
        raise ValueError("entry must end with a single terminal period")
    if text.count(".") != 1:
        raise ValueError("entry must contain exactly one period")
    if "!" in text or "?" in text:
        raise ValueError("entry must be one plain sentence, no ! or ?")


def output_path() -> Path:
    """Default to /output/entry.txt; allow an override for local tests."""
    override = os.environ.get("ENTRY_OUTPUT_PATH")
    return Path(override) if override else DEFAULT_OUTPUT


def main() -> int:
    validate(ENTRY)

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")

    # Read it back: what landed on disk is what counts, not what we meant.
    written = path.read_text(encoding="utf-8")
    if written != ENTRY:
        print(f"error: read-back mismatch in {path}", file=sys.stderr)
        return 1
    validate(written)

    print(written)
    print(f"({len(written)} characters, written to {path})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
