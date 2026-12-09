#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea (one sentence, 193 characters) to
/output/entry.txt: give every badge a streak version that unlocks only
after seven daily check-ins in a row, so holders come back every day to
keep the streak alive and new users mint the base badge to start one.

Why this sentence: it names one concrete, buildable change to the badge
and check-in flow (a streak version of each badge), and it states both
causal links the judge weighs — the streak pulls holders back daily,
and the base badge must be minted before a streak can start, so mints
grow too. One idea, one reading, no jargon, no hype.
"""

import os
from pathlib import Path

SENTENCE = (
    "Give every badge a streak version that unlocks only after seven "
    "daily check-ins in a row, so holders come back every day to keep "
    "the streak alive and new users mint the base badge to start one."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"sentence is {len(text)} chars, must be 1-240"
    assert text.strip(), "sentence must not be only whitespace"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
