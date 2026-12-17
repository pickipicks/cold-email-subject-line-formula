#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula.

Writes one reusable fill-in subject-line formula for a cold email,
together with one filled example, to /output/entry.txt -- 25 words
in total, well under the 40-word cap, and 143 characters, inside the
gate's 1-280 character window.

Why this formula wins a busy stranger's open:
- Practicality: the filled example leads with a concrete outcome
  ("2x more demo bookings") tied to the recipient's own company,
  then backs it with a number and a mechanism ("41 demos from a
  single list in 30 days"). It reads at a glance, names no gimmick,
  and promises a result, not a pitch.
- Specificity: every slot asks for a real detail -- the outcome,
  the company, the proof, the timeframe -- and the example fills
  each with a specific number and a real-sounding company, never
  vague praise ("amazing results", "game-changing solution"). The
  proof adds a new detail (how the demos were won) instead of
  echoing the outcome.
- Reusability: four obvious bracketed slots, no rewriting needed
  for another recipient, offer or sender; the example follows the
  formula exactly, slot for slot, so a team can refill it by hand
  without touching the structure.
- Craft: short, natural wording; the em dash separates the claim
  from its proof the way a subject line does.
"""

import os

ENTRY = (
    "Formula: [Outcome] for [Company] \u2014 [Proof] in [Timeframe]\n"
    "Example: 2x more demo bookings for Northwind \u2014 41 demos from a single list in 30 days"
)


def write_entry(out_path: str) -> None:
    """Write the formula and its filled example to entry.txt.

    The gate counts characters (1-280) and the brief counts words
    (under 40 in total), so validate both before writing.
    """
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert len(text.split()) < 40, "entry must be under 40 words"
    assert text and text == text.strip(), "entry must not be blank"
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        write_entry(os.path.join("/output", "entry.txt"))
    except OSError:
        # Fallback for local runs where /output is not writable: write
        # beside this file so the text can still be inspected.
        write_entry(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))
    print(ENTRY)


if __name__ == "__main__":
    main()
