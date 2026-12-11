#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest entry.

Judge criteria, in order:
1. A joke about a phone dying at 1%.
2. An instantly recognisable moment (last percent, charger pleading,
   goodbye text, panic).
3. An unexpected turn.
4. Warm and self-recognising, not mocking.
5. Tight enough to read in one breath.

Candidates considered (>=8, per one-liner standard; criterion 1 first):
1. "At 1% I whisper 'stay with me' to my phone, then realise I'm the
   one who ignored its warnings since 20%." -- CHOSEN. Pleading scene
   everyone knows; the turn flips blame onto me (warm, self-aware);
   one punchline, one breath.
2. "At 1%, I stop scrolling and start negotiating: 'Send this one
   text and I'll never ignore your updates again.'" -- funny, but the
   bargaining-with-phone beat is a familiar first cliche.
3. "1% is when my phone and I finally agree: we both need to sit by
   a wall and do nothing for a while." -- warm, but the turn is soft
   and the joke lands slowly.
4. "My phone dies at 1% right after I type 'almost there' --
   technically true, just not for the phone." -- neat wordplay, yet
   the scene is thinner and less recognisable than pleading.
5. "At 1% I send 'call you in 5', knowing the next call is me begging
   a cafe for an outlet." -- concrete, but two beats compete and it
   drifts from the dying moment itself.
6. "At 1%, brightness down and apps closed, I become a charger
   archaeologist." -- vivid image, no real turn; reads as a label.
7. "I treat 1% like a movie climax, then plug in and ignore it again
   by 87%." -- relatable, but the punchline is the expected one.
8. "At 1% my phone becomes a diplomat: every text turns short,
   polite, and ends with 'charger pls'." -- charming, though the
   metaphor needs a beat to decode, hurting criterion 5.
9. "At 1% I don't text goodbye, I text my address so someone knows
   where the charger hunt ended." -- darker than the warm brief.

Rationale: candidate 1 hits criterion 1 in the first three words,
stages the pleading moment (2), turns on self-blame (3), stays warm
because the joke is on me (4), and fits one breath at ~105 chars (5).
"""

import os
import sys

# The entry: pleading scene, self-blame turn, warm, one breath.
LINE = (
    "At 1% I whisper 'stay with me' to my phone, then realise "
    "I'm the one who ignored its warnings since 20%."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print(f"error: line is {len(LINE)} chars, must be 1-140", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("error: read-back mismatch", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
