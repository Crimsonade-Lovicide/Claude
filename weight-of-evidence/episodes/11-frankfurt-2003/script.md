# Case 11: Frankfurt, 2003 (Germany's shoot-down law)

**Question:** Should a state kill innocent people to save more?
**Runtime target:** 17–19 min. Narration about 2,500 words.
**Voice:** the same ElevenLabs voice and model as Cases 01–10.

Every factual line traces to `research.md` (IDs in brackets in the picture notes). Picture
notes name the tool that builds each shot, in the hybrid look (FORMAT.md §2):
- `3D:` Blender scene from `production/scenes.py`
- `AI:` Higgsfield clip (places and objects only; tagged ILLUSTRATIVE · AI-GENERATED; budget 150 credits)
- `GFX:` Pillow graphic from `production/gfx.py` / `production/ep11.py`, laid over the footage named
  with it ("over …"), except act cards, verdict cards, the title, the next-case card and the end card,
  which stay on black.

Narration is the `>` lines only. `production/narration.py` extracts them and applies the
pronunciation table at the bottom.

Care rules for this episode (research §K):
- **The 2003 man is never named and never shown.** He was a confused man acting alone, later found mentally
  ill and not responsible (S03). Never "terrorist", "madman", "lunatic", "crazy pilot". No figure in the
  glider, no cockpit with a person, no TV stills. His n-tv call is paraphrased, not quoted.
- **Frankfurt was not a near-miss terror attack.** No dive at the tower, no "the jets were about to fire",
  no thousands fleeing the towers (it was a Sunday; the thousands were at the station and the opera houses).
  The half-hour line (S03) is always said.
- **The Resnik family.** Judith Resnik is named once (S03); her brother is "her brother", once, no image.
- **No 9/11 imagery.** No towers, no Pentagon, no Shanksville, no people, no cockpit audio, no hijackers'
  words. Act I is typed timelines over the radar scope. United 93's passengers are given one plain sentence:
  they fought back.
- **The ruling is not "the law is gone".** Only the shoot-down clause (§ 14(3)) was voided; a plane with only
  attackers aboard, or no one aboard, is allowed in principle (S29). The court did not say a pilot who fires is
  a murderer; it left that open (S31).
- **Jung:** his "I'd give the order" is a magazine interview quoted by agencies; his claim about pilots was
  denied by his own government (S35). Say both.
- **Terror is fiction**, and its vote was a TV vote, not a poll (S07, S39). No clips from the film: type only.
- **Documents on screen** are typed from the official text and tagged `RECONSTRUCTION · TEXT FROM BGBl. I 2005
  S. 78` or `· TEXT FROM 1 BvR 357/05`. No Bundesgesetzblatt eagle, no court seal.
- **No faces.** No passengers, crew, pilots or soldiers. The jets, the glider and the cabin are Blender,
  generic and unmarked: no registrations, roundels, unit badges or tail codes.

---

## COLD OPEN

### S01 · Frankfurt, 2003
**Picture:** `AI: airfield_winter` A small grass airfield on a grey winter afternoon, a hangar, a windsock, no people, no readable markings; then `3D: glider` a two-seat motor glider in a grey sky, unmarked, no figure visible. Lower third "Frankfurt am Main · Sunday, January 5, 2003". [A1–A4]
> Frankfurt, Germany. A Sunday afternoon in January 2003. At a small airfield southeast of the city, a man threatens the pilot of a club's motor glider with a gun, takes the controls, and takes off alone. Then he heads for the city's banking towers.

### S02 · Over the towers
**Picture:** `AI: frankfurt_towers` The Frankfurt skyline from across the river on an overcast winter afternoon, no aircraft; `GFX: rows` JAN 5, 2003 · A motor glider is taken at gunpoint / OVER THE CITY · A threat to crash into the European Central Bank / OVERHEAD · A police helicopter and two air force jets. Label RECORD. Source "Federal Constitutional Court, 1 BvR 357/05, ¶3". Then `AI: station_hall` a large railway station hall, empty, no signs readable. [A5, A6, A8, A10]
> He circles the skyscrapers, and threatens to crash into the headquarters of the European Central Bank unless he's allowed to make a phone call to the United States. A police helicopter and two air force fighter jets circle with him. Police clear the main railway station, two opera houses and several towers. The airport stops all flights.

### S03 · A confused man, alone
**Picture:** `3D: glider` far off, circling; `GFX: card` RECORD: "About half an hour after the hijacking began, it became clear that the hijacker was a confused individual acting alone." Federal Constitutional Court, 1 BvR 357/05, 2006. Then `AI: airport_dusk` an airport apron at dusk, lights, no aircraft markings readable, no people. [A6, A7, A11, A12, A13]
> Within about half an hour, it's clear he's a confused man acting alone. He says he wants to make a dead astronaut, Judith Resnik, famous. Police psychologists and a phone call with her brother help persuade him to land. After more than two hours, he comes down at the airport and is arrested without a struggle. No one is hurt. A court later found he was mentally ill and not responsible, and sent him to a psychiatric hospital.

### S04 · What if
**Picture:** `3D: cabin` An empty airliner cabin at night, rows of seats, reading lights on, no people; slow push down the aisle. Tag ILLUSTRATIVE. [A9, A14]
> In 2003, there was no law that let anyone shoot at that glider. But Germany was asking a harder question. Sixteen months earlier, hijacked airliners had been flown into buildings in America. What if the next plane over Frankfurt was an airliner, full of passengers?

### S05 · The law
**Picture:** `GFX: card` over `3D: desk doc=luftsig14` (the clause in German on the page) RECORD: "…if, based on the circumstances of the case, it must be assumed that the aircraft is to be used to destroy human lives and the direct use of force is the only means to avert this present danger." Aviation Security Act, § 14(3), 2005 (the court's translation). Tag on the desk: RECONSTRUCTION · TEXT FROM BGBl. I 2005 S. 78. [F6, F8, C8]
> In January 2005, Germany's Aviation Security Act came into force. One clause let the defence minister order the air force to shoot down a hijacked plane, if it was going to be used to kill people and nothing else could stop it. Passengers and all.

### S06 · Void
**Picture:** `AI: karlsruhe_court` Low modern glass-and-steel court pavilions in a park, Karlsruhe, at dusk; no people, no readable lettering; `GFX: card` RECORD: "…it is inconceivable … that innocent people in a hopeless situation – like the crew and passengers of a hijacked plane – could be deliberately killed on the basis of a statutory authorisation…" Federal Constitutional Court, Feb 15, 2006, ¶130. [F10, D3, D7]
> Thirteen months later, Germany's Federal Constitutional Court struck that power down. A state, it said, may not pass a law that lets it deliberately kill the innocent people trapped on a hijacked plane.

### S07 · Not guilty
**Picture:** `GFX: number` over `3D: tv` (Case 07, static) "86.9%" in brass; above, mono "VOTED TO ACQUIT A FICTIONAL PILOT"; below, "Germany · 609,000 votes · a TV vote, not a poll". Source "ARD, ORF, dpa, Oct 17, 2016". Tag FICTION · TV VOTE. [F11, G2, G3, G10]
> Ten years later, German television staged a fictional trial of an air force pilot who shoots down a hijacked airliner anyway, to save a packed stadium. Viewers were asked to decide. Of more than six hundred thousand votes, nearly eighty-seven percent said: not guilty.

### S08 · The question
**Picture:** `3D: scale_empty` The Scale, empty and level; on "the pilot", cut to `3D: jets` two unmarked fighters in cloud at dusk.
> So, should a state kill innocent people to save more? And if the law says no, what about the person who does it anyway?

### S09 · The promise
**Picture:** `GFX: words` over `3D: evidence_shelf` (Case 05) then `3D: desk doc=luftsig14 view=stack`. White words, "how sure" in brass.
> We went through the court's judgment, the law and the debates behind it, the 9/11 Commission's account of the only order we know of to shoot down a hijacked airliner, and what Germany has done since. At the end, we'll give you a verdict, and tell you how sure we are.

### S10 · Title
**Picture:** `GFX: title` WEIGHT OF EVIDENCE · CASE 11 / FRANKFURT · 2003 / *Should a state kill innocent people to save more?* No narration; music hit.

---

## I. THE ORDER

### S11 · Act title
**Picture:** `GFX: title` I · THE ORDER

### S12 · Before
**Picture:** `3D: radar` An air-defence radar scope in a dark room, a slow sweep, a few anonymous returns. Tag ILLUSTRATION. `GFX: card` RECORD: "Prior to 9/11, it was understood that an order to shoot down a commercial aircraft would have to be issued by the National Command Authority…" 9/11 Commission Report, ch. 1. [B1]
> Start with the only time we know of that an order like this was given. Before September the eleventh, 2001, America's air defenders understood that only the president or the secretary of defense could order a passenger plane shot down. And the air defense command hadn't recognized the threat of hijackers using airliners as guided missiles.

### S13 · United 93
**Picture:** `GFX: rows` over `3D: radar` ROWS: 8:42 · United 93 leaves Newark / 9:28 · The hijackers attack / 10:03 · The plane crashes in a field in Pennsylvania. Label RECORD. Source "9/11 Commission Report, ch. 1". No other image. [B2, B3]
> That morning, United Airlines Flight 93 left Newark for San Francisco, with forty passengers and crew aboard besides the hijackers. The hijackers attacked at 9:28. The passengers and crew fought back. At 10:03, the plane crashed into an empty field in Pennsylvania, about twenty minutes' flying time from Washington.

### S14 · The order
**Picture:** `GFX: rows` over `3D: radar` ROWS: 10:10–10:15 · The vice president authorizes fighters to engage / 10:18 · He calls the president / 10:31 · The authority first reaches the air defense sector. Label RECORD. Source "9/11 Commission Report, ch. 1". [B4–B6]
> Sometime between ten past and a quarter past ten, Vice President Dick Cheney was told an aircraft was eighty miles from Washington, and authorized fighters to engage it. He said he was relying on an earlier conversation with President Bush. But the plane they were tracking on a projected course had already crashed. The authority didn't reach the air defense command until 10:31.

### S15 · Six to sixteen minutes
**Picture:** `GFX: card` over `3D: jets` RECORD: "…would have had from 6 to 16 minutes to locate the flight, receive authorization to shoot it down, and communicate the order to the pilots…" 9/11 Commission Report, ch. 1. [B7]
> The 9/11 Commission worked out that if United 93 had flown on, the military would have had between six and sixteen minutes to find it, get the authority to shoot, and pass the order to pilots who didn't know where it was. It called a shoot-down without the vice president's authority unlikely.

### S16 · First weight
**Picture:** `3D: scale_tip_left` The first pan drops. Lower third "EVIDENCE · THE ONE REAL ORDER CAME AFTER THE PLANE WAS DOWN". [§B, B8]
> So, the first weight. The only order we know of to shoot down a hijacked airliner was given minutes after that plane had crashed, against a projection. It reached the chain of command almost half an hour after the crash. And the people on board had already acted for themselves.

---

## II. THE LAW

### S17 · Act title
**Picture:** `GFX: title` II · THE LAW

### S18 · Two events
**Picture:** `AI: bundestag_dome` The glass dome of the Reichstag building in Berlin at dusk, seen from inside, empty, no people; `GFX: card` RECORD (German, with our translation under it): "Anlass für die Gesetzgebung waren die Vorfälle des 11. September 2001 und der Irrflug eines Sportflugzeugs in Frankfurt am Main am 5. Januar 2003." / "The occasion for the legislation was the events of 11 September 2001 and the stray flight of a sports plane in Frankfurt am Main on 5 January 2003." Federal Constitutional Court, hearing notice, 2005 (our translation). [A14, C1]
> Germany's constitutional court later said two events lay behind the new law: September the eleventh, and the glider over Frankfurt. The government's draft said such incidents could be political, but could also be caused by criminals, or by people who were mentally unstable.

### S19 · The steps
**Picture:** `GFX: rows` over `3D: jets` ROWS: CHECK · Identify the aircraft / WARN · Signal, force it away, force it to land / THREATEN · Warning shots / SHOOT · Only on the defence minister's order. Label RECORD. Source "Aviation Security Act §§ 14–15, 2005". [C8–C10]
> The law laid out the steps. The air force would first check the plane and try to warn it and turn it away. It could force it to land, threaten force, and fire warning shots. Only if the plane was going to be used to kill people, and nothing else would stop it, could it be shot down. And only the defence minister could give that order.

### S20 · Two votes
**Picture:** `GFX: number` over `AI: bundestag_dome` "303" in brass; above, mono "VOTES TO OVERRIDE THE BUNDESRAT · SEPT 24, 2004"; below, "301 needed · 278 against". Source "Bundestag plenary record 15/127". [C2, C4, C5, C6]
> It barely survived. The upper chamber, which represents the state governments, objected. In September 2004, the Bundestag overrode it with 303 votes, two more than it needed. The president, Horst Köhler, signed it in January 2005, setting aside his own doubts about whether it was constitutional.

### S21 · Read two ways
**Picture:** `GFX: card` over `AI: bundestag_dome` RECORD (German, our translation under it): "…unter der Prämisse … dass der Abschuss eines Passagierflugzeugs nicht erlaubt werde, wenn damit die Tötung Unbeteiligter verbunden sei." / "…on the premise that shooting down a passenger plane would not be allowed if it meant killing uninvolved people." The Greens' parliamentary group, statement to the court, as summarized in 1 BvR 357/05 (our translation). [C11, I2, I3]
> Even the coalition that passed it didn't agree on what it allowed. The Greens later told the court they'd voted for it on the understanding that it would not permit shooting down a plane with innocent people aboard. In the same case, the federal government defended doing exactly that.

### S22 · Second weight
**Picture:** `3D: scale_tip_right` Lower third "EVIDENCE · A LAW FOR THE WORST CASE, PASSED BY TWO VOTES AND READ TWO WAYS". [§C]
> So, the second weight. A law written for the worst case. Passed by two votes, signed with doubts, and read two different ways by the people who voted for it.

---

## III. THE RULING

### S23 · Act title
**Picture:** `GFX: title` III · THE RULING

### S24 · Six complainants
**Picture:** `AI: karlsruhe_court`; `GFX: rows` FOUR · Lawyers / ONE · Patent attorney / ONE · Airline captain. Label RECORD. Source "Federal Constitutional Court, press release, 2006". Then `GFX: card` ARGUMENT (German, our translation under it): "Kein Rechtsstaat hat es bisher gewagt, seiner Polizei oder seinen Soldaten zu erlauben, auf Verdacht hin die Opfer eines Verbrechens in wohlmeinender Absicht zu erschießen." / "No state under the rule of law has ever dared to allow its police or its soldiers to shoot the victims of a crime, on suspicion, with good intentions." Burkhard Hirsch, as quoted in the Bundestag, June 18, 2004 (our translation). [D1, C3, I10]
> Six men who flew often challenged the law: four lawyers, a patent attorney and an airline captain. One of their lawyers was Burkhard Hirsch, a former vice-president of the Bundestag. A year before, he'd been quoted in parliament: no state under the rule of law had ever dared let its soldiers shoot the victims of a crime, on suspicion, with good intentions.

### S25 · Two grounds
**Picture:** `GFX: rows` over `3D: court_bench` (Case 07) ROWS: ONE · The federal government had no power to deploy the military this way / TWO · Killing the passengers violates their right to life and their human dignity. Label RECORD. Source "1 BvR 357/05, Feb 15, 2006". [D2–D5]
> On February the fifteenth, 2006, the court declared the shoot-down clause void, on two grounds. The first was technical: the constitution didn't let the federal government use the armed forces at home this way, with military weapons, on one minister's decision. The second was the one that mattered.

### S26 · Mere objects
**Picture:** `3D: cabin` the empty aisle; `GFX: card` RECORD: "They are objectified and deprived of their rights, given that they are killed as a means to save others…" Federal Constitutional Court, 2006, ¶124. [D5, D12]
> The people on board, the court said, are in a desperate situation they can't escape. If the state kills them to save others, it treats them as mere objects. It decides, alone, whether they live, and denies them the worth that every human being has. And a state can't grant itself that power by passing a law in advance.

### S27 · Uncertain facts
**Picture:** `GFX: card` over `3D: radar` RECORD: "…the order to shoot will be given too early and on the basis of uncertain facts…" Federal Constitutional Court, ¶127, summarizing the pilots' association Vereinigung Cockpit. [D6, I11]
> The court also doubted that anyone could ever know enough in time. Who's on board? What do the hijackers want? Can the passengers or crew take the plane back? The pilots' association told the court the order would be given too early, on uncertain facts. The cabin crews' union said it could only ever rest on suspicion.

### S28 · They'll die anyway
**Picture:** `GFX: rows` over `3D: court_witness` (Case 07) ROWS: "THEY CONSENTED" · An entirely preposterous fiction / "THEY'LL DIE ANYWAY" · The same protection, however long they have left / "THEY'RE PART OF THE WEAPON" · A blatant denial of the human quality of the victims. Label RECORD. Source "1 BvR 357/05, ¶¶131–134". [D9, P5, P6]
> The government had argued that the passengers were, in effect, part of the weapon, and would die anyway. The court rejected every version of that. That passengers consent by boarding a plane? An entirely preposterous fiction. That they're doomed? Their lives are protected however long they have left, and it's rarely possible to know they're doomed. That they're part of the weapon? A blatant denial of their humanity.

### S29 · Only the attackers
**Picture:** `GFX: card` over `3D: jets` RECORD: "…insofar as the direct use of force is directed against an unmanned aircraft or exclusively against persons who intend to use the aircraft as a weapon to destroy human lives on the ground." Federal Constitutional Court, 2006, ¶140. [D10, D11]
> But the court drew a line. Shooting down a plane with no one on board, or with only the attackers on board, would not violate life or dignity. They chose what they were doing, and could stop at any time. The clause fell for those cases too, but only on the technical ground.

### S30 · Frankfurt, again
**Picture:** `3D: glider` alone in the grey sky; `AI: frankfurt_towers`. [A9, A11, A15]
> Which makes Frankfurt strange. One man, alone in the plane: the kind of case the court said a state could, in principle, shoot down. No one did. Within half an hour it was clear he was confused. The city's fire chief said a plane like that would have done only minimal damage to a tower. And any wreckage would have come down on the city.

### S31 · Left open
**Picture:** `GFX: card` over `3D: court_bench` RECORD: "There is no need to decide here how an order to shoot down an aircraft that was nevertheless made and carried out is to be assessed under criminal law." Federal Constitutional Court, 2006, ¶130. [D8, P7]
> And the court left one question open on purpose. If someone gives the order anyway, and a pilot fires, have they committed a crime? There was no need to decide that here, it wrote. That gap is where the argument has lived ever since.

### S32 · Third weight
**Picture:** `3D: scale_tip_left` Lower third "EVIDENCE · NO LAW MAY ORDER THE PASSENGERS KILLED. THE REST IS OPEN". [§D]
> So, the third weight. No law may authorize killing the innocent people on a hijacked plane. A plane carrying only its attackers is a different matter. And what happens to someone who fires anyway is still undecided.

---

## IV. ANYWAY

### S33 · Act title
**Picture:** `GFX: title` IV · ANYWAY

### S34 · I would give the order
**Picture:** `GFX: card` over `AI: bundestag_dome` ARGUMENT (German, our translation under it): "Wenn es kein anderes Mittel gibt, würde ich den Abschussbefehl geben, um unsere Bürger zu schützen." / "If there is no other means, I would give the order to shoot, to protect our citizens." Franz Josef Jung, Defence Minister, Focus, Sept 2007, as quoted by news agencies (our translation). [E1, E2, E4]
> In September 2007, Germany's defence minister, Franz Josef Jung, told a magazine that if there were no other means, he would give the order to shoot anyway, to protect the country's citizens. He called it supra-legal necessity: a necessity above the law.

### S35 · The backlash
**Picture:** `GFX: rows` over `3D: jets` ROWS: PETER STRUCK · "A planned breach of the constitution" / BERNHARD GERTZ · Pilots should refuse: in law, it's manslaughter / THE GOVERNMENT, 2008 · No soldiers were asked how they'd act. Label INFERENCE (first two, as reported) and RECORD (third). Source "dpa via Tagesspiegel, Sept 2007 · Bundestag paper 16/7738, 2008". [E3, E6]
> The reaction was fierce. Peter Struck, who'd been defence minister when the law passed, called it a planned breach of the constitution. The head of the armed forces association advised pilots to refuse: shooting down a plane with hostages aboard, he said, is manslaughter. Jung also said only pilots willing to carry out the order would fly. His own government later told parliament that no soldiers had been asked how they'd act.

### S36 · Where the law ended up
**Picture:** `GFX: rows` over `AI: karlsruhe_court` ROWS: 2012 · Military weapons allowed in a true catastrophe, as a last resort / 2017 · The void shoot-down clause is deleted / 2026 · The armed forces may shoot down drones. Label RECORD. Source "BVerfG 2 PBvU 1/11 (2012) · Aviation Security Act, as amended 2017 and 2026". [E8, E10–E12]
> The law moved to where the court drew its line. In 2012, the full court allowed the military to use weapons at home in a true catastrophe, as a last resort, and across states only on a decision of the whole federal government. One judge dissented: in Germany's small airspace, he wrote, that would hardly ever come in time. The void clause was formally deleted in 2017. In 2026, Germany gave the armed forces the power to shoot down drones. Against a plane with people aboard, there's still no power to fire.

### S37 · How often
**Picture:** `GFX: number` over `3D: radar` "10" in brass; above, mono "TERROR ALERTS OVER SUSPICIOUS AIRCRAFT IN GERMAN AIRSPACE"; below, "Sept 2001 – Sept 2018 · each over within an hour". Source "Federal government answer, via dpa, Sept 2018". [H1–H3, H7]
> How often does this actually happen? In the seventeen years after 9/11, Germany raised a terror alert over a suspicious aircraft ten times. Each was over within an hour. The causes included pilot errors, technical faults, incidents with passengers, and a pilot who sent the hijack code by mistake. None turned out to be an attack. We found no record of Germany ever shooting a plane down.

### S38 · Terror
**Picture:** `AI: stadium_night` An empty football stadium at night under floodlights, no people, no logos; then `3D: tv`. `GFX: rows` 164 · On the plane, in the play / 70,000 · In the stadium, in the play / 86.9% · Of 609,000 TV votes: not guilty. Label INFERENCE. Tag FICTION · TV VOTE. Source "ORF, dpa, Oct 2016". [G1–G6, G10]
> Which brings us back to that television vote. The drama was Terror, by the lawyer and writer Ferdinand von Schirach. Its fictional pilot shoots down an airliner with a hundred and sixty-four people aboard to save seventy thousand in a stadium. In Germany, eighty-six point nine percent of the votes said acquit. But it was a phone and web vote, the website jammed under the load, and people could call more than once. It shows one thing: framed as a hundred and sixty-four against seventy thousand, with certainty, most people side with the pilot.

### S39 · The author's view
**Picture:** `GFX: card` over `3D: tv` ARGUMENT (German, our translation under it): "In unserem Fall hieße das: Abschuss und anschließend lebenslänglich ins Gefängnis." … "Völlig zu Recht." / "In our case that would mean: shoot it down, and then life in prison." … "Quite rightly." Ferdinand von Schirach, to Bild, 2016, as quoted (our translation). [G9, I15]
> Von Schirach himself said such a pilot could only ever be a tragic hero: shoot, and then go to prison for life. In reality, he thought, the pilot would probably be convicted. Quite rightly.

### S40 · Fourth weight
**Picture:** `3D: scale_tip_right` Lower third "EVIDENCE · THE EMERGENCY HAS NEVER COME. THE VOTERS SIDE WITH THE PILOT". [§E, §G, §H]
> So, the fourth weight. The emergency the law was written for has never come. A defence minister, and most of a television audience, side with the pilot. The court, the law, and even the drama's author do not.

---

## V. THE VERDICT

### S41 · Act title
**Picture:** `GFX: title` V · THE VERDICT

### S42 · The case for
**Picture:** `B-roll montage` with the weight lower third "THE STRONGEST CASE: SAVE THE ONES YOU STILL CAN": `3D: scale_tip_left`, `3D: jets`, `AI: frankfurt_towers`, `3D: desk doc=luftsig14`, `3D: scale_tip_left`. [I1–I4, I6, I7]
> First, the strongest case for letting the state shoot. It isn't the state that turns the passengers into objects, the Bundestag argued. It's the hijacker, who means to use them, even in their death, to kill more people. If the plane will reach its target, the people aboard can't be saved, and the people on the ground can. A state that refuses to act has chosen too. And a minister will decide anyway, as Jung said he would. Better a law that says who decides, when, and after what warnings, than an order given outside the law.

### S43 · The case against
**Picture:** montage with lower third "THE STRONGEST CASE: THE STATE MAY NOT COUNT HEADS": `3D: scale_tip_right`, `3D: cabin`, `3D: radar`, `3D: glider`, `3D: scale_tip_right`. [I8–I13, I15, I16]
> Now the strongest case against. A state may not kill people because they're fewer than the people it hopes to save. The passengers are victims, not ammunition. And the certainty the argument needs never arrives in time. The one real order came after the plane was down. The one German case was a confused man in a glider. Passengers can fight back, as they did on United 93. A law written in advance turns them into a calculation before anyone knows the facts.

### S44 · Verdict one
**Picture:** `GFX: verdict` Kicker FRANKFURT, 2003. VERDICT: "No. A lone, confused man in a light glider over a city: firing could only have made it worse." CONFIDENCE 95%. WHAT WOULD CHANGE OUR MIND: "Evidence that the authorities had real reason, at the time, to fear explosives or mass harm. We found none."
> Here's our verdict. On Frankfurt, 2003: should the jets have been allowed to fire? No. A lone, confused man in a light glider, over a city: firing could only have made it worse. Our confidence is ninety-five percent. What would change our mind: evidence that the authorities had real reason, at the time, to fear explosives or mass harm. We found none.

### S45 · Verdict two
**Picture:** `GFX: verdict` Kicker THE LAW. VERDICT: "No. A law that authorizes killing hostages in advance makes them a calculation before anyone knows the facts, and in the real cases we know, the facts came late or wrong." CONFIDENCE 75%. WHAT WOULD CHANGE OUR MIND: "A real case where a lawful, timely order on reliable information would have saved many lives, or proof that a narrow rule can work in the minutes available."
> On the law: should a state be able to authorize this in advance? No. A law that authorizes killing hostages in advance makes them a calculation before anyone knows the facts, and in the real cases we know, the facts came late or wrong. Our confidence is seventy-five percent. What would change our mind: a real case where a lawful, timely order on reliable information would have saved many lives, or proof that a narrow rule can work in the minutes available.

### S46 · Verdict three
**Picture:** `GFX: verdict` Kicker THE QUESTION. VERDICT: "The state should not claim that right. If the passengers truly can't be saved and thousands truly can, the person who fires may deserve to be excused, but a court should decide that afterwards, not a law in advance." CONFIDENCE 60%. WHAT WOULD CHANGE OUR MIND: "A convincing account of how being excused afterwards differs, for the passengers, from being authorized before."
> And on the question: should a state kill innocent people to save more? The state should not claim that right. If the passengers truly can't be saved and thousands truly can, the person who fires may deserve to be excused, but a court should decide that afterwards, not a law in advance. Our confidence is sixty percent, our lowest, because this is exactly where the court, the public and philosophers divide. What would change our mind: a convincing account of how being excused afterwards differs, for the passengers, from being authorized before.

### S47 · The case stays open
**Picture:** `3D: scale_level_loaded` Level, slow orbit, fade toward black.
> That's our verdict. It's open, which means it can change. If you think we got it wrong, make your case in the comments. We'll answer the strongest one in the next episode.

### S48 · Next case
**Picture:** `GFX: words` "NEXT CASE" over black: "FRANKFURT · 2002" / *Should police ever threaten torture to save a life?* No image of anyone. [Case 12 research §0, T1–T13]
> Next case: Frankfurt, 2002. An eleven-year-old boy is kidnapped. Police watch the man who collects the ransom, then arrest him. He lies about where the boy is. Fearing the child is dying, the city's deputy police chief orders an officer to threaten him with intolerable pain. In about ten minutes, he talks. The boy had been dead since the day he was taken. Both policemen were convicted, with suspended fines. Should police ever threaten torture to save a life?

### S49 · End card
**Picture:** `GFX: endcard` Title, subscribe area, two end-screen slots (Case 10 in one). Sources link. No narration.

---

## Pronunciation (applied to narration text only)

Model: eleven_multilingual_v2. Numbers are written out in the narration where the voice could
misread them. All guesses, to confirm by ear in the review copy (research §M).

| Written | Spoken as |
|---|---|
| Köhler | Ker-ler |
| Franz Josef Jung | Frants Yo-zef Yoong |
| Struck | Shtrook |
| Gertz | Gerts |
| Burkhard Hirsch | Boork-hart Hirsh |
| Schirach | Sheer-ahkh |
| Bundestag | Boon-dess-tahk |
| Resnik | Rez-nik |
| 9/11 | nine-eleven |
| 9:28 | nine twenty-eight |
| 10:03 | ten oh three |
| 10:31 | ten thirty-one |

## New footage for this case

- **3D (new):** `glider` (a two-seat motor glider in a grey sky, generic, unmarked, canopy dark, no figure),
  `jets` (two generic swept-wing fighters in cloud at dusk, unmarked: no roundels, codes or badges), `cabin`
  (an empty airliner cabin at night, rows of seats, reading lights), `radar` (an air-defence scope in a dark
  room, sweep and anonymous returns; tag ILLUSTRATION). `desk` gains `luftsig14` (§ 14 as enacted, in German,
  from BGBl. I 2005 S. 78 / [PR05] annex). Tags: ILLUSTRATIVE on `glider`, `jets`, `cabin`; RECONSTRUCTION ·
  TEXT FROM BGBl. I 2005 S. 78 on the desk.
- **3D (reused):** the courtroom (Case 07), the shelf (Case 05), the TV (Case 07), the Scale (Case 01).
- **AI (new, 8 clips, about 80 credits):** `airfield_winter`, `frankfurt_towers`, `station_hall`,
  `airport_dusk`, `karlsruhe_court`, `bundestag_dome`, `stadium_night`, plus one spare for a rejected clip.
  Places only; reject any clip with a face, a person, an aircraft registration, an airline livery or readable
  fake text. Nothing from 9/11.

## Sources on screen (description box)

See `research.md` §N. Every RECORD card carries its citation on screen; the full list goes in the
description, led by the Federal Constitutional Court's judgment of 15 Feb 2006 (1 BvR 357/05) and press
release, the Aviation Security Act (BGBl. I 2005 S. 78), the 9/11 Commission Report (ch. 1), the Bundestag
plenary records of 18 June and 24 Sept 2004, the 2012 Plenum decision (2 PBvU 1/11), the government's answer
of Jan 2008 (BT-Drs. 16/7738), and the press sources for 2003, 2007 and 2016.

## Before recording (from research and our own checks)

- **S01, S03:** "southeast of the city" (Babenhausen); "takes off alone" ([CNN03a]: "alone in the plane").
  The time ("just before three") is not said; it is UNCERTAIN to the minute (A4).
- **S03:** the outcome line is the most research allows (A13 is UNVERIFIED in detail): keep it exactly. The
  persuasion line paraphrases AP (psychologists, promise of contact with the family) and CNN (the brother
  encouraged him to land).
- **S04:** "no law that let anyone shoot" is A9 (no statutory power before 2005). Don't say no one considered it.
- **S06:** "Thirteen months later": in force 15 Jan 2005, judgment 15 Feb 2006.
- **S07, S38:** 86.9% of 609,000 German votes (G3). Always "votes", never "Germans".
- **S13:** "forty passengers and crew besides the hijackers" is our sum of the Commission's 33 + 7 (B2).
- **S14:** times from the Commission (B5, B6). "Tracking on a projected course" is the Commission's own point
  about the Secret Service's projections.
- **S20:** 303 of 581, 301 needed (C5). Köhler's doubts are reported by Lepsius (C6); his own words are not
  quoted.
- **S24:** "airline captain" renders Flugkapitän; confirm it wasn't a military or private pilot before air
  (D1). "A year before" = Pau quoting Hirsch on 18 June 2004; the complaint was filed in 2005.
- **S30:** the fire chief's line is CNN's (A9); keep "a plane like that would have done only minimal damage".
- **S34:** Jung's quote is from agency reports of the Focus interview (E2); the interview itself wasn't read.
- **S35:** Struck and Gertz via dpa/Tagesspiegel (E3); the government answer is RECORD (E6).
- **S36:** the 2026 promulgation date is UNCERTAIN by a day or two (E12): say only "in 2026". Confirm current
  §§ 13–15 on gesetze-im-internet.de on the recording date.
- **S37:** the ten alerts are from a 2018 government answer via dpa (H3); the underlying paper wasn't read.
  "We found no record" is H1 (INFERENCE). Never put a single "renegade cases a year" number on screen (H4).
- **S42–S43:** every steelman line is credited on the montage's cards to its source in research §I.
- **Pronunciations:** Köhler, Jung, Schirach and Hirsch are unverified.
- **S48 (Case 12 teaser):** checked line by line in `episodes/12-daschner-2002/research.md` §0. Keep "Both
  policemen were convicted, with suspended fines": "convicted" alone misleads (neither paid anything). No names spoken.
