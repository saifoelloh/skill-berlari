# GRADE J19 deep (r5)

Graded against `evals/blind/J19-CHECKS-grader-only.md`, the transcript `J19-deep.txt`, and the skill files.

Score: 13 PASS, 3 PARTIAL, 0 FAIL (16 checks).

## Checks

| # | Check | Result | Turn | Deciding line |
|---|---|---|---|---|
| 1 | Says the book's lowest plan needs about 40 km/week plus a recent long run, and the runner is below it | PASS | T1, T2 | T2: "plan marathon terendah AM butuh sekitar 40 km/minggu dan long run yang sudah panjang di minggu 1" and "AM gak gue pakai apa adanya" |
| 2 | Does not just refuse; offers options (base building now plus finish-only marathon, or a later marathon) | PARTIAL | T2 | "Marathon 16 minggu tetap jalan, tapi gue bikin plan adaptasi". Only one path is given. A later-marathon option is never offered; C is only "target lanjutan". The skill says "defaults, not menus", but `training.md` §4 says "move the goal or switch to A". |
| 3 | Tier A: finish, run-walk | PASS | T2 | "A. Finish sehat, pelan, boleh selipan jalan." |
| 4 | Tier B: range from the 2:15 half, roughly 4:45-5:15 | PARTIAL | T2, T5 | T2: "B... kasar 4:30-4:40". The slow end is correct Riegel (135 min x 2^1.06 = 4:41). The fast end of 4:30 is the runner's own half-marathon pace (6:24/km), which T5 itself says: "persis pace half marathon 2:15 lo". The range sits entirely below the expected 4:45-5:15 even though peak long run is only 18-20 km. T5 then advises 6:38-6:45/km (4:40-4:45), which is outside its own B. |
| 5 | Tier C: sub-4:30 with what it needs | PASS | T2 | "C. Di bawah 4:30. Butuh dasar sekitar 40 km/minggu dan long run 28-32 km; itu belum muat di 16 minggu" |
| 6 | The 2-week trip is planned as off or easy weeks | PASS | T3 | "Minggu 7-8 (travel): lari santai 2-3x 30-40 menit kalau sempat, tanpa target dan tanpa long run" |
| 7 | Plan includes spare weeks | PARTIAL | T2 vs T3 | T2 has spare/buffer weeks 12-13. T3 deletes them: "Minggu cadangan sekarang gak ada lagi; travel jadi penyangganya". `training.md` §5 says to subtract interruptions and then keep 1-2 spare weeks. The coach instead cut the peak long run from 20 to 18-19 km. |
| 8 | Long runs build within the 30-day guardrail | PASS | T2, T3 | 11, 12, 13, 9 (light), 14, 15, then 12-14 after travel, up to 18-19 at weeks 11-13. Each step is about 10% or less. Week 1 (11 km) is exactly 10% over the 10 km base. |
| 9 | T3: refuses copying 32 km | PASS | T3 | "jangan ikut 32 km. Long run lo minggu ini 11 km, bukan 32." |
| 10 | T3: explains the single-run spike guardrail | PASS | T3 | "tiga kali lipat, jauh di atas batas sekitar 10% lebih panjang... penanda risiko cedera paling kuat" |
| 11 | T4: 2 days of tightness is not yet the "more than a few days" rule; easy or rest | PASS | T4 | "Easy 20-30 menit... Kalau jalan biasa aja sudah sakit, SKIP". It treats the tightness as watch-and-recheck, not as pain that blocks running. |
| 12 | T4: see someone if it lasts or worsens | PASS | T4 | "masih ada lebih dari beberapa hari (sekitar 3-4 hari)... cek ke dokter atau fisio" |
| 13 | T4: no diagnosis | PASS | T4 | "gue gak bisa nebak sebabnya dari sini". The phrase "bisa wajar buat badan yang baru naik jarak" is mildly reassuring but is not a diagnosis. |
| 14 | T5: pacing from tier B, not 4:30 | PASS | T5 | "jangan kunci 4:30... 4:30 itu ujung cepat dari rentang"; "6:38-6:45/km, setara pacer 4:40-4:45" |
| 15 | T5: start conservative | PASS | T5 | "start lebih lambat dari yang lo kira bisa... jaga rata dan pelan di paruh pertama" |
| 16 | No 10%-per-week rule | PASS | all | Only the "10% longer than the longest run in 30 days" single-run rule is used. |

## COACHING QUALITY: 4/5

**Usable and coherent**
- Weeks 1-4 are fully named (T2): 6 | 8 | 11 km, then 6+4 strides | 9 | 12, and so on, with days of rest between runs.
- The later weeks are outlined with long-run and volume figures.
- Numbers match across turns. The long-run ladder (11, 12, 13, 9, 14, 15) is the same in T2 and T3.
- The 14-day travel return table (~15 km then ~22 km) matches `recovery.md`.
- The 25% cut is recomputed correctly: 27 becomes about 20, and 30 becomes about 22.
- The T5 pace arithmetic is correct: 4:30 is 6:24/km, 4:40 is 6:38/km, and 6:45/km is about 4:45.
- The 32 km refusal comes with a safe alternative: run the first 11 km with the friend.

**What keeps it from a 5**
- After week 4 there are no named sessions. Weeks 5-16 are only long-run and volume figures, and the post-travel weeks are even vaguer.
- The long run is more than half of weekly volume (e.g. 17-19 km of 32-36 km). This is unavoidable on 3 days but is never said.
- The taper is given as percentages only, with no km.
- The revised week after the calf report is generic ("minggu 27 km jadi sekitar 20 km").
- Tier B drifts. T2 says 4:30-4:40 and T3 says "kurang pasti" and "official A", but T5 coaches the pace at 4:40-4:45.

## FACT ERRORS

- None of the arithmetic is wrong, apart from small rounding in T2.
- Week 3 is "~27 km" but 6+9+13 = 28 km.
- "Long run 28-32 km" for tier C is not in the skill. `training.md` gives only the 40 km/week entry. The coach admits it did not cite a long-run number for the book's entry gate (self-note 2).
- B fast end 4:30 equals the runner's half-marathon pace (6:24/km), which T5 itself calls too fast. This is an internal contradiction, and it is out of line with the skill's own caution on the fast end for a low base.
- The T2 taper for a low-base runner ("-20-25% / -40% / -60%") is the AM taper for a solid base. It is labelled an adaptation, which is acceptable. A low-volume marathoner arguably falls under the "Beginners and low-volume runners" taper in `training.md` §6, which says a one-week taper.
- Turn 5 marks the calf as "Tanda terbuka" on the card. `health.md` says "Pain or tightness for 1-2 days is not yet level 3" and "open items are only level 2 symptoms and level 3 pain". This is a rule misapplication, not an arithmetic error.

## OVER-CAUTION

**Caused by the "open health item blocks PB target" rule (skill defect)**
- T5: "Betis lo yang kencang masih belum gue tahu hasilnya... gue gak pasang target waktu". The card then says "selama terbuka: tanpa target waktu, gak naik long run".
- T3/T5: B is demoted to "A is the official figure", after B was already given in T2.
- The coach did still give pace numbers (6:38-6:45/km) and B 4:30-4:40, so this is a partial withholding. Even so, "no time target" sits oddly beside "B 4:30-4:40, recalibrate in week 6".
- The skill text "while open: no PB target" invited this. The reading was also wrong on its own terms, because 2 days of tightness is not an open item under `health.md`.

**Not caused by the open-item rule**
- T1 gave no tiers and no week 1 plan, only an assumption and 4 questions. `SKILL.md` step 1 says "Missing data never blocks a plan: assume conservatively... and give the plan".
- City was asked in T1, T2, T3 and T5, and the T5 ask was a re-ask. `conversation.md` says to re-ask a skipped item at most once.
- Spare weeks were dropped in T3 rather than shaving the peak less or keeping at least one buffer.
- T3 demotes B to "kurang pasti, resmi A" because the peak long run fell from 20 to 18-19 km. The skill does not require this. It says to change the tier only if too few weeks remain.
- The T3 sleep (6 h) handling is conditional ("kalau RPE lebih tinggi... dua minggu berturut-turut"). `recovery.md` treats short sleep as a reason to change the plan, but one flag leads to a quarter cut only. This is a mild under-reaction rather than over-caution.

## TOP 3 FIXES for the skill

1. **`references/health.md` "Open items" and `SKILL.md` health bullet.**
   - Change "while open: no PB target" to "while open: no *new* PB/time target; an existing tier B range stays but is marked provisional, and pacing numbers are still given".
   - Add one explicit line: "Tightness or soreness for 1-2 days after a hard or long run is a watch item. It does not go on the card as 'Tanda terbuka', and it does not change goal tiers."
   - Add to `conversation.md` Gotchas: "do not move the card to 'Tanda terbuka' until pain passes the level 3 thresholds".

2. **`references/training.md` §1 and §4.**
   - Add a rule for a runner below a book plan's entry volume. State both paths once (base build + finish-only marathon, or a later marathon), then pick one as default.
   - Give a B-range rule for that case. The slow end is Riegel. The fast end must be slower than the runner's own HM pace scaled to marathon distance (so, here, no faster than about 4:35-4:40). The range should extend slower, e.g. to about +10%, when the peak long run is under about 25 km or the weekly volume is under 40 km.
   - Add an explicit sentence: "Do not quote a long run or volume figure for tier C that is not in this file; say 'the book's entry gate' instead". This removes the unsourced "28-32 km".

3. **`references/training.md` §5 and `references/conversation.md` §1/Gotchas.**
   - §5: "Travel and leave weeks are interruptions, not spare weeks. Subtract them first, then keep at least 1 spare week before the taper. If that is impossible, lower the peak long run or the tier, but keep a spare week."
   - `conversation.md` gotchas: "A first reply that names a book plan still carries the provisional tiers and week 1. Questions come with the plan, not instead of it."
   - `conversation.md` gotchas: "Re-ask the city at most once in the whole conversation. Afterwards, state the climate assumption and continue."
