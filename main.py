#!/usr/bin/env python3
"""Empty-mug 3 PM refill text entry.

Angle: not the saturated "I'm empty, fill me / running on empty" plea.
The derived pain is workplace politics: the mug knows the owner's calendar
(the 3:30 call moved to 3:15) and knows the backup mug is lobbying to take
its place. The refill request is framed as stopping a promotion, which
gives the mug a desperate, dramatic voice and puts the punchline last.
The brief asks for under 159 characters, so the validator enforces 158
even though the sealed gate itself allows up to 159.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "3 PM. Your 3:30 call just moved to 3:15, and the backup mug is already "
    "telling people it's available. Refill me before this becomes a promotion."
)
MAX_CHARS = 158  # brief: under 159 characters
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(entry: str) -> None:
    """Enforce the competition gate exactly before writing anything."""
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def audit(entry: str) -> None:
    """Self-check the text's load-bearing beats before it ships.

    The joke depends on three specific details, in order:
    (1) the timestamped opening ("3 PM.") places the text exactly when
        the brief asks for it, with no throat-clearing;
    (2) the calendar knowledge (a 3:30 call moved to 3:15) proves the
        mug knows the owner's schedule better than the owner does, and
        the times are arithmetically consistent: the call moved
        fifteen minutes earlier, so the refill is suddenly urgent;
    (3) the backup mug lobbying for the job turns a generic refill
        plea into office politics, and "promotion" is the final word
        so the punchline lands last with nothing after it.
    A future edit that loses any beat fails here instead of quietly
    submitting a blander text.
    """
    if not entry.startswith("3 PM."):
        raise ValueError("entry must open with the 3 PM timestamp")
    if "3:30" not in entry or "3:15" not in entry:
        raise ValueError("calendar detail (3:30 moved to 3:15) missing")
    if "backup mug" not in entry:
        raise ValueError("backup-mug rival missing from entry")
    if not entry.endswith("becomes a promotion."):
        raise ValueError("punchline must land in the final clause")


def main() -> int:
    validate(ENTRY)
    audit(ENTRY)
    output_path = Path(os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
