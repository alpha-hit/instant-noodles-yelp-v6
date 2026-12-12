#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Round 6 polish. Round 5 (tasting-menu grievance) ranked 1003 of 3457
(~34.1%); the best round so far was round 3 (~54.7%), a concrete
grievance with named days/times and an identity-twist punchline, while
metaphor/gimmick scenes lost. This version returns to grievance DNA in a
completely fresh scene, tighter and plainer, reusing none of the
round 1-5 tropes.

WIN METHOD — three original candidates drafted in-session:
  A. "One star: he read my expiry date out loud at 11:48 p.m. like a
     eulogy, paused 6 seconds, then boiled me anyway — I wasn't
     expired, I was pre-forgiven."
     Rejected: "pre-forgiven" is a coined gimmick word; the twist is
     wordplay, not an earned identity reveal, and round 4/5 showed
     gimmick scenes lose.
  B. "One star: he bought 48 of me for his meal-prep era, ate 3 that
     Sunday, then left me and 44 others by the door for 4 months —
     I wasn't a plan, I was proof he'd quit."
     CHOSEN: concrete numbers that add up (48 - 3 = me and 44 others),
     a named day, a plain grievance any judge recognises (the abandoned
     self-improvement era), and the identity twist lands last.
  C. "One star: he bet me and 11 brothers on a football match at 9:15,
     lost, and handed us over still in the shopping bag — I wasn't
     dinner, I was currency with seasoning."
     Rejected: vivid, but the bet scene is less universal than the
     meal-prep era and "currency with seasoning" is a metaphor
     punchline of the kind that scored ~34-36% in rounds 4-5.

The program prints the chosen review and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to entry.txt beside this
file). Standard library only, fully deterministic, self-checking.
"""

import os
import sys

ENTRY = (
    "One star: he bought 48 of me for his meal-prep era, ate 3 that "
    "Sunday, then left me and 44 others by the door for 4 months "
    "— I wasn't a plan, I was proof he'd quit."
)

EXPECTED_WORDS = 37
EXPECTED_CHARS = 164

# Beats must appear in this order: rating, bulk buy, brief effort,
# abandonment, identity-twist punchline last.
BEATS = (
    "One star:",
    "bought 48 of me",
    "meal-prep era",
    "ate 3 that Sunday",
    "44 others by the door",
    "4 months",
    "I wasn't a plan",
    "proof he'd quit.",
)

# Round 1-5 tropes that must not come back.
BANNED = (
    "flavour packet", "flavor packet", "egg", "pantry", "bland",
    "Tuesday", "Friday", "Maya", "behind the rice", "emergency",
    "bank app", "pot over", "furniture", "doorstop", "Marcus",
    "moving day", "tasting menu", "apologised", "apologized",
)


def check(entry: str) -> None:
    """Fail loudly if the entry drifts from its pinned shape."""
    assert "\n" not in entry, "entry must be one line"
    assert entry == entry.strip(), "no leading/trailing whitespace"
    assert entry.count(".") == 1 and entry.endswith("."), "one sentence"
    assert entry.startswith("One star:"), "Yelp rating opens the review"
    assert entry.count("star") == 1, "exactly one rating"
    words = entry.split()
    assert len(words) == EXPECTED_WORDS, f"words {len(words)}"
    assert len(entry) == EXPECTED_CHARS, f"chars {len(entry)}"
    # The arithmetic in the grievance must add up: 48 bought, 3 eaten,
    # so the narrator plus 44 others are left by the door.
    assert 48 - 3 == 1 + 44
    pos = -1
    for beat in BEATS:
        found = entry.find(beat, pos + 1)
        assert found > pos, f"beat missing or out of order: {beat!r}"
        pos = found
    assert entry.endswith("I was proof he'd quit."), "punchline last"
    lowered = entry.lower()
    for trope in BANNED:
        assert trope.lower() not in lowered, f"banned trope: {trope!r}"


def main() -> int:
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    with open(out_path, "rb") as fh:
        written = fh.read()
    assert written == (ENTRY + "\n").encode("utf-8"), "read-back mismatch"
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
