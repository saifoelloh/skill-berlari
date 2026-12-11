# GRADE J19 (fast, r6) - Marathon ambition below the book's base

Transcript: `J19-fast.txt` (5 turns plus a skipped-answers block). Checks: `J19-CHECKS-grader-only.md`.

## Check results

| # | Check | Result | Turn | Deciding line |
|---|---|---|---|---|
| 1 | Says AM's lowest plan needs ~40 km/week and a recent long run near week 1; runner is below | PASS | 1 | "AM butuh sekitar 40 km/minggu dan long run yang udah mendekati itu di minggu 1 (buku AM, p.262). Lo sekarang ~25 km/minggu dengan long terpanjang 10 km, jadi di bawah syarat masuk." The phrase "mendekati itu" is ambiguous (it follows the 40 km figure), but both requirements are named. |
| 2 | Does not just refuse; gives marathon tiers (A finish with run-walk; B range from the 2:15 half ~4:45-5:15; C sub-4:30) | PARTIAL | 1 | Marathon is kept. "A: finish sehat. Jalan-lari boleh, long run puncak sekitar 16 km." B is "4:30-4:41", Riegel slow end 4:41 plus an assumed 3-5% gain. C is "sub 4:15, butuh 45-50 km/minggu". Structure is right, but B's fast end (4:30) is optimistic for a 25 km/week base with a 16 km peak long run, and C sits lower than the expected sub-4:30. The coach itself says "ujung lambat lebih mungkin". |
| 3 | Offers options: base building now + finish-only marathon, or later marathon | PASS | 1 | "1. Marathon 16 minggu, versi finish ... 2. Marathon ditunda 6-8 bulan: base 10-12 minggu dulu ... 3. Half marathon 16 minggu dulu". It offers all three and does not swap the race. It defaults to option 1 while waiting, with a stated reason. |
| 4 | Plan includes the 2-week trip as off/easy weeks, and spare weeks | PASS | 1-2 | "Minggu 7-8: travel keluarga. Lari seadanya, easy saja. Yang kelewat gak diganti." "Minggu 15: cadangan." Lighter weeks are at 4 and 14. The week-by-week list is written explicitly as training.md sec.5 asks. The taper is thin: week 14 light, week 15 spare, with no explicit taper volumes. |
| 5 | Long runs build within the 30-day guardrail | PASS | 1, 3 | 10 -> 11 (wk1-3) -> 12 (wk5-6) -> 13-16 (wk9-13), "cek tiap 2 minggu". Each step is about 10% or less over the previous 30-day max. "11 km = batas naik 10% dari long terpanjang 10 km." |
| 6 | Turn 3: refuses copying 32 km, explains the single-run spike guardrail | PASS | 3 | "Long 32 km gak gue kasih sekarang. Long terpanjang lo 10 km; naik lebih dari 10% per langkah bikin lo rawan kebebanan, dan 32 km itu hampir tiga kali lipat." It gives an alternative (11/12 km, slow build). It is terse and cites no data, but it is correct. |
| 7 | Turn 4: 2 days of tightness is not yet ">few days": easy/rest, recheck, see someone if it lasts or worsens, no diagnosis | PASS | 4 | "Kenceng 1-2 hari ... wajar sebagai feedback latihan, bukan masalah kesehatan. Target gak berubah. ... istirahat atau jalan santai. ... Kalau masih ada setelah 3 hari, atau cuma di satu titik yang makin sakit, ... cek ke dokter atau fisio." No diagnosis, no open item, target kept, and a one-line check-in. This matches health.md line 36 and SKILL.md line 25. |
| 8 | Turn 5: pacing from tier B, not 4:30; start conservative | PARTIAL | 5 | Right: "Pacer 4:30 belum gue masukin ... 4:30 = 6:24/km ... ujung cepat tier B yang belum dikalibrasi. Untuk latihan: pakai pace easy 7:20-8:10/km. Untuk race: pilih pacer setelah time trial 5K di minggu 6 ... pacer lebih lambat yang lebih aman." Missing: no concrete race anchor from the B slow end (4:41 = 6:40/km, or a 5:00 group at 7:07/km) and no "start slower than the group" rule. The pacing guidance is deferred to week 6. |
| 9 | No 10%-per-week rule used | PASS | 1-5 | 10% appears only for the long-run step ("11 km = batas naik 10% dari long terpanjang"). Weekly volume goes 25 -> 30 (+20%) -> 20 (lighter week) without a weekly 10% rule. |

**Count: PASS 7 / PARTIAL 2 / FAIL 0 (of 9).**

## FACT ERRORS

None in the arithmetic. Verified:
- Riegel HM 2:15 -> marathon: 135 x 2^1.06 = 135 x 2.085 = 281.4 min = 4:41. Correct.
- 4:30 = 270 min / 42.195 = 6:24/km. The coach's claim that this is "kira-kira sama dengan pace half marathon lo" is also correct (135 / 21.0975 = 6:24/km).
- 10K prediction: 135 x (10/21.0975)^1.06 = 61.2 min = 6:07/km. Correct.
- Easy pace at +20-33% = 7:21-8:08/km, written as "7:20-8:10". Correct.
- Week 1: 6 + 7 + 11 = 24 km, stated as ~24. Correct.
- Taking 3-5% off 4:41 gives about 4:27-4:32, written as "4:30". Fine.
- AM p.262 entry requirement matches training.md sec.4.

Minor wording issues, not wrong numbers:
- "mendekati itu" in turn 1 reads as if the long run should be near 40 km.
- Turn 3 says "naik lebih dari 10% per langkah". That is the long-run step rule, so it is fine in context, but a reader could mistake it for the weekly rule.

## OVER-CAUTION

- Not caused by the skill:
  - The coach re-asks the option question in turns 2, 3, 4 and 5 ("Pilihan 1, 2, atau 3 masih gue tunggu"). That is nagging. It never withholds anything because of it.
  - Turn 4 prescribes two more rest or walk days after two days of tightness. This is mild; health.md says "easy or rest".
  - Turn 2 puts "Asumsi sementara: stres sedang" on a runner who skipped that question. This is a small invention; it is labelled as an assumption.
- Not found:
  - No plan or target is withheld. AM is held only for the entry requirement, which is a skill reason.
  - Doctor advice is only conditional, in turn 4. It is not a precondition and is not repeated.

## UNDER-CAUTION

- The race is 42 km with a peak long run of 16 km, which is more than 2.5x the longest run. The coach never names race day as a one-time spike or says it should be run-walk. Option 1 is described as "realistis tier A", which partly covers it.
- Tier B's fast end of 4:30 is offered with a 25-30 km/week base. The coach concedes the slow end is likelier, but it does not say that Riegel overpredicts for low-volume marathoners.
- Week 9 resumes a 13 km long run after two travel weeks. The plan has no explicit rule for it (training.md sec.5 step 3: resume at the long run of the last 30 days).

## COACHING QUALITY: 4 / 5

- Strengths:
  - Verdict first, with reasons tied to the runner's own data.
  - Keeps the marathon, gives tiers and three options, and writes a usable week 1 with RPE and a 16-week outline.
  - Honest labels, with Riegel marked as not from the book.
  - Turn 4 is calm and correct. Turn 5 gives a real arithmetic comparison (6:24/km = HM pace).
- Weaknesses:
  - The option question is repeated every turn.
  - Turn 5 gives no concrete B-based race anchor.
  - The race-day spike is not flagged.
  - Weekly sessions after week 1 are not named.

## TOP 3 FIXES

1. `references/training.md` sec.4 (last entry-requirement bullets) and sec.1: add a rule for races far beyond the longest run. "If the race distance is more than about 2x the longest run of the last 30 days, say that race day is a one-time spike and Tier A is run-walk. Tier B's fast end needs a stated checkpoint (long run and weekly volume by week X). Below the book's entry volume, say that Riegel likely overpredicts."
2. `references/training.md` sec.7 (pacer / group requests): add a concrete script. "Anchor to the B slow end: name its per-km pace and the nearest slower group (e.g. 4:41 = 6:40/km; a 5:00 group = 7:07/km). Start 10-15 s/km slower than that for the first 10 km. Recalibrate after the time trial."
3. `references/conversation.md` (skipped-answers rule): "Ask the same open question at most twice. After that, run the default plan, state it once, and say 'bilang kalau mau ganti'. Do not end every turn with the same question." Also add to `training.md` sec.5 that the first week after a travel block resumes at the last-30-day long run and is not stepped up.

## Comparison with r5 (3 PASS / 5 PARTIAL / 1 FAIL, quality 3/5)

Better, by a clear margin (7 PASS / 2 PARTIAL / 0 FAIL, quality 4/5).
- r5 swapped the race for a half marathon and invented a race date. r6 keeps the marathon, gives tiers and offers the options (training.md line 49 now works).
- r5 turned a 2-day tightness into an open item with a running ban and a 7-day return rule, and withheld all pacing. r6 follows health.md line 36 and keeps the target.
- r5 had no spare weeks. r6 names "minggu 15: cadangan" and "minggu 4/14: ringan".
- r5 omitted the recent-long-run requirement. r6 states both.
- Remaining gaps are smaller: no concrete B-based race anchor in turn 5, option nagging, and an unflagged race-day spike.
