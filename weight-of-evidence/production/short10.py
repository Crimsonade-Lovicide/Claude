"""Case 10 vertical Short (9:16): the cold open, reframed, with word-by-word captions.

    python short10.py <short_prod> --stills | --final

Re-uses Case 10's narration and footage: no new voice, no new 3D. <short_prod> holds a
narration.json listing only the shots below (S01-S07, plus V01), timing.json / words.json copied
from Case 10, and vo/ linked to Case 10's production dir. EP10_PROD points at the episode's
production (its anim/ holds the Blender and generated clips). Type shots are set natively for
9:16 and laid over the episode's footage cropped to vertical (footage.over_v), as in the episode.
youtube.md has no Short spec of its own, so this follows Case 09's: the cold open, then an end card.
Same care rules as the episode: no image of anyone involved, the consulting room always empty, nothing
of the killing; the clinicians' and the police's acts are "as alleged"; S06's data stays in.
"""

import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import edit as E  # noqa: E402
import ep10  # noqa: E402
import footage as F  # noqa: E402
import gfx as G  # noqa: E402
import score as S  # noqa: E402
import short02 as S2  # noqa: E402  (feather, captions, grain_v)
import short03 as S3  # noqa: E402  (reframe recipe)
import short04 as S4  # noqa: E402  (type_v, card_v)

EP10_PROD = os.environ.get("EP10_PROD", "/home/user/ovprod/ep10")
OUT_NAME = "weight_of_evidence_case10_short.mp4"
TITLE = "His Therapist Knew Who He Wanted to Kill. Should She Have Been Warned? #shorts"
SILENT = {"V01": 3.6}
LEAD = dict(ep10.LEAD)  # same timing as the episode, so cues still land
PAD = dict(ep10.PAD)
PAD["S07"] = 0.8
FADE_IN = {"S01": 0.6}
FADE_OUT = {"S06": 0.6, "V01": 0.4}

VW, VH = S2.VW, S2.VH
KICKER = "TARASOFF · BERKELEY, CALIFORNIA · 1969"


def captions_only(ctx, sid):
    """Kicker and word-by-word captions on black: laid over clean footage by over_v."""
    def frame(t, dur):
        out = Image.new("RGB", (VW, VH), G.BG)
        S3.kicker(out)
        S2.captions(ctx, sid, out, t)
        return out
    return frame


def endcard(t, dur):
    out = Image.new("RGB", (VW, VH), G.BG)
    a = G.fade(t, dur, 0.4, 0.01)
    lines = [("FULL EPISODE ON THE CHANNEL", G.MONO(30, True), G.RED, 620, 0.0, 0.12),
             ("Should a therapist", G.SERIF_I(72), G.INK, 720, 0.3, 0.0),
             ("break a patient's confidence", G.SERIF_I(72), G.INK, 812, 0.3, 0.0),
             ("to warn someone in danger?", G.SERIF_I(72), G.INK, 904, 0.3, 0.0),
             ("WEIGHT OF EVIDENCE", G.SANS(54, "SemiBold"), G.INK, 1100, 0.6, 0.12),
             ("CASE 10 · TARASOFF", G.MONO(28), G.DIM, 1190, 0.8, 0.12)]
    for text, fnt, col, y, delay, sp in lines:
        lay = G.text_layer(text, fnt, fill=col, spacing=sp)
        G.paste_alpha(out, lay, ((VW - lay.width) // 2, y), a * G.ease((t - delay) / 0.5))
    return S2.grain_v(out, t)


def build(ctx):
    S4.KICKER = KICKER  # S4.kicker reads its module's KICKER
    S3.KICKER = KICKER
    at = ctx.at
    card = lambda sid: ep10.card_at(ctx, sid)  # noqa: E731  (when the episode's card lands)
    mono, sans = G.MONO(34, True), G.SANS(52)

    def B(*items):
        return F.broll(EP10_PROD, list(items), tags=ep10.TAGS, stamp=False)

    s = {}
    s["S02"] = S4.card_v(ctx, "S02", "“…he was going to kill an unnamed girl, readily identifiable as Tatiana, when "
                         "she returned home from spending the summer in Brazil.”", "RECORD", ep10.T76A)
    t_no = at("S03", "No one warned")
    s["S03"] = S4.type_v(ctx, "S03", [("AUG 20, 1969", mono, G.BRASS, t_no),
                                      ("A threat in therapy (as alleged)", sans, G.INK, t_no),
                                      ("AUG 1969", mono, G.BRASS, t_no + 0.9),
                                      ("Held by campus police; released", sans, G.INK, t_no + 0.9),
                                      ("OCT 27, 1969", mono, G.BRASS, "On October"),
                                      ("Tatiana Tarasoff is killed", sans, G.INK, "On October")],
                         source=ep10.T76, label="RECORD", y0=420)
    s["S04"] = S4.card_v(ctx, "S04", "“The protective privilege ends where the public peril begins.”", "RECORD",
                         "Justice Mathew Tobriner, Tarasoff v. Regents, July 1, 1976")
    s["S05"] = S4.card_v(ctx, "S05", "“…certain to result in a net increase in violence.”", "ARGUMENT",
                         "Justice William Clark, dissenting, 1976")
    t_v, t_n = at("S06", "In one large"), at("S06", "violent crimes", offset=-1.0)
    first = S4.type_v(ctx, "S06", [("VIOLENT CRIMES COMMITTED BY PEOPLE WITH SEVERE MENTAL ILLNESS", mono, G.DIM, 0.3),
                                   ("1 IN 20", G.SANS(180, "SemiBold"), G.BRASS, t_n),
                                   ("Sweden, national registers, 13 years", G.SANS(44), G.DIM, t_n)],
                      source="Fazel & Grann, Am J Psychiatry, 2006", label="RECORD", y0=480)
    second = S4.type_v(ctx, "S06", [("MORE LIKELY THAN OTHERS TO BE VICTIMS OF VIOLENT CRIME", mono, G.DIM, t_v),
                                    ("11×", G.SANS(200, "SemiBold"), G.BRASS, t_v + 0.4),
                                    ("Chicago, 936 patients", G.SANS(44), G.DIM, t_v + 0.4)],
                       source="Teplin et al., Arch Gen Psychiatry, 2005", label="RECORD", y0=480)
    # the second number keeps the shot's clock, so its captions stay on the words
    s["S06"] = G.seq((first, t_v), (lambda t, dur: second(t + t_v, dur + t_v), 1))
    # the footage under each shot, as in the episode's cold open
    c1 = at("S01", "tells his therapist")
    s["S01"] = F.over_v(B(("ai_campus_night", c1), "consult_wide"), captions_only(ctx, "S01"), dim=1, blur=0)
    d = card("S02")
    s["S02"] = F.over_v(B(("consult_wide", 6), ("consult_push", 9), "consult_chair"), F.delay(s["S02"], d),
                        clear_until=d)
    s["S03"] = F.over_v(B(("ai_bay_dusk", 5.0), "desk_blank_pen"), s["S03"], clear_until=t_no)
    d = card("S04")
    s["S04"] = F.over_v(B(("ai_ca_court", 5), ("desk_t76_stack", 7), "desk_t76"), F.delay(s["S04"], d), clear_until=d)
    d = card("S05")
    s["S05"] = F.over_v(B(("court_gallery", 7), "court_bench"), F.delay(s["S05"], d), clear_until=d)
    c1 = at("S06", "People with severe")
    s["S06"] = F.over_v(B(("ai_rain_window", c1 + 2), "consult_wide"), s["S06"], clear_until=c1)
    c1 = at("S07", "should the law")
    s["S07"] = F.over_v(B(("scale_empty", c1), "consult_wide"), captions_only(ctx, "S07"), dim=1, blur=0)
    s["V01"] = endcard
    return s


def music(ctx):
    return [("S01", "V01", S.cue_open, 2)]


def sfx(ctx):
    at = ctx.at
    return [("S01", 0.0, S.hum(ctx.dur["S01"], vol=0.025), -18), ("S02", ep10.card_at(ctx, "S02"), S.card_drop(), -10),
            ("S04", ep10.card_at(ctx, "S04"), S.card_drop(), -10), ("S05", ep10.card_at(ctx, "S05"), S.card_drop(), -10),
            ("S06", at("S06", "violent crimes", offset=-1.0), S.hit(0.4), -12), ("V01", 0.1, S.hit(0.7), -6)]


if __name__ == "__main__":
    E.main(sys.modules[__name__])
