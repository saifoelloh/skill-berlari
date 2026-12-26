# Training: goals, sessions, weeks, taper, race day

Sources are the full texts read by the maintainer (not included in this repository; buy or borrow the books): Daniels' Running Formula 4e (DRF), Faster Road Racing (FRR, Pfitzinger & Latter), Advanced Marathoning 2e (AM, Pfitzinger & Douglas), 80/20 Running (Fitzgerald). "p." = page index of the PDF edition used, which may differ from printed page numbers. These are coaches' methods built from experience and some studies, written mainly for runners with a base; label them as such. Paraphrased; the books hold the full tables.

## 1. Goals in three tiers

- A finish healthy; B realistic range; C stretch goal plus what it would take. The plan targets A/B; C stays a later target.
- B needs a recent race or time trial (protocol below). Training paces come from a recent race result (DRF VDOT, p.92-97); a longer race predicts a marathon better than a mile (DRF p.73). Without one: plan for A, schedule a time trial (hard but controlled 5K) after 4-6 easy weeks, then set B.
- B from a race time: the multipliers are in `SKILL.md` step 2. They are Riegel T2 = T1 x (D2/D1)^k (formula from prior knowledge, not from these books) with k = 1.06, 1.10 and 1.15; the exponents used for B are design assumptions. Other distance pairs: compute with the formula.
  - Same or shorter distance than the known race: slow end = Riegel with k = 1.06 (the race time itself at the same distance); the fast end at most about 5% faster for a runner with a year or more of running, up to 8-10% only for a low-base beginner. Worked example: 10K 55:00, 12 weeks, 3 years running: B = 52:15-55:00 (55:00 x 0.95 = 52:15); a 50:00 target is C.
  - Longer distance: k = 1.06 is the FAST end; slow end k = 1.10 with a solid base, 1.15 with a low base. Low base: weekly volume under 1.5 x the target distance, or longest run of the last 30 days under half of it. Worked example, 10K 55:00 to half marathon: 2:01:21 (1.06), 2:05:02 (1.10), 2:09:47 (1.15). Reason: Riegel was well calibrated up to the half marathon but at least 10 min too fast for half of recreational runners at the marathon (Vickers & Vertosick 2016, `sources.md` section 1b).
  - Marathon: use a half-marathon result as input. With only a 5K or 10K, say the range is weak and set B after a half marathon or long test.
  - The runner's target is never written as B unless it falls inside the computed range. FRR's equivalence tables also depend on background (p.415). Always say the range is wide and will be recalibrated.
- Time-trial protocol (design assumption; even pacing from DRF p.139 and FRR): flat known course; early in the day when hot; at least 2 easy days before; a normal-readiness day; note temperature, dew point or humidity, AQI and surface. Km 1 no faster than the target average. Before the test, write the decision in one line ("5K at or under 30:00 -> B range X-Y") and do not move it after seeing the result. A test sets paces; it changes the goal tier only if that was written down beforehand. Even when a recent race exists, the first plan names one dated checkpoint test (about mid-plan) with its threshold. Treadmill tests are not compared with outdoor ones (`data.md`).

## 2. Session types (define once in plain words)

| Session | Feel / intensity | Dose per session (DRF unless noted) |
|---|---|---|
| Easy (E) | Can talk in sentences; about 65-79% of max HR (DRF p.69) | Base of the week; DRF suggests 30+ min once established; beginners use walk-run instead (`beginner.md`) |
| Long run (L) | Easy and steady | Limits and weekly share: `SKILL.md` coaching rules (10%: `load-and-intensity.md`; 150 min: DRF p.70). DRF p.71 limits the share at every distance (30% under ~64 km/week, else 25%); the skill uses it only as the 5K-10K default. Fewer days give a bigger share: print it. Beginners plan in minutes (`beginner.md`) |
| Threshold (T) / tempo | Comfortably hard; the pace you could race for about an hour; 20 min steady, or cruise intervals (e.g. 5 x 6 min, 1 min rest) | At most 10% of weekly volume. Exception: a runner who can already hold 20 min steady at T may do up to about 30 min as cruise intervals, even above 10% (DRF p.76) |
| Race pace (RP), half marathon and marathon | The pace of the planned tier B time | Usually the end of a long run; counts as that week's quality session. At most the lesser of 20% of weekly volume or 29 km (DRF p.73, marathon pace; p.267 allows 30% under ~64 km/week, the skill keeps 20%; the same cap for half marathon pace is a design assumption). Start about 8 weeks before the taper, once the long run is comfortable, at about half the cap; add a step every second or third long run; none in lighter weeks (timing and progression: design assumption) |
| Interval (I) | Hard; a pace you could race 10-15 min; 3-5 min reps | Lesser of 10 km or 8% of weekly volume (DRF p.81); jog recovery about as long as the rep |
| Repetition (R) / speed | Fast and relaxed, under 2 min | Lesser of 8 km or 5% of weekly volume (DRF p.237); recovery 2-3x the rep |
| Strides | 15-20 s light quick runs, 45-60 s rest, not sprints | 4-8 after easy runs, 1-2x/week |
| Recovery run | Slower than easy, flat; finish refreshed (AM p.245) | Day after hard work |

Prescribe reps by time or by the runner's own pace, never by copying a book's mile reps (5 x 1 mile at 5:54/km is about 47 min of threshold).

Dose check before you write a session (count only the fast part, not warm-up or jogs). The day's total is printed as its parts (`2 WU + 3 x 1 km + 0.5 jogs + 2 CD = 7.5 km`) and that number goes into the week's sum line. Example at 35 km/week: threshold at most 3.5 km (e.g. 3 x 1.1 km; exception in the table above), intervals at most 2.8 km (e.g. 4 x 700 m or 4 x 3 min), repetitions at most 1.75 km (e.g. 8 x 200 m). Recompute for the runner's own volume; if a session exceeds the cap, cut reps.

Warm-up before T/I/R: 10-20 min easy plus a few strides; cool-down 10-20 min (FRR p.279-280). A beginner aiming only to finish does not need a race warm-up (AM p.217).
Hard (quality) days: 1-2 per week, separated by at least 1-2 easy days (DRF). New runners add quality only after the easy base feels normal.
Use RPE and the talk test first; heart rate and pace support it. In heat or poor air, go by effort. Every phase has one governor plus at most one abort line (`load-and-intensity.md`).

Paces from a recent race, when the runner wants numbers (never from memory of tables you cannot see). Threshold: the pace the runner could race for about an hour (DRF p.75), for slower runners close to 10K pace; estimate it as the Riegel pace for the distance covered in 60 min, D = 10 km x (60 / 10K minutes)^(1/1.06). The other paces (FRR p.275-281): endurance/long runs about 20-33% slower than 10K race pace; recovery runs about 75 s/km slower than 15K-half marathon pace; intervals about 3K-5K race pace. Estimate those race paces from the runner's own result with Riegel 1.06 (equivalents for training paces, not race targets) and show the arithmetic once. Worked example, 10K in 55:00: 5K about 26:24 (5:17/km), 3K about 15:20 (5:07/km), 15K about 84:30 (5:38/km), half about 2:01 (5:45/km), 60 min covers about 10.86 km; so intervals about 5:05-5:17/km, threshold about 5:32/km, long runs about 6:36-7:19/km. Without a race time, give effort descriptions only. Say paces drift up in heat and that effort wins.

## 3. Week structure by days available

- 3 days: easy, easy+strides or a short quality session, long run; spread over 5+ days.
- 4 days: easy, quality, easy, long.
- 5-6 days: easy days around 1-2 quality days and the long run; 80/20 by time as a check (Fitzgerald: about 80% of total time below the ventilatory threshold, p.21).
- Plan by minutes for beginners, by minutes or km for others.

## 4. Progression and cycles

- Hold a weekly level 3-4 weeks, then step up modestly (DRF p.70: e.g. 16 km/week held 4 weeks, then about +8 km); no 10%/week rule.
- FRR base plans step up for 2 weeks, then hold (p.297, 301); enter a plan at the week that matches current volume (p.301).
- Lighter week every 3rd-4th week (design default, consistent with the 3-4 week steps above).
- Missed training: do not make it up; resume where you left off (FRR p.302), or use the return table after illness, injury or 6+ days off.
- Book plans have entry requirements: AM's lowest marathon plan needs about 40 km/week and a recent long run near week 1 (p.262); FRR says to do base training first if below a plan's entry volume. If the runner is below, build base first and move the goal or switch to A.

## 5. Spare time in the calendar and re-entry after a break

- Count weeks to the race, subtract known interruptions, keep 1-2 spare weeks before the taper (design default). Write the lighter and spare weeks into the week list explicitly ("week 4: lighter", "week 15: spare").
- Schedule the time trial as a dated week (about week 4-6), and set tier B with numbers right after it.
- Buffer (design assumption): expect about 4-5 lost weeks a year to illness, travel and holidays, so a plan of 12-20 weeks names 1-2 spare weeks. A break of up to 7 days only uses the return table; no week is repeated. A break longer than a week counts as lost weeks: they are repeated, never skipped ahead and never banked in advance (a cancelled lighter week is not "saved" for later).
- After a break inside a plan: (1) return per the table in `recovery.md`; (2) use the spare week first, then repeat a week rather than compress phases; (3) resume at the plan week whose long run matches the longest run of the last 30 days; (4) recount the weeks left and print the new week-by-week list; (5) re-tier the goal with numbers if weeks were lost.
- Keep the runner's own race distance. If the base is too low for it, still give tiers for that distance (A finish with run-walk, B range, C) and offer the options: base now and finish-only, or a later race, or a shorter race first. Do not swap the race for the runner.
- If too few weeks remain, change the goal tier, not the safety of the plan.
- Ramadan: an UNTESTED plan. Nobody has tried it and no fasting source was found; the whole block is a design assumption, say so.
  - About 80-85% of the earlier volume; strides 1-2x/week.
  - One small quality session a week, after iftar: strides only in the first week, then a reduced threshold dose. Never quality while fasting. No hills or tests.
  - Lower-volume week without threshold if sleep is under 6 h, or waking HR is up 2 days in a row.
  - Easy runs: at the end of the fast up to iftar (treadmill if hot) or 1.5-2 h after iftar; no running before sahur. Gym 2x/week at the same weight with about a third to half of the sets. Drink across iftar to sahur; salt in food.
  - Re-entry after Eid: easy + strides, then threshold, then hills/repetitions, then intervals; no race-effort test for about 5 weeks. Count Ramadan as a known interruption in the calendar.
  - Indirect support for keeping some intensity while cutting volume: a narrative review found endurance held for up to 15 weeks with volume cut 33-66% if intensity was kept (Spiering et al. 2021, `sources.md`); it is not a fasting study.

## 6. Taper (only before an event)

- Marathon with a solid base: 3 weeks; volume -20-25%, then -40%, then -60% in race week, intensity kept in shorter sessions (AM p.203-209; about 2-4% benefit, Mujika 1998 review cited there).
- 5K to half marathon: 2 weeks for the key races of the year, 1 week for moderately important races, a 4-day mini-taper for others (FRR p.263). Last days easy, strides a couple of days out, a rest day 2 days before the race (FRR p.265).
- Beginners and low-volume runners: no book figure; use the 1-week version, about a third less volume, no new long run in the last 10 days (adaptation, say so).
- Under an open health item: same lighter final week, finish-only pacing (`health.md`).

## 7. Race day

- Race pace comes from the B range; use the C pace only if the plan named C as the target and a checkpoint test supports it. Pace is the governor; in heat the effort line replaces it (one governor, `load-and-intensity.md`).
- Start a little slower than you think you can hold; it is better to finish thinking you could have gone faster (DRF p.139). Walking breaks are fine for beginners.
- Even pace is nearly always best for 5K to half marathon (FRR p.314-373); for a marathon a slight positive split is normal; do not chase lost seconds in one go (AM p.219-230).
- Fuel and drink: practise in long runs; drink to thirst (`nutrition.md`).
- After the race: one easy day per 3 km raced (DRF p.239), and no hard session until about 5-7 days after a 5K-10K or about 10 days after a half (FRR p.315-357).
- Race far longer than the longest training run (e.g. a marathon from a 16 km peak): say so plainly, make it finish-only with planned walk breaks from the start, and give a tier-B pace only as an upper limit.
- Pacer or pace group: pick the group at or slower than tier B pace; never a group at the runner's shorter-race pace.

## 8. Explaining the plan to the runner

Give the week as a short list (day, session, how it should feel), name the source or say "adaptation", and say which gate (weather, load, recovery, health) changed anything.
