"""Thumbnails for Case 10 (1280x720 JPEG), per episodes/10-tarasoff/youtube.md.

    python thumbs10.py <prod_dir> <case01_prod_dir>

A: the empty consulting room (scenes.py consult, wide view: two chairs, one lamp), pushed left, with
   WHO DO / YOU TELL? on the right, "TELL?" in brass.
B: the Scale (Case 01's hero render), tipped, with SECRET / OR SAFE?
No photograph of Tatiana Tarasoff, Prosenjit Poddar or anyone involved; no house, weapon or image of the
killing; no figure in the room (research §K). Writes thumb_a.jpg and thumb_b.jpg into <prod_dir>.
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
    room = T.hero(prod, "thumb_consult", "consult", ["view=wide", "push=0"])
    room = ImageEnhance.Brightness(room).enhance(1.3)  # reads at 120 px
    return T.thumb(T2.feathered(room, 150, 0.74, edge=200),
                   [("WHO DO", 150, G.INK), ([("YOU ", G.INK), ("TELL?", G.BRASS)], 150, None)],
                   os.path.join(prod, "thumb_a.jpg"))


def thumb_b(prod, prod1):
    # Case 01's hero still of the Scale; rendered (same settings as thumbs.py) if it isn't there
    os.makedirs(os.path.join(prod1, "renders"), exist_ok=True)
    scale = T.hero(prod1, "thumb_scale", "scale", ["tilt=-12", "left=1", "right=0"])
    return T.thumb(T2.feathered(scale, 120, 0.7), [("SECRET", 150, G.INK), ("OR SAFE?", 150, G.BRASS)],
                   os.path.join(prod, "thumb_b.jpg"))


def main(prod, prod1):
    G.FONT_DIR = os.environ.get("WOE_FONTS", os.path.join(prod, "fonts"))
    os.makedirs(os.path.join(prod, "renders"), exist_ok=True)
    print(thumb_a(prod))
    print(thumb_b(prod, prod1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
