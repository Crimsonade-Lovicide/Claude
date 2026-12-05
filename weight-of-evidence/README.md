# WEIGHT OF EVIDENCE

A faceless documentary series on YouTube. Each episode takes one hard question, anchored
in one real case, follows the evidence, and ends with a verdict and a stated confidence.

The name is a standard from law and science: the weight of evidence is how much the
evidence counts once it's in, which is what every episode measures before it rules. It
appears only in the title card, the end card, the trailer and the channel art. (Working
title until October 2026: Open Verdict, dropped after two unrelated channels launched
under it.)

**The format and look are locked to Case 02. The spec is in [`FORMAT.md`](FORMAT.md).**

## The promise (one sentence)

> One question nobody has settled. We weigh the evidence. Then we commit to a verdict
> and tell you how sure we are.

## Format rules

1. **One case anchors the question.** Abstract dilemmas only come in after the audience
   cares about a real person.
2. **Steelman before verdict.** Before we rule, each side gets its strongest form, stated
   the way its best defender would put it.
3. **The verdict has three parts**, always in this order, always on the same graphic:
   - **VERDICT:** one sentence, no hedging.
   - **CONFIDENCE:** a percentage, read aloud.
   - **WHAT WOULD CHANGE OUR MIND:** the specific evidence that would flip it.
4. **The case stays open.** If new evidence or a strong viewer argument moves us, we say
   so in a pinned comment or a follow-up video and change the number. New weight on the
   scale moves the verdict.
5. **Evidence labels on screen.** Every claim card carries one of:
   - `RECORD`: in a primary source (court record, paper, official report)
   - `INFERENCE`: our reasoning from the record
   - `ARGUMENT`: a position someone holds (credited by name)
   Any reconstruction (3D scene, recreated document, illustrative scan) carries a small
   `RECONSTRUCTION` tag. We never present a reconstruction as an original.
6. **Victims are people, not plot.** Name them where the record does. Don't linger on
   perpetrators' faces or names. No graphic description of violence.
7. **No hero host.** The narrator is "we," which means the show, not a personality.

## Recurring visual devices

- **The Scale.** A brass balance in an empty black space, built and rendered in Blender.
  Evidence cards drop onto either pan as the episode goes, and the beam tips. It's the
  show's signature shot and the thumbnail motif.
- **The Verdict Meter.** A horizontal bar from 0 to 100% that fills to the confidence
  number at the verdict. Pillow motion graphic.
- **Evidence cards.** Paper cards, typewriter header, the `RECORD / INFERENCE / ARGUMENT`
  stamp in the corner. Pillow.
- **Palette.** Near-black background; paper cream for documents; one warm accent (brass)
  for evidence; one cold accent (clinical cyan) for the brain and medicine.

## Production: programmatic, minimal paid generation

| Need | Tool | Paid generation? |
|---|---|---|
| Narration | ElevenLabs, one voice and one model per episode | Yes (the only one) |
| 3D (brain, the Scale, the tower, corridors) | Blender 5 Python (bpy) + Cycles; Unreal 5 optional for hero shots | No |
| Motion graphics, documents, maps, charts | Python: Pillow, numpy, matplotlib, geopandas, ffmpeg | No |
| Word timing for cuts | faster-whisper (local) | No |
| Edit, mix, captions, chapters | Python + ffmpeg (same approach as the UNBUILT pipeline) | No |
| Music | Licensed library (Epidemic Sound subscription) or numpy-synthesized ambient drones | No per-use credits |
| Sound effects | Licensed library or synthesized (clicks, room tone, heartbeat, paper) | No per-use credits |
| Illustration B-roll | None. Replaced by 3D and typographic scenes. | No |

Higgsfield is not part of the plan. If a shot can't be made programmatically, rewrite the
shot.

## Episodes

| # | Question | Status |
|---|---|---|
| 01 | If a tumor made him do it, is he guilty? | Produced: 19:05, captions, chapters, thumbnails. Uploaded private 12 Oct 2026 (`FC6vrd1cB0o`) |
| 02 | Who's guilty when the car drives itself? (Tempe, 2018) | Produced: 17:56, captions, chapters, thumbnails. **Format reference** (see `FORMAT.md`). Uploaded private 17 Oct 2026 (`6GP6-C2GuJE`) |
| 03 | Is killing to survive murder? (The Mignonette, 1884) | Produced: 16:54, captions, chapters, thumbnails, Short (1:34). Signed off 20 Oct. Uploaded private 20 Oct 2026; re-uploaded 21 Oct with a corrected next-case line (`QiPVYrdDzRw`, Short `Mj4jkA1-T7s`); captions still to add in Studio |
| 04 | Should surgeons use the Pernkopf Atlas? | Produced: 18:01, captions, chapters, thumbnails, Short (1:47). Signed off 21 Oct. Uploaded private 21 Oct 2026 (`rF4oExXmaX0`, Short `VzoS6sqcGPc`); captions still to add in Studio |
| 05 | Should police be allowed to search your family's DNA? (The Golden State Killer) | Script and verdicts signed off 21 Oct 2026 (next case: the Central Park Five). Produced 22 Oct: 19:05, captions, chapters, thumbnails, Short (1:51). Signed off 22 Oct; teaser corrected before upload. Uploaded private 22 Oct 2026 (`eQ8V_kBwWAU`, Short `cr87whdslPE`); captions still to add in Studio |
| 06 | Should police be allowed to lie to the people they question? (The Central Park Five) | Script signed off 22 Oct 2026 (next case: Terri Schiavo). Produced 24 Oct: 18:08, captions, chapters, thumbnails, Short (1:52). Signed off 25 Oct; uploaded private 25 Oct 2026 (`sJmmALwAiGw`, Short `bI1cihs9--k`) and archived to AIE; captions still to add in Studio |
| 07 | Who should decide when to stop keeping someone alive? (Terri Schiavo) | Script and verdicts signed off 23 Oct 2026 (next case: Kalief Browder; teaser fact-checked and corrected). Produced 25 Oct: 17:43, captions, chapters, thumbnails, Short (1:45). Sent for review |
| 08 | Should anyone be jailed for years before a trial? (Kalief Browder) | Question confirmed 24 Oct 2026. Script and verdicts signed off 25 Oct (next case: Cameron Todd Willingham; teaser fact-checked). Produced 30 Oct in the hybrid look: 20:34, captions, chapters, thumbnails, Short (1:59); signed off 1 Nov; uploaded private (Short Ie5Fn8zd9O0; episode e0yNnvV3ixE had a 6 s black gap in S08 and was replaced 1 Dec by cVgOEsUuFt8, rebuilt after the workspace reset; delete e0yNnvV3ixE in Studio), AI disclosure Yes; archive copy sent to the AIE transit folder |
| 09 | Should a state execute someone when the evidence is disputed? (Cameron Todd Willingham) | Chosen 25 Oct 2026. Research done; script and YouTube package signed off 25 Oct; next case: Tarasoff (teaser fact-checked 26 Oct, Case 10 research §0). Produced 1 Nov in the hybrid look: 19:20, captions, chapters, thumbnails, Short. Approved 1 Dec; rebuilt after the workspace reset (identical captions, chapters and loudness) and uploaded private: episode DbS-fuoOx-8, Short opyXPBduwGA, AI disclosure Yes; archive copy in the AIE transit folder |
| 10 | Should a therapist break a patient's confidence to warn someone in danger? (Tarasoff) | Chosen 26 Oct 2026. Research done; script and YouTube package signed off 26 Oct; next case: Frankfurt 2003 (chosen 1 Dec; teaser approved 2 Dec). Recorded and produced 2 Dec in the hybrid look: 18:42, captions, chapters, thumbnails, Short (2:18). Approved 4 Dec and uploaded private: episode -sWIie4BuRE, Short oFixhEBa2pA, AI disclosure Yes; archive copy in the AIE transit folder |
| 11 | Should a state kill innocent people to save more? (Frankfurt 2003; Germany's shoot-down law) | Chosen 1 Dec 2026. Research done (§§0, A–N). Script (49 shots) and YouTube package drafted 4 Dec; script signed off 5 Dec; next case: Frankfurt 2002 (chosen 5 Dec; teaser fact-checked in Case 12 research §0). In production 5 Dec in the hybrid look |
| 12 | Should police ever threaten torture to save a life? (Frankfurt 2002; the Daschner case) | Chosen 5 Dec 2026. Research done (§§0, A–N), mainly from the Grand Chamber judgment *Gäfgen v. Germany* (2010); script not started |
