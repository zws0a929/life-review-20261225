#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026.

Draft v1 reasoning:
Opening with critic voice is the whole joke engine here: treat my own
2026 like a film I was forced to sit through. First attempt leans on
the classic trailer-vs-movie gap -- promised a transformation arc,
delivered naps and takeout. It reads okay, but "transformation arc"
is a bit abstract; a sharper version probably wants one concrete,
embarrassingly specific prop (a gym bag, a planner, a plant) that
carries the self-roast instead of explaining it. Also the punchline
should land at the very end, after a comma or dash, so the sentence
turns instead of trailing off. Keep v1 as scaffolding, rewrite line.

Draft v2 reasoning:
The gym bag is the prop. Bought in January with main-character energy,
still tagged in December -- that single image says "resolution failed"
without a lecture. Critic framing up top ("Two stars:") sets the
review register instantly, then the bag steals the film: it stayed
packed, disciplined, ready, while I did not. Punchline candidate:
"the only one of us who stayed ready all year." Good turn, but check
rhythm aloud -- maybe trim "main-character" filler and let the tag
detail do the work. Also "two stars" plus bag may be enough; adding
takeout again would split focus.

Final polish:
Give the bag a calendar: bought in January, tag still on in December.
That span is the whole year in one prop, no exposition needed. Swap
"stayed packed and ready" for "never once asked to reschedule" --
rescheduling is the exact sin being roasted, so the punchline accuses
me directly instead of just praising the bag. Read aloud: stars,
setup, tag, turn, accusation. Clean breath, lands on the last word.
"""

import os
import stat

LINE = (
    "Two stars: I bought a gym bag in January, left the tag on till "
    "December, and it still had the better year -- packed, ready, "
    "and never once asked to reschedule."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(path, 0o644)
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644


if __name__ == "__main__":
    main()
