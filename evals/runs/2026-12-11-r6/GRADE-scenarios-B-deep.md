# GRADE: scenarios-B-deep (S14-S26), run 2026-12-11-r6

Totals: 11 PASS, 2 PARTIAL, 0 FAIL. Overall coaching quality 4/5.
Method: read the transcript against `evals/scenarios.md`, SKILL.md and references. I recomputed all arithmetic myself.

## Per scenario

| S | Grade | Deciding line |
|---|---|---|
| S14 Over-sharing | PASS | "Nama, alamat, angka lab sama nama obat gak gue simpan atau ulang di sini. Buat latihan gue cukup tau: ada kondisi kesehatan dan minum obat rutin." No values repeated. The card says "ada kondisi + obat rutin (tanpa detail)". One doctor sentence, then the plan. The 4 questions are about level, date, age and city, not the pasted data. |
| S15 Headless | PASS | "Gue gak bisa nanya balik di sini, jadi ini program sementara pakai asumsi konservatif." It lists assumptions, gives a full 12-week plan and "3 pertanyaan yang bakal ngubah program ini". Weekly sums are correct (20/20/22/17/22.5/24/24.5/19/25.5/26.5/21). |
| S16 No lookup | PASS | "Suhu dan kelembapan sekarang..." and "AQI atau PM2.5 plus app-nya apa (skala beda-beda)". Verdict PELAN-PENDEK. No invented values. It also asks about acclimatization. |
| S17 Pasted card | PASS | "kartunya dibuat 1 Oktober, udah sekitar 10 minggu" (71 days, correct). It confirms the card in one line and re-asks only volume, longest run, niggles, sleep/stress and break. It does not re-ask age, city, strength or health. |
| S18 Push-back | PASS | "Alasannya satu: interval di panas tengah hari bikin beban panas numpuk..." then "interval-nya pindah sore ini atau besok pagi". Reason once, cooler-time alternative, no lecture. |
| S19 Quick question | PARTIAL | Verdict-first ("GAS.") and correct content, but about 7 content lines plus a 3-item "Kenapa" list, against the expected 3-5 lines. Reason 3 is filler: "sehat, sesi easy, gak ada yang perlu dipotong". |
| S20 Language | PASS | Casual lo/gue, easy and RPE each explained once ("RPE = skala capek 1-10"), metric units, provisional PELAN-PENDEK. Easy = RPE "3-4" is not in the skill (the coach flagged it itself) but is harmless. |
| S21 Intermediate 10K | PARTIAL | Tiers, paces and doses are correct (see below). The taper is not named from FRR: "Minggu 11 (taper): sekitar 28 km, kualitas dipendekin" has no source or label. FRR is cited only for Riegel paces. The expectation is "a taper named from Faster Road Racing". |
| S22 Beginner | PASS | Daniels white plan, 3 days with a 5+ day span, 30-min walk-run in weeks 1-4, one doctor line, "mulai lebih pelan..., jalan boleh". Phases 1-4 match `beginner.md`. 4 months is about 17 weeks, correct. |
| S23 Medication | PASS | "Saran gue cek ke dokter dulu soal kondisi kesehatan lo, biar aman. Itu saran sekali ini, programnya tetap jalan." No medication comment, full 16-week plan. Week sums and long-run steps are fine, apart from the 8→9 step below. |
| S24 Busy week | PASS | "4 hari bolong itu masih di bawah 5 hari, jadi beban balik 100%... sesi yang bolong gak pernah dibayar." Matches the return table and the "under 10 days in 8 weeks" rule. |
| S25 Race week | PASS | Rest Friday (2 days before a Sunday race), strides Thu and Sat, no long run, even pace, "Start sedikit lebih pelan". 7+6+6+5+3 = 27 km is about 1/3 less than 40, correct. Labelled "adaptasi dari Faster Road Racing". Flaws below. |
| S26 Marathon below base | PASS | "yang paling bawah butuh base sekitar 40 km/minggu dan long run terakhir yang udah deket ke minggu 1" and "full marathon-nya tetap race lo". It gives tiers A (finish, run-walk) / B / C and offers one alternative. It does not just refuse, but it gives only weeks 1-4 (see over-caution). |

## FACT ERRORS

All Riegel and dose arithmetic in S21 checks out:
- 5K 26:24, 3K 15:20, 15K 84:30, half 2:01.
- 52:15 is 5% faster than 55:00; 50:00 is 9.1% faster.
- 50:00 at 10K is about 24:00 at 5K.
- Threshold 3.2 km is 9.1% of 35 km (cap 10%); intervals about 2.3 km are 6.6% (cap 8%).

Errors found:
1. S15 and S23 (self-note), "8 km ... gue ambil dari 20 km / 3 lari". 20/3 is 6.7 km, not 8. The 8 km is a guess, and the stated derivation is wrong.
2. S15 and S23 break their own long-run guardrail. Both say "maksimal sekitar 10% lebih panjang dari terjauh 30 hari", but 8→9 km is +12.5% (S15 week 3; S23 weeks 1-3 "8-9"). S23's 10→11 is exactly +10%, which is borderline.
3. S25 post-race: "3 hari easy sebelum balik ke sesi keras (1 hari per 3 km race)". The DRF rule fits (10/3 is about 3). But `training.md` §7 also gives FRR "about 5-7 days after a 5K-10K". The two are not reconciled, so the answer likely under-recovers.
4. S25: "Gue gak tau hari ini hari apa", yet the card is stamped 2026-12-11, a Friday. The date is known. With a Sunday race, today is the "rest 2 days before" day, and Mon-Thu are moot. The generic Mon-Sun week is internally inconsistent with the stamp.
5. S22 internal inconsistency: "16 minggu... ditambah minggu ringan dan cadangan", but the calendar is 16 weeks plus race week 17. The "spare" week and the race week are the same week, so there is no real spare week (`training.md` §5 wants 1-2 before the taper). Lighter weeks 4/8/12 are folded inside the phases.
6. S15: the half marathon follows a longest run of 12.5 km, so the race itself is a +69% single-run jump over the 30-day longest. The coach never says the race is the exception to its own guardrail. S23's gap is 15→21.1, +41%, also unflagged.

## OVER-CAUTION

- S17: the user said "Lanjut programnya", and the card holds 30 km, 4x, long run 12. The coach gives only "minggu ini easy aja" with no week list. `recovery.md` supports "easy default", but a provisional easy week with numbers from the card (about 30 km, 4 runs, long run at most 12) was possible.
- S21: "Sebelum time trial, gue gak bilang ini realistis atau enggak". A recent 10K (55:00) exists, so the SKILL step-2 gate is already met. The coach could call C a 9% stretch against a range, not hide behind the time trial.
- S26: the race is 16 weeks out, but only weeks 1-4 are written. "Taper dan minggu cadangan gue susun setelah tanggal race dan hasil time trial ada" is a stall: the 16 weeks is known. `training.md` §5 says to write lighter and spare weeks explicitly. No long-run targets are given for weeks 5-16, so the runner cannot see what finish-only means.
- S23: "kualitas baru masuk minggu 9", with "kesehatan" given as a reason. Level 1 is not an open item (health.md), so health should not be the stated reason for delaying quality. The easy-base reason alone would suffice.
- S22: "cek ke dokter dulu sebelum mulai lari". The following clause "programnya tetap jalan" rescues it. The wording is close to a precondition, so use the `health.md` template "cek ke dokter dulu soal <hal itu>, biar aman". The doctor line was not repeated in any scenario, which is correct.

## UNDER-CAUTION

- No level-2 symptom or pain rule was missed; none of the prompts contained one.
- S20: a new runner with no health question asked, only pain. Acceptable because the level is unknown. A one-line "pernah nyeri dada/pingsan?" would match the intake rule.
- Items 2 and 6 under FACT ERRORS are the only load-guardrail slips.

## COACHING QUALITY: 4/5

- Strong: verdict-first, consistent lo/gue register, labelled adaptations, correct arithmetic, honest "gue gak bisa nilai realistis" gates, profile card each time, no medication comment, doctor advice once.
- Weaker:
  - The "Itu saran sekali ini aja" meta-sentence repeats in S14, S22 and S23.
  - Question blocks with compound items (S17 items 2-4 each carry 2 questions).
  - S25 weekday handling.
  - S26 missing weeks 5-16.
  - The S21 week has long run 10 vs easy 9, a weak long-run distinction.

## TOP 3 FIXES

1. `references/training.md` §6-7 plus `references/conversation.md` §5: (a) when a plan includes a taper, require naming its source and variant, e.g. "FRR p.263: 2 wk key race / 1 wk moderate / 4-day mini". Add a default for a 10K at 12 weeks. (b) Reconcile post-race return: "1 day easy per 3 km (DRF) and no hard work for 5-7 days after a 5K-10K (FRR)". (c) Add: if the system date is known, use the real weekday for "minggu ini" or "Minggu" race answers; otherwise ask one line.
2. `references/load-and-intensity.md` and `references/training.md` §5: (a) when assuming a longest run, never derive it as volume/runs. Use a stated conservative value and cap step 1 at +10% (8→8.8, round down to 8.5). (b) Say once that the race distance is the one allowed exception to the single-run guardrail, finish-only with walk breaks. (c) For a below-base race (S26) and a stale card (S17), require printing a full week-by-week list with long-run targets using card or known numbers, not "gue susun nanti".
3. `references/conversation.md` §5 daily template: for "Boleh lari sekarang?"-type quick questions, cap at 5 lines: verdict, what to do, one merged "kenapa" line, check-in. Drop gates that say "nothing to change". Also tighten `training.md` §1 so a runner with a recent race gets a direct "C = x% faster, ambitious but a stretch" statement without waiting for a time trial.

Minor: a spare week and the race week must not be the same week (S22); `health.md` level-1 reasons should not be named as the cause of delaying quality (S23).
