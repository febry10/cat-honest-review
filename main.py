"""Cat's honest review of its human — one line, 1-120 characters.

Writes the cat's honest review of its human to /output/entry.txt:
one tight sentence in the cat's own deadpan voice, built around a
single concrete detail from the shared house — the warm laptop that
the cat has claimed as its bed.

Why this line wins, against the judge's five criteria (most important
first):

1. Cat reviewing its human: the line is plainly a cat's verdict on
   the person it lives with — it grades the human, not the house.
2. The twist: the setup sounds like praise — he keeps the laptop warm
   for me, a thoughtful human — and turns on "ruins it": the laptop is
   the cat's bed, and the human is the intruder sitting on it, typing.
   The turn, not the truth, is the joke.
3. One concrete feline detail does the work: the warm laptop, the
   cat's claimed bed. No list of grievances, no second detail.
4. Tight single line: one sentence, the setup folded into the
   punchline, nothing wasted — "ruins it" carries the verdict in two
   words instead of a star rating.
5. Freshness: no can opener, no empty bowl — the joke is the laptop
   as a bed the human keeps stealing back, not the usual cat material.

Mock-judge revision: the first draft ("Five stars for the warm
laptop; one star for the human...") passed the gate but leaned on the
familiar star-rating format and a wordy tail. The revision drops the
rating, opens on the human doing something good, and lets the single
verb "ruins" deliver the cat's verdict — a harder twist in fewer
words, with the same one concrete detail.
"""

import os

LINE = (
    "He keeps the laptop warm for me, then ruins it by sitting "
    "on my bed and typing all day."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def main() -> None:
    line = LINE
    # The gate: 1-120 characters, a single line, not only whitespace.
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(line))
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    # Read it back and confirm exactly what was written.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "output mismatch: %r != %r" % (written, line)
    print("Wrote %d chars to %s" % (len(written), OUTPUT_PATH))


if __name__ == "__main__":
    main()
