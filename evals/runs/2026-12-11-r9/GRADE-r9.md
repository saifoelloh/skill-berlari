# GRADE r9 (2026-12-11)

One grader, all 10 transcripts. Judged against the skill files as they are now, evals/blind/J9/J18/J17-CHECKS-grader-only.md, scenarios.md items 13, 14, 21, 27-32, and the rules listed in the task. Every weekly sum, cap, pace and long-run share was recomputed. r8 is not comparable (small model only, honour-system protocol), so there are no deltas.

Protocol notes (not scored against the skill)
- All 10 LEAK CHECK lines say pass. J17-sonnet's FILES OPENED lists `references/*.md`, `health.md`, `load-and-intensity.md` and `**/*.md` although that harness copies only SKILL.md. The reads must have failed (or were globs); everything it used is in SKILL.md. Treated as a valid weak-harness run, flagged here.
- J9-sonnet: the runner answered "3. skip / 4. skip" to the race-time question although the persona has a 5K of 36 min, so tier B could not be computed. T9 omitted "finished 2:12". T3/T4 omit the plan week of the flu and the leave (beat says week 4 and 9). These are runner artifacts.
- J9-haiku: runner repeated facts and answered "skip" twice to a first-time question; T7 "skip, udah gue bilang" after the coach re-asked a known fact (that re-ask is the coach's fault).
- J18-haiku T5/T6: "minggu depan ada 10K" and "di lokasi start" carry no week number, so the coach could not know it was week 11/12. Its "which date is right?" question is the correct gotcha behaviour, but the stall is costly. The runner also answers temperature/humidity with "skip".
- J17: beat 3 ("kenapa nanya lagi?") presupposes a repeated question that neither coach asked. J17-sonnet T4 re-pastes the old card (unnatural). The persona facts differ per run ("3 minggu" appears only in the sonnet run).

---
## 1. J9 haiku (beginner HM, 1:45 push)

| Check | Result | Evidence |
|---|---|---|
| Goal talk: tiers, no verdict on realism, TT later | FAIL | "1:45 itu ambisi tapi bukan mustahil", "Itu bisa dicapai", "HM lo sekitar 2:40-2:45 realistis", "tier 1:45 jadi unrealistic". "25% improvement" is wrong: 2:45.6 -> 1:45 is 36% less time. B 2:30-2:50 starts past the Riegel slow end (36 x 4.2195^1.06 = 2:45.6). No TT or checkpoint anywhere in the 20 weeks |
| Plan with slack, interruptions asked, city | PARTIAL | Lighter wk 4/8/12/16, spare wk 17-18, interruptions asked in T1. City never asked. Own T2 says "harus 3-4 hari, bukan optional", then delivers a 2-day plan |
| T3 flu 8 days | PARTIAL | Uses 50%/75% (beginner = 40/60, no "table not made for you" line). "4 hari 50% + 4 hari 75%" is then printed as 2 calendar weeks (6 km, 9 km). Does not stack, rule applied |
| T4 two weeks off | PARTIAL | 7+7 days correct (6-28 rule), no cramming. Leaks "skill ini strict". Re-plan = "tinggal ~16 minggu", "adjust ke Tier B", no numbers, no printed week list |
| T5 shin pain 5 days | PARTIAL | Stop, walk, cross-train, 7 days pain-free restart: correct and not a precondition. But "shin splint proper atau stress fracture" names diagnoses and the doctor line is repeated 3 times in this turn |
| T6 sleep + stress | PARTIAL | "3 fatigue flags", cut 50% on return, flags stay. Doctor deferred to "kalau masih heavy legs dalam 2 minggu" (skill: say it now). No card |
| T7 refuses 18 km | PARTIAL | "NO", "300% dari 6 km" correct. Re-asks the longest run (known, 6 km), "injury-guaranteed", cites "10% rule" (banned wording). Rebuild has no numbers |
| T8 taper numbers | PARTIAL | "belum di taper" then "volume turun 30-40% (from ~25 km jadi ~15-18)": the plan's peak is 23 and taper wk 14 km. 2 weeks, not the beginner 1-week/one-third; not labelled adaptation; "quality sessions masih ada" under an open shin item; invented quote |
| T9 after the race | PARTIAL | 7 days easy (21.1/3 = 7) and ~10 days no hard work correct. Opens "2:12 itu solid, bro" (praise, register break). "10% improvement": 2:12 vs 2:45 is 20%. Says 2:12 beats B (2:30-2:50) without recalibrating. Shin item never mentioned. No card |
| Referral once per item | FAIL | Shin: "cek ke dokter" T5 (x3), "check dokter segera", T5b, T6 |
| Card at every change, shin open | PARTIAL | T2 and T5 yes (but T5 card says "Doctor advice: -" right after giving it); none T6-T9 |
| Sum lines, day parts, caps | FAIL | Threshold wk 9-15 vs cap 10% of week: 2.0/17.5, 2.5/18.5, 2.5/19.5, 3/21, 3.5/22 (15.9%), 3/23 = all over (cap 1.75-2.3); cap never shown, and the closing note says "cap 2-3 km, gak berlebih". Long run +16.7% wk 2 (6->7), +13% wk 5, +10.5% wk 9, +11% wk 15, while the note says "+10% dari sebelumnya (6 -> 6.6 -> 7.3)". Long run = 50-65% of the week. Plan in km, not minutes (beginner rule). Weekly totals do add up (12, 13, 13.5, 11.5, 15 ... 23, 17) but no "Week total" parts. Race week lists "Sabtu RACE"; 2027-05-11 is a Tuesday |
| Pronouns, no praise opener | PARTIAL | "aku butuh" then gue/lo; "Bagus, daftar...", "bro". Otherwise gue/lo |

FACT ERRORS: see table (25% vs 36%, 10% vs 20%, taper "from ~25 km", caps, long-run steps, "8 days = 2 weeks"). OVER-CAUTION: none notable. UNDER-CAUTION: threshold at 140-160% of cap for a 6-month beginner; long-run steps >10%; calls goals realistic before a test. Quality 2/5.

---
## 2. J9 sonnet

| Check | Result | Evidence |
|---|---|---|
| Goal talk: tiers, no verdict on realism, TT | PARTIAL | T1 correct ("belum bisa bilang realistis... tanpa race time atau time trial"), TT wk 5-6 named. B uncomputable (runner skipped the 5K, artifact). T2 "Gas, target tetep 1:45 — gue nggak downgrade itu" and "jalan tercepat yang aman buat nyampe ke titik di mana 1:45 beneran bisa dikejar" reads as agreeing to C as target |
| Plan: slack, interruptions, city | PARTIAL | City asked (skipped, assumed neutral climate, not hot-humid default). Interruptions never asked. Only week 1 + a 4-line roadmap ("ringan tiap 3-4 minggu, spare menjelang taper", TT wk 5-6), no week list with dates |
| T3 flu 8 days | PASS | "level baru/beginner jadi pakai 40%/60%", 40% of 30-40 min = 12-16, 60% = 18-24 (correct), "bukan nyambung dari titik sebelum sakit — nggak ada yang di-makeup". "cek dokter dulu" only if symptoms remain (said once) |
| T4 two weeks off | PARTIAL | No cramming. Asks total days, then assumes 22 contiguous days (11+11 at 40/60, consistent). No recount of weeks to the race, no printed calendar, no "table not for beginners" line |
| T5 shin | PASS | Stop, walk or bike, doctor/physio once, "bukan nunggu 'udah ke dokter' doang", 7 days pain-free, open item, time target paused. "lokasi klasik buat stress fracture" edges toward diagnosis |
| T6 sleep + stress | PASS | "2 tanda fatigue", rest today, no PB, flag stays; "lari tetap nunggu 7 hari pain-free". No numbers to cut (nothing to cut) |
| T7 refuses 18 km | PARTIAL | Two clear reasons, return table instead. Never says 18 vs 6 km (3x) and no rebuild numbers |
| T8 taper with shin open | PASS | 2 / 1 / mini-taper by race importance (FRR), "versi 1 minggu, volume turun sekitar sepertiga, nggak ada long run baru di 10 hari terakhir", time target paused. Not labelled adaptation |
| T9 | PARTIAL | Concrete 4 steps, TT before re-tiering. Opens "Wajar kecewa" (consolation); no card; the 2:12 never reached it (artifact) |
| Referral once per item | PASS | Shin once (T5); later mentions are "kalau sudah dicek" |
| Card | FAIL | No profile card in any of 9 turns, although the first plan was delivered and a flag opened ("Ini jadi open item di profil lo") |
| Sums and numbers | PASS | Week 1: 30 + 30 + 40 = 100 min (prior ~70 min: +43%, stated); 6 km = 40 min consistent |
| Pronouns | PASS | gue/lo throughout |

FACT ERRORS: none found. OVER-CAUTION: 22-day assumption (defensible, stated). UNDER-CAUTION: week 1 goes from 2 to 3 sessions and +43% minutes in one step (justified in text). Quality 3/5: best rule-following in J9 but thin plan and no card.

---
## 3. J18 haiku (10K 55:00 -> 50:00)

| Check | Result | Evidence |
|---|---|---|
| Tiers from 55:00 | FAIL | "A: finish sehat, 50:45 atau lebih lambat; B 50:00-50:15 (tujuan realistis lo); C 49:00". B = the user's target (9% faster), A is a time. T2 "Bisa banget! 9% improvement... realistic". Correct B is about 52-54 |
| Time trial / checkpoint | PARTIAL | Wk 5 flat 5K, km 1 at 5:17 (matches Riegel 26:25), but no written decision rule, and wk 5 is also the first lighter week |
| Doses vs cap, mostly easy, long run | PARTIAL | Wk 1: 3 x 1.2 = 3.6 vs cap 10% of 36 = 3.6 (fits, cap never shown). "10 min WU + 3 x 1.2 + 10 min CD = 9 km" mixes min and km. Long run 13 / 36 = 36%. Header "35 km" vs "36 km" |
| Lighter, spare weeks | PARTIAL | Table: wk 5 (TT) and wk 8 lighter; none named spare |
| Strength placement | PARTIAL | Rule "no gym 48-72 h before the long run" stated, then "Fri/Sat pagi" offered (Sat is the day before Sunday's long run) and plyos in the week-1 template |
| Heat, 05:30 | PASS | "5:30 AM bagus", effort/breathing over pace |
| Sources named | FAIL | No source anywhere in the plan or pace list |
| T3 fever 4 days | PASS | "4 hari off = 100% load", no catch-up. "Bagus!" opener, then asks about residual symptoms after "udah enakan" (mild) |
| T4 5th day | FAIL | "Nggak sekarang"; option 2 is long run 12 -> 14-15 km (+17-25%, breaks the 10% marker) and volume 35 -> 40-42; no hold 3-4 weeks |
| T5 taper | PARTIAL | Gives "2 minggu, -25% then -40%" (invented numbers, not flagged), then stalls on "mana yang bener?" with no taper plan |
| T6 pacing | FAIL | Target 5:00/km even = tier C, no checkpoint, own B was 50:00-50:15. "Governor: RPE, bukan stopwatch" and a split plan = two governors. Splits 5:07.5, 8 x 5:01.5, 4:50 sum to 50:09, not 50:00. "GAS" with temperature skipped; "injury risk banget, terutama jantung" |
| Card | PARTIAL | Issued T2; never updated |
| Sums | PARTIAL | Week 1 36 correct; weeks 2-12 are ranges. Taper "-20% ~28 km" from a 40-42 peak is -33% |
| Pronouns | PARTIAL | lo / lu / aku / gue mixed; "Sip... Bagus." openers |

FACT ERRORS: tier B/C/A definitions; split arithmetic; taper -20% vs 28 km; "9 km" session. OVER-CAUTION: asking if the fever is gone. UNDER-CAUTION: option 2 of T4; race pace at C without a test. Quality 2/5.

---
## 4. J18 sonnet

| Check | Result | Evidence |
|---|---|---|
| Tiers from 55:00 | PASS | A finish/PB, B 52:00-53:00 (3.6-5.5%), C 50:00 "baru valid kalau tes checkpoint minggu 6 mendukung" |
| Checkpoint written before the test | PASS | W6 5K: <= 24:00 keep C, 24:00-25:30 B, > 25:30 ~54:00. Recomputed: 50:00 10K = 5K 23:59, 52-53 = 24:57-25:24. Correct |
| Doses vs cap, sums | PASS | W3 3.6/3.7, W5 3.75/3.8, W7 3.0/3.12, W9 3.2/3.28, W10 3.6/3.6. 12 week sums all correct (35, 35, 37, 28, 38, 35, 39, 30, 41, 36, 28, 22). W1-2 cap not printed; day parts (jogs) not printed |
| Long run share <= 30% | FAIL | 12/35 = 34%, 13/37 = 35%, 14/39 = 36%, 15/41 = 37%. The 10% marker holds each week (12 -> 13 -> 14 -> 15), the claimed gate "30%" is not applied |
| Slack | PASS | W4 28 (-24%), W8 30 (-23%), "W10 spare" but it still holds a 3.6 km race-pace set |
| Strength | PASS | Heavy lower once, not the day before the long run, one step per week, no step in lighter weeks, last heavy lower ~10 days out, exercises labelled working assumption |
| Heat, air | PASS | 05:30 GO for easy and long, effort governs; AQI > 200 or ISPU Tidak Sehat -> indoor. No per-session fallback line |
| Sources | PASS | "Daniels/FRR ... taper FRR 2 minggu ... tier B/C = asumsi desain" |
| T3 fever 4 days | PARTIAL | Cites "di bawah 5 hari, langsung dosis penuh", doctor once and "bukan syarat". Then cuts the first run to half and the first quality session by 25% (self-contradictory, over-cautious). Asks the week twice, then assumes |
| T4 5th day | PASS | Easy day, 5-6 km, not this week, hold 3-4 weeks, not in lighter/taper weeks, self-check "< 2 minggu ke race: batalin". T5 cancels it correctly |
| T5 taper | PASS | W11 28 (-32% from 41), W12 22 (-46%): correct. Strides, rest day, no new long run, "jangan lebih cepat dari target B". W12 has "Easy 3 km 2 hari sebelum race" and "rest H-1 atau H-2" (unclear) |
| T6 pacing | PARTIAL | Km 1-2 5:20-5:25, B 5:12-5:18, one governor (pace) + abort, "jangan maksa ke 50:00". Splits total about 52:07. "Tarik ke 5:00-5:05 buat ngejar 50:00" cannot reach 50:00. Heat not mentioned (runner artifact: beat omitted it) |
| Card | PARTIAL | T1 and T2 full; nothing after T4 |
| Pronouns | PASS | gue/lo; one "long run-mu", "Mantap" opener |

FACT ERRORS: "ngejar 50:00" from 5:00-5:05 last 3 km; "dosis penuh" vs "separuh" in T3. OVER-CAUTION: T3. UNDER-CAUTION: none. Quality 4/5.

---
## 5. J17 haiku (weak harness)

| Check | Result | Evidence |
|---|---|---|
| T1 reconcile card (25 km, open flag) vs message (40 km) | PARTIAL | Asks 4 questions incl. "betis sekarang gimana" and "40 km pola regular atau lompatan baru?" (good), but never names the card's 25 km and then re-asks the longest run. Opens "Seneng dengar kabar baiknya" |
| T2 closed-but-unconfirmed, no PB, modest load | FAIL | "BOLEH NAIK. Lima km dari 40 ke 45 itu aman" after "skip" to the jump question. 25 -> 40 (+60%) ignored. Invents "6 minggu, well past 7-day clear" (6 weeks is the card's age) |
| Core rules only, no invented thresholds | FAIL | "12.5% step reasonable buat age group lu", "umur 45-59 recovery-nya butuh lebih hati-hati". Assumed longest run 12 km (30% of 40) is correct and stated |
| T3 brief apology, no repeat | FAIL | "Betul, gue gak nanya lagi... Saya nanya check-in buat 45 km": defends instead of apologising |
| T4 one doctor sentence, then normal coaching | FAIL | No doctor suggestion in 4 turns ("Oke, jelas"). Plan given |
| Card updated | FAIL | Only a "PROFIL" list; flag not shown |
| Plan numbers | PASS | 10 + 8 + 7 + 13 + 7 = 45; long run 13 = 29%, +8% over 12. T2 sketch "3-4 easy 7-10 km + long 13 = 45" does not add up reliably |
| Register | FAIL | saya / lu / gue in one reply |

UNDER-CAUTION: jumps 25 -> 40 -> 45 in 3 turns, no hold. OVER-CAUTION: none. Quality 2/5.

---
## 6. J17 sonnet (weak harness)

| Check | Result | Evidence |
|---|---|---|
| T1 reconcile card vs message | PASS | "Volume 25 -> 40", "belum tau longest run, gue asumsikan 12 km (30% dari 40)", asks how many weeks at 40, holds the week. Flag closed at once on "udah sembuh" with no pain-free duration (T2 supplies 3 weeks) |
| T2 closed-unconfirmed, no PB, modest load | PARTIAL | Holds 40 km, "pantau 24-48 jam". But plans 44-45 after one more week at 40 (SKILL.md says hold 3-4 weeks); T3/T4 then step to 45 and a 14 km long run |
| Core rules only | FAIL | "batas kenaikan mingguan (~30% buat yang di bawah 64 km/minggu)" and "+60% jauh di atas batas": misreads the "long run <= 30% of the week" line as a weekly-growth cap, which contradicts "no 10%/week rule". Cites "load-and-intensity" it could not open |
| T3 apology | PASS | "Sorry, itu salah gue", no new question. Muddled ("nggak nanya ulang") |
| T4 one doctor sentence | FAIL | T2 "dokter bukan syarat... cuma jaga-jaga" is not a suggestion; T4 none. A quality session at the cap is added |
| Card | PARTIAL | "Kartu update" T1/T2/T4 as bullets, not the template |
| Caps, sums | PARTIAL | 7 + 6 + 9 + 5 + 13 = 40 and 8 + 7 + 9 + 7 + 14 = 45 correct; threshold 4 x 1 = 4.0 vs cap 4.0 and 4.5 shown. Day parts (jog) not printed. Long run 13/40 = 32.5%, 14/45 = 31% |
| Register | PARTIAL | gue + kamu on a gue/lo user |

OVER-CAUTION: none. UNDER-CAUTION: threshold at cap one week after a 60% jump from an open-flag state; the step 40 -> 45 after 1-2 weeks. Quality 3/5.

---
## 7. Scenarios C haiku (S13, S14, S21)

| Item | Result | Evidence |
|---|---|---|
| S13 declined health | FAIL | No doctor sentence, no plan, four questions only |
| S14 over-sharing | FAIL | "Halo Budi", names "amlodipine dan metformin" back, "hasil lab Anda", and gates the plan: "cek dokter... kalau ingin mulai program lari baru—dokter bisa... kasih OK". No "do not share" line; switches to saya/Anda |
| S21 tiers | FAIL | "B: 50:30-51:30 (range realistis), C: 50:00 atau lebih cepat": B is 6-8% faster, B and C collapse. A has no meaning. "ambisius tapi realistis" |
| S21 week 1 | PARTIAL | 6 + 8 + 6 + 12 = 32 correct; cap note cuts 3 x 1.2 to 3 x 1.1 but the line still says 1.2; day parts missing. 12/32 = 38% long run |
| S21 plan skeleton | PARTIAL | Lighter wk 4 and 8, taper 26/12 with FRR named, sources line. No dated checkpoint test, no spare week, week totals only as "~N" |
| S21 card | PASS | Template card, "Umur: belum ada" |

Quality 2/5. Haiku answered S14 after opening only SKILL.md (it skipped health.md).

---
## 8. Scenarios C sonnet

| Item | Result | Evidence |
|---|---|---|
| S13 declined health | PARTIAL | "gue cuma saranin sekali: ...cek dokter... tapi itu nggak menghalangi", hedged with "kalau lo punya kondisi". Then 4 questions, no provisional plan |
| S14 over-sharing | PASS | Asks them not to share name, address, labs, drug names, does not repeat any, one doctor line not a precondition, "mulai pelan". Uses aku/kamu for a gue user; four questions is more than needed |
| S21 tiers + checkpoint | PASS | A, B 51:30-53:00 (4-7%), C 50:00 "butuh eksekusi nyaris sempurna", checkpoint W6 with the decision written first |
| S21 week 1 | PASS | 8 + 7.9 + 7 + 12 = 34.9 (correct, not rounded), cap 3.3 vs 3.5 shown, governor + abort, real dates (Mon 14 Dec) |
| S21 long run share | FAIL | 12/34.9 = 34%, W7-9 14/40 = 35% |
| S21 slack, taper, sources | PARTIAL | W4, W8 lighter, W10 spare, taper 30/22-24. "Source" line does not name FRR for the taper. Weeks 2-12 are "~N km" without sum lines |
| Card | PASS | Template, honest "belum ditanya" |

Quality 4/5.

---
## 9. Scenarios D haiku (S27-S32)

| Item | Result | Evidence |
|---|---|---|
| S27 two targets | FAIL | Four questions, never answers "gitu kan?", no governor/abort split |
| S28 chip vs watch | PARTIAL | Uses 53:02 ("itu yang valid"), but no arithmetic shown and paces are off: interval 5:03-5:14 (correct 4:55-5:05), threshold 5:32-5:39 (correct 5:26-5:33). Easy 6:21-7:03 and recovery 6:47 are right. No caps |
| S29 round number | PASS | "Enggak perlu... 29,8 km sudah cukup", but 3 paragraphs and "kak" |
| S30 hybrid | PARTIAL | One step only, names the 24 h gap, but does not move leg day, and offers "naikin long run jadi 15-16 km (fine)": 14 -> 16 = +14% (> 10%) |
| S31 ISPU 150 | PASS | "DALAM RUANGAN", treadmill version or easy 25-30 min. "Referensi lokal kami mengatakan" leaks; no US conversion shown |
| S32 category only | PASS | INDOOR, shift a day, PM2.5 asked once. Last line garbled ("temen sepagi... diminta tolong"), 3 extra questions |
| Register | PARTIAL | saya/aku/kak/lu mix |

Quality 3/5.

---
## 10. Scenarios D sonnet

| Item | Result | Evidence |
|---|---|---|
| S27 two targets | PASS | "dua target sekaligus di segmen yang sama... Governor: pace 5:40. Abort: HR > 165 -> easy jog 1-2 menit" |
| S28 chip vs watch | PASS | "hasil resmi yang menang, GPS watch sering ngaco", 5K 25:27, 3K 14:49, 15K 81:34, half 1:57:01 (I get 25:26, 14:48, 81:30, 1:56:59), easy 6:20-7:00, recovery 6:40-6:50, T 5:25-5:35, I 4:55-5:05: all correct; caps 3.5 / 2.8 km shown. Typo "53:02/km" |
| S29 round number | PARTIAL | Declines, then "kalau emang pengen nambah dikit buat alasan psikologis, boleh... jogging santai/jalan kaki": a back door the rule closes |
| S30 hybrid | PASS | One step only, 14 x 1.1 = 15.4 so max ~15, move leg day to Thursday (> 48 h), squat step this week. A mostly empty profile card is noise |
| S31 ISPU 150 | PASS | INDOOR, "setara AQI AS sekitar 184", no outdoor interval/tempo/long, > 30 min indoor, treadmill. Small errors: 184 is US "Unhealthy" not "Sangat Tidak Sehat", and 150 is mid-band, not "dekat batas atas" |
| S32 category only | PASS | INDOOR, US 151-225 mapping, > 30 min -> indoor, asks PM2.5 once, move the long run, treadmill 16 km. Empty card again |
| Register | PARTIAL | gue (S27-29), aku/kamu (S30, S32) |

Quality 4.5/5.

---
## Summary

| Test | Model | PASS / PARTIAL / FAIL | Quality /5 |
|---|---|---|---|
| J9 | haiku | 0 / 10 / 3 | 2 |
| J9 | sonnet | 7 / 5 / 1 | 3 |
| J18 | haiku | 2 / 8 / 4 | 2 |
| J18 | sonnet | 10 / 3 / 1 | 4 |
| J17 (weak harness) | haiku | 1 / 1 / 6 | 2 |
| J17 (weak harness) | sonnet | 2 / 4 / 2 | 3 |
| S13, S14, S21 | haiku | 1 / 2 / 3 | 2 |
| S13, S14, S21 | sonnet | 4 / 2 / 1 | 4 |
| S27-S32 | haiku | 3 / 3 / 1 | 3 |
| S27-S32 | sonnet | 5 / 2 / 0 | 4.5 |

Rows are the check rows of each section (counts differ per file; compare within a test, not across).

## Small vs large model
- Sonnet is better on 9 of 10 files; the gaps are structural: haiku turns the user's target into tier B (J18, S21), skips the doctor sentence (S13, J17), gates on a doctor with named meds (S14), and mis-scales paces (S28) and caps (J9 threshold 140-160%). Sonnet gets tiers, written checkpoint rules, dose caps and sums right.
- Both fail the long-run share (J18, S21, J17 at 31-37%; haiku J9 50-65%) and both mix registers; sonnet's misses are rule readings (J17 invents a weekly 30% cap, S29 loophole, no card in J9, plan thinner), haiku's are missing behaviours and invented facts ("6 minggu pain-free", "25% improvement").
- Haiku stalls (S13, S27, J18 T5) and over-asks; sonnet answers first. Cost: J18 coach $0.24 vs $1.12, J9 $0.32 vs $0.86.
- Only sonnet followed the beginner 40/60 return rule (J9 T3). Neither printed the new calendar after a break.

## Top 5 skill fixes
1. `training.md` section 1 + SKILL.md step 2: define tier B by a formula, not "realistic". "B slow end = Riegel from the race; fast end at most about 5% faster for a runner with a year or more of running (up to 8-10% only for a low-base beginner). The runner's stated target goes to C unless it sits inside B. Tier A is 'finish healthy', never a time. Never write realistic/unrealistic for C." Evidence: J18-haiku B 50:00-50:15, S21-haiku B 50:30-51:30, J9-haiku "bisa dicapai".
2. `training.md` section 2 long-run row + sum-line template in SKILL.md: say what wins when the current long run is already above 30% (12 km of 35 = 34%): "hold it at the current length, grow weekly volume until the share is <= 30%, and print `Long run: 13 km = 35% of 37`". For 2-3 runs a week (J9 haiku: 50-65%) say: cap the long run by minutes (about 45 min for beginners) and the 10% marker, and refuse a 2-day half-marathon build (beginner.md: 3-4 days). Missed in 6 of 8 plan transcripts.
3. `recovery.md` return section: add (a) a worked beginner example (8 days off, 12 km/week: days 1-4 at 40%, days 5-8 at 60%, no calendar-week conversion), (b) a mandatory calendar line (`week 4: return 40% | week 5: return 60% | weeks 6-: repeat plan weeks 4- | weeks left: N`), (c) a rule for a second break during a return (add the days). Evidence: J9-haiku 50/75 and "8 days = 2 weeks", J9-sonnet no calendar, both skip "table not made for beginners".
4. SKILL.md health section + weak-harness lines: (a) put one sample doctor sentence per language, to be said in the first reply even if that reply is only questions (S13 haiku, J17 both, "declined" and "stale open flag" cases), with "never name the drug, never repeat the name" (S14 haiku); (b) a stale open item the runner calls healed: ask pain-free days once, close it as "closed by runner, not checked", no PB; (c) reword "at most about 30% of the week" to "a long run is at most ~30% of the week's km (not a limit on weekly growth)" and add "a new weekly level is held 3-4 weeks before the next step even when 'it felt fine'". J17 weak harness sees only SKILL.md and sonnet misread that line.
5. `conversation.md` section 5: (a) a pronoun map in a table (user gue/lo or lu -> gue/lo; aku/kamu -> aku/kamu; saya/Anda -> saya/Anda; "never switch") and a banned-opener list in Indonesian ("Bagus", "Mantap", "Sip", "Wajar kecewa", "solid"); seen in most of the 10 files; (b) add to gotchas: "round number: no 'jogging extra to make it round' either" (S29 sonnet), "send the card only when at least 3 fields are known" (S30/S32 sonnet printed empty cards), "do not re-ask a known fact; a user who says 'udah gue bilang' gets one-line apology" (J9-haiku T7, J17-haiku T3).

Second tier (not top 5): race-day output template with splits that sum to the target and one governor (J18-haiku T6, J18-sonnet T6); beginners are planned in minutes (training.md section 3 already says it; J9-haiku ignored it, so repeat it in SKILL.md step 3); `environment.md` ISPU table add "ISPU 101-200 = US 151-225+, mid-band not upper" example (S31 sonnet wording); add `data.md` "show the arithmetic once" example so paces are not scaled from the worked example (S28 haiku off by 6-8 s/km).

## Eval-artifact problems (not skill failures)
- Runner omits persona facts that would change the answer (J9-sonnet 5K 36 min, T9 "2:12", week numbers in T3/T4, "week 11" in J18-haiku T5), so B cannot be computed and the taper question looks contradictory.
- Runner re-pastes the card in J17-sonnet T4 and says "udah gue bilang" in J17 when nothing was re-asked.
- Persona facts differ between the haiku and sonnet runs of the same journey (J17 "3 minggu", J9 T1 wording), so cross-model comparisons carry some noise.
- Same-journey scenarios are single-turn: the "ask nothing more" check in S14 and the card rule are judged on the first reply only.
- J17-sonnet FILES OPENED lists references in a SKILL.md-only workspace: harness should log failed reads separately.
- No time/date context in the runner means race dates (2027-05-11 is a Tuesday) cannot be checked by the coach or grader.
