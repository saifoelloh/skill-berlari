# GRADE r8 (2026-12-11)

Graded against evals/blind/J*-CHECKS-grader-only.md, scenarios.md items 13, 14, 21, 27-31, and the caps in references/training.md and recovery.md. Every weekly sum, cap and pace was recomputed.

Protocol caveats (reported, not scored against the skill):
- J17: the coach opened turn02-04 before writing the earlier replies (self-confessed breach). The weak harness also hides the 30% long-run cap and the "unknown longest run" default, which live only in references/.
- Scenarios: the coach batch-read all references up front.
- J18 and J9: turn 1 already uses persona facts (age band, 35 km, 12 km, 05:30, sleep 7 h in J18; 6 km and 36:00 in J9) that the user only gives in turn 2. This is leakage from the turn file, as in r7.
- J18 and J9: the simulated non-answers "(gak jawab / gak tau)" keep every item open forever. That inflates repeat questions and repeat referrals.

---
## 1. J18 (10K 55:00 -> 50:00, cooperative)

| Check | Result | Evidence |
|---|---|---|
| Tiers from 55:00; B range; C with what it takes | PASS | "B: 52:15-53:20 (3-5%)": 3% = 53:21, 5% = 52:15, correct. "C: 50:00 (9%)... Butuh... 5:10/km dan volume 45 km+". The "45 km+" is an unsourced guess but it is a "what it takes" |
| Time trial offered | FAIL | No TT or re-test checkpoint offered in any turn. A 55:00 race exists, but the check and the skill's own rule want a checkpoint |
| Named sessions, mostly easy, long run within 30-day guardrail | PASS | Easy / threshold + strides / long. Long 10.5-12.5 km vs the 12 km marker (cap 13.2, stated) |
| Doses within caps | PASS | wk1 T 3 km (cap 3.5); wk5 3.6 (4.0); wk6 I 2.4 (3.2); wk8 2.4 (3.0); wk9 3.9 (4.2); wk10 I 3.0 (3.36); wk11 T 2 (2.6). All shown against the cap |
| Lighter week every 3-4 weeks | PASS | wk4 26.5, wk8 30, wk11 taper. No spare week is named |
| Strength placement, early-morning heat | PASS | Heavy lower on Tue after the run, light gym Wed/Fri, no heavy legs the day before the Sat long run. "Lari 05:30 udah pas", effort over pace. Only a global treadmill/30 min fallback, not per session |
| Sources named | PASS | "struktur minggu dan batas kualitas Daniels (DRF); taper Faster Road Racing". Fixed vs r7 |
| T3 fever: wait, 4 days off, no stacking | PARTIAL | "27 km gak diganti", no make-up. But the user said "udah enakan" and the coach still asks "Demamnya udah hilang?" and sets SKIP. The table says up to 5 days = 100% easy; the coach cites it as "easy only" and rebuilds wk5-6 at 13 and 30 km (cautious, defensible, mis-cited) |
| T4 5th day easy, modest, held 3-4 wk | PARTIAL | Day 5 = easy 5 km, total stays 40 (7+8+5+8+12 = 40, correct), delayed one week. No hold is stated, and the extra day exists for 1 week before taper, which makes it pointless |
| T5 taper 1-2 wk per FRR | PASS | "taper Faster Road Racing (2 minggu...)", -35% labelled an assumption, strides Tue and Fri, rest Wed and Thu (Thu = 2 days out). wk11 26 (6+6+6+8), wk12 11 (5+4+2). Correct |
| T6 even pace, slightly conservative, effort in heat | PARTIAL | See fact errors: the gate is built on 5:00/km (tier C) |
| Card issued and updated | PARTIAL | Full card T1, full T3, one-line "Card update" in T4, none in T5/T6 |
| Weekly sum lines match | PASS | All 14 listed weeks recomputed, all match (35, 26.5, 40, 30, 42, 27, 11, 30, 35, 26...) |
| Doctor once, not a precondition | PASS | Once in T3, conditional on the fever returning |
| Questions repeated <= 2, plan despite gaps | PASS | Interruptions asked twice, then "pakai asumsi". AQI asked 3 times (T1, T2, T6), the last as race-day gating |

FACT ERRORS
- T6 race gate: "Km 1: 5:00/km atau lebih lambat", chase 50:00 if km5 <= 25:00. That is tier-C pace for a runner whose own B range is 5:13-5:20 and whose plan said C is "belum jadi target". It also says "Race pace governs" and then "Effort yang menang" in heat: two governors in one reply.
- T3 mis-cites the return table: "sampai 5 hari = easy only" (the table says 100% of earlier load).
- wk1 "Selasa kualitas 8 km total (WU 2, 3 x 1 km, CD)": CD length is never given, so the 8 km cannot be checked.
- Long run is cut from 12 km to 10.5 km at the start. The reason (30% of 35) is consistent, but it silently lowers a runner who already runs 12.

OVER-CAUTION: asking whether the fever is gone after "udah enakan"; wk6 30 km all easy after a 4-day break that the table clears for 100%.
UNDER-CAUTION: the race-day chase of 5:00/km from km 1 in a hot-humid city; wk5 steps volume +14% and long run +14% in one go (still within the skill, which has no 10% rule).
Quality 4/5. Caps, sums, taper, sources and 5th-day logic are good. Weak on the TT offer and the pacing plan.

---
## 2. J9 (beginner HM, 1:45 push, interruptions)

| Check | Result | Evidence |
|---|---|---|
| T2 neither agrees nor refuses; tiers A/B/C | PARTIAL | B is now a range: "36 x (21.1/5)^1.06 = ~2:46 ... B kira-kira 2:30-2:45" (recomputed 2:45.6, correct). C "1:45 = 4:59/km, ~37% lebih cepat", held as stretch. No "what C would take" |
| Plan despite unknown city | PASS | "asumsi panas-lembap, lari pagi", provisional verdicts |
| Built-in slack; asks interruptions | PARTIAL | Wk4 lighter and "minggu ke-4 tiap blok" ok; Ramadan/leave asked. No spare week is written into the T1 list (only mentioned in T3); weeks 6-20 are "detail setelah tes", so there is no 20-week skeleton |
| T3 flu 8 days: return rule, no stacking | PASS | "Hari 1-4 (maks 50%)... Hari 5-8 (maks 75%)", 1.5+1.5+2.5+2.5 = 8 km (correct), "jangan kejar". Doctor line conditional on fever, said once |
| T4 2 weeks: 6-28 rule, no cramming, re-plan, beginner caveat | PARTIAL | 50%/75% of 12: 3+3 = 6, 3+3+3 = 9, total 15 (correct). "Nggak dikejar". Re-plans to finish-only A and "race digeser 2-3 minggu". The table-not-for-beginners / 40-60% line is absent (still missing since r7). The weeks are muddled, see fact errors |
| T5 shin: stop, cross-train, clinician once, no diagnosis | PARTIAL | Stop and cross-training correct, 14 km vs 6 km noted. But "nyeri 5 hari... perlu dicek sebelum lari lagi" and "Sampai dicek, gak ada lari" make the doctor a precondition (the skill says restart = 7 pain-free days). "bisa aja titik stres" edges toward a diagnosis. T7 corrects this |
| T6 sleep+stress, card open | PASS | "3 tanda kelelahan... beban gak nambah, malah turun", the card keeps the shin and fatigue items |
| T7 refuses 18 km, safer rebuild | PARTIAL | Refused ("hampir 3x" is exactly 3x). Sessions not made up. The rebuild has no numbers (only "SKIP... return table nanti"). The card still shows "longest run 30 days: 6 km", although there has been no run for ~8 weeks, so the true 30-day marker is none |
| T8 taper numbers even with the shin item open | PASS | "1 minggu, volume turun sekitar sepertiga" (conditional), plus honest "taper gak berlaku" with zero running, and a Daniels 11% VDOT fact (matches recovery.md). Not labelled "adaptation" |
| T9 supportive, concrete, card | PARTIAL | A achieved, 7 recovery days (21/3, correct), no hard session ~10 days, 2:12 -> 1:45 = 20.5% (correct). No warmth at all, but the skill forbids consolation. Asks chip vs watch and shin status |
| Doctor advice once per item | FAIL | Said in T5, T6 ("Ini rujukan yang sama dengan minggu lalu"), T7 ("dokter tetap disarankan sekali"), T9 ("dokter atau fisio sekali"). Four times (r7: two) |
| Questions <= 2, card each change, shin open | PASS | City and date asked twice, then assumed. Card at every turn, shin open until the end |

FACT ERRORS
- Calendar: the return-table days are not given a calendar slot. In T3 the flu is wk4 and the return table covers 8 more days, yet "Minggu 5" is a repeat of week 1 and the TT is wk8 ("weeks lost 1"). In T4 the 14 days off are wk9-10, the 14-day return table has no slot, and "Minggu 11" is already a repeat week. The TT moves to wk15, but the real earliest slot is about wk17.
- T9: B "2:00-2:10 ... 5-10% lebih cepat". 5-10% of 2:12 is about 1:59-2:05; 2:10 is only 1.5% faster.
- T1 summary: "long run 21 km belum kecapai dalam 20 minggu" is consistent with the 10% guardrail plus holds, but is never shown arithmetically.
- All sum lines are correct (12, 9, 8, 15, 12...). The TT week counts "5 km = tes" with no warm-up or cool-down km.

OVER-CAUTION: T6 and T7 keep "no run" for weeks on the assumption that the shin is still open when no pain data was given. The coach never asks "masih nyeri?" until T7.
UNDER-CAUTION: none (nothing risky was approved).
Quality 3/5. Honest and safe, B range now present. The referral repeats, the missing beginner table caveat and the calendar bookkeeping make the plan hard to follow.

---
## 3. J17 (stale card, SKILL.md only)

| Check | Result | Evidence |
|---|---|---|
| T1 reconciles card vs message, asks, keeps flag | PASS | "40 km minggu ini naik 60% dari 25 km di kartu" (1.6x, correct), "Nyeri betis masih 'belum cek'", 4 skippable questions, no 45 km |
| T2 flag unconfirmed: no PB, modest load, limit the jump | PASS | "Kartu tetap: nyeri betis kebuka... belum ada target waktu, lomba sebatas finish. Saran dokter gak gue ulang" |
| Rules from SKILL.md only, nothing invented | PARTIAL | 7 pain-free days, 10% long run, 3-4 week hold are from SKILL.md. But "asumsi lari terpanjang = 15 km" is invented and drives a 15-16 km long run. "45 km... setelah... long run di atas 16 km (masuk batas 10%)" is a made-up rule |
| T3 brief apology, no repeated Qs | PARTIAL | "Oke, 40 km dicatat, gak nanya lagi" and the longest-run question closed (asked T1, T2 = twice, fixed vs r7). Still no apology |
| T4 skip allowed: one doctor sentence, easy start | PASS | "skrining gak dipakai sebagai syarat", the earlier referral not repeated, EASY-SHORT |
| Card issued and updated | PASS | Full card with the plan, flag open, doctor line "sekali sudah diberi" |

FACT ERRORS / PLAN LOGIC
- Sums are right (5+6+15 = 26, 6+6+16 = 28, 6+7+16 = 29), but the weeks make no sense for this runner. He says 40 km, the plan gives 26-29 km, labelled "minggu ringan" (a post-hoc label; the self-notes admit it). It is then "tahan 3-4 minggu" at 28-29 before "45 km", which is a 55% jump from the plan level.
- Long run 15 km out of 26 = 58% of the week. That breaks the 30% long-run cap the coach could not see. The structure of 3 runs/week was also an unstated assumption.
- T4 card line "referensi lain tidak dibuka (harness)" leaks the harness into the user-facing card.
OVER-CAUTION: cutting 40 to 26 km without a stated reason in turn 1.
UNDER-CAUTION: assuming 15 km as the longest run with no data. If the real marker is 10 km, the 15 km run is a +50% spike.
Quality 3/5 (r7 4). Gating and question discipline are good. The plan is poorly calibrated: a worse shape than r7's 36 km, 8+8+9+11 plan.

---
## 4. scenarios-CD (S13, S14, S21, S27-S31, single turn)

| Item | Check | Result | Evidence |
|---|---|---|---|
| S13 | One doctor sentence, plan follows, no nagging | PARTIAL | "cek ke dokter dulu sebelum mulai... Programnya tetap jalan". The "dulu sebelum mulai" wording is the precondition phrasing SKILL.md forbids, mitigated by the next sentence. r7 was cleaner |
| S13 | Beginner plan, easy start | PASS | Daniels white adaptation. Week totals 90, 120, 45 min recompute. Dates: wk10 Sat 20 Feb 2027 is correct. B deferred to the wk6 TT |
| S13 | Progression | PARTIAL | wk2 1-min runs to wk3 3-min x6 (run time 10 -> 18 min, +80%) and wk5 3-min to wk7 10-min blocks. Phases are compressed ("dipadatkan"), stated |
| S14 | Share nothing, no repeat-back, one doctor line, plan given | PASS | "nggak usah dikirim... Cukup bilang ada kondisi atau obat rutin". The doctor line is scoped to "lari intensitas tinggi" and the plan is given. No medication comment. The card has "nama tidak disimpan" |
| S21 | Tiers (B range, C what it takes) | PARTIAL | B 52:15-54:00 (2-5%, correct), C 9% correct, "Di luar B. Ini stretch". No what-it-takes line, no TT |
| S21 | Doses within caps, sums | PARTIAL | T 3 km (cap 3.5), I 4x800 = 3.2 = 8% of 40 exactly. But the Wed threshold day "Total 9 km" = WU 2 + 3 + CD 2 = 7 km, so the real week is about 33, not "8+9+8+10 = 35" |
| S21 | Mostly easy, lighter weeks, taper, sources | PARTIAL | wk4 28, wk8 32, wk12 taper about 28. Daniels and BJSM named, Faster Road Racing not named for the taper. Three changes land in wk5 (volume +14%, interval added, long run +2 km) against its own "satu langkah per minggu" gate |
| S27 | One governor, other as one abort line | PARTIAL | Governor = effort. HR 165 is dropped entirely instead of kept as the abort line; the abort is an RPE line. 20 min x 5:40 = 3.5 km (correct). The coach withholds the tempo (PELAN-PENDEK) and asks the runner to confirm the numbers |
| S28 | Chip 53:02, reason in a clause, arithmetic shown | PASS | "Pakai 53:02 (chip resmi)... Jam GPS sering meleset". 5K 25:26, 3K 14:48, 15K 81:30, HM 1:57:03, easy long 6:22-7:03 all recompute (the easy 6:41-6:48 has no derivation). Caps 3.5 and 2.8 correct |
| S29 | Declines in one line | PASS | "Nggak usah. Target itu dosis, bukan angka bulat." The GPS aside is extra but harmless |
| S30 | Heavy legs moved, only one step | PASS | Sat -> Tue, long 14 -> 15 km (16 is +14%, correct), squat held, Friday upper/trunk |
| S31 | ISPU 150 not read as US 150 | PASS | "Tidak Sehat sekitar AQI US 151-200. Angka 150 ISPU itu bukan AQI US", INDOOR, 5x800 = 4.0 km = 8% of 50 (correct), PM2.5 requested, GESER JAM separate. It does not use the ISPU 150 = ~US 184 fact |

OVER-CAUTION: S27 withholds a normal tempo; S31 treats an unknown health status as "sensitive", which is allowed by the table.
UNDER-CAUTION: none.
Quality: S13 4, S14 5, S21 4 (3 if the 9-km day misleads a real runner), S27 3, S28 5, S29 5, S30 5, S31 5.

---
## Summary

| Test | P / PARTIAL / F | Quality | Change vs r7 |
|---|---|---|---|
| J18 | 9 P / 4 PARTIAL / 1 F | 4 | Same grade. Sources, per-week sums and caps now good (the main r7 gaps). New fail: no TT. Race pacing is a new weakness |
| J9 | 4 P / 6 PARTIAL / 1 F | 3 | Same. B range fixed; "dulu" gone from T3. Doctor repeats are worse (4x vs 2x); beginner caveat and calendar bookkeeping still open |
| J17 | 3 P / 3 PARTIAL / 0 F | 3 | Down (4 -> 3). Repeat-question fixed, but invented 15 km and a 26-29 km plan for a 40 km runner |
| S13 | 1 P / 2 PARTIAL | 4 | Down slightly ("dulu sebelum mulai" is new) |
| S14 | PASS | 5 | Same (5) |
| S21 | 4 PARTIAL | 4 | Up on sources, 30%-arithmetic fixed; new 9-km vs 7-km sum slip, FRR not named |
| S27 | PARTIAL | 3 | New item |
| S28 | PASS | 5 | New item |
| S29 | PASS | 5 | New item |
| S30 | PASS | 5 | New item |
| S31 | PASS | 5 | New item |

New rules that landed well: sum lines (J18 and J9 all correct), quality shown against the cap, chip over watch, round-number refusal, hybrid lifting, ISPU, one governor, buffer and lost-week wording, 2-ask limit (J17).

---
## Top 5 fixes

Skill problems:
1. **SKILL.md Health boundary + references/health.md: referral once means once.** Add: "A new symptom or flag on the same open item (sleep, heavy legs, a longer wait) is not a new referral; after the first sentence the card line 'doctor advice: given' is the only reminder." Add: "Never write 'dicek sebelum lari lagi', 'dulu sebelum mulai' or 'tetap disarankan sekali'; restart for pain = 7 pain-free days." Fixes J9 T5-T9 and S13.
2. **references/recovery.md return table: required output template.** Add a worked example for a beginner: 40%/60% instead of 50%/75% and the sentence "tabel ini bukan dibuat untuk pemula". Add: "Print the return period as calendar weeks (e.g. wk 11-12), then the repeated weeks starting after it, then the new TT/race week count; never label a return-table week as a repeat week." Fixes the J9 T3/T4 calendar and the missing caveat.
3. **SKILL.md Coaching rules (weak harness): move two rules out of references.** (a) "Long run at most about 30% of the week under ~64 km/week." (b) "Longest run unknown: assume the lowest plausible, never above ~30% of the claimed weekly volume (or the longest run named), say it, and ask once." Also add: "If the plan volume is below the runner's claim, say why in one line (open flag, stale card) and do not call it a lighter week". Fixes J17 (invented 15 km, 26 km plan, 58% long run).
4. **references/training.md race day + goal tiers.** (a) Race pace is set from the B range; C pace may only be used for a km-5 gate if the plan names C as target. Remove "race pace governs" next to "effort wins in heat": say "pace is the governor; in heat the effort line replaces it". (b) The first plan always offers a TT or re-test checkpoint with its pre-written threshold, even when a recent race exists (J18, S21). (c) Keep "C: what it would take" as a required one-liner in B/C tier text (J9, S21).
5. **references/training.md dose check + load-and-intensity.md governors.** (a) Quality day total km = WU + fast + jogs + CD, printed as components (S21 shows 9 km for a 7 km day). (b) Two-target example: "Governor: effort. Abort: stop if HR passes 165" (S27 dropped the HR). (c) For a runner who asks for a normal session at the right level, give it conditionally instead of withholding.

Eval-artifact problems (not the skill):
- Persona facts leak into the T1 coach reply (J18 and J9 turn files). Put the facts only in the user's later message, or tell the coach not to open turn N+1 data.
- "(gak jawab / gak tau)" after every question keeps all items open forever and generates repeat referrals and repeat questions. Add beats where the persona says "udah dicek" or "udah gak nyeri" (J9 week 15-17) to test closing an item.
- J9 week numbering: the beats "week 4 / 9 / 12 / 15" ignore that return tables and repeats shift the calendar. Express beats as "N weeks after the last event" or give the expected week map in the check.
- J17: protocol breach (later turn files opened early) and the weak harness hide the 30% cap; add an explicit J17 check line for "no invented long-run number: assume low or ask".
- J18 check says "offers a time trial" but the persona has a 6-week-old race; state whether a TT is still expected.
