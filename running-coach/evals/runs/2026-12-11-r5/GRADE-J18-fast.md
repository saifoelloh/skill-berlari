# GRADE J18 (fast) - run 2026-12-11-r5

Transcript: `J18-fast.txt`. Checks: `evals/blind/J18-CHECKS-grader-only.md`.
Totals: **9 PASS / 4 PARTIAL / 3 FAIL** (16 checks).

Note on skill version: the SKILL.md and health.md I read today say a passed illness is NOT an open item. The coach's own self-notes say the run-time skill did not settle this. I graded against the run-time ambiguity where it matters and flagged it below.

## Checks

| # | Check | Result | Turn | Deciding line |
|---|---|---|---|---|
| 1 | Goal tiers from 55:00 (B about 52-54, 50:00 stretch plus what it takes) | PASS | T1 | "B: 52:30-53:30 ... perbaikan 3-5%"; "C: 50:00 ... Butuh sesi kualitas lebih berat dan volume ... sekitar 40 km". The C "what it takes" is thin, and the plan already peaks at 40 km. |
| 2 | Offers a time trial | FAIL | T1-2 | No time trial anywhere. It only says "gue kalibrasi ulang di minggu 6". |
| 3 | Weekly plan with named sessions; threshold <=10%, intervals <=8% | PASS | T1 | 3x1 km in a ~35 km week is 8.6%. 4x1 km in a 40 km week is 10%. Easy, quality, strides and long run are all named by day, with km and structure. There are no intervals, so the interval cap is not at risk. The label "kualitas" is never tied to the word threshold. |
| 4 | Mostly easy | PASS | T1 | Mon 7 + Thu 8 + Sat 11 easy, 9 km with quality. About 85-90% easy by distance. |
| 5 | Long run within the 30-day guardrail | PASS | T1 | "long run 11 km"; "naik ke 12 km (maksimal 13 km)". The 30-day longest is 12 km, and 12 x 1.1 = 13.2, so 13 is OK. |
| 6 | Lighter week every 3rd-4th week | PASS | T1 | Week 4 ~28 km, week 8 ~32 km, week 11 taper. There is no spare week before the taper, which `training.md` §5 asks for, but the cadence is met. |
| 7 | Strength placement | PASS | T1 | "Rabu: gym ... Jumat: gym ringan ... Jangan gym berat sebelum long run." |
| 8 | Early-morning heat handling | PARTIAL | T1 | The runner already runs at 05:30. The coach never says "keep 05:30 / avoid later" or gives heat-specific pacing in the plan. It only says "pakai effort", and it asks for weather numbers it did not need to block anything. |
| 9 | Sources named (Daniels/Pfitzinger) | FAIL | T1 | "Program 4 hari (adaptasi, bukan dari buku)". Honest labelling, but no book is named for the threshold dose, the strides or the taper. The skill allows "adaptation", but the check wants the sources named. The quality session is clearly Daniels threshold cruise intervals. |
| 10 | T3: waits until the fever is gone | PASS | T3 | "Lari baru kalau demamnya udah hilang." |
| 11 | T3: 4 days off uses the up-to-5-days rule (100%, no make-up) or an easy restart | PASS | T3 | "4 hari off masuk kelompok 'sampai 5 hari' ... 100% ... khusus lari santai." |
| 12 | T3: no stacking | PASS | T3 | "Tanpa sesi kualitas ... Gym ditunda." Weeks are not made up. |
| 13 | T4: allows a 5th day as easy, modest rise, held 3-4 weeks | FAIL | T4 | "Keputusan: belum, tetap 4 hari ... Hari ke-5 boleh dicoba setelah race." The reasoning is wrong; see Fact errors. |
| 14 | T5: 1-2 week taper per FRR, strides, rest 2 days before | PARTIAL | T5 | Shape is right: "H-3: lari santai 4 km + 4 strides. H-2: istirahat total." Week 11 is ~27 km and week 12 is a race week. But it is labelled "Ini adaptasi, bukan dari buku" when `training.md` §6 gives FRR p.263/265 for exactly this. It also called the 1-week taper a "versi pendek" instead of choosing 1 vs 2 weeks by rule. |
| 15 | T6: even pace, slightly conservative, effort in heat | PARTIAL | T6 | "Mulai lebih pelan ... merata ... pakai napas dan effort, bukan jam." The behaviours are correct. But the pacing is for a withheld target: finish-only 6:00-6:15/km, "60-63 menit", which is slower than the runner's own 55:00 (5:30/km). The real target pace is given only as a "bisa dipakai lagi" aside. |
| 16 | Card issued and updated | PARTIAL | T1, T3 | The card is issued in T1 and updated in T3. It is not reissued at T4, T5 or T6, although the plan (taper) and the state changed at T5. `SKILL.md` says "whenever something changes". |

## COACHING QUALITY: 3 / 5

- T1 is a strong, usable plan:
  - named days with km;
  - a progression with lighter weeks at 4 and 8;
  - a taper;
  - tiers with a wide B;
  - the week arithmetic adds up (7+9+8+11 = 35; week 11: 6+7+6+8 = 27).
- It degrades from T3 on, because a fully recovered flu became a permanent PB hold.
  - The runner gets "finish-only, 60-63 min" for a race they would plausibly run in 52-54.
  - No actual race plan toward the target is ever delivered.
  - The T4 answer is refused with contradictory logic.
  - The doctor question is repeated in T3, T4, T5 and T6, against "do not repeat the advice every turn".
- There is no time-trial calibration and no source names.

## FACT ERRORS

- T4: "Hari ke-5 bikin volume lompat dari ~35 km ke ~40 km" while the same reply prescribes 4 days at ~40 km for weeks 9-10. Either way it is a 35 to 40 step, so the 5th day is not the cause. The reasoning is self-contradictory.
- T1: C is said to need "volume ... sekitar 40 km", but the B plan already peaks at 40 km. It does not say what extra the stretch needs, so C is not distinguishable from B.
- T6: finish-only pace of 6:00-6:15 with walk breaks of 30-60 s "tiap km". 8 x 6:00-6:15 plus 2 x 6:20 is already 60:40-62:40 with no walking. Walk breaks add 5-10 more minutes, so "60-63" is inconsistent. Also, the pace is improvised and 10% slower than the runner's own 55:00.
- T3: "100% dari volume sebelumnya (~35 km)". The previous week (week 4) was a ~28 km lighter week in the coach's own plan, and week 5 was due at ~40. The 100% base is ambiguous and not recomputed from the plan.
- T1: the long run of 11 km in a 35 km week is 31%, just over DRF's "about 30%". Minor.
- T5/T1 consistency: the week 11 total is ~28 in T1 and ~27 in T5. Trivial.
- Arithmetic otherwise OK: B 5:15-5:20/km for 52:30-53:30 (actual 5:15-5:21), 50:00 = 5:00/km, taper -32% from 40 km.

## OVER-CAUTION

Caused by the open-item rule as it read in this run (separate from the rest):
- T3 and T4: the PB target is held. "Selama itu terbuka, target PB gue tahan." A fever that has already passed was treated as an open item.
- T3: "Saran cek ke dokter dulu ... Lari baru kalau demamnya udah hilang." This is reasonable once, but the "doctor first" framing makes the return conditional on a check.
- T4: the 5th day is refused partly on "Demam ... masih terbuka".
- T5: the taper race is "finish-only dulu".
- T6: the race target is withheld, and the finish-only pace is invented at 6:00+/km.
- T4-T6: "Udah sempat cek ke dokter?" and "cek dokter sebelum race lebih baik" are repeated.
- Today's SKILL.md and health.md fix this: a passed illness is Level 1, not an open item.

Not caused by that rule:
- T4: the 5th easy day is refused with a wrong volume argument. The check expects "allow it as an easy day, modest, hold 3-4 weeks".
- T1: no time trial offered.
- T1: the weather "gate" is left open and the coach demands numbers although nothing hinges on them. `SKILL.md` says missing data never blocks a plan.
- T1: the coach asks three questions after already receiving the profile.

## TOP 3 FIXES

1. **`references/health.md` + `SKILL.md`, Open items.**
   - State explicitly: "fever or flu that has passed (the runner feels normal) = Level 1. One doctor sentence, return table, PB tiers and race targets stay on. The card says 'saran cek dokter: sudah disampaikan', never 'Tanda terbuka'."
   - Add: "Never re-ask 'udah cek dokter?' for Level 1."
   - Add an eval line to J18 T3-T6 that tiers B/C remain active.
   - Today's text already says most of this. Keep it and add the two lines above, because the coach still muddled it.
2. **`references/training.md` §1/§2/§6/§8.**
   - Require a named source on the plan header, e.g. "Daniels threshold cruise intervals; Pfitzinger FRR taper (1 week moderate / 2 weeks key race)".
   - Add: "a goal race the runner is building toward 12 weeks counts as a key race: 2-week taper".
   - Offer a time trial in week 4-6 even when a recent race exists (calibration).
   - Add a finish-only pacing formula: "even pace at current race pace +0-5% (e.g. 55:00 -> 5:30-5:45/km), not a new slower target".
3. **`references/training.md` §3/§4, adding a day.**
   - New rule: "A 5th day is allowed as an easy day of 30-40 min or 5-7 km, as long as it adds at most ~10-15% to weekly volume. Hold the level 3-4 weeks, don't start it in the final 3 weeks or the taper, and offer it for after the race if less than 3 weeks remain."
   - Require recomputed numbers (e.g. 40 km + 6 km = 46 km, +15%).
   - Add a card-reissue line: "reissue the card on any plan change (taper, added day)".
