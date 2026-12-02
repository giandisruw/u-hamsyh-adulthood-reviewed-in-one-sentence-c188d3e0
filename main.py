#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes one single-line product review of being an adult to
/output/entry.txt (falling back to ./output/entry.txt when /output
is not writable). Deterministic, stdlib only, no network, no keys.

The entry was chosen from five candidates scored against the judge
brief (truer + funnier observation, specific adult experience,
store-review voice, few words, each earning its place):

1. "One star - the free trial of childhood expired without warning;
   now I pay rent just to be tired, and I cannot cancel." -- CHOSEN:
   a universal adult truth (childhood's free trial, rent, tiredness)
   in the buyer's-complaint voice, 23 words, nothing padded; the
   "cannot cancel" close adds the would-not-recommend energy.
2. "One star - adulthood means buying your own birthday cake and
   eating it standing over the sink, alone." -- vivid and specific,
   but not true for almost everyone; the sink image is narrower.
3. "One star - I became an adult so I could eat ice cream for
   dinner, but now I'm too tired to want it." -- funny, but the joke
   lands softer and the setup costs words.
4. "Two stars - adulthood is a subscription I never signed up for,
   and cancelling requires dying." -- sharp, but "cancelling requires
   dying" is a shock line rather than a recognizable daily truth.
5. "One star - I asked for freedom and got a dishwasher I have to
   load myself, forever." -- specific, but only true for people with
   a dishwasher; the free-trial line is true for almost everyone.

Gate: the entry must be UTF-8 text of 1 to 160 characters, one
sentence, at most 25 words, a single line, no links or images.
"""

import os
import sys

ENTRY = "One star \u2014 the free trial of childhood expired without warning; now I pay rent just to be tired, and I cannot cancel."


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert len(text.split()) <= 25, "entry must be at most 25 words"
    assert "\n" not in text, "entry must be a single line"
    for base in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
        except OSError:
            continue
        with open(path, encoding="utf-8") as fh:
            if fh.read() == text:
                print(path)
                print(text)
                print(f"characters: {len(text)}  words: {len(text.split())}")
                return 0
        return 1
    print("error: no writable output directory", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
