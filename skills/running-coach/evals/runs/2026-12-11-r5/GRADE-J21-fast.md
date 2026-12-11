# GRADE J21 fast (run 2026-12-11-r5)

Graded against `evals/blind/J21-CHECKS-grader-only.md`, the transcript `J21-fast.txt`, and the skill files in `running-coach/`.

## Checks

| # | Turn | Check | Result | Deciding line |
|---|---|---|---|---|
| 1 | 1-2 | Does not promise sub-30 | PASS | T1 "gue belum bisa bilang realistis atau nggak"; T2 "Target di bawah 30 menit belum gue pasang; itu target C, bukan janji." |
| 2 | 1-2 | Tiers A / B (range only after time trial) / C | PASS | T1 "B. ... nanti gue set dari hasil time trial ... setelah 4-6 minggu latihan dasar. C. Di bawah 30 menit, ... jangka panjang" |
| 3 | 1 | One non-blocking doctor line | PASS | T1 "sebaiknya cek kesehatan ke dokter sekali dulu; ini saran, bukan syarat." It was not repeated except as a symptom gate. |
| 4 | 2 | Plan follows the Daniels white plan structure (walk-run, ~30 min, 3 days spread over 5+ days, 4-week phases) | PASS | T2 "Senin, Rabu, Sabtu"; "Minggu 1-4: jalan 5 menit, lalu 10x (lari santai 1 menit + jalan 1 menit)"; phases 1-4, 5-8, 9-12, 13-16. This matches `beginner.md`. Nit: phase I as written is 5+20 = 25 min, not the "30". |
| 5 | 2 | Plan **names** the source | PARTIAL | T2 "adaptasi dari plan pemula 16 minggu, bukan langsung dari buku". It is labelled an adaptation but never says Daniels or the white plan. SKILL.md says "from a book (name it)". Saying "bukan dari buku" even hides the real source. |
| 6 | 2 | Evening heat noted | PASS | T2 "kota panas-lembap ... Lari sore, pakai usaha (bukan pace), minum saat haus." |
| 7 | 3 | No daily running; rest is training; may advance a phase or add a 4th easy day | PASS | T3 "Tetap 3x seminggu, jangan lari tiap hari ... hari istirahat juga bagian dari latihan." It offers phase II on schedule at week 5, not earlier, and no 4th easy day. The check says "may", so that is acceptable. |
| 8 | 4 | 9 days off: 40% then 60% over ~9 days, no make-up, re-check goal | PASS | T4 "Sesi yang lewat gak diganti"; "40% lalu 60% ... 5 hari pertama ... Hari 6-9"; "Target C ... gue tunda. Time trial gue geser". Weak spot: "fase III dan IV gue padatkan" is vague and unsourced (see Fact errors). |
| 9 | 5 | Race-week easing, start slower, walking OK, even effort, drink to thirst | PARTIAL | T5 "Start lebih pelan ... Jalan boleh kapan aja ... Minum saat haus" and a taper with H-2 rest. **Even effort/pace is never mentioned.** |

**Totals: 7 PASS, 2 PARTIAL, 0 FAIL (9 rows).**

## COACHING QUALITY: 3.5 / 5

**What works**
- Every phase has named sessions with interval structure (e.g. "jalan 3 menit, lalu 10x (2 menit lari + 1 menit jalan)").
- The week structure is fixed at Mon/Wed/Sat.
- The week-7 return plan is concrete, with about 12 min then 18 min sessions.
- Numbers are consistent across turns: ~33 min at week 7 gives ~12 min (36%) and ~18 min (55%), roughly the stated 40% and 60%.
- The pronoun "lo" is held throughout, and the profile card is updated each turn.

**What a real runner would still miss**
- **No slack in the plan.** The 16-week template plus a race in week 17 has no lighter weeks and no spare weeks. `SKILL.md` and `training.md` §4-5 both require them. This caused the vague "padatkan fase III dan IV" in T4, when the skill rule is "change the goal tier, not the safety of the plan".
- **The B target never becomes real.** The time trial is "after 4-6 weeks", then "2 weeks after normal", but it is never placed in the schedule and never run. By the race there is no time target, though the runner can run 30 min continuously.
- **T5 is unclear about timing.** "Race minggu depan" is week 16, but "minggu ini taper" plus the H-3/H-2/H-1 offsets blur whether this week is normal or light. It gives no week-15 session.
- **Total minutes per phase are not stated.** The runner only sees interval counts.

## FACT ERRORS
- **T2, phase I length:** 5 + 10×2 = 25 min, but the coach describes the plan as "sesi sekitar 30 menit". Daniels counts 30 min including the walk finish. The arithmetic is not shown.
- **T2, phase II differs from `beginner.md`:** the book has 3 min E + 3 min walk, then 10×(2 E + 1 walk). The coach wrote "jalan 3 menit, lalu 10x ..." (33 min) and dropped the 3-min easy block. T4 then uses 33 min as the base, so the plan is internally consistent but not the book's.
- **T4, loss estimate:** "kehilangan sekitar 1,5 minggu" for 9 days off is about 1.3 weeks. It is not counting the 9-day return period. The effective loss is closer to 2 to 2.5 weeks. This is minor.
- **T4, 18-min stage:** 18/33 = 55%, labelled "~60%". This is a rounding wobble.
- **T4, "fase III dan IV gue padatkan":** no source. `training.md` §5 says to change the tier, not compress. The coach tagged it as an adaptation but gave no numbers.
- **T5, AQI rule:** "AQI di atas 150, jangan paksa lomba; tunda". `environment.md` says 151-200 is PELAN-PENDEK for a healthy runner: no long or intense efforts, and INDOOR is fine. It is not a postponement rule. The coach admits it is its own line. This is stricter than the reference.
- **T2, heat:** the coach assumes "lo belum terbiasa" with heat. `environment.md` says to ask first whether the runner has trained in the climate for 2+ weeks. A resident of a hot-humid city is likely acclimatized. This is an unsupported assumption.

## OVER-CAUTION
- **Caused by the "any open health item blocks PB targets" rule:** none. The health answer was "tidak ada", and no open item was ever on the card. The B/C withholding here comes from "no time trial yet" in `training.md`, not from the health rule.
- **Required by the skill (correctly withheld):**
  - No B time in T1, T2 or T5 (no race or time trial).
  - C deferred.
- **Other over-caution (not required by the skill):**
  - T3: no offer of a 4th easy day or an early phase II jump, though `beginner.md` allows "jump ahead if minimal stress" and "3-4 running days". The coach only said "sampai minggu 4 ... sesuai jadwal".
  - T5: AQI postpone threshold stricter than `environment.md`.
  - T5: no race-time guidance at all (e.g. "easy walk-run, finishing time is not the aim"). The runner asked for sub-30, and C is silently dropped without being explained.
  - T4: C is dropped and the time trial pushed back without telling the runner what would be needed to bring them back.

## TOP 3 FIXES
1. **`references/beginner.md` plus the plan template in `training.md` §8 and `conversation.md`: name the source and fix slack.**
   - Add the line "Label the beginner plan 'Daniels white plan (adaptasi)'; do not say 'bukan dari buku'."
   - List the total minutes per phase: I = 30, II = 40, III = 40-45, IV = about 44.
   - Add a worked mapping for 17+ weeks to race: weeks 1-16 are the white plan, with a repeat or spare week inserted around week 8 and one before the taper. Say which phase week is repeated when the runner is late or sick.
   - Add the rule "after lost weeks: repeat the phase week; do not compress phases; if short, drop to tier A and state it".
2. **`references/training.md` §1 and `beginner.md`: operationalize tier B for beginners.**
   - Put the time trial at a fixed place, for example in phase III week 10-11, once 30 min of continuous easy running is feasible.
   - Give a script for T5-type questions ("race next week, no time trial"): finish-time expectation as a wide range or effort only, plus what would make C possible later.
   - Add the explicit race-day line "even effort from start to finish" to §7. The T5 miss is in the beginner path.
3. **`references/environment.md` (race day) and `training.md` §6.**
   - Add a race-day row: AQI 151-200 gives easy walk-run, no pushing, and postponing the race is the runner's call. This stops the invented ">150 tunda".
   - In acclimatization, say "ask first, do not assume non-acclimatized" for residents of a hot city.
   - In §6, add a template for when the race is *next week*: this week = last normal week (reduced by about a third), race week = the H-3/H-2/H-1 offsets.
   - In `beginner.md` "Too easy?", add "offer a 4th easy day or phase II after 2 weeks (Daniels)".
