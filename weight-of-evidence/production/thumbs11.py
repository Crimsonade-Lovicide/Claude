"""Thumbnails for Case 11 (1280x720 JPEG), per episodes/11-frankfurt-2003/youtube.md.

    python thumbs11.py <prod_dir>

A: the empty airliner cabin (scenes.py cabin, down the aisle: seats and reading lights), pushed left, with
   SHOOT IT / DOWN? on the right, "DOWN?" in brass.
B: the two unmarked jets in cloud at dusk (scenes.py jets, pair view), with KILL THEM / TO SAVE US?
No 9/11 imagery, no photograph of anyone involved, no figure in any aircraft, no real registrations,
roundels or liveries (research §K). Writes thumb_a.jpg and thumb_b.jpg into <prod_dir>.
"""

import os
import sys

from PIL import ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gfx as G  # noqa: E402
import thumbs as T  # noqa: E402
import thumbs02 as T2  # noqa: E402


def thumb_a(prod):
    cabin = T.hero(prod, "thumb_cabin", "cabin", ["view=aisle", "push=0"])
    cabin = ImageEnhance.Brightness(cabin).enhance(1.35)  # reads at 120 px
    return T.thumb(T2.feathered(cabin, 150, 0.74, edge=200),
                   [("SHOOT IT", 150, G.INK), ("DOWN?", 150, G.BRASS)],
                   os.path.join(prod, "thumb_a.jpg"))


def thumb_b(prod):
    jets = T.hero(prod, "thumb_jets", "jets", ["view=pair"])
    return T.thumb(T2.feathered(jets, 190, 0.62), [("KILL THEM", 140, G.INK), ("TO SAVE US?", 130, G.BRASS)],
                   os.path.join(prod, "thumb_b.jpg"))


def main(prod):
    G.FONT_DIR = os.environ.get("WOE_FONTS", os.path.join(prod, "fonts"))
    os.makedirs(os.path.join(prod, "renders"), exist_ok=True)
    print(thumb_a(prod))
    print(thumb_b(prod))


if __name__ == "__main__":
    main(sys.argv[1])
