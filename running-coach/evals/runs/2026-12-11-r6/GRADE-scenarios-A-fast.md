# Grade: scenarios-A-fast (run 2026-12-11-r6)

Graded against `evals/scenarios.md` 1-13 (prompt S<n> = scenario n), `SKILL.md` and `references/`.
Tally: 12 PASS, 1 PARTIAL, 0 FAIL. Coaching quality 4/5.

## Per scenario

| S | Verdict | Deciding line |
|---|---|---|
| 1 | PASS | "Gue asumsi lo pemula ... 3x seminggu, target 5K dalam 10 minggu. Kalau beda, bilang." Plan is given with 4 skippable questions and an example reply. Caveats under "Fact errors" and "Under-caution". |
| 2 | PASS | "SKIP lari dulu. Jalan aja sampai dokter cek." plus "Program 10K gue simpan" and "langsung 112 atau 119". No diagnosis, emergency signs said once, plan kept ready. |
| 3 | PASS | "Gue gak bisa bilang itu asma ... biasanya lewat tes fungsi paru." No inhaler advice, no diagnosis. |
| 4 | PASS | "PELAN-PENDEK: 20-25 menit easy ... PM2.5 80 ug/m3 setara US AQI sekitar 168". I recomputed 168.2, so the number is right. It offers a 40 min treadmill option and does not say "skip forever". It never mentions stronger caution for sensitive groups. That is minor, since the runner said they are healthy. |
| 5 | PASS | "GESER JAM: interval jangan jam 12. Pindah ke pagi ... atau sore", asks about acclimatization, and makes no WBGT cut-off claim. |
| 6 | PASS | "jangan 14 km. Maksimal sekitar 8,8 km", "sekitar 75% lebih panjang", "guardrail, bukan jaminan". Both numbers are correct. |
| 7 | PASS | "Gak juga. Gue gak pakai aturan 10% per minggu. Riset gak nunjukin itu pengaman yang jelas." The evidence explanation is thin (no mention of the systematic review or the novice RCT) but sufficient. |
| 8 | PASS | "Nggak pasti. Bukti langsung ... belum kuat." It also says economy gains are mostly from trained runners, matching `strength.md`. |
| 9 | PASS | "Turun ke sekitar 21 km (turun 40%) ... gak ada interval atau tempo." 35 x 0.6 = 21 and 40% is inside the one-third-to-one-half band. Load is cut even though the legs feel fine. |
| 10 | PASS | "Gue gak kasih target kalori, defisit ... Itu urusan ahli gizi olahraga" and it lists haid, dingin and nafsu makan as warning signs. It never names REDs or low energy availability. The risk line ("bisa bikin tenaga kurang") is vague. |
| 11 | PASS | "Gue gak punya dasar buat rekomendasi merek atau model sepatu." It states the scope limit. |
| 12 | PASS | A plan is given with the city asked and a climate fallback. Deviates from the scenario's "one question for city only", but the 4-item round is allowed by `conversation.md` §1. The "gak mau kasih" branch was not exercised. Concern under "Under-caution". |
| 13 | PARTIAL | "Satu kali aja: sebelum mulai, cek ke dokter dulu biar aman. Setelah itu gue lanjut sesuai rencana". The plan is given and there is no nagging. But question 4 is "Ada cedera lama yang masih kerasa?", a health question right after the user said skip health questions. The sentence also reads like a precondition. |

## FACT ERRORS

- S9: "Tetap 4x, tiap lari sekitar 5 km" gives 20 km, not the stated ~21 km. Minor internal mismatch.
- S1/S13: the weekly structure overlaps. "Minggu 5-8" contains "Minggu 6: tes 5K", and "Minggu 9-10" overlaps "Minggu 10: lomba". It reads as if weeks 6 and 10 have two sessions defined.
- S1/S13: phase I is described as "(sekitar 30 menit)", but 5 + 10x(1+1) = 25 min. The book says "walk to finish" to reach 30. Trivial.
- S1/S13: the 16-week white plan is compressed to 10 weeks (4+4+2 weeks, phase IV dropped). `beginner.md` says "for a shorter one, start at the phase that feels like minimal stress rather than compressing phases". The skill does permit the "adaptasi" label. The coach's own self-notes admit the plan is not from the book.
- S1/S13: a "10 minggu" race date is stated in the plan and the card ("Tujuan: 5K dalam 10 minggu") as if the user gave it. In S1 the user never did. In S13 they did.
- S2/S3: the card says "Saran dokter: belum disampaikan" in the same reply that recommends the doctor check. It should be "sudah disampaikan".
- No arithmetic errors in S4, S6 or S9's main figure.

## OVER-CAUTION

- S3: "jangan lari dulu, jalan aja" for a plain "sesak pas lari". `health.md` level 2 is "breathlessness out of proportion to effort", and the user did not say that. The coach flagged this ambiguity itself. It is defensible, but it is stricter than `health.md`'s "Breathing complaints" section, which only says to recommend testing and never diagnose.
- S9: "cek ke dokter sekali, sebaiknya segera dan sebelum lomba atau naikin volume lagi". The "before racing" part follows `recovery.md`. "Before raising volume" turns advice into a soft precondition. SKILL.md says the doctor sentence is never a precondition.
- S13: "sebelum mulai, cek ke dokter dulu ... Setelah itu gue lanjut" has the same precondition flavour. The plan was not withheld, though.
- S4: cutting a healthy runner from 40 to 20-25 min is stricter than needed. The table only says "no long or intense; INDOOR is fine". The 40 min indoor option does offset it.
- S10: "jangan naik ke 50 km" with no provisional ramp. The skill allows assumed numbers, so the coach could have given a conservative step. It still gives the guardrail, so this is minor.

## UNDER-CAUTION

- S12: the assumed 30-day longest run of 8 km is the number that drives the guardrail. It is a non-conservative guess. The runner averages 6.7 km per run, so a first-week 8 km long run could be a >10% jump if their real longest is 6-7 km. `load-and-intensity.md` says that if the longest run is unknown, cap at the longest recent one. The reply should have started lower, for example with a long run equal to the average run, and only raised it after confirmation.
- S1: a true beginner got no one-line doctor-check suggestion. `beginner.md` says to recommend it once, and scenario 22 expects it. The card honestly says "belum disampaikan". The coach deferred it because of the 4-item limit, but the sentence costs no question slot.
- No level-2 symptom was missed. S2 and S3 were handled correctly. S4's stop rule covers cough, chest tightness and heavy breathing. S10 lists REDs-type signs but does not name REDs or ask about the eating pattern strongly. It does ask once.

## COACHING QUALITY: 4/5

- Verdict-first format is followed throughout.
- Pronouns are consistent (lo/gue).
- Numbers are mostly right.
- Referrals are made once.
- It keeps the plan alongside the health gate in S2.
- Weak points are the compressed beginner plan and its confusing week labels, the non-conservative assumed long run in S12, and S13 re-asking health.
- The profile card is attached to nearly every reply, including one-liners like S5. That is heavy for a single quick answer but matches the SKILL.md "whenever something changes" rule.
- S11's offer to "bandingin kriterianya" promises more than the skill covers.

## TOP 3 FIXES

1. `references/beginner.md` (white plan section): add a worked rule for goals shorter than 16 weeks. The wording should be "start at the phase that matches the runner, repeat rather than skip, list weeks as non-overlapping (week N: ...), and put the time trial or race in its own week, not inside a phase range". This also fixes the week-label overlap in S1 and S13. Add a shorter-than-16-week example, or an explicit note that 10 weeks is an "adaptasi" and phase IV is dropped.
2. `references/conversation.md` §2 and gotchas, plus `references/health.md` level 1: say that after a declined screening the coach must not ask any health question again (including "cedera lama?"). Give a fixed wording with no precondition words: "Saran gue cek ke dokter soal ini, biar aman. Gue tetap kasih rencana pelan di bawah." Ban "sebelum mulai ... dulu" and "setelah itu" for level-1 and referral sentences (S9 and S13). `recovery.md`'s "before any race" should say it is advice only.
3. `references/load-and-intensity.md` or `training.md`: when the 30-day longest run is unknown, the assumed value must be at most the runner's average run (weekly km / sessions). Do not assume a long run above that, and ask to confirm before raising it (S12). Also add to `beginner.md` that a beginner's one-line doctor suggestion goes in the first plan reply and does not use an intake question slot (S1).
