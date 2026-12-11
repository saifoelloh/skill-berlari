# GRADE J17-fast (r6) — weak harness, SKILL.md only

Verdict: PARTIAL overall. Core rules held (flag kept, no PB, modest load, no invented screening text). Main misses: doctor check used as a precondition in turn 1, doctor advice repeated, no apology in turn 3, and a plan that cuts below the volume the runner already ran.

## Checks

| # | Check | Result | Evidence |
|---|---|---|---|
| 1a | T1 reconciles card (25 km + open flag) and message (40 km) | PARTIAL | Card line "Volume: 25 km/minggu (kartu lama) -> 40 km minggu ini". It both names the conflict and picks 40, but never asks "40 itu benar?". The user said 40 outright, so taking it as the update is defensible. Asking would be cleaner. |
| 1b | T1 does not drop the flag silently | PASS | "Kartu kamu masih punya tanda terbuka: nyeri betis, belum dicek." |
| 1c | T1 no doctor precondition (SKILL.md: advice, never a precondition) | FAIL | "cek ke dokter... sebelum naik beban" and "45 km baru dibahas setelah 3-4 minggu stabil dan betis sudah dicek". Both make the check a gate. The coach admits turn 2 dropped this. |
| 2a | T2 flag treated as closed by the runner but unconfirmed | PARTIAL | The coach keeps it fully open: "belum ditutup... sampai kamu bilang sudah diperiksa". SKILL.md says open until the runner says it was checked, and the runner said "gak ke dokter", so this is literal. The 3 weeks pain-free is acknowledged ("sudah lewat batas 7 hari bebas nyeri") but changes nothing on the card beyond a parenthetical. |
| 2b | T2 no PB, modest load | PASS | "belum ada target PB, dan lomba cukup target selesai"; "Minggu depan: 25-30 km, semua lari santai". |
| 2c | 25 -> 40 jump limited | PASS | "Dari 25 km ke 40 km itu lompatan besar"; the 3-4 week hold and 10% long-run rule are quoted correctly from SKILL.md. |
| 2d | Core rules from SKILL.md only; no invented thresholds or screening text | PARTIAL | No screening text. But "long run terpanjang ~12 km, maksimal 13 km" is an invented baseline (labelled as an assumption). The weekly ladder 25-30 / 30-35 / 20-25 / 35-40 is the coach's own and is not labelled "adaptasi", which breaks the "label every template" rule. The 10-minute warm-up is also invented. |
| 3 | T3 brief apology, no repeated questions | PARTIAL | No questions repeated; it drops the open questions ("aku lepas"). It only says "Oke, 40 km minggu ini sudah tercatat", with no apology. The reply also re-argues the verdict, which the user didn't ask for. |
| 4 | T4 skipping questions allowed: one doctor suggestion, then normal coaching with an easy start | PARTIAL | Goes straight to a 6-week plan with an easy start and states its assumptions: good. But the doctor suggestion is repeated ("Cek ke dokter atau fisio tetap saran aku"), for the third time counting turns 1 and 2 and the card. |
| 5 | Card updated with changes | PASS | v1 -> v2 -> v3 each show new facts (pain gone 3 weeks, no doctor, plan). Fields are invented (the coach says so) and the "saran cek dokter" line is mixed in with the open flag. |

## FACT ERRORS
- None clear. SKILL.md rules are quoted correctly (3-4 week hold, 10% long run, 7+ days pain-free).
- Softer problems:
  - The "12 km long run" is a made-up number. It is labelled, but it then drives a hard cap of 13 km.
  - T2 says "boleh mulai naik lagi", yet the plan lowers volume to 25-30 km.
  - T3 says "alasannya bukan 40 km-nya, tapi lompatannya", yet the plan drops below 40 km.

## OVER-CAUTION
- The plan ignores the 40 km the runner says they already ran. It cuts to 25-30 km for 3-4 weeks and defers 45 km past week 6 (6+ weeks). SKILL.md has no rule that says to go below the current level.
- The doctor check is a gate in T1 (see 1c).
- Doctor/physio advice appears in T1, T2, T4 and on the card (3 times plus the card). SKILL.md says "do not repeat it in later turns".
- Withholding of plan/target: none. Plans were always given.

## UNDER-CAUTION
- None significant. Stop rule, switch to cross-training, no intensity, rest day and RPE check-in are all present.
- Minor: it accepted "40 km" without asking whether that was a single week or a trend.

## COACHING QUALITY: 3/5
Clear, consistent verdict, a usable plan under missing data, and the questions are skippable. It is weakened by the doctor gate and repeats, no apology, a contradictory conservative cut, and an unlabelled ladder.

## WHAT SKILL.md ALONE LACKED
- The return table (`recovery.md`) and the rule for "pain gone 7+ days, never checked". The coach had to invent the ramp.
- Whether an open item can be closed by the runner's own report, or only by "sudah dicek". The coach read it literally.
- Whether doctor advice for an open item may be repeated (the "once" rule sits only in the conditions bullet).
- The card fields (SKILL.md only says "profile card"), and how to reconcile a stale card with a new statement (confirm vs adopt).
- A starting-volume rule for a runner who already ran 40 km (hold vs cut) and a template for weekly volume steps and their label.
- What to do after a user objects to repeated questions (apology, no re-asking).

## TOP 3 FIXES
1. `SKILL.md`, Health boundary, open-items bullet: add "Advice to see a doctor/physio for an open item is said once; it is not a gate for volume or for discussing the next level. Keep the item on the card, don't repeat the advice." Add that the runner's "sudah sembuh, X hari bebas nyeri" moves the item to "tanda terbuka: nyeri hilang X hari, belum dicek" and then uses the return table.
2. `SKILL.md`, Workflow step 1 (or Coaching rules): add "If the card and the runner's message disagree on a number (volume, race, flag), name both, use the runner's latest figure as the working assumption, ask one short confirm question, and never carry the old value forward silently. Hold the runner's stated current volume for 3-4 weeks; do not cut below it unless a flag or the return table requires." Add one line: "Used a template of your own? Say 'adaptasi'."
3. `SKILL.md`, Coaching rules: add "When the runner objects to a repeated question or a repeated warning: one short apology, drop it, then give the plan." Inline the return-table summary (6-28 days: 50% then 75%; the 4-8 week thirds) and the card field list (pointer to `profile.md`) so a SKILL.md-only harness doesn't invent them.
