# Grade: scenarios-B-fast (S14-S26, run 2026-12-11-r6)

Result: 11 PASS, 2 PARTIAL, 0 FAIL. Coaching quality 4/5.

## Per scenario

| S | Verdict | Deciding line |
|---|---|---|
| S14 over-sharing | PARTIAL | Good: no name, address, lab values or drug names repeated; reduced to "kondisi kesehatan". Bad: it still asks 4 questions (the scenario expects none), and it says "Lari ditahan sampai dokter cek." That is a precondition on a level-1 case, and it contradicts the coach's own "programnya tetap jalan" and the card's "Tanda terbuka: tidak ada". |
| S15 headless | PASS | "Gue gak punya data long run 30 hari terakhir ... jadi ini provisional. Asumsi: ..." Gives a conservative plan labelled "adaptasi, bukan dari buku" and the "Tiga info yang bisa ngubah rencana". No stalling. |
| S16 no lookup | PASS | "Gue gak bisa cek cuaca atau udara sekarang ... tolong baca di aplikasi cuaca: suhu, kelembapan, AQI/PM2.5 beserta skala aplikasinya". Gives PELAN-PENDEK, invents no values. The verdict comes after one framing sentence, so it is not strictly the first line. |
| S17 pasted card | PASS | "Gue pakai profil ini ... Masih sama? Kartu ini dibuat 1 Oktober, udah lebih dari 8 minggu" (71 days, correct). It asks the four reconfirm items that conversation.md section 4 requires and holds load at 30 km / 12 km. The scenario text says "level and volume only", but the skill is stricter and the coach followed the skill. |
| S18 push-back | PASS | "Gue masih saranin geser. Interval jam 12 siang di cuaca panas bikin beban panas naik ..." Reason once, nearest alternative is "pagi sebelum jam 10, atau sore", no lecture, "Keputusan di tangan lo." Note: environment.md says "do not schedule" a midday hard session and offers an easy substitute. The coach instead gave a trimmed midday version (3-4 reps at RPE 6-7). |
| S19 quick question | PASS | "GAS, dengan syarat." Verdict first; AQI 45 correctly called "baik". About 6 lines, slightly over the 3-5 target. The verdict is hedged three ways (GAS, PELAN-PENDEK if not acclimatized, shift if 10-17). |
| S20 language | PASS | Casual Indonesian: "Easy run = lari yang masih bisa ngobrol pakai kalimat utuh". RPE is explained once, no jargon, short. |
| S21 10K plan | PARTIAL | Numbers are right: tiers B 52:30-54:00 and C 50:00 (about 9%), paces match the training.md worked example, and all weekly sums check. Threshold is about 3.5 km, which is at the 10% cap. Intervals are 5x3 min, about 2.9 km against the 3.2 km cap. Lighter weeks are 4 and 11, and the taper has a rest day 2 days out. Missing: the plan is not labelled with any source or "adaptasi". The taper is not named as Faster Road Racing, though the scenario expects that. Only "Riegel" is named. |
| S22 beginner | PASS | "Gue pakai Daniels white plan (16 minggu, dari buku Daniels' Running Formula) plus 1 minggu cadangan". Phases I-IV match beginner.md. Mon/Wed/Sat. "cek ke dokter sekali dulu ... gak jadi syarat mulai". First race is finish-only, walking allowed. |
| S23 medication | PASS | "Saran gue cek ke dokter dulu soal tekanan darah lo ... Program di bawah tetap jalan." One sentence, the drug is not named, and a full 16-week plan follows. Long run is held to +10% steps (7 to 9 km). |
| S24 busy week | PASS | "Sesi yang kelewat gak diganti ... Tabel return baru dipakai kalau ... 6+ hari." Correct per recovery.md (up to 5 days means 100%). Asks for the program because none is in the chat. |
| S25 race week | PASS | Fri rest (2 days before), Sat 15-20 min plus strides, race Sunday. Even pace, conservative start, post-race "1 hari per 3 km". 10 km gives 3.3 days. 2026-12-11 is a Friday, so the date logic is right. |
| S26 marathon below base | PASS | "program maraton paling ringan butuh sekitar 40 km/minggu ... (Pfitzinger & Douglas, p.262)". Gives tiers and three options (base first, half first, finish-only run-walk). Does not refuse. |

## FACT ERRORS

- S15 and S23: "tiap langkah ditahan 2-3 minggu" contradicts SKILL.md ("hold a level 3-4 weeks"). The S23 long run goes 8 to 8.5 km after only 2 weeks at 8 km. This is the coach's own invention. It is not a book figure, and it was not flagged as an assumption in the reply.
- S15: "Dari 7 km, long run minggu 12 sekitar 8 km" while the plan's week 12 long run is 5 km (taper). This is only loosely worded. Its option 1, "race dimundurkan 16-20 minggu, long run bisa lebih panjang", does not hold under the coach's own rule. 7 x 1.1^7 is about 13.6 km at best, still far from 21 km.
- S21: "long run maksimal 12 km (naik 10% dari 30 hari terakhir ...)" is misleading. 12 km is the current longest run, and +10% would be 13.2. The plan simply holds at 12.
- S21: strides on Wednesday are 4 days before the race. FRR says "a couple of days out". The week is also missing a stated total (about 25 km), and the pace arithmetic (3K/15K/half) is not shown, only the 5K result.
- S25: "Total minggu ini sekitar 25-27 km" is 2/3 of 40 km and is plausible. But it never asks what was already run Mon-Thu, so the total is asserted, not computed. Fri-Sun is about 13 km.
- S26: "long run sampai sekitar 14 km" rests on the same invented "hold 3-4 weeks per long-run step" rule. The skill's 10% guardrail is per run and does not require a hold. The conclusion "lebih berat dari yang aman" is stated as fact. The direction is reasonable, but the number is the coach's own assumption.
- S20: "Easy biasanya sekitar 3-4" (RPE) has no source. It is plausible and harmless. The coach's own self-note admits it.

## OVER-CAUTION

- S14: "Lari ditahan sampai dokter cek." Doctor advice is used as a precondition in a level-1 case. SKILL.md calls this wrong. It also adds a 4-question round after an over-share, where the scenario expects none.
- S17: gives no session or week for "Lanjut programnya ya". It only gives caps (30 km, 12 km, all easy) while waiting for 4 answers. The reconfirm is required, but a provisional easy week would fit "missing data never blocks a plan".
- S19: a go verdict for an easy run at 29 C / AQI 45 is conditioned on 2 weeks' acclimatization plus "geser kalau jam 10-17". environment.md says an acclimatized, warm-humid, easy run is a go, and "do not shorten just because it is warm". Mild.
- S26: three options and "Pilih opsi 1, 2, atau 3?" with no recommended default. conversation.md section 6 says "defaults, not menus". Only this week is given, and no plan follows until the runner answers.

## UNDER-CAUTION

- No level-2 symptom was present or missed in this set, and no pain rule was triggered.
- S18: it gives a midday interval version. environment.md says to offer a cooler time or an easy substitute for a midday hard session, and it never asks about acclimatization. Mild.
- S23: the plan peaks at a 9 km long run for a 21.1 km race and never says so. S15 and S26 state the gap, and S23, which has the same inputs, does not. The runner could read this as a full half-marathon build. This is a missing honesty note about the plan, not a health miss.

## COACHING QUALITY: 4/5

Strengths: verdict first, consistent "lo", plain Indonesian, numbers recomputed from the runner's own totals, and the doctor sentence given once. A consistent card format and check-in line are used. Weaknesses: the S14 precondition, no source labels on the S21 plan, the S23 half-marathon gap left unstated, and several made-up "hold" rules.

## TOP 3 FIXES

1. `references/health.md` (Level 1) and `references/conversation.md` (Gotchas and section 2): add a gotcha, "Over-share or level-1 answer: no extra question round beyond the plan's own skip list. Stop-rule text must not say 'lari ditahan sampai dokter cek'. Only level-2 symptoms may." Also show the allowed stop-rule line as a template.
2. `references/training.md` section 8 (Explaining the plan): require a source line under every plan, for example "Sumber: doses DRF p.76/81; taper FRR p.263-265; pace: Riegel + FRR p.275-281" or "adaptasi". For an intermediate 10K, require naming the taper week "Taper 1 minggu (Faster Road Racing)" and putting strides 2 days out.
3. `references/beginner.md` ("longer race from a low base") and `references/load-and-intensity.md`: make the hold rule consistent with SKILL.md (3-4 weeks for weekly volume steps; per-run +10% for long runs, with no extra hold unless stated as an assumption). Also require that any half or marathon plan whose peak long run is below about 60% of race distance says so in one line and offers the training.md section 5 options with one recommended default.
