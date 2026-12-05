# Case 12: Frankfurt, 2002 (the Daschner case)

**Question:** Should police ever threaten torture to save a life?
**Runtime target:** 17–19 min (about 18:30). Narration about 2,440 words, plus about 75 for the S48 teaser (at about 135 words per minute of finished
runtime, silent cards included: Case 02 ran 2,475 words in 17:56, Case 10 2,433 words in 18:42).
**Voice:** the same ElevenLabs voice and model as Cases 01–11.

Every factual line traces to `research.md` (IDs in brackets in the picture notes). Picture
notes name the tool that builds each shot, in the hybrid look (FORMAT.md §2):
- `3D:` Blender scene from `production/scenes.py`
- `AI:` Higgsfield clip (places and objects only; tagged ILLUSTRATIVE · AI-GENERATED; budget 150 credits)
- `GFX:` Pillow graphic from `production/gfx.py` / `production/ep12.py`, laid over the footage named
  with it ("over …"), except act cards, verdict cards, the title, the next-case card and the end card,
  which stay on black.

Narration is the `>` lines only. `production/narration.py` extracts them and applies the
pronunciation table at the bottom.

**Look (new footage, details at the bottom).** Blender first: the Case 06 interview room re-framed
as an empty, generic room at dawn (no video camera, grey light through blinds; never the real room), a new
empty tram platform at night, the desk with Article 1 of the Basic Law, and a plain typed card for
Daschner's note. Reused: the Scale, the Case 07 courtroom, the Case 11 glider, and three Case 11 AI clips.
New AI clips, real places only: Frankfurt police headquarters before dawn, a Frankfurt street at night, the
Strasbourg court. No people anywhere.

**The spine (research F3–F4).** Same city, three months before Case 11's glider; the same clause of the
constitution, human dignity (Art. 1). Case 11's third verdict said a court, not a law in advance, should
decide afterwards. Frankfurt 2002 is that model tested in practice, and the script says so (S08, S39, S45).

Care rules for this episode (research §K, §L):
- **The kidnapper is never named** in narration or captions: "the kidnapper", "the man who collected the
  ransom", "a twenty-seven-year-old law student", "the man". Source cards cite **"Grand Chamber, application
  no. 22978/05, 2010"**. Showing the case name *Gäfgen v. Germany* on a card is the **owner's decision**
  (research §K recommends showing it once, unspoken, as a citation).
- **The boy is named once, as "Jakob" (S02)**; after that "the boy". Using his full name is the **owner's
  decision**. Nothing about how he died, no description of the flat, the pond or the body: "he had been dead
  since the day he was taken" is the limit. No school, family, home or bank, by name or image.
- **Daschner is named. The detective (Ennigkeit) is never named**: "a detective", "the detective", "the
  officer". Neither man is ever called a torturer.
- **Only established facts about the threat:** intolerable / considerable pain, a specialist on his way by
  helicopter, a doctor, a truth serum, about ten minutes, ordered three times over his heads of department's
  objections. Never the alleged, unproven items (B5): no rape threat, blows, head against a wall, helicopter
  noises or barefoot walk.
- **Outcomes, exactly:** both policemen convicted, **"with suspended fines"** (never "fined" alone,
  "acquitted", "got off" or "suspended sentence"). Strasbourg: **inhuman treatment, not torture**; all
  seventeen judges agreed it was inhuman treatment; the 11–6 was on victim status; no Article 6 violation (the
  trial was fair). He confessed again at trial; his pre-trial statements were excluded; the body was not.
- **The two men he falsely blamed** are never named, initialled or described: "he blamed others".
- **Polls** only as "about two in three Germans didn't want him punished", tagged INFERENCE (S07). Never
  "Germans supported torture".
- **Nothing UNVERIFIED on air.** The UN Convention against Torture is not used: its Art. 2 speaks of torture,
  and this was found to be inhuman treatment (G7).
- **No images of any real person.** No archive photos, sketches, TV stills, police or court emblems. The room is
  generic and empty: no figure, no handcuffs, no helicopter. Daschner's note is a plain typed card (we have not
  seen the note: no letterhead, signature, stamp or handwriting).
- **We rule on the law and the question, not on persons.** The first verdict rules on the conviction.

---

## COLD OPEN

### S01 · Frankfurt, 2002
**Picture:** `AI: police_hq_dawn` The exterior of Frankfurt's police headquarters before dawn, a few lit windows, an empty forecourt, no people, no readable lettering, no emblems; then `3D: room camera=0 light=dawn view=push` the empty interview room. Lower third "Frankfurt am Main · Tuesday, October 1, 2002". [T1, A7, B1, B4]
> Frankfurt, October 2002. Early on a Tuesday morning, at police headquarters, a man in custody has spent the night lying about where a kidnapped eleven-year-old boy is. The city's deputy police chief gives an order: tell him that if he doesn't talk, he'll suffer intolerable pain.

### S02 · Four days
**Picture:** `AI: frankfurt_street_night` A Frankfurt residential street at night, wet paving, parked cars with no readable plates, no people; `GFX: rows` FRI, SEPT 27 · An 11-year-old boy is taken / MON, SEPT 30, ABOUT 1 A.M. · The ransom is collected / MON AFTERNOON · The man who collected it is arrested. Label RECORD. Source "Grand Chamber, application no. 22978/05, 2010, ¶¶11–14". [A1–A7, T2–T4]
> The boy, Jakob, had been taken on the Friday. A ransom note demanded a million euros. On Monday, at about one in the morning, a twenty-seven-year-old law student collected the money. Police watched him for about half a day, then arrested him at the airport. Questioned that night, he said another kidnapper had the boy. Then he blamed others, and named a hut by a lake.

### S03 · Ten minutes
**Picture:** `3D: room camera=0 light=dawn view=chair` the empty far chair, slow push; `GFX: rows` A SPECIALIST · On his way by helicopter / A DOCTOR · To supervise / A TRUTH SERUM · To be administered. Label RECORD. Source "Frankfurt Regional Court, 2004, as summarised in application no. 22978/05, ¶47". Tag on the room: ILLUSTRATIVE · NOT THE REAL ROOM. [B3, B4, B6]
> A detective tells him what's coming. A specialist is on his way by helicopter, to cause him pain without leaving a trace. A doctor will supervise. He'll be given a truth serum. After about ten minutes, he tells them where to find the boy.

### S04 · Already dead
**Picture:** `3D: room camera=0 light=dawn view=window` grey light through the blinds, the room empty; `GFX: words` over it, late and small: "HE HAD BEEN DEAD SINCE THE DAY HE WAS TAKEN". [T9, A8, I10]
> The boy had been dead since the day he was taken. The police didn't know. The man they'd threatened had known all along.

### S05 · Convicted
**Picture:** `3D: courtroom view=bench` (Case 07); `GFX: card` RECORD: "Through the defendants' criminal conviction it had been made clear that an order by a State agent to use force to obtain information was illegal." Frankfurt Regional Court, Dec 20, 2004, as summarised in application no. 22978/05, ¶50. [C5, D4, D7, T10–T12]
> The kidnapper was convicted of murder and sentenced to life. Then the police were put on trial. The deputy chief, Wolfgang Daschner, and the detective were both convicted, with suspended fines. The point, the court said, was to make one thing clear: an order to use force to get information is illegal.

### S06 · Strasbourg
**Picture:** `AI: strasbourg_court` The Human Rights Building in Strasbourg by the river at dusk, no people, no readable lettering, no flags in close-up; `GFX: card` RECORD: "Torture, inhuman or degrading treatment cannot be inflicted even in circumstances where the life of an individual is at risk." European Court of Human Rights, Grand Chamber, application no. 22978/05, 2010, ¶107. [E3–E5]
> In 2010, the European Court of Human Rights ruled on the threat. It wasn't torture, the court said. But it was inhuman treatment, and that is banned even when someone's life is at risk.

### S07 · Two in three
**Picture:** `GFX: number` over `AI: frankfurt_street_night` "2 IN 3" in brass; above, mono "DIDN'T WANT HIM PUNISHED"; below, "Germany · polls at the time, 2003 and 2004". Label INFERENCE. Source "Forsa, Feb 2003 · ZDF, Dec 2004 · as reported". **Hold:** no percentages on screen until the Forsa and ZDF originals are found (research H6–H7, §N); if they aren't found by picture lock, drop the number card and keep the line over the street with an INFERENCE card in words. [H3, H6–H8]
> Outside the courts, Daschner had wide sympathy, including from politicians in his own state. Polls at the time found that about two in three Germans didn't want him punished.

### S08 · The question
**Picture:** `3D: scale_empty` The Scale, empty and level; on "a confused man", cut to `3D: glider` (Case 11) far off in a grey sky; back to the Scale on "So". [F3, F4; Case 11 A1, D5]
> Last episode, we asked whether a state may kill innocent people to save more, after a confused man circled Frankfurt in a hijacked glider. This happened in the same city, three months earlier, and the courts answered both from the same line of Germany's constitution: human dignity is inviolable. We also said that if someone breaks that rule to save lives, a court should decide afterwards. This is the case where one did. So, should police ever threaten torture to save a life?

### S09 · The promise
**Picture:** `GFX: words` over `3D: evidence_shelf` (Case 05) then `3D: desk doc=gg1 view=stack`. White words, "how sure" in brass.
> We went through the European Court's judgment, which sets out the German courts' findings in detail, the law Germany applied, and the debate the case started. At the end, we'll give you a verdict, and tell you how sure we are.

### S10 · Title
**Picture:** `GFX: title` WEIGHT OF EVIDENCE · CASE 12 / FRANKFURT · 2002 / *Should police ever threaten torture to save a life?* No narration; music hit.

---

## I. THE NIGHT

### S11 · Act title
**Picture:** `GFX: title` I · THE NIGHT

### S12 · The note
**Picture:** `AI: frankfurt_street_night`; `GFX: card` RECORD: "…if the kidnappers received the ransom and managed to leave the country, then the child's parents would see their son again." Grand Chamber, application no. 22978/05, ¶12, summarising the ransom note. No image of a note. [A1–A3]
> The man was a law student who knew the boy's sister. On Friday, the twenty-seventh of September, he got the boy to come to his flat, and killed him that day. Then he left a note at the family's home, demanding a million euros. It spoke of kidnappers, plural. If they got the money and left the country, it said, the parents would see their son again.

### S13 · The pickup
**Picture:** `3D: tramstop` An empty tram platform among trees at night, one lamp, wet rails, no signs or names; `GFX: rows` ABOUT 1 A.M. · He picks up the ransom at a tram station / THEN · Part of it goes into his bank accounts / AFTERNOON · Arrested at Frankfurt airport. Label RECORD. Source "Grand Chamber, application no. 22978/05, ¶13". Then `AI: airport_dusk` (Case 11, reused). [A4–A6]
> At about one in the morning on Monday, he picked up the ransom at a tram station. From then on, police had him under watch. He paid part of the money into his bank accounts and hid the rest. That afternoon, police arrested him at Frankfurt airport. The record doesn't say why they waited, but the likely reason is that they hoped he'd lead them to the boy. He didn't.

### S14 · Lies
**Picture:** `3D: room camera=0 light=night view=push` the empty table under the fluorescent light; `GFX: card` RECORD: "The applicant intimated that the child was being held by another kidnapper." Grand Chamber, application no. 22978/05, ¶14. [A7, T4]
> That evening, a detective told him his rights and questioned him. He hinted that another kidnapper was holding the boy. Late that night, he spoke to a lawyer for half an hour. Afterwards, he blamed others by name, and said the boy was hidden in a hut by a lake.

### S15 · What the police believed
**Picture:** `GFX: typed` over `3D: room camera=0 light=night view=window` A plain paper card in Courier Prime, no letterhead, no signature: "J.'s life had been in great danger, if he was still alive at all, given his lack of food and the temperature outside." Below: "Note for the police file, Oct 1, 2002, as summarised in application no. 22978/05, ¶20". Tag RECONSTRUCTION · CONTENT FROM ECHR 22978/05 ¶20. [A8, B8]
> By the next morning, the boy had been missing for about four days. The deputy chief later wrote down what he'd believed: that the child's life was in great danger, if he was still alive at all, given that he had no food, and given the temperature outside.

### S16 · First weight
**Picture:** `3D: scale_tip_left` The first pan drops. Lower third "EVIDENCE · THEY BELIEVED THE BOY MIGHT BE ALIVE. HE HAD BEEN DEAD FOR DAYS". [§A, I10]
> So, the first weight. When the police made their choice, they believed a child might still be alive, and that the man who knew was lying. He was. But the boy had been dead for days, and the only person who knew it was the one they were questioning.

---

## II. THE ORDER

### S17 · Act title
**Picture:** `GFX: title` II · THE ORDER

### S18 · Three times
**Picture:** `AI: police_hq_dawn`; `GFX: rows` MON, SEPT 30, EVENING · Force ordered / TUE, OCT 1, MORNING · Ordered again / TUE, OCT 1, MORNING · And again. Label RECORD. Source "Frankfurt Regional Court, 2004, as summarised in application no. 22978/05, ¶47". [B2, T6, D6]
> It wasn't a decision made in a panic. Daschner first ordered force on the Monday evening. His heads of department opposed it. He ordered it again the next morning, and then again. Each time they resisted, and proposed something else: question him further, and confront him with the boy's family. Daschner, the European court said, had grown increasingly impatient with his own officers.

### S19 · The order
**Picture:** `GFX: card` over `3D: room camera=0 light=dawn view=push` RECORD: "…to threaten the applicant with considerable physical pain, and, if necessary, to subject him to such pain in order to make him reveal the boy's whereabouts." Grand Chamber, application no. 22978/05, ¶15. [B1]
> Early on Tuesday, before the detective who'd questioned him came back to work, Daschner gave the order to another officer. Threaten the man with considerable pain, and if necessary inflict it, to make him say where the boy was.

### S20 · The plan
**Picture:** `3D: room camera=0 light=dawn view=window`; `GFX: rows` HOW · Under medical supervision, leaving no trace / WHO · A specially trained officer, brought in by helicopter / ALSO · A "truth serum". Label RECORD. Source "Frankfurt Regional Court, 2004, as summarised in application no. 22978/05, ¶47". Then `GFX: card` RECORD: "…ill-treatment, induced fatigue, physical interference, the administration of drugs, torment, deception or hypnosis…" Code of Criminal Procedure, § 136a (the Court's translation, ¶61). [B3, B4, G3]
> The plan was specific. The pain would come from a specially trained officer, brought to the station by helicopter, leaving no trace. A police doctor had agreed to supervise. The detective also told the man he'd be given a truth serum, and warned him it was about to happen. German law forbids every part of that when police question a suspect: threats, physical interference, and drugs.

### S21 · Ten minutes
**Picture:** `GFX: number` over `3D: room camera=0 light=dawn view=chair` "10" in brass; above, mono "MINUTES, APPROXIMATELY"; below, "until he said where the boy's body was". Source "application no. 22978/05, ¶¶16, 102". Then `GFX: typed` (as S15): "…exclusively aimed at saving the child's life rather than furthering the criminal proceedings." Tag RECONSTRUCTION · CONTENT FROM ECHR 22978/05 ¶20. [B6–B8, A9–A11]
> It took about ten minutes. Afraid of what he'd been threatened with, he told them where the boy's body was. Nothing was carried out. Police drove him there, and on the way back he confessed. That same day, Daschner wrote a note for the police file, saying what he'd ordered and why. The threat, he wrote, was aimed only at saving the child's life, not at the prosecution. That morning, a lawyer sent by the man's mother had tried to reach him, and failed.

### S22 · Second weight
**Picture:** `3D: scale_tip_right` Lower third "EVIDENCE · ORDERED THREE TIMES, OVER HIS OWN OFFICERS' OBJECTIONS. IT WORKED IN TEN MINUTES". [§B]
> So, the second weight. The order was pressed three times over one night, against the advice of every head of department under him, and planned down to a doctor and a helicopter. And it worked, in about ten minutes.

---

## III. THE TRIALS

### S23 · Act title
**Picture:** `GFX: title` III · THE TRIALS

### S24 · Day one
**Picture:** `3D: courtroom view=push` (Case 07); `GFX: card` RECORD: "…not such an exceptional and intolerable violation of the rule of law as to bar the continuation of the criminal proceedings." Frankfurt Regional Court, April 9, 2003, as summarised in application no. 22978/05, ¶¶24–27. [C1, G2, G3]
> In April 2003, the kidnapper went on trial for murder, and asked the court to drop the case because of the threat. It refused. The threat had been illegal, under German law, the constitution and the European Convention on Human Rights, but not so extreme a breach that he couldn't be tried at all.

### S25 · Excluded
**Picture:** `GFX: rows` over `3D: courtroom view=witness` EXCLUDED · Every statement to police, prosecutors and a judge before the trial / ADMITTED · The body, and the evidence found through it. Label RECORD. Source "Frankfurt Regional Court, April 9, 2003, as summarised in application no. 22978/05, ¶¶28–31". [C2, C3]
> The court threw out everything he'd said before the trial, to police, prosecutors and a judge: the threat hung over all of it. But it refused to throw out the body, or the evidence found through it. Set against the murder of a child, it said, excluding them would be disproportionate.

### S26 · Again
**Picture:** `3D: courtroom view=witness` the empty witness chair; `GFX: card` RECORD: "…the essential, if not the only, basis…" Frankfurt Regional Court, July 28, 2003, on his confession at trial, as summarised in application no. 22978/05, ¶34. [C4–C7, G11]
> Then, on the second day, he confessed again, in court, after being told that nothing he'd said before could be used. That confession was the main basis for his conviction. In July 2003, he was sentenced to life, and the court found his guilt particularly grave, which can keep him in prison well past the usual fifteen years.

### S27 · No exceptions
**Picture:** `3D: desk doc=gg1` (Article 1, first sentence, in German on the page; tag RECONSTRUCTION · TEXT FROM GG ART. 1); `GFX: card` RECORD: "The protection of human dignity was absolute, allowing of no exceptions or any balancing of interests." Frankfurt Regional Court, Dec 20, 2004, as summarised in application no. 22978/05, ¶48. [D1–D3, G1, G9]
> In December 2004, Frankfurt's regional court tried the two policemen. It accepted that they had only wanted to save the boy, but rejected every defence. Necessity? No: the threat violated human dignity, the first article of Germany's constitution, and dignity is absolute. It can't be weighed against anything. Defending the boy? No: a threat like that wasn't the mildest means they had.

### S28 · Convicted, with suspended fines
**Picture:** `GFX: rows` over `3D: courtroom view=bench` THE DETECTIVE · Coercion in office · 60 days × €60, suspended / DASCHNER · Inciting a subordinate to coercion · 90 days × €120, suspended. Label RECORD. Source "Frankfurt Regional Court, Dec 20, 2004, as summarised in application no. 22978/05, ¶49". [D4, T10–T12]
> Both were convicted. The detective, of coercion in office. Daschner, of inciting a subordinate to commit it. The court fixed fines of three thousand six hundred euros and ten thousand eight hundred euros, and suspended them. They'd only have to pay if they broke the law again while on probation. Convicted, with suspended fines.

### S29 · Why so light
**Picture:** `GFX: rows` over `3D: courtroom view=gallery` FOR THEM · Their only concern was to save the boy / FOR THEM · Exhausted, under extreme pressure / FOR THEM · The first case of its kind in a German criminal court / AGAINST · Daschner had not acted spontaneously / AGAINST · They risked the murder conviction. Label RECORD. Source "application no. 22978/05, ¶50". [D5, D6]
> Why so lenient? Their only concern, the court said, had been the boy's life. They were exhausted, under extreme pressure, and no German criminal court had judged a case like it before. Against them: Daschner hadn't acted on the spur of the moment. And they'd put the murder conviction at risk.

### S30 · Afterwards
**Picture:** `AI: police_hq_dawn`; `GFX: rows` DASCHNER · Moved to the state interior ministry; later made head of the state police HQ for technology, logistics and administration / THE DETECTIVE · Barred from criminal investigation work. Label RECORD. Source "application no. 22978/05, ¶¶50, 52, 125". [D5, D11, E6]
> Neither man went to prison. Daschner had been moved to the state interior ministry, and was later put in charge of the state's police headquarters for technology, logistics and administration. The detective was barred from criminal investigation work.

### S31 · Turned away
**Picture:** `AI: karlsruhe_court` (Case 11, reused); `GFX: card` RECORD: the exclusion of his statements had "remedied" the flaw. Federal Constitutional Court, Dec 14, 2004, as summarised in application no. 22978/05, ¶¶39–46. [C10]
> His appeals failed. In the same month the policemen were convicted, Germany's Federal Constitutional Court turned his complaint away. Throwing out his statements, it said, had already put the wrong right. So he took his case to Strasbourg.

### S32 · Third weight
**Picture:** `3D: scale_tip_left` Lower third "EVIDENCE · ILLEGAL, AND A BREACH OF DIGNITY. CONVICTED, WITH SUSPENDED FINES". [§C, §D]
> So, the third weight. German courts called the threat what it was: illegal, and a breach of human dignity. They convicted the killer anyway, on what he said in court. And they convicted the policemen, then let them go with a warning.

---

## IV. STRASBOURG

### S33 · Act title
**Picture:** `GFX: title` IV · STRASBOURG

### S34 · Seventeen judges
**Picture:** `AI: strasbourg_court`; `GFX: rows` 2008 · Chamber of seven: Germany has already put it right (6–1) / 2010 · Grand Chamber of seventeen. Label RECORD. Source "application no. 22978/05, ¶¶1–4, 109". [E1–E3]
> He complained to the European Court of Human Rights that he'd been tortured, and that his trial had been unfair. In 2008, a chamber of seven judges said Germany had already put things right, by convicting the officers and throwing out his statements. Then the case went to the Grand Chamber: seventeen judges.

### S35 · Not torture
**Picture:** `GFX: card` over `AI: strasbourg_court` RECORD: "…sufficiently serious to amount to inhuman treatment prohibited by Article 3, but … it did not reach the level of cruelty required to attain the threshold of torture." Grand Chamber, application no. 22978/05, 2010, ¶108. [E4, E7, G4]
> First, what was it? Not torture, the court said. It didn't reach that level of cruelty. But it was serious enough to be inhuman treatment, which the European Convention bans just as absolutely. On that, all seventeen judges agreed.

### S36 · Even to save a life
**Picture:** `GFX: card` over `3D: room camera=0 light=dawn view=window` RECORD: "…the prohibition on ill-treatment of a person applies irrespective of the conduct of the victim or the motivation of the authorities. … No derogation is allowed even in the event of a public emergency threatening the life of the nation." Grand Chamber, application no. 22978/05, 2010, ¶107. [E5, G4]
> The court accepted that the police had acted to save a child's life. It made no difference. The ban applies whatever the victim has done and whatever the authorities' motive, even when a life is at risk, even in a national emergency.

### S37 · Almost token
**Picture:** `GFX: card` over `AI: strasbourg_court` RECORD: "…imposing almost token fines … and, furthermore, opting to suspend them, cannot be considered an adequate response to a breach of Article 3…" Grand Chamber, application no. 22978/05, 2010, ¶124. Then `GFX: card` RECORD: "…the question of the quantum of the penalties should no longer be relevant." Judge Casadevall, joined by five judges, partly dissenting, ¶6. [E6, E7]
> Then the part that split the court. By eleven votes to six, it found that Germany had violated the ban, and that the man could still claim to be a victim, because the response had been too weak: almost token fines, suspended at that, with no real deterrent effect. It also noted that Daschner had later been promoted. The six dissenters agreed the threat was inhuman. They thought the convictions and the excluded statements were enough.

### S38 · A fair trial
**Picture:** `GFX: rows` over `3D: courtroom view=gallery` VIOLATION · The threat: inhuman treatment (11–6 on the violation; all 17 agree it was inhuman) / NO VIOLATION · The trial was fair (11–6). Label RECORD. Source "Grand Chamber, application no. 22978/05, June 1, 2010, operative part". [E3, E8, E9]
> But his trial, the court said, had been fair, also by eleven votes to six. What convicted him was his own confession in court, and that broke the chain back to the threat. Six judges disagreed. The surest way to keep the ban absolute, they wrote, is to throw out everything it produces, so the police have no reason to try.

### S39 · The test
**Picture:** `GFX: card` over `AI: frankfurt_towers` (Case 11, reused) ARGUMENT, credited "Weight of Evidence, Case 11, verdict three": "If the passengers truly can't be saved and thousands truly can, the person who fires may deserve to be excused, but a court should decide that afterwards, not a law in advance." [F3, F4; Case 11 script S46]
> Which brings us back to last episode. We said that someone who breaks the rule to save many lives may deserve to be excused, but that a court should decide that afterwards, not a law in advance. Frankfurt 2002 is that idea, tested in real life. No law allowed the threat. A court judged it afterwards. It convicted, and put its mercy into the sentence. And Europe's human rights court said the mercy went so far that the ban was left without teeth.

### S40 · Fourth weight
**Picture:** `3D: scale_tip_right` Lower third "EVIDENCE · NO EXCEPTION, EVEN FOR A CHILD. AND A PENALTY TOO LIGHT TO DETER". [§E, F3, F4]
> So, the fourth weight. Europe's human rights court said there is no exception, not even to save a child. It accepted the motive, found a violation anyway, and said the penalty was too light to deter. Last time, the people the state would harm were innocent passengers. This time, it was the guilty man who'd made the danger. The answer was the same.

---

## V. THE VERDICT

### S41 · Act title
**Picture:** `GFX: title` V · THE VERDICT

### S42 · The case for
**Picture:** `B-roll montage` with the weight lower third "THE STRONGEST CASE: HE HELD THE KEY": `3D: scale_tip_left`, `3D: room camera=0 light=dawn view=chair`, `AI: police_hq_dawn`, `GFX: typed` (the note card), `3D: scale_tip_left`. ARGUMENT cards, each credited: Wolfgang Daschner, 2003 (as quoted by the Washington Post): "I thought, I can sit with my hands in my lap and wait until [he] maybe, at some point, decides to tell the truth. … Or I do everything I can now to prevent just that." / Winfried Brugger, 1996 and 2000 (paraphrase, see notes) / Geert Mackenroth, 2003 (later withdrawn): "There are situations that cannot really be resolved by legal means…" / Judge Casadevall and five judges, 2010. [I1–I6, B10, H4]
> First, the strongest case for. The man in custody made the danger, and he could end it by speaking. As Daschner put it, he could sit with his hands in his lap and wait, or do everything he could, now. The legal philosopher Winfried Brugger had argued, years before, that the ban should give way in a case like this: if police may shoot a hostage-taker dead to save a hostage, why not cause him pain, which is less? Nothing was carried out, and Europe's court itself said it wasn't torture. And Germany did name the wrong. Six of the Strasbourg judges thought that was enough.

### S43 · The case against
**Picture:** montage with lower third "THE STRONGEST CASE: NO EXCEPTIONS, BY DESIGN": `3D: scale_tip_right`, `AI: strasbourg_court`, `3D: room camera=0 light=dawn view=window`, `3D: desk doc=gg1`, `3D: scale_tip_right`. ARGUMENT cards, each credited: Grand Chamber, 2010, ¶107 / Frankfurt Regional Court, 2004, as summarised, ¶48 / Hans-Christian Ströbele, 2003 (as quoted by the Washington Post): "If you open the window, even just a crack, the cold air of the Middle Ages will fill the whole room." / Grand Chamber, 2010, ¶124. [I8–I14, I16]
> Now the strongest case against. Every argument for torture in an emergency needs a captive who knows, a victim who can still be saved, and no other way. Frankfurt is the closest real case anyone points to, and it failed. The boy was already dead, and the officers on the case proposed another way. "If you open the window, even just a crack," the Green politician Hans-Christian Ströbele said, "the cold air of the Middle Ages will fill the whole room." And a ban that costs almost nothing to break doesn't deter.
> Both sides have to face something. Defenders: their best real case was a man lying about a child already dead, and an order pressed three times overnight against the officers on the case. Opponents: if the boy had been alive in that hut by the lake, their rule would still have told the police to keep asking, and wait. And the judges who convicted Daschner chose a warning over punishment.

### S44 · Verdict one
**Picture:** `GFX: verdict` Kicker FRANKFURT, 2002. VERDICT: "Yes, the conviction was right. He meant to save a child, and he still had a helpless prisoner threatened with pain, over his own officers' objections. That is what the law forbids." CONFIDENCE 90%. WHAT WOULD CHANGE OUR MIND: "Evidence that the alternatives his heads of department proposed had been tried and had failed, and that the threat was a last resort, not an order pressed three times in one night."
> Here's our verdict, on the law and the question, not on the men. On Frankfurt, 2002: was the court right to convict? Yes. He meant to save a child, and he still had a helpless prisoner threatened with pain, over his own officers' objections. That is what the law forbids. Our confidence is ninety percent. What would change our mind: evidence that the alternatives his heads of department proposed had been tried and had failed, and that the threat was a last resort, not an order pressed three times in one night.

### S45 · Verdict two
**Picture:** `GFX: verdict` Kicker THE SENTENCE. VERDICT: "No, suspended fines weren't enough. Strasbourg was right: they told the next officer that breaking the ban costs almost nothing." CONFIDENCE 60%. WHAT WOULD CHANGE OUR MIND: "Evidence that German police after 2004 treated the case as a warning, not a precedent: no later cases, and clear rules in training."
> On the sentence: were suspended fines enough? No. Strasbourg was right: they told the next officer that breaking the ban costs almost nothing. Our confidence is sixty percent, our lowest. Prison would also have been wrong for a man who acted to save a child, and six of the seventeen judges thought conviction was enough. And it's a warning about our own answer last time: a court that decides afterwards can let mercy swallow the rule. What would change our mind: evidence that German police after 2004 treated the case as a warning, not a precedent: no later cases, and clear rules in training.

### S46 · Verdict three
**Picture:** `GFX: verdict` Kicker THE QUESTION. VERDICT: "No. A rule that allows it when the police are sure will be used when they're wrong, and the one real case anyone points to is a case where they were wrong: the boy was already dead." CONFIDENCE 75%. WHAT WOULD CHANGE OUR MIND: "A documented case in which a threat, and only a threat, saved a life that couldn't have been saved any other way, under a rule so narrow it was never used again."
> And on the question: should police ever threaten torture to save a life? No. A rule that allows it when the police are sure will be used when they're wrong, and the one real case anyone points to is a case where they were wrong: the boy was already dead. Our confidence is seventy-five percent. What would change our mind: a documented case in which a threat, and only a threat, saved a life that couldn't have been saved any other way, under a rule so narrow it was never used again.

### S47 · The case stays open
**Picture:** `3D: scale_level_loaded` Level, slow orbit, fade toward black.
> That's our verdict. It's open, which means it can change. If you think we got it wrong, make your case in the comments. We'll answer the strongest one in the next episode.

### S48 · Next case
**Picture:** `GFX: words` "NEXT CASE" over black: "[PLACE · YEAR]" / *[Case 13 question]*. No image of anyone.
**Waits on the Case 13 choice** (`episodes/13-candidates.md`). The teaser (about 70–80 words, no names
spoken) is written once the owner chooses, then checked line by line in Case 13's `research.md` §0 before it
is recorded, as Case 11's S48 was. No narration line until then, so `narration.py` skips this shot.

### S49 · End card
**Picture:** `GFX: endcard` Title, subscribe area, two end-screen slots (Case 11 in one). Sources link. No narration.

---

## Pronunciation (applied to narration text only)

Model: eleven_multilingual_v2. Numbers are written out in the narration where the voice could
misread them. All guesses, to confirm by ear in the review copy (research §M).

| Written | Spoken as |
|---|---|
| Daschner | Dash-ner |
| Jakob | Yah-kop |
| Winfried Brugger | Vin-freed Broo-ger |
| Hans-Christian Ströbele | Hahns Kris-tee-ahn Shtrer-beh-luh |

## New footage for this case

- **3D (new or re-framed):**
  - `room` (Case 06) gains options rather than a new scene: `camera=0` (no video camera on the tripod),
    `light=dawn|night` (grey dawn through blinds, or the fluorescent light alone), and `view=chair|window`.
    Generic and empty: no figure, no handcuffs, no papers, no emblems, nothing German-specific that would read
    as the real room. Tag ILLUSTRATIVE · NOT THE REAL ROOM (research §K says RECONSTRUCTION; this tag avoids
    implying we rebuilt the real room, F5).
  - `tramstop` (new): an empty tram platform among trees at night, one lamp, wet rails, a plain shelter; no
    signs, names, timetables or logos. Tag ILLUSTRATIVE.
  - `desk` gains `gg1`: Article 1(1) of the Basic Law, first sentence, in German ("Die Würde des Menschen ist
    unantastbar.", [GC] ¶59). Add the second sentence only from the official German text. Tag RECONSTRUCTION ·
    TEXT FROM GG ART. 1.
- **GFX (new):** `typed`, a plain paper card in Courier Prime for Daschner's note, with the content as the
  court summarised it ([GC] ¶20); no letterhead, signature, stamp or handwriting. Tag RECONSTRUCTION · CONTENT
  FROM ECHR 22978/05 ¶20.
- **3D (reused):** the courtroom (Case 07), the shelf (Case 05), the glider (Case 11), the desk, the Scale.
- **AI (new, 4 clips, about 40 credits):** `police_hq_dawn` (Frankfurt police headquarters exterior before
  dawn), `frankfurt_street_night` (a residential street at night), `strasbourg_court` (the Human Rights Building
  at dusk), plus one spare for a rejected clip. Places only; reject any clip with a person, a face, readable
  text, police livery or emblems, or anything resembling a helicopter.
- **AI (reused from Case 11, no credits):** `airport_dusk`, `frankfurt_towers`, `karlsruhe_court`.

## Sources on screen (description box)

See `research.md` §Sources. Every RECORD card carries its citation on screen; the full list goes in the
description, led by the European Court of Human Rights, Grand Chamber judgment of 1 June 2010 (application no.
22978/05; whether the description names the case is the owner's decision, see the care rules), which sets out
the Frankfurt Regional Court's findings of 2003 and 2004 and the Federal Constitutional Court's decision of
14 Dec 2004; then the Washington Post report of early 2003 (Daschner, Mackenroth, Ströbele), the reported Forsa
(Feb 2003) and ZDF (Dec 2004) polls, and Brugger's articles (1996, 2000).

## Before recording (from research and our own checks)

- **S01:** "early on a Tuesday morning" is the record's "early in the morning of 1 October" ([GC] ¶15); no clock
  time is said. "Lying" through the night: A7, T4.
- **S02, S12:** only "taken", "got the boy to come to his flat" and "killed him that day" (A2, T2, T9). Nothing
  about how, nothing about the flat. Jakob is named only in S02.
- **S02, S13:** "about half a day", 1 a.m. to the afternoon (T3). Why police waited is INFERENCE (A6) and is
  said as such.
- **S07:** polls are INFERENCE, known only through junge Welt (Forsa) and Berliner Zeitung/FAZ (ZDF) (H6–H7).
  Find the originals before any number goes on screen; "two in three" stays the only figure. "Wide sympathy,
  including from politicians": Bouffier and Koch's "human understanding" (H3, via CILIP).
- **S08:** "three months earlier": 1 Oct 2002 to 5 Jan 2003 (T1; Case 11 A1). Not "a year earlier".
- **S20:** the list read out is § 136a StPO in the Court's English (G3); the German text was not read
  (gesetze-im-internet.de blocked). "When police question a suspect" is our plain gloss of "the accused".
- **S21:** "kept waiting" = "had tried, in vain, to contact and advise the applicant earlier that morning" (A11).
  "On the way back he confessed" (A10). The note's same-day date is the courts' version (B9); don't lean on it
  beyond "that same day".
- **S26:** "can keep him in prison well past the usual fifteen years" is particular gravity of guilt (C5, G11);
  his parole status now is not said (F2).
- **S27:** "not the mildest means" is the German judgment as quoted by Jura Online (D3, INFERENCE); it is the
  narration's only use of that source.
- **S28:** amounts and "suspended" are T11 (RECORD). The probation length (one year, WSWS) is INFERENCE: not
  said. Whether either man ever paid is an open question (§N): S30 says only "neither went to prison".
- **S30:** "later" promotion is Strasbourg's own word (¶125); the appointment date is not known (D11).
- **S37:** the victim-status vote and the Article 3 violation were both 11–6; all seventeen agreed on inhuman
  treatment (E3, E7). "The six dissenters" here are Casadevall's group; the six in S38 are a different group
  (Rozakis and others, E9).
- **S39:** Case 11's third verdict is quoted from Case 11 `script.md` S46 as recorded. If Case 11's verdict text
  changes before it is published, change this card and the narration to match.
- **S42:** Daschner's words are WaPo's English of a *Frankfurter Neue Presse* interview (B10); the kidnapper's
  name is replaced by "[he]" on the card and by "the man" in narration. **Brugger is a paraphrase of his line of
  argument (I2): his articles were not read (H2), and the police-law "rescue shot" he starts from is UNVERIFIED
  (G10).** Read *Der Staat* 1996 before lock, or cut the Brugger sentence (−40 words). Mackenroth's
  withdrawal is WaPo's (H4).
- **S43:** "three things" is our framing of the ticking-bomb argument (research, "Bigger question"). Ströbele's
  quote is WaPo's English (H5). The I16 "both sides" paragraph is said in full.
- **Verdicts:** research §J candidates 1–3, unchanged in substance and confidence. Candidate 4 (the Case 11
  link as its own card) is not used: there is no slot in S01–S49, and its "yes, in sentencing" sits awkwardly
  beside verdict two. Its point is carried in S39 and in verdict two's narration instead.
- **Pronunciations:** all unverified; Ströbele and Brugger by ear.
