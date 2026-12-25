#!/usr/bin/env python3
"""Empty mug, 3 PM: the refill text (auto-resubmit, new angle).

Version 1 had the spare mug lobbying for a promotion. This version
drops that whole frame: the mug is not campaigning, it is quietly
blackmailing its owner with the one thing only a desk mug could
have witnessed -- the 2:47 draft that was typed, deleted, typed
again, and deleted again, thirteen minutes before the 3:00 plea.
The numbers do the scene-setting (2:47, twice, 3:00), the threat
stays clean enough to read over a shoulder, and the refill is the
price of the mug's silence.
"""

# The single deliverable text. One constant, so the validator below
# measures exactly what the judge will read.
LINE = (
    "3:00. The 2:47 draft you deleted twice? I read it. "
    "Refill me and it stays between us — leave me empty "
    "and I remember out loud."
)

# Gate from the competition brief: UTF-8 text of 1 to 159
# characters, not only white space, written to /output/entry.txt.
# The sponsor asks for under 159 characters, so the stricter
# reading (at most 158) is enforced here as well.
MAX_CHARS = 158
MIN_CHARS = 1

# Words from the version-1 angle that must not survive into this
# resubmit; checked below so the new angle stays genuinely new.
RETIRED_ANGLE_WORDS = ("lobbying", "backup mug", "promotion")


def render() -> str:
    """Return the refill text exactly as it should be judged."""
    return LINE


def validate(text: str) -> str:
    """Enforce every limit in the brief before anything is written."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if text != text.strip():
        raise ValueError("entry must not carry surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single text message")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters; "
            f"the gate allows {MIN_CHARS} to {MAX_CHARS}"
        )
    lowered = text.lower()
    for word in RETIRED_ANGLE_WORDS:
        if word in lowered:
            raise ValueError(f"retired version-1 angle survived: {word}")
    # Judge-brief checks, in the brief's own order of importance:
    # (1) it must read as a 3 PM text from the mug begging for a
    # refill, so both the hour and the plea are asserted outright;
    # (2) the specific beat (the twice-deleted 2:47 draft) must be
    # present, since a generic coffee request is what loses;
    # (3) it stays clean office humor -- no profanity is used, and
    # the threat is only to "remember out loud".
    if "3:00" not in text:
        raise ValueError("the 3 PM moment must be explicit")
    if "refill" not in lowered:
        raise ValueError("the mug must actually beg for the refill")
    if "2:47" not in text or "twice" not in lowered:
        raise ValueError("the specific 2:47 twice-deleted beat is missing")
    text.encode("utf-8")  # raises if the text is not encodable
    return text


def self_test() -> None:
    """Exercise the validator against the failure modes that matter.

    Each bad text below is a way this entry could silently lose:
    over the character gate, padded, multi-line, blank, drifting
    back into the retired version-1 angle, or dropping the hour,
    the plea, or the specific beat the judge brief rewards.
    """
    good = validate(render())
    assert len(good) == 126, len(good)
    bad_texts = [
        "x" * 159,  # over the stricter under-159 reading
        " padded refill at 3:00, 2:47 twice ",
        "3:00 refill\n2:47 twice",
        "   ",
        "3:00. The backup mug is lobbying for a promotion, refill?",
        "The 2:47 draft you deleted twice? Refill me.",
        "3:00. The 2:47 draft you deleted twice? I read it.",
        "3:00. Refill me, please, I am empty and sad.",
    ]
    for bad in bad_texts:
        try:
            validate(bad)
        except (TypeError, ValueError):
            continue
        raise AssertionError(f"validator accepted a bad text: {bad!r}")


def main() -> None:
    """Write the validated text to /output/entry.txt and echo it."""
    import os

    self_test()
    text = validate(render())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
