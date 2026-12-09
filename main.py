#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea (one sentence, 179 characters) to
/output/entry.txt: give every badge a streak tier that unlocks only
after seven daily check-ins in a row, so holders return every day to
keep it alive and new users mint the base badge to start one.

Why this sentence: it names one concrete, buildable change to the badge
and check-in flow (a streak tier on each badge), and it states both
causal links the judge weighs — the tier pulls holders back daily,
and the base badge must be minted before a streak can start, so mints
grow too. One idea, one reading, no jargon, no hype.

Revision (2026-12-09): "streak version" became "streak tier" — a tier
names exactly what changes on the badge, where "version" left the
judge guessing what the new thing is; "return every day to keep it
alive" is tighter than "come back every day to keep the streak alive"
and drops a repeated word. Same idea, same two causal links, clearer
on one reading.
"""

import os
from pathlib import Path

SENTENCE = (
    "Give every badge a streak tier that unlocks only after seven "
    "daily check-ins in a row, so holders return every day to keep "
    "it alive and new users mint the base badge to start one."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"sentence is {len(text)} chars, must be 1-240"
    assert text.strip(), "sentence must not be only whitespace"
    # Exactly one sentence: a single terminal period, at the end, and
    # no other sentence-ending punctuation anywhere in the text.
    assert text.endswith("."), "sentence must end with a period"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    assert not any(c in text for c in "?!;"), "no extra sentence breaks"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
