"""The pillow files its complaint, in its own weary voice.

Judged on: biggest laugh, a grievance only a pillow could
carry, tight one-line craft, and a fresh phrase. Drafts are
scored on those axes; the winner uses the memory-foam pun as
its engine -- the pillow literally remembers -- then stacks
specific evidence (drool, 3 a.m. punches, the flip) so the
last clause can land as the twist.
"""
import os
from pathlib import Path

# (laugh, pillow-only grievance, freshness, line)
DRAFTS = [
    (9, 9, 9, "I'm memory foam, so yes, I remember every drool "
              "puddle and 3 a.m. punch — and I still get flipped "
              "like the damp side was my idea."),
    (8, 9, 7, "You flip me to the cool side at 3 a.m. like a "
              "pancake, then drool on the fresh side before it "
              "even cools."),
    (8, 8, 8, "For something you hug tighter than your family, "
              "you wash my case like a tax audit: once a year, "
              "under protest."),
    (7, 9, 6, "Nine years of drool, sweat and midnight punches, "
              "and the floor still sees more of me than the "
              "washing machine does."),
]


def entry():
    return max(DRAFTS)[3]


if __name__ == "__main__":
    line = entry()
    assert "\n" not in line and 1 <= len(line) <= 160, len(line)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
