"""Weight of Evidence, Case 11: Frankfurt, 2003 (Germany's shoot-down law). Shot definitions for edit.py,
hybrid look.

    python ep11.py <prod_dir> --stills | --only S02,S13 | --final -j 2

Shot ids, picture notes and research IDs are in episodes/11-frankfurt-2003/script.md.
graphics() lays out the cards, rows, numbers and the verdicts as the script describes; build() puts the
picture under them (FORMAT.md §2): the motor glider, the two jets, the empty cabin and the radar scope
(Blender, generic and unmarked), the desk with § 14 of the 2005 Act in its own words, the courtroom, the
Scale and other sets from earlier cases, and a few Higgsfield clips of real places (anim/ai_*.mp4).

Care rules (research §K): the 2003 man is never named or shown, and there is never a figure in the glider;
nothing from 9/11 (Act I is typed rows over the radar scope); no faces, no passengers, crews, pilots or
soldiers; the jets carry no roundels, codes or badges; Terror is fiction and its vote a TV vote (tagged);
the documents carry only the Act's and the court's own words.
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

OUT_NAME = "weight_of_evidence_case11.mp4"
TITLE = "Weight of Evidence, Case 11: Frankfurt, 2003"

SILENT = {"S10": 6.5, "S11": 3.4, "S17": 3.4, "S23": 3.4, "S33": 3.4, "S41": 3.4, "S49": 20.0}
LEAD = {"S01": 2.0, "S02": 0.6, "S12": 0.8, "S18": 1.0, "S24": 0.8, "S34": 0.8, "S42": 0.6, "S48": 0.8}
PAD = {"S01": 1.0, "S02": 1.4, "S03": 1.8, "S04": 1.8, "S05": 1.8, "S06": 1.8, "S07": 1.8, "S08": 1.2,
       "S09": 1.6, "S12": 1.6, "S13": 1.8, "S14": 1.8, "S15": 1.6, "S16": 1.8, "S18": 1.8, "S19": 1.6,
       "S20": 1.6, "S21": 1.8, "S22": 1.8, "S24": 1.8, "S25": 1.4, "S26": 1.8, "S27": 1.6, "S28": 1.8,
       "S29": 1.6, "S30": 1.8, "S31": 1.8, "S32": 1.8, "S34": 1.8, "S35": 1.6, "S36": 1.8, "S37": 1.8,
       "S38": 1.8, "S39": 1.8, "S40": 1.8, "S42": 1.6, "S43": 1.8, "S44": 3.0, "S45": 3.0, "S46": 3.0,
       "S47": 2.0, "S48": 2.4}
FADE_IN = {"S01": 1.4, "S10": 0.6, "S11": 0.6, "S17": 0.6, "S23": 0.6, "S33": 0.6, "S41": 0.6}
FADE_OUT = {"S08": 0.4, "S09": 1.0, "S16": 1.2, "S22": 1.2, "S32": 1.2, "S40": 1.2, "S47": 1.5, "S49": 1.5}
CHAPTERS = [("S01", "Frankfurt, 2003"), ("S11", "I. The order"), ("S17", "II. The law"),
            ("S23", "III. The ruling"), ("S33", "IV. Anyway"), ("S41", "V. The verdict"), ("S48", "Next case")]

J06 = "Federal Constitutional Court, 1 BvR 357/05, 2006"
COMM = "9/11 Commission Report, ch. 1"

# Case 12 teaser card (S48)
NEXT_NAME = "FRANKFURT · 2002"
NEXT_Q = "Should police ever threaten torture to save a life?"
NEXT_AT = ("Frankfurt, 2002", "Should police")

# honesty tag per clip (generated ai_* clips get "ILLUSTRATIVE · AI-GENERATED" from footage.py; the Scale none)
ILL = "ILLUSTRATIVE"
DOC = "RECONSTRUCTION · TEXT FROM BGBl. I 2005 S. 78"
TAGS = {"desk_luftsig14": DOC, "desk_luftsig14_stack": DOC, "tv_static": "FICTION · TV VOTE"}
for _c in ("glider_far", "glider_close", "glider_alone", "jets_pair", "jets_close", "jets_pass", "cabin_aisle",
           "cabin_back", "court_bench", "court_witness", "evidence_shelf"):
    TAGS[_c] = ILL
for _c in ("radar_push", "radar_face", "radar_room"):
    TAGS[_c] = "ILLUSTRATION"

# when each card lands: card_after() delays (footage plays clean first). Seconds, or a phrase in the shot.
CARD_AT = {"S03": 2.5, "S05": "One clause", "S06": 3.0, "S12": "America's air defenders", "S15": "worked out that",
           "S18": 3.0, "S21": "The Greens later", "S26": "If the state kills", "S27": "The pilots' association",
           "S29": "Shooting down a plane", "S31": "There was no need", "S34": 3.0, "S39": 3.0}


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

    # COLD OPEN
    shots["S01"] = E.clip_shot(C("glider_far"), tag=ILL,
                               overlay=E2.lower("Frankfurt am Main", "SUNDAY, JANUARY 5, 2003", 2.4))
    t_ecb = at("S02", "and threatens to crash")
    shots["S02"] = rows([("JAN 5, 2003", "A motor glider is taken at gunpoint"),
                         ("OVER THE CITY", "A threat to crash into the European Central Bank"),
                         ("OVERHEAD", "A police helicopter and two air force jets")],
                        [t_ecb - 0.9, t_ecb, at("S02", "A police helicopter")], label="RECORD", source=J06 + ", ¶3")
    shots["S03"] = card("“About half an hour after the hijacking began, it became clear that the hijacker was a "
                        "confused individual acting alone.”", "RECORD", J06)
    shots["S04"] = E.clip_shot(C("cabin_aisle"), tag=ILL)
    shots["S05"] = card("“…if, based on the circumstances of the case, it must be assumed that the aircraft is to be "
                        "used to destroy human lives and the direct use of force is the only means to avert this "
                        "present danger.”", "RECORD", "Aviation Security Act, § 14(3), 2005 (the court's translation)")
    shots["S06"] = card("“…it is inconceivable … that innocent people in a hopeless situation – like the crew and "
                        "passengers of a hijacked plane – could be deliberately killed on the basis of a statutory "
                        "authorisation…”", "RECORD", "Federal Constitutional Court, Feb 15, 2006, ¶130")
    shots["S07"] = num("86.9%", "VOTED TO ACQUIT A FICTIONAL PILOT", "Germany · 609,000 votes · a TV vote, not a poll",
                       "ARD, ORF, dpa, Oct 17, 2016", colour=G.BRASS, label="INFERENCE",
                       at=at("S07", "nearly eighty-seven"))
    shots["S08"] = E.clip_shot(C("scale_empty"), tag=None)
    shots["S09"] = G.words_shot("We'll give you a verdict, and tell you how sure we are.", size=64,
                                emphasis={"how", "sure"}, per_word=0.3, start=0.2)  # build() cuts to it
    shots["S10"] = G.title_shot("FRANKFURT · 2003", "Should a state kill innocent people to save more?",
                                "WEIGHT OF EVIDENCE · CASE 11")

    # I. THE ORDER
    shots["S11"] = G.title_shot("I · THE ORDER")
    shots["S12"] = card("“Prior to 9/11, it was understood that an order to shoot down a commercial aircraft would "
                        "have to be issued by the National Command Authority…”", "RECORD", COMM)
    shots["S13"] = rows([("8:42", "United 93 leaves Newark"), ("9:28", "The hijackers attack"),
                         ("10:03", "The plane crashes in a field in Pennsylvania")],
                        [at("S13", "left Newark"), at("S13", "The hijackers attacked"), at("S13", "the plane crashed")],
                        label="RECORD", source=COMM)
    shots["S14"] = rows([("10:10–10:15", "The vice president authorizes fighters to engage"),
                         ("10:18", "He calls the president"),
                         ("10:31", "The authority first reaches the air defense sector")],
                        [at("S14", "and authorized fighters"), at("S14", "He said he was"),
                         at("S14", "The authority didn't")], label="RECORD", source=COMM)
    shots["S15"] = card("“…would have had from 6 to 16 minutes to locate the flight, receive authorization to shoot "
                        "it down, and communicate the order to the pilots…”", "RECORD", COMM)
    shots["S16"] = E.clip_shot(C("scale_tip_left"), tag=None,
                               overlay=weight("EVIDENCE · THE ONE REAL ORDER CAME AFTER THE PLANE WAS DOWN"))

    # II. THE LAW
    shots["S17"] = G.title_shot("II · THE LAW")
    shots["S18"] = card("„Anlass für die Gesetzgebung waren die Vorfälle des 11. September 2001 und der Irrflug eines "
                        "Sportflugzeugs in Frankfurt am Main am 5. Januar 2003.“", "RECORD",
                        "Federal Constitutional Court, hearing notice, 2005 (our translation)",
                        translation="“The occasion for the legislation was the events of 11 September 2001 and the "
                        "stray flight of a sports plane in Frankfurt am Main on 5 January 2003.”")
    shots["S19"] = rows([("CHECK", "Identify the aircraft"), ("WARN", "Signal, force it away, force it to land"),
                         ("THREATEN", "Warning shots"), ("SHOOT", "Only on the defence minister's order")],
                        [at("S19", "first check"), at("S19", "try to warn"), at("S19", "threaten force"),
                         at("S19", "Only if the plane")], label="RECORD", source="Aviation Security Act §§ 14–15, 2005")
    shots["S20"] = num("303", "VOTES TO OVERRIDE THE BUNDESRAT · SEPT 24, 2004", "301 needed · 278 against",
                       "Bundestag plenary record 15/127", colour=G.BRASS, at=at("S20", "overrode it"))
    shots["S21"] = card("„…unter der Prämisse … dass der Abschuss eines Passagierflugzeugs nicht erlaubt werde, wenn "
                        "damit die Tötung Unbeteiligter verbunden sei.“", "RECORD",
                        "The Greens' group, as summarized in 1 BvR 357/05 (our translation)",
                        translation="“…on the premise that shooting down a passenger plane would not be allowed if it "
                        "meant killing uninvolved people.”")
    shots["S22"] = E.clip_shot(C("scale_tip_right"), tag=None,
                               overlay=weight("EVIDENCE · A LAW FOR THE WORST CASE, PASSED BY TWO VOTES AND READ TWO WAYS"))

    # III. THE RULING
    shots["S23"] = G.title_shot("III · THE RULING")
    t_hirsch = at("S24", "A year before")
    shots["S24"] = G.seq((rows([("FOUR", "Lawyers"), ("ONE", "Patent attorney"), ("ONE", "Airline captain")],
                               [at("S24", "four lawyers"), at("S24", "a patent attorney"), at("S24", "an airline captain")],
                               label="RECORD", source="Federal Constitutional Court, press release, 2006"), t_hirsch),
                         (card("„Kein Rechtsstaat hat es bisher gewagt, seiner Polizei oder seinen Soldaten zu erlauben, "
                               "auf Verdacht hin die Opfer eines Verbrechens in wohlmeinender Absicht zu erschießen.“",
                               "ARGUMENT", "Burkhard Hirsch, quoted in the Bundestag, 2004 (our translation)",
                               translation="“No state under the rule of law has ever dared to allow its police or its "
                               "soldiers to shoot the victims of a crime, on suspicion, with good intentions.”"), 1))
    shots["S25"] = rows([("ONE", "The federal government had no power to deploy the military this way"),
                         ("TWO", "Killing the passengers violates their right to life and their human dignity")],
                        [at("S25", "The first was"), at("S25", "The second was")], label="RECORD",
                        source="1 BvR 357/05, Feb 15, 2006")
    shots["S26"] = card("“They are objectified and deprived of their rights, given that they are killed as a means to "
                        "save others…”", "RECORD", "Federal Constitutional Court, 2006, ¶124")
    shots["S27"] = card("“…the order to shoot will be given too early and on the basis of uncertain facts…”", "RECORD",
                        "1 BvR 357/05, ¶127, summarizing Vereinigung Cockpit (pilots)")
    shots["S28"] = rows([("“THEY CONSENTED”", "An entirely preposterous fiction"),
                         ("“THEY'LL DIE ANYWAY”", "The same protection, however long they have left"),
                         ("“PART OF THE WEAPON”", "A blatant denial of the human quality of the victims")],
                        [at("S28", "That passengers consent"), at("S28", "That they're doomed"),
                         at("S28", "That they're part")], label="RECORD", source="1 BvR 357/05, ¶¶131–134")
    shots["S29"] = card("“…insofar as the direct use of force is directed against an unmanned aircraft or exclusively "
                        "against persons who intend to use the aircraft as a weapon to destroy human lives on the "
                        "ground.”", "RECORD", "Federal Constitutional Court, 2006, ¶140")
    shots["S30"] = E.clip_shot(C("glider_alone"), tag=ILL)
    shots["S31"] = card("“There is no need to decide here how an order to shoot down an aircraft that was "
                        "nevertheless made and carried out is to be assessed under criminal law.”", "RECORD",
                        "Federal Constitutional Court, 2006, ¶130")
    shots["S32"] = E.clip_shot(C("scale_tip_left"), tag=None,
                               overlay=weight("EVIDENCE · NO LAW MAY ORDER THE PASSENGERS KILLED. THE REST IS OPEN"))

    # IV. ANYWAY
    shots["S33"] = G.title_shot("IV · ANYWAY")
    shots["S34"] = card("„Wenn es kein anderes Mittel gibt, würde ich den Abschussbefehl geben, um unsere Bürger zu "
                        "schützen.“", "ARGUMENT",
                        "Franz Josef Jung, Focus, Sept 2007, via agencies (our translation)",
                        translation="“If there is no other means, I would give the order to shoot, to protect our "
                        "citizens.”")
    shots["S35"] = rows([("PETER STRUCK", "“A planned breach of the constitution”"),
                         ("BERNHARD GERTZ", "Pilots should refuse: in law, it's manslaughter"),
                         ("THE GOVERNMENT, 2008", "No soldiers were asked how they'd act")],
                        [at("S35", "who'd been defence"), at("S35", "The head of"), at("S35", "His own government")],
                        label="INFERENCE",
                        source="dpa via Tagesspiegel, Sept 2007 (as reported) · Bundestag paper 16/7738, 2008 (record)")
    shots["S36"] = rows([("2012", "Military weapons allowed in a true catastrophe, as a last resort"),
                         ("2017", "The void shoot-down clause is deleted"),
                         ("2026", "The armed forces may shoot down drones")],
                        [at("S36", "In 2012"), at("S36", "The void clause"), at("S36", "gave the armed")],
                        label="RECORD", source="BVerfG 2 PBvU 1/11 (2012) · Aviation Security Act, as amended 2017 and 2026")
    shots["S37"] = num("10", "TERROR ALERTS OVER SUSPICIOUS AIRCRAFT IN GERMAN AIRSPACE",
                       "Sept 2001 – Sept 2018 · each over within an hour",
                       "Federal government answer, via dpa, Sept 2018", colour=G.BRASS, label="INFERENCE",
                       at=at("S37", "ten times"))
    shots["S38"] = rows([("164", "On the plane, in the play"), ("70,000", "In the stadium, in the play"),
                         ("86.9%", "Of 609,000 TV votes: not guilty")],
                        [at("S38", "a hundred and sixty-four"), at("S38", "seventy thousand in"),
                         at("S38", "In Germany, eighty-six")], label="INFERENCE", source="ORF, dpa, Oct 2016")
    shots["S39"] = card("„In unserem Fall hieße das: Abschuss und anschließend lebenslänglich ins Gefängnis.“ … "
                        "„Völlig zu Recht.“", "ARGUMENT",
                        "Ferdinand von Schirach, to Bild, 2016, as quoted (our translation)",
                        translation="“In our case that would mean: shoot it down, and then life in prison.” … "
                        "“Quite rightly.”")
    shots["S40"] = E.clip_shot(C("scale_tip_right"), tag=None,
                               overlay=weight("EVIDENCE · THE EMERGENCY HAS NEVER COME. THE VOTERS SIDE WITH THE PILOT"))

    # V. THE VERDICT
    shots["S41"] = G.title_shot("V · THE VERDICT")
    shots["S42"] = E.clip_shot(C("scale_tip_left"), tag=None,
                               overlay=weight("THE STRONGEST CASE: SAVE THE ONES YOU STILL CAN"))
    shots["S43"] = E.clip_shot(C("scale_tip_right"), tag=None,
                               overlay=weight("THE STRONGEST CASE: THE STATE MAY NOT COUNT HEADS"))
    shots["S44"] = G.verdict_shot("No. A lone, confused man in a light glider over a city: firing could only have made "
                                  "it worse.", 95,
                                  "Evidence that the authorities had real reason, at the time, to fear explosives or "
                                  "mass harm. We found none.",
                                  meter_at=at("S44", "Our confidence"), change_at=at("S44", "What would change"),
                                  kicker="FRANKFURT, 2003")
    shots["S45"] = G.verdict_shot("No. A law that authorizes killing hostages in advance makes them a calculation before "
                                  "anyone knows the facts, and in the real cases we know, the facts came late or wrong.",
                                  75,
                                  "A real case where a lawful, timely order on reliable information would have saved "
                                  "many lives, or proof that a narrow rule can work in the minutes available.",
                                  meter_at=at("S45", "Our confidence"), change_at=at("S45", "What would change"),
                                  kicker="THE LAW")
    shots["S46"] = G.verdict_shot("The state should not claim that right. If the passengers truly can't be saved and "
                                  "thousands truly can, the person who fires may deserve to be excused, but a court "
                                  "should decide that afterwards, not a law in advance.", 60,
                                  "A convincing account of how being excused afterwards differs, for the passengers, "
                                  "from being authorized before.",
                                  meter_at=at("S46", "Our confidence"), change_at=at("S46", "What would change"),
                                  kicker="THE QUESTION")
    shots["S47"] = E.clip_shot(C("scale_level_loaded", start=4), tag=None, fout=1.5)
    shots["S48"] = stack([("NEXT CASE", G.MONO(30, True), G.RED),
                          (NEXT_NAME, G.SANS(58, "SemiBold"), G.INK),
                          (NEXT_Q, G.SERIF_I(46), G.DIM)],
                         [0.3, at("S48", NEXT_AT[0]), at("S48", NEXT_AT[1])])
    shots["S49"] = E1.endcard_shot()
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
    shots["S01"] = B(("ai_airfield_winter", 5.0), "glider_far",
                     overlay=lower("Frankfurt am Main", "SUNDAY, JANUARY 5, 2003", 2.4))
    c1, c2 = at("S02", "and threatens to crash") - 1.1, at("S02", "Police clear")
    shots["S02"] = under("S02", ("ai_frankfurt_towers", 5.0), ("glider_close", max(1.0, c2 - 5.0)),
                         ("ai_station_hall", 5.0), "ai_airport_dusk", clear=c1)
    t_land = at("S03", "After more than two hours")
    shots["S03"] = G.seq((card_after("S03", "glider_far"), t_land),
                         (B(("ai_airport_dusk", 5.0), "court_bench", fin=0.01), 1))
    shots["S04"] = B("cabin_aisle")
    shots["S05"] = card_after("S05", ("desk_luftsig14_stack", 5.0), "desk_luftsig14")
    shots["S06"] = card_after("S06", ("ai_karlsruhe_court", 5.0), "court_bench")
    c1 = at("S07", "Viewers were asked")
    shots["S07"] = under("S07", ("ai_stadium_night", min(5.0, c1 + 1.0)), "tv_static", clear=c1)
    shots["S08"] = B(("scale_empty", at("S08", "And if the law")), "jets_pair")
    q = [at("S09", p) for p in ("the law and", "and what Germany", "At the end")]
    shots["S09"] = G.seq((B(("evidence_shelf", q[0]), ("radar_push", q[1] - q[0]), "desk_luftsig14_stack"), q[2]),
                         (old["S09"], 1))

    # ------------------------------------------------------------ I. THE ORDER
    shots["S12"] = card_after("S12", ("radar_room", 6.0), "radar_push")
    shots["S13"] = under("S13", "radar_face", clear=at("S13", "left Newark"))
    shots["S14"] = under("S14", ("radar_room", 8.0), "radar_push", clear=at("S14", "and authorized fighters"))
    shots["S15"] = card_after("S15", ("jets_pass", 8.0), "jets_pair")

    # ------------------------------------------------------------ II. THE LAW
    shots["S18"] = card_after("S18", ("ai_bundestag_dome", 5.0), "desk_luftsig14_stack")
    shots["S19"] = under("S19", ("jets_close", 10.0), "jets_pair", clear=at("S19", "first check"))
    c1 = at("S20", "In September")
    shots["S20"] = under("S20", ("ai_bundestag_dome", 5.0), "desk_luftsig14", clear=c1)
    shots["S21"] = card_after("S21", ("ai_bundestag_dome", 5.0), "court_bench")

    # ------------------------------------------------------------ III. THE RULING
    shots["S24"] = under("S24", ("ai_karlsruhe_court", 5.0), ("court_bench", 9.0), "evidence_shelf",
                         clear=at("S24", "four lawyers"))
    shots["S25"] = under("S25", ("court_bench", 9.0), "court_witness", clear=at("S25", "The first was"))
    shots["S26"] = card_after("S26", ("cabin_back", 7.0), "cabin_aisle")
    shots["S27"] = card_after("S27", ("radar_room", 6.0), "radar_face")
    shots["S28"] = under("S28", ("court_witness", 10.0), "court_bench", clear=at("S28", "That passengers consent"))
    shots["S29"] = card_after("S29", ("jets_pass", 8.0), "jets_close")
    c1 = at("S30", "The city's fire chief")
    shots["S30"] = B(("glider_alone", c1), ("ai_frankfurt_towers", 5.0), "glider_far")
    shots["S31"] = card_after("S31", ("court_bench", 7.0), "court_witness")

    # ------------------------------------------------------------ IV. ANYWAY
    shots["S34"] = card_after("S34", ("ai_bundestag_dome", 5.0), "jets_pair")
    shots["S35"] = under("S35", ("jets_close", 10.0), ("jets_pass", 8.0), "jets_pair",
                         clear=at("S35", "who'd been defence"))
    shots["S36"] = under("S36", ("ai_karlsruhe_court", 5.0), ("court_bench", 9.0), ("desk_luftsig14", 8.0), "jets_pass",
                         clear=at("S36", "In 2012"))
    c1 = at("S37", "In the seventeen")
    shots["S37"] = under("S37", ("radar_room", c1 + 4.0), "radar_face", clear=c1)
    shots["S38"] = under("S38", ("ai_stadium_night", 5.0), "tv_static", clear=at("S38", "a hundred and sixty-four"))
    shots["S39"] = card_after("S39", "tv_static")

    # ------------------------------------------------------------ V. THE VERDICT: the two strongest cases
    q = [at("S42", p) for p in ("It isn't the state", "If the plane will", "A state that refuses", "Better a law")]
    shots["S42"] = B(("scale_tip_left", q[0]), ("jets_pair", q[1] - q[0]), ("ai_frankfurt_towers", 5.0),
                     ("jets_close", max(1.0, q[3] - q[1] - 5.0)), ("desk_luftsig14", 7.0), ("scale_tip_left", None, 2.0),
                     overlay=weight("THE STRONGEST CASE: SAVE THE ONES YOU STILL CAN"))
    q = [at("S43", p) for p in ("A state may not", "And the certainty", "The one German case", "A law written")]
    shots["S43"] = B(("scale_tip_right", q[0]), ("cabin_aisle", q[1] - q[0]), ("radar_face", q[2] - q[1]),
                     ("glider_alone", q[3] - q[2]), ("cabin_back", 6.0), ("scale_tip_right", None, 2.0),
                     overlay=weight("THE STRONGEST CASE: THE STATE MAY NOT COUNT HEADS"))
    return shots


# ---------------------------------------------------------------- sound

def music(ctx):
    return [("S01", "S10", S.cue_open, 2), ("S11", "S16", S.cue_tower, -1), ("S17", "S22", S.cue_law, -1),
            ("S23", "S32", S.cue_science, -2), ("S33", "S40", S.cue_patient, -1), ("S41", "S49", S.cue_verdict, 0)]


def sfx(ctx):
    at = ctx.at
    ev = [("S01", 0.0, S.hum(ctx.dur["S01"], vol=0.025), -18), ("S10", 0.2, S.hit(), -3),
          ("S07", at("S07", "nearly eighty-seven"), S.hit(0.4), -12), ("S20", at("S20", "overrode it"), S.marker(), -14),
          ("S37", at("S37", "ten times"), S.hit(0.4), -12)]
    for sid in ("S12", "S13", "S14", "S27"):
        ev.append((sid, 0.0, S.hum(ctx.dur[sid], vol=0.02), -20))
    for sid in CARD_AT:
        ev.append((sid, card_at(ctx, sid), S.card_drop(), -10))
    ev.append(("S24", at("S24", "A year before"), S.card_drop(), -10))
    for sid in ("S16", "S22", "S32", "S40", "S42", "S43"):
        ev.append((sid, 0.3, S.clink(), -11))
    for sid in ("S44", "S45", "S46"):
        ev.append((sid, at(sid, "Our confidence"), S.whoosh(1.4), -12))
    for sid in ("S11", "S17", "S23", "S33", "S41"):
        ev.append((sid, 0.1, S.whoosh(1.6), -10))
    return ev


if __name__ == "__main__":
    E.main(sys.modules[__name__])
