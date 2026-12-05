# Release schedule (confirmed by the owner, 22 Oct 2026)

Every episode is uploaded **private**. This schedule puts them out one a week. The order is fixed
because each episode's closing teaser names the next case: 01 → 02 → 03 → 04 → 05 → 06.

## The schedule

**One episode a week, Thursdays at 12:00 US Eastern** (9:00 Pacific; 17:00 UK, or 16:00 on
29 October, when the UK has changed its clocks and the US hasn't yet). The Short follows
on the **Sunday after**, with its Related video set to that week's episode, so each Short sends
viewers to an episode that is already live.

The day and time are an assumption, not a finding. Most of the cases are American, so the
audience is likely to be mostly in the US, and midday Eastern lands in the US morning and the UK
evening. Consistency matters more than the exact slot. After four episodes, YouTube Analytics
("When your viewers are on YouTube") shows the real best time, and we move to it.

| Week | Episode (public, Thu 12:00 ET) | Short (Sun 12:00 ET) | Studio steps done by |
|---|---|---|---|
| Thu 29 Oct | Trailer `eAZXxwX4b2E` + **Case 01** `FC6vrd1cB0o` | Sun 1 Nov · `T5RjIL720gw` | Tue 27 Oct |
| Thu 5 Nov | **Case 02** `6GP6-C2GuJE` | Sun 8 Nov · `glkhjcQDBig` | Tue 3 Nov |
| Thu 12 Nov | **Case 03** `QiPVYrdDzRw` | Sun 15 Nov · `Mj4jkA1-T7s` | Tue 10 Nov |
| Thu 19 Nov | **Case 04** `rF4oExXmaX0` | Sun 22 Nov · `VzoS6sqcGPc` | Tue 17 Nov |
| **Wed** 25 Nov | **Case 05** `eQ8V_kBwWAU` | Sun 29 Nov · `cr87whdslPE` | Mon 23 Nov |
| Thu 3 Dec | **Case 06** `sJmmALwAiGw` | Sun 6 Dec · `bI1cihs9--k` | Tue 1 Dec |
| Thu 10 Dec | **Case 07** `hOOC3jte4U0` | Sun 13 Dec · `ZKmIFNiwEGU` | Tue 8 Dec |
| Thu 17 Dec | **Case 08** `cVgOEsUuFt8` | Sun 20 Dec · `Ie5Fn8zd9O0` | Tue 15 Dec |
| Thu 24 Dec | **Case 09** `DbS-fuoOx-8` | Sun 27 Dec · `opyXPBduwGA` | Tue 22 Dec |
| Thu 31 Dec | **Case 10** `-sWIie4BuRE` | Sun 3 Jan · `oFixhEBa2pA` | Tue 29 Dec |

- **Case 05 moves to Wednesday** because Thursday 26 November is Thanksgiving in the US. The
  alternative is Thursday 3 December, with everything after it shifting a week.
- **Case 06** was produced and uploaded (private) on 25 October, well ahead of 3 December.
- **Case 07** was rebuilt in the hybrid look (FORMAT.md §2) and uploaded (private) on 26 October, with the
  AI disclosure set to Yes.
- **Case 08** was replaced on 1 Dec: the first upload, `e0yNnvV3ixE`, has a 6-second black gap at the end of
  the cold open (S08). Delete it in Studio; `cVgOEsUuFt8` is the corrected one. Dates kept by the owner on
  1 Nov, including Case 09 on Christmas Eve and Case 10 on New Year's Eve.
- **Case 05's teaser** was corrected before upload (four of the five confessed on video, not five).

## What has to happen before each date

The Studio steps (`channel/setup.md` §10) are yours; the API can't do them, or was blocked when
we tried:

1. **Captions:** Cases 01 and 02 have them. Cases 03, 04, 05, 06 and 07 still need the `.srt` uploaded.
2. **Test & Compare:** title 2 and thumbnail B, from each `youtube.md`.
3. **End screen:** two video slots on the end card. Point one at the previous case, and once the
   next case is live, update the other slot to it.
4. **After it goes live:** pin the verdict comment from `youtube.md`.
5. **The Short:** set its Related video to the episode before it goes public.

**Scheduling is done in Studio.** YouTube's API rejected a scheduled publish time on 22 October
("invalid scheduled publishing time", for a valid future time), so the videos uploaded through Make
can't be scheduled from here. In Studio: open the video → **Visibility** → **Schedule** → pick the
date and 12:00 in your time zone. Each scheduled video stays private, and editable, until then.
Schedule each Short the same way, for the Sunday after.

## After each release

Per the checklist, 48 hours after each episode goes public, compare its click-through rate and
average view duration with the previous case's first 48 hours, and note them in its `youtube.md`.
The Test & Compare result decides which title and thumbnail style to lead with next time.
