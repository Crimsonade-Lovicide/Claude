"""Weight of Evidence, Case 10: Tarasoff. Shot definitions for edit.py, hybrid look.

    python ep10.py <prod_dir> --stills | --only S02,S13 | --final -j 2

Shot ids, picture notes and research IDs are in episodes/10-tarasoff/script.md.
graphics() lays out the cards, rows, numbers, the base-rate dots and the verdicts as the script
describes; build() puts the picture under them (FORMAT.md §2): the empty consulting room, the desk with
the opinion's and the statutes' own words, the courtroom, the Scale and other Blender sets from earlier
cases, and a few Higgsfield clips of real places (anim/ai_*.mp4).

Care rules (research §K): no image of Tatiana Tarasoff or of Prosenjit Poddar, no faces, no figure in the
consulting room (it is always empty, tagged ILLUSTRATIVE); the killing is never shown or described: the
date sits on black (S17); no recreated letter or note: the desk pages carry only the opinion's, the
statute's and the regulation's own words; everything the clinicians and the police are said to have done
after the threat is "as alleged"; the mental-illness data (S06) comes before any diagnosis.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import edit as E  # noqa: E402
import ep01 as E1  # noqa: E402  (shared helpers: stacked words, end card, overlays)
import ep02 as E2  # noqa: E402  (shared helpers: dated rows, big words, lower thirds)
import ep04 as E4  # noqa: E402  (shared helpers: number, bars, footnote)
import footage as F  # noqa: E402
import gfx as G  # noqa: E402
import score as S  # noqa: E402

OUT_NAME = "weight_of_evidence_case10.mp4"
TITLE = "Weight of Evidence, Case 10: Tarasoff"

SILENT = {"S09": 6.5, "S10": 3.4, "S20": 3.4, "S29": 3.4, "S37": 3.4, "S45": 3.4, "S53": 20.0}
LEAD = {"S01": 2.0, "S02": 0.6, "S11": 0.8, "S17": 0.8, "S18": 1.0, "S21": 0.6, "S30": 0.8, "S33": 0.8,
        "S38": 0.6, "S46": 0.6, "S52": 0.8}
PAD = {"S01": 0.8, "S02": 1.4, "S03": 1.8, "S04": 1.8, "S05": 1.6, "S06": 1.6, "S07": 1.6, "S08": 1.2,
       "S11": 1.4, "S12": 1.6, "S13": 1.6, "S14": 1.6, "S15": 1.6, "S16": 1.8, "S17": 2.6, "S18": 1.6,
       "S19": 1.8, "S21": 1.4, "S22": 1.6, "S23": 1.6, "S24": 1.6, "S25": 1.8, "S26": 1.6, "S27": 1.6,
       "S28": 1.8, "S30": 2.0, "S31": 1.6, "S32": 1.6, "S33": 1.8, "S34": 1.6, "S35": 1.6, "S36": 1.8,
       "S38": 1.6, "S39": 1.6, "S40": 1.6, "S41": 1.6, "S42": 1.8, "S43": 1.6, "S44": 1.8, "S46": 1.6,
       "S47": 1.8, "S48": 3.0, "S49": 3.0, "S50": 3.0, "S51": 2.0, "S52": 2.4}
FADE_IN = {"S01": 1.4, "S10": 0.6, "S18": 0.6, "S20": 0.6, "S29": 0.6, "S37": 0.6, "S45": 0.6}
FADE_OUT = {"S08": 0.4, "S09": 1.0, "S17": 1.2, "S19": 1.0, "S28": 1.0, "S36": 1.2, "S44": 1.2,
            "S51": 1.5, "S53": 1.5}
CHAPTERS = [("S01", "Berkeley, 1969"), ("S10", "I. The threat"), ("S20", "II. The ruling"),
            ("S29", "III. The prediction"), ("S37", "IV. The rules"), ("S45", "V. The verdict"),
            ("S52", "Next case")]

T76 = "Tarasoff v. Regents, 1976"
T76A = T76 + " (as alleged)"
POD = "People v. Poddar, 1974"
TOB = "Justice Mathew Tobriner, " + T76

# Case 11 teaser card (S52)
NEXT_NAME = "FRANKFURT · 2003"
NEXT_Q = "Should a state kill innocent people to save more?"
NEXT_AT = ("Frankfurt, 2003", "Should a state kill")

# honesty tag per clip (generated ai_* clips get "ILLUSTRATIVE · AI-GENERATED" from footage.py; the Scale none)
ILL = "ILLUSTRATIVE"
TXT = "RECONSTRUCTION · TEXT FROM "
TAGS = {"desk_t76": TXT + "17 CAL.3D 425", "desk_t76_pen": TXT + "17 CAL.3D 425",
        "desk_t76_stack": TXT + "17 CAL.3D 425", "desk_t76_complaint": TXT + "17 CAL.3D 425",
        "desk_civ4392": TXT + "CAL. CIV. CODE § 43.92", "desk_hipaa": TXT + "45 C.F.R. § 164.512(j)"}
for _c in ("consult_push", "consult_wide", "consult_chair", "court_push", "court_bench", "court_witness",
           "court_gallery", "desk_blank_pen", "evidence_shelf", "corridor_b", "book_night", "ward_window",
           "tv_static"):
    TAGS[_c] = ILL

# the police-car clip shows a licence plate in its first ~1.2 s: always start it here, at most ~3.5 s a use
COP = 1.5

# when each card lands: card_after() delays (footage plays clean first). Seconds, or a phrase in the shot.
CARD_AT = {"S02": 3.0, "S04": "And it wrote", "S05": 3.0, "S12": "He secretly recorded",
           "S13": "The court later said", "S15": 3.0, "S16": "and ordered no action", "S23": "When a therapist",
           "S24": 3.0, "S26": "Psychiatric predictions", "S27": "Therapy, he argued", "S34": "A 1995 review",
           "S38": "Today a therapist", "S41": 3.0, "S43": "The Court of"}


def card_at(ctx, sid):
    v = CARD_AT[sid]
    return v if isinstance(v, (int, float)) else max(1.0, ctx.at(sid, v) - 0.2)


# ---------------------------------------------------------------- the graphics

def graphics(ctx):
    P = ctx.prod
    C = lambda name, **kw: E.Clip(P, name, **kw)
    at = ctx.at
    rows = E2.rows_shot
    weight = E1.scale_overlay
    card = G.card_shot
    num = E4.number_shot
    stack = E1.stacked_words_shot
    shots = {}

    def handoff(sid, phrase):
        """When the second card of a two-card shot takes over: the narration time, less the delay
        build() puts before the whole card shot (CARD_AT), so it lands on the words."""
        return max(0.5, at(sid, phrase) - card_at(ctx, sid))

    # COLD OPEN
    shots["S01"] = E.clip_shot(C("consult_wide"), tag=ILL,
                               overlay=E2.lower("Berkeley, California", "SUMMER 1969", 2.4))
    shots["S02"] = card("“…he was going to kill an unnamed girl, readily identifiable as Tatiana, when she returned "
                        "home from spending the summer in Brazil.”", "RECORD", T76A)
    t_no = at("S03", "No one warned")
    shots["S03"] = rows([("AUG 20, 1969", "A threat in therapy (as alleged)"),
                         ("AUG 1969", "Held by campus police; released"),
                         ("OCT 27, 1969", "Tatiana Tarasoff is killed")],
                        [t_no, t_no + 0.9, at("S03", "On October")], label="RECORD", source=T76)
    shots["S04"] = card("“The protective privilege ends where the public peril begins.”", "RECORD",
                        "Justice Mathew Tobriner, Tarasoff v. Regents, July 1, 1976")
    shots["S05"] = card("“…certain to result in a net increase in violence.”", "ARGUMENT",
                        "Justice William Clark, dissenting, 1976")
    shots["S06"] = G.seq((num("1 IN 20", "VIOLENT CRIMES COMMITTED BY PEOPLE WITH SEVERE MENTAL ILLNESS",
                              "Sweden, national registers, 13 years", "Fazel & Grann, Am J Psychiatry, 2006",
                              colour=G.BRASS, at=at("S06", "violent crimes", offset=-1.0)), at("S06", "In one large")),
                         (num("11×", "MORE LIKELY THAN OTHERS TO BE VICTIMS OF VIOLENT CRIME", "Chicago, 936 patients",
                              "Teplin et al., Arch Gen Psychiatry, 2005", colour=G.BRASS, at=0.6), 1))
    shots["S07"] = E.clip_shot(C("scale_empty"), tag=None)
    shots["S08"] = G.words_shot("We'll give you a verdict, and tell you how sure we are.", size=64,
                                emphasis={"how", "sure"}, per_word=0.3, start=0.2)  # build() cuts to it
    shots["S09"] = G.title_shot("TARASOFF", "Should a therapist break a patient's confidence to warn someone in "
                                "danger?", "WEIGHT OF EVIDENCE · CASE 10")

    # I. THE THREAT
    shots["S10"] = G.title_shot("I · THE THREAT")
    shots["S11"] = rows([("FALL 1968", "They meet at a folk-dance class"),
                         ("LATE 1968", "She tells him she isn't interested")],
                        [at("S11", "In the fall"), at("S11", "she told him")], label="RECORD", source=POD)
    shots["S12"] = card("“…tape recorded various of their conversations in an attempt to ascertain why she did not "
                        "love him.”", "RECORD", POD)
    shots["S13"] = card("“…readily identifiable as Tatiana…”", "RECORD", T76A)
    shots["S14"] = rows([("THE PSYCHOLOGIST", "Believes the threat"),
                         ("TWO PSYCHIATRISTS", "Agree: commit him for observation"),
                         ("THE CAMPUS POLICE", "Asked to pick him up")],
                        [at("S14", "took it seriously"), at("S14", "two psychiatrists"), at("S14", "told the campus")],
                        label="RECORD", source=T76A)
    shots["S15"] = card("“…satisfied that Poddar was rational, released him on his promise to stay away from "
                        "Tatiana.”", "RECORD", T76A)
    shots["S16"] = E4.footnote(card("“…‘ordered no action to place Prosenjit Poddar in 72-hour treatment and "
                                    "evaluation facility.’”", "RECORD",
                                    "Her parents' complaint, as quoted in " + T76),
                               "AS ALLEGED · NEVER TESTED AT TRIAL", 1.2)
    shots["S17"] = E2.big_words("OCTOBER 27, 1969", 96)
    shots["S18"] = rows([("TRIAL", "Second-degree murder; the jury finds him sane"),
                         ("FEB 7, 1974", "Conviction reversed: the jury wasn't properly instructed"),
                         ("AFTER", "Never retried; returned to India")],
                        [at("S18", "A jury convicted"), at("S18", "In 1974"), at("S18", "The state never")],
                        label="RECORD", source=POD)
    shots["S19"] = E.clip_shot(C("scale_tip_left"), tag=None,
                               overlay=weight("EVIDENCE · A THREAT, A FAILED HOLD, AND A FAMILY NEVER TOLD"))

    # II. THE RULING
    shots["S20"] = G.title_shot("II · THE RULING")
    t_w = at("S21", "or warned them")
    shots["S21"] = rows([(None, "FAILURE TO DETAIN"), (None, "FAILURE TO WARN"),
                         (None, "ABANDONMENT OF A DANGEROUS PATIENT")],
                        [at("S21", "should have held"), t_w, t_w + 1.0], label="RECORD",
                        source=T76 + " (her parents' claims)")
    shots["S22"] = rows([("DEC 23, 1974", "“A duty to warn” (vacated)"),
                         ("1975", "Rehearing; the profession objects"),
                         ("JULY 1, 1976", "“A duty to protect”")],
                        [at("S22", "In December"), at("S22", "Then it agreed"),
                         at("S22", "predict it", end=True) + 0.2],
                        label="RECORD", source="Tarasoff v. Regents, 1974 and 1976")
    shots["S23"] = card("“When a therapist determines, or pursuant to the standards of his profession should "
                        "determine, that his patient presents a serious danger of violence to another, he incurs an "
                        "obligation to use reasonable care to protect the intended victim against such danger.”",
                        "RECORD", T76)
    t_pr = handoff("S24", "And he answered")
    shots["S24"] = G.seq((card("“…the public policy favoring protection of the confidential character of "
                               "patient-psychotherapist communications must yield to the extent to which disclosure "
                               "is essential to avert danger to others.”", "RECORD", TOB), t_pr),
                         (card("“The risk that unnecessary warnings may be given is a reasonable price to pay for the "
                               "lives of possible victims that may be saved.”", "RECORD", TOB), 1))
    # rows in the order the narration takes them (the script lists the parents' row last)
    t_st = at("S25", "The case was reportedly")
    shots["S25"] = G.seq((rows([("IT DID NOT", "Find anyone liable"), ("IT DID", "Let her parents' case go forward"),
                                ("IT DID NOT", "Give the police a duty")],
                               [at("S25", "It found no one"), at("S25", "It ruled that"),
                                at("S25", "and that the police")], label="RECORD", source=T76), t_st),
                         (card("The case was reportedly settled out of court. No amount has been made public.",
                               "INFERENCE", "Psychiatric Times, 2009 · Orthopedics Today, 2013"), 1))
    shots["S26"] = card("“The majority's expansion of that rule will take us from the world of reality into the "
                        "wonderland of clairvoyance.”", "ARGUMENT",
                        "Justice Stanley Mosk, concurring and dissenting, 1976")
    t_cl = handoff("S27", "The new duty")
    shots["S27"] = G.seq((card("“…the very practice of psychiatry vitally depends upon the reputation in the community "
                               "that the psychiatrist will not tell.”", "ARGUMENT",
                               "Ralph Slovenko, quoted by Justice Clark, dissenting, 1976"), t_cl),
                         (card("“…certain to result in a net increase in violence.”", "ARGUMENT",
                               "Justice William Clark, dissenting, 1976"), 1))
    shots["S28"] = E.clip_shot(C("scale_tip_right"), tag=None,
                               overlay=weight("EVIDENCE · A DUTY TO STRANGERS, ON FACTS NO COURT EVER TESTED"))

    # III. THE PREDICTION
    shots["S29"] = G.title_shot("III · THE PREDICTION")
    t_kill = at("S30", "of whom a hundred")
    t_catch, t_flag = at("S30", "It catches"), at("S30", "It also flags")
    shots["S30"] = G.dots_shot(
        100000,
        [dict(count=100, at=t_kill, colour=G.BRASS, size=7),
         dict(count=4995, at=t_flag, colour=G.DIM, size=0, ring=G.DIM, ring_r=5, ring_w=1, reveal=1.6),
         dict(count=95, within=0, at=t_catch, colour=G.BRASS, size=0, ring=G.INK, ring_r=8)],
        header="AN IMAGINARY TEST · 100,000 PEOPLE",
        legend=[("100 WOULD KILL · 95 CAUGHT", G.BRASS, t_catch),
                ("4,995 FLAGGED · NEVER WOULD", G.INK, t_flag + 0.6)],
        source="Comment quoted in Thompson v. County of Alameda, 1980", field_at=0.8)
    shots["S31"] = E4.bars_shot("VIOLENT WITHIN SIX MONTHS",
                                [("Predicted violent", 53, G.BRASS, at("S31", "of those clinicians", offset=-0.8)),
                                 ("Not predicted", 36, G.DIM, at("S31", "So were"))],
                                "Lidz, Mulvey & Gardner, JAMA, 1993")
    shots["S32"] = G.seq((num("41%", "FLAGGED HIGH RISK WHO WENT ON TO BE VIOLENT", "median · 73 samples, 24,827 people",
                              "Fazel et al., BMJ, 2012", colour=G.BRASS, at=at("S32", "a median")),
                          at("S32", "People rated low")),
                         (num("91%", "RATED LOW RISK WHO DID NOT", "median · 73 samples, 24,827 people",
                              "Fazel et al., BMJ, 2012", colour=G.DIM, at=0.5), 1))
    shots["S33"] = G.words_shot("HE SAID WHO. HE SAID WHAT.", size=78, per_word=0.35,
                                start=at("S33", "He said who"))
    shots["S34"] = card("“…these findings do not hold up in research with actual therapy patients…”", "RECORD",
                        "Roback & Shelton, review, 1995")
    shots["S35"] = rows([("ALMOST HALF", "Of residents had issued a warning"),
                         ("MOST", "Said it had little effect on therapy, or helped"),
                         ("~3 IN 4", "Of people reached already knew")],
                        [at("S35", "almost half"), at("S35", "Most said"), at("S35", "And in almost")],
                        label="RECORD", source="Binder & McNiel, Psychiatric Services, 1996 · 46 residents, San Francisco")
    shots["S36"] = E.clip_shot(C("scale_tip_left"), tag=None,
                               overlay=weight("EVIDENCE · PREDICTION IS WEAK. HERE, IT WASN'T NEEDED."))

    # IV. THE RULES
    shots["S37"] = G.title_shot("IV · THE RULES")
    shots["S38"] = card("“…a serious threat of physical violence against a reasonably identifiable victim or "
                        "victims.”", "RECORD", "Cal. Civ. Code § 43.92 (1985; amended 2012)")
    shots["S39"] = rows([("1983", "A veterans' hospital is liable: the doctors never got his past records"),
                         ("2004", "A threat told by a patient's family counts too")],
                        [at("S39", "In 1983"), at("S39", "And in 2004")], label="RECORD",
                        source="Jablonski v. United States, 9th Cir. 1983 · Ewing v. Goldstein, Cal. Ct. App. 2004")
    s40 = rows([("MUST", "23 states by statute, 10 by court ruling"), ("MAY", "11 states"), ("SILENT", "6 states")],
               [at("S40", "Some states require"), at("S40", "Others only allow"), at("S40", "A few say")],
               label="RECORD", source="Johnson, Persad & Sisti, JAAPL, 2014 (laws as of 2012)")

    def s40_note(t, dur):  # the caveat the script puts under the source
        img = s40(t, dur)
        G.paste_alpha(img, G.text_layer("Counts differ by method and year", G.MONO(22), fill=G.DIM), (220, G.H - 108),
                      G.fade(t, dur, 0.4, 0.5))
        return img
    shots["S40"] = s40_note
    shots["S41"] = card("“A covered entity may … use or disclose protected health information, if the covered entity, "
                        "in good faith, believes the use or disclosure … is necessary to prevent or lessen a serious "
                        "and imminent threat to the health or safety of a person or the public…”", "RECORD",
                        "45 C.F.R. § 164.512(j)")
    shots["S42"] = num("+5%", "HOMICIDES WHERE WARNINGS WERE MADE MANDATORY", "one study · observational · not replicated",
                       "Griffin Edwards, Journal of Law and Economics, 2014", colour=G.BRASS,
                       at=at("S42", "homicides rose"))
    shots["S43"] = card("“…is entitled to take such steps as are reasonable in all the circumstances to communicate "
                        "the grounds of his concern to the responsible authorities.”", "RECORD",
                        "Lord Justice Bingham, W v Egdell, Court of Appeal, 1989")
    shots["S44"] = E.clip_shot(C("scale_tip_right"), tag=None,
                               overlay=weight("EVIDENCE · EVERYONE SAYS MAY. NO ONE AGREES ON MUST."))

    # V. THE VERDICT
    shots["S45"] = G.title_shot("V · THE VERDICT")
    shots["S46"] = E.clip_shot(C("scale_tip_left"), tag=None,
                               overlay=weight("THE STRONGEST CASE: SILENCE HAS A VICTIM WITH A NAME"))
    shots["S47"] = E.clip_shot(C("scale_tip_right"), tag=None,
                               overlay=weight("THE STRONGEST CASE: DON'T MAKE SILENCE A LAWSUIT"))
    shots["S48"] = G.verdict_shot("On the facts as her parents alleged them: once the clinicians judged him dangerous "
                                  "enough to hold, and the hold failed, someone should have made sure Tatiana or her "
                                  "family knew.", 80,
                                  "Evidence that she or her family already knew of the threat, or that a warning would "
                                  "have made an attack more likely.",
                                  meter_at=at("S48", "Our confidence"), change_at=at("S48", "What would change"),
                                  kicker="BERKELEY, 1969")
    shots["S49"] = G.verdict_shot("A legal duty to protect, not a duty to warn: when a patient makes a serious threat "
                                  "against an identifiable person, the therapist must act, and a warning is one way to "
                                  "do it.", 70,
                                  "A replicated study showing that states with the duty have more violence, or fewer "
                                  "people seeking treatment, than states that only permit disclosure.",
                                  meter_at=at("S49", "Our confidence"), change_at=at("S49", "What would change"),
                                  kicker="THE RULE")
    shots["S50"] = G.verdict_shot("Yes, but only for a serious threat against someone identifiable, only when nothing "
                                  "less will protect them, and only as much as the danger requires. A narrow exception, "
                                  "not a reporting rule.", 75,
                                  "Good evidence that patients who know about the limit stop telling therapists about "
                                  "the threats that matter.",
                                  meter_at=at("S50", "Our confidence"), change_at=at("S50", "What would change"),
                                  kicker="THE QUESTION")
    shots["S51"] = E.clip_shot(C("scale_level_loaded", start=4), tag=None, fout=1.5)
    shots["S52"] = stack([("NEXT CASE", G.MONO(30, True), G.RED),
                          (NEXT_NAME, G.SANS(58, "SemiBold"), G.INK),
                          (NEXT_Q, G.SERIF_I(46), G.DIM)],
                         [0.3, at("S52", NEXT_AT[0]), at("S52", NEXT_AT[1])])
    shots["S53"] = E1.endcard_shot()
    return shots


# ---------------------------------------------------------------- the footage under them

def build(ctx):
    P = ctx.prod
    at = ctx.at
    shots = graphics(ctx)
    old = dict(shots)

    def B(*items, **kw):
        return F.broll(P, list(items), tags=TAGS, **kw)

    def Bq(*items):  # footage for under a graphic: over() stamps the tag
        return B(*items, stamp=False)

    def under(sid, *items, clear=0.0):
        """The shot's own graphic over footage; the footage plays clean until `clear`, and the graphic
        (its label and source line too) is held back until then, so nothing sits on clean footage."""
        g = F.reveal(old[sid], clear - 0.2) if clear > 0.5 else old[sid]
        return F.over(Bq(*items), g, clear_until=clear)

    def card_after(sid, *items):
        """A card shot whose card lands CARD_AT[sid] in, over footage that plays clean until then."""
        d = card_at(ctx, sid)
        return F.over(Bq(*items), F.delay(old[sid], d), clear_until=d)

    lower = E2.lower
    weight = E1.scale_overlay

    # ------------------------------------------------------------ COLD OPEN
    c1 = at("S01", "tells his therapist")
    shots["S01"] = B(("ai_campus_night", c1), "consult_wide",
                     overlay=lower("Berkeley, California", "SUMMER 1969", 2.4))
    shots["S02"] = card_after("S02", ("consult_wide", 6), ("consult_push", 9), "consult_chair")
    c1 = at("S03", "No one warned")
    shots["S03"] = under("S03", ("ai_bay_dusk", 5.0), "desk_blank_pen", clear=c1)
    shots["S04"] = card_after("S04", ("ai_ca_court", 5), ("desk_t76_stack", 7), "desk_t76")
    shots["S05"] = card_after("S05", ("court_gallery", 7), "court_bench")
    c1 = at("S06", "People with severe")
    shots["S06"] = under("S06", ("ai_rain_window", c1 + 2), "consult_wide", clear=c1)
    c1 = at("S07", "should the law")
    shots["S07"] = B(("scale_empty", c1), "consult_wide")
    q = [at("S08", p) for p in ("the criminal appeal", "the research on", "At the end")]
    shots["S08"] = G.seq((B(("evidence_shelf", q[0]), ("desk_t76_stack", q[1] - q[0]), "court_gallery"), q[2]),
                         (old["S08"], 1))

    # ------------------------------------------------------------ I. THE THREAT
    c1 = at("S11", "In the fall")
    shots["S11"] = under("S11", ("ai_dance_hall", c1 + 4.5), ("ai_campus_night", 5.5), "ai_dance_hall", clear=c1)
    shots["S12"] = card_after("S12", ("ai_campus_night", 4), "tv_static")
    shots["S13"] = card_after("S13", ("consult_push", 12), "consult_chair")
    c1 = at("S14", "took it seriously")
    shots["S14"] = under("S14", ("ai_hospital_1969", c1 + 4), ("consult_chair", 7), "ai_hospital_1969", clear=c1)
    shots["S15"] = card_after("S15", ("ai_police_car_1969", 3.5, COP), ("ai_campus_night", 5), "ai_hospital_1969")
    shots["S16"] = card_after("S16", ("ai_hospital_1969", 5), "desk_t76_complaint")
    t_date = at("S17", "On October")
    shots["S17"] = G.seq((B(("ai_campus_night", at("S17", "She came back")), "ai_bay_dusk"), t_date),
                         (old["S17"], 1))  # the date on black: nothing shown of what happened
    c1 = at("S18", "A jury convicted")
    shots["S18"] = under("S18", ("court_bench", 9), "court_gallery", clear=c1)

    # ------------------------------------------------------------ II. THE RULING
    c1 = at("S21", "should have held")
    shots["S21"] = under("S21", ("ai_ca_court", c1 + 3), ("court_gallery", 6), "court_push", clear=c1)
    c1 = at("S22", "In December")
    shots["S22"] = under("S22", ("court_push", c1 + 7), ("ai_ca_court", 5), "court_gallery", clear=c1)
    shots["S23"] = card_after("S23", ("ai_ca_court", 5), ("desk_t76_stack", 7), "desk_t76")
    shots["S24"] = card_after("S24", ("desk_t76_pen", 9), "desk_t76")
    c1 = at("S25", "It found no one")
    shots["S25"] = under("S25", ("court_witness", c1 + 7), "court_bench", clear=c1)
    shots["S26"] = card_after("S26", ("court_bench", 9), "court_gallery")
    shots["S27"] = card_after("S27", ("consult_wide", 9), "consult_chair")

    # ------------------------------------------------------------ III. THE PREDICTION
    # S30 (the dots) stays on black: an illustration, tagged ILLUSTRATION · NOT DATA
    c1 = at("S31", "In a 1993")
    shots["S31"] = under("S31", "corridor_b", clear=c1)
    c1 = at("S32", "studies", offset=-1.0)
    shots["S32"] = under("S32", ("evidence_shelf", c1 + 8), "desk_blank_pen", clear=c1)
    c1 = at("S33", "He said who")
    shots["S33"] = under("S33", ("consult_chair", c1 + 6), "consult_wide", clear=c1)
    shots["S34"] = card_after("S34", ("ai_rain_window", 5), ("consult_wide", 8), "ai_rain_window")
    c1 = at("S35", "almost half")
    shots["S35"] = under("S35", "ward_window", clear=c1)

    # ------------------------------------------------------------ IV. THE RULES
    shots["S38"] = card_after("S38", ("ai_ca_court", 5), "desk_civ4392")
    c1, c2 = at("S39", "In 1983"), at("S39", "And in 2004")
    shots["S39"] = under("S39", ("ai_va_hospital", min(c2, c1 + 5.5)), ("court_push", 8), "court_gallery", clear=c1)
    c1 = at("S40", "Some states require")
    shots["S40"] = under("S40", ("book_night", c1 + 10), "court_gallery", clear=c1)
    shots["S41"] = card_after("S41", "desk_hipaa")
    c1 = at("S42", "An economist")
    shots["S42"] = under("S42", ("ai_rain_window", c1 + 3), ("evidence_shelf", 9), "book_night", clear=c1)
    shots["S43"] = card_after("S43", ("ai_london_courts", 5.5), ("court_gallery", 8), "ai_london_courts")

    # ------------------------------------------------------------ V. THE VERDICT: the two strongest cases
    q = [at("S46", p) for p in ("A therapist isn't", "In 1969", "A warning costs", "And when therapists")]
    shots["S46"] = B(("scale_tip_left", q[0]), ("consult_wide", q[1] - q[0]), ("ai_police_car_1969", 3.5, COP),
                     ("consult_chair", max(1.0, q[2] - q[1] - 3.5)), ("desk_t76", q[3] - q[2]), ("scale_tip_left", None, 2.0),
                     overlay=weight("THE STRONGEST CASE: SILENCE HAS A VICTIM WITH A NAME"))
    q = [at("S47", p) for p in ("Therapy works", "Make therapists", "Patients who sense", "Let therapists act")]
    shots["S47"] = B(("scale_tip_right", q[0]), ("consult_wide", q[1] - q[0]), ("ward_window", q[2] - q[1]),
                     ("ai_rain_window", q[3] - q[2]), ("scale_tip_right", None, 2.0),
                     overlay=weight("THE STRONGEST CASE: DON'T MAKE SILENCE A LAWSUIT"))
    return shots


# ---------------------------------------------------------------- sound

def music(ctx):
    return [("S01", "S09", S.cue_open, 2), ("S10", "S19", S.cue_patient, -1), ("S20", "S28", S.cue_law, -1),
            ("S29", "S36", S.cue_science, -2), ("S37", "S44", S.cue_tower, -1), ("S45", "S53", S.cue_verdict, 0)]


def sfx(ctx):
    at = ctx.at
    ev = [("S01", 0.0, S.hum(ctx.dur["S01"], vol=0.025), -18), ("S09", 0.2, S.hit(), -3),
          ("S06", at("S06", "violent crimes", offset=-1.0), S.hit(0.4), -12), ("S17", at("S17", "On October"), S.hit(0.35), -14),
          ("S30", at("S30", "It also flags"), S.marker(), -14), ("S42", at("S42", "homicides rose"), S.hit(0.4), -12)]
    for sid in CARD_AT:
        ev.append((sid, card_at(ctx, sid), S.card_drop(), -10))
    for sid, ph in (("S06", "In one large"), ("S24", "And he answered"), ("S25", "The case was reportedly"),
                    ("S27", "The new duty"), ("S32", "People rated low")):
        ev.append((sid, at(sid, ph), S.card_drop(), -10))
    for sid in ("S19", "S28", "S36", "S44", "S46", "S47"):
        ev.append((sid, 0.3, S.clink(), -11))
    for sid in ("S48", "S49", "S50"):
        ev.append((sid, at(sid, "Our confidence"), S.whoosh(1.4), -12))
    for sid in ("S10", "S20", "S29", "S37", "S45"):
        ev.append((sid, 0.1, S.whoosh(1.6), -10))
    return ev


if __name__ == "__main__":
    E.main(sys.modules[__name__])
