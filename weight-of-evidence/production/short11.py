"""Case 11 vertical Short (9:16): the cold open, reframed, with word-by-word captions.

    python short11.py <short_prod> --stills | --final

Re-uses Case 11's narration and footage: no new voice, no new 3D. <short_prod> holds a
narration.json listing only the shots below (S01-S08, plus V01), timing.json / words.json copied
from Case 11, and vo/ linked to Case 11's production dir. EP11_PROD points at the episode's
production (its anim/ holds the Blender and generated clips). Type shots are set natively for
9:16 and laid over the episode's footage cropped to vertical (footage.over_v), as in the episode.
Same care rules as the episode: the 2003 man is never named or shown and there is no figure in the
glider; nothing from 9/11; Terror's vote is a TV vote (the TV is tagged FICTION · TV VOTE).
"""

import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import edit as E  # noqa: E402
import ep11  # noqa: E402
import footage as F  # noqa: E402
import gfx as G  # noqa: E402
import score as S  # noqa: E402
import short02 as S2  # noqa: E402  (feather, captions, grain_v)
import short03 as S3  # noqa: E402  (reframe recipe)
import short04 as S4  # noqa: E402  (type_v, card_v)

EP11_PROD = os.environ.get("EP11_PROD", "/home/user/ovprod/ep11")
OUT_NAME = "weight_of_evidence_case11_short.mp4"
TITLE = "Germany Let Its Air Force Shoot Down Hijacked Planes. Then Its Court Said No. #shorts"
SILENT = {"V01": 3.6}
LEAD = dict(ep11.LEAD)  # same timing as the episode, so cues still land
PAD = dict(ep11.PAD)
PAD["S08"] = 0.8
FADE_IN = {"S01": 0.6}
FADE_OUT = {"S07": 0.4, "V01": 0.4}

VW, VH = S2.VW, S2.VH
KICKER = "THE SHOOT-DOWN LAW · FRANKFURT · 2003"


def captions_only(ctx, sid, shift=0.0):
    """Kicker and word-by-word captions on black: laid over clean footage by over_v. shift keeps the
    shot's clock when the frame is the second part of a G.seq."""
    def frame(t, dur):
        out = Image.new("RGB", (VW, VH), G.BG)
        S3.kicker(out)
        S2.captions(ctx, sid, out, t + shift)
        return out
    return frame


def endcard(t, dur):
    out = Image.new("RGB", (VW, VH), G.BG)
    a = G.fade(t, dur, 0.4, 0.01)
    lines = [("FULL EPISODE ON THE CHANNEL", G.MONO(30, True), G.RED, 620, 0.0, 0.12),
             ("Should a state", G.SERIF_I(72), G.INK, 720, 0.3, 0.0),
             ("kill innocent people", G.SERIF_I(72), G.INK, 812, 0.3, 0.0),
             ("to save more?", G.SERIF_I(72), G.INK, 904, 0.3, 0.0),
             ("WEIGHT OF EVIDENCE", G.SANS(54, "SemiBold"), G.INK, 1100, 0.6, 0.12),
             ("CASE 11 · FRANKFURT, 2003", G.MONO(28), G.DIM, 1190, 0.8, 0.12)]
    for text, fnt, col, y, delay, sp in lines:
        lay = G.text_layer(text, fnt, fill=col, spacing=sp)
        G.paste_alpha(out, lay, ((VW - lay.width) // 2, y), a * G.ease((t - delay) / 0.5))
    return S2.grain_v(out, t)


def build(ctx):
    S4.KICKER = KICKER  # S4.kicker reads its module's KICKER
    S3.KICKER = KICKER
    at = ctx.at
    card = lambda sid: ep11.card_at(ctx, sid)  # noqa: E731  (when the episode's card lands)
    mono, sans = G.MONO(34, True), G.SANS(52)

    def B(*items):
        return F.broll(EP11_PROD, list(items), tags=ep11.TAGS, stamp=False)

    s = {}
    c1 = at("S02", "and threatens to crash") - 1.1
    t_ecb = c1 + 1.1
    rows = S4.type_v(ctx, "S02", [("JAN 5, 2003", mono, G.BRASS, t_ecb - 0.9),
                                  ("A motor glider is taken at gunpoint", sans, G.INK, t_ecb - 0.9),
                                  ("OVER THE CITY", mono, G.BRASS, t_ecb),
                                  ("A threat to crash into the European Central Bank", sans, G.INK, t_ecb),
                                  ("OVERHEAD", mono, G.BRASS, "A police helicopter"),
                                  ("A police helicopter and two air force jets", sans, G.INK, "A police helicopter")],
                     source=ep11.J06 + ", ¶3", label="RECORD", y0=420)
    c2 = at("S02", "Police clear")
    s["S02"] = F.over_v(B(("ai_frankfurt_towers", 5.0), ("glider_close", max(1.0, c2 - 5.0)), ("ai_station_hall", 5.0),
                          "ai_airport_dusk"), F.reveal(rows, c1 - 0.2), clear_until=c1)
    c1 = at("S01", "a man threatens")
    s["S01"] = F.over_v(B(("ai_airfield_winter", 5.0), "glider_far"), captions_only(ctx, "S01"), dim=1, blur=0)
    d, t_land = card("S03"), at("S03", "After more than two hours")
    c3 = S4.card_v(ctx, "S03", "“About half an hour after the hijacking began, it became clear that the hijacker was a "
                   "confused individual acting alone.”", "RECORD", ep11.J06)
    s["S03"] = G.seq((F.over_v(B("glider_far"), F.delay(c3, d), clear_until=d), t_land),
                     (F.over_v(B(("ai_airport_dusk", 5.0), "court_bench"), captions_only(ctx, "S03", t_land),
                               dim=1, blur=0), 1))
    s["S04"] = F.over_v(B("cabin_aisle"), captions_only(ctx, "S04"), dim=1, blur=0)
    d = card("S05")
    c5 = S4.card_v(ctx, "S05", "“…if, based on the circumstances of the case, it must be assumed that the aircraft is to "
                   "be used to destroy human lives and the direct use of force is the only means to avert this present "
                   "danger.”", "RECORD", "Aviation Security Act, § 14(3), 2005 (the court's translation)")
    s["S05"] = F.over_v(B(("desk_luftsig14_stack", 5.0), "desk_luftsig14"), F.delay(c5, d), clear_until=d)
    d = card("S06")
    c6 = S4.card_v(ctx, "S06", "“…it is inconceivable … that innocent people in a hopeless situation – like the crew "
                   "and passengers of a hijacked plane – could be deliberately killed on the basis of a statutory "
                   "authorisation…”", "RECORD", "Federal Constitutional Court, Feb 15, 2006, ¶130")
    s["S06"] = F.over_v(B(("ai_karlsruhe_court", 5.0), "court_bench"), F.delay(c6, d), clear_until=d)
    c1, t_n = at("S07", "Viewers were asked"), at("S07", "nearly eighty-seven")
    n7 = S4.type_v(ctx, "S07", [("VOTED TO ACQUIT A FICTIONAL PILOT", mono, G.DIM, t_n),
                                ("86.9%", G.SANS(200, "SemiBold"), G.BRASS, t_n),
                                ("Germany · 609,000 votes · a TV vote, not a poll", G.SANS(40), G.DIM, t_n)],
                   source="ARD, ORF, dpa, Oct 17, 2016", label="INFERENCE", y0=480)
    s["S07"] = F.over_v(B(("ai_stadium_night", min(5.0, c1 + 1.0)), "tv_static"), F.reveal(n7, c1 - 0.2),
                        clear_until=c1)
    c1 = at("S08", "And if the law")
    s["S08"] = F.over_v(B(("scale_empty", c1), "jets_pair"), captions_only(ctx, "S08"), dim=1, blur=0)
    s["V01"] = endcard
    return s


def music(ctx):
    return [("S01", "V01", S.cue_open, 2)]


def sfx(ctx):
    at = ctx.at
    return [("S01", 0.0, S.hum(ctx.dur["S01"], vol=0.025), -18),
            ("S03", ep11.card_at(ctx, "S03"), S.card_drop(), -10), ("S05", ep11.card_at(ctx, "S05"), S.card_drop(), -10),
            ("S06", ep11.card_at(ctx, "S06"), S.card_drop(), -10),
            ("S07", at("S07", "nearly eighty-seven"), S.hit(0.4), -12), ("V01", 0.1, S.hit(0.7), -6)]


if __name__ == "__main__":
    E.main(sys.modules[__name__])
