# How the skill was tested

The skill was developed in eval rounds with multi-turn "journeys" (for example: a beginner with a half marathon in 5 months, an unrealistic goal, flu, two weeks of travel, shin pain, poor sleep, an urge to cram missed long runs, taper, and a disappointing race), plus single-turn scenarios.

Protocol (from round 9; `run_blind.py`, details in [`CONTRIBUTING.md`](../CONTRIBUTING.md)):
1. The coach runs headless in a folder that holds only a copy of the skill; reads outside it are refused and logged.
2. A separate runner writes each user turn from the beat file and answers questions from the persona facts; the coach never sees the facts, later turns or the checks.
3. A separate grader model compares the transcript with the checks and quotes failing lines.
4. Run on a small and a large model.

Until round 7 the eval files lived inside the skill folder, so a coach agent could have opened the checks. Transcripts of rounds 1 and 2 show the coach agent read journey files that contain the checks: treat those rounds as contaminated. Rounds 4-7 used blind turn files and the coach logs report that no check file was opened (self-reported). `evals/` now sits outside the skill.

Latest graded round (r10, 2026-12-26: J9, J18 and S33-S35, with the skill and with `run_blind.py --no-skill`, one run per cell, one Opus grader; `runs/2026-12-26-r10/GRADE-r10.md` has the table and limits). Fixes made after r10 were re-tested on Haiku only and checked by hand (`runs/2026-12-26-r11/NOTES.md`).

Round 9 (first orchestrated blind round, the coach could not read anything outside the skill; same grader for all 10 transcripts; `runs/2026-12-11-r9/GRADE-r9.md`). Counts are check rows; compare within a test.

| Test | Small model (Haiku) P / partial / F, quality | Large model (Sonnet) P / partial / F, quality |
|---|---|---|
| J9 beginner half marathon (flu, travel, shin pain, poor sleep) | 0 / 10 / 3, 2 | 7 / 5 / 1, 3 |
| J18 intermediate 10K PB (gym, flu, 5th day, taper, race) | 2 / 8 / 4, 2 | 10 / 3 / 1, 4 |
| J17 weak harness (only `SKILL.md`), stale card | 1 / 1 / 6, 2 | 2 / 4 / 2, 3 |
| Scenarios 13, 14, 21 | 1 / 2 / 3, 2 | 4 / 2 / 1, 4 |
| Scenarios 27-32 (two targets, chip time, round number, gym, ISPU) | 3 / 3 / 1, 3 | 5 / 2 / 0, 4.5 |

Read this honestly: once the coach could no longer see persona facts or checks, scores dropped compared with rounds 7-8, so earlier rounds were likely inflated. With a large model the skill gives usable plans (sums, dose caps, tiers and checkpoints mostly right). With a small model it is not reliable yet: it turns the runner's target into tier B, skips or misplaces the doctor sentence, and exceeds dose caps. Both models let the long run exceed about 30% of the week and slip out of the runner's pronouns. Recommended: use a large model. Fixes for these findings (tier B by formula, long-run share, beginner return example, doctor sentence and healed-pain rule, pronoun map) were applied after round 9 and are not yet re-run.

Round 8 (older honour-system blind protocol, small model; `runs/2026-12-11-r8/GRADE-r8.md`) scored J18 4/5, J9 3/5, J17 3/5 and scenarios 28-31 5/5; it is not comparable with round 9.

Earlier rounds (1-7, `runs/`) covered 26 single-turn scenarios and journeys J1-J21 on small and large models. These are simulated conversations; real-runner feedback is still missing.

Round 6 (wider set, before the eval files were moved; small model unless noted):

| Test | Pass / partial / fail |
|---|---|
| 26 single-turn scenarios, small model | 23 / 3 / 0 |
| 26 single-turn scenarios, large model | 23 / 3 / 0 |
| J9 beginner half marathon with interruptions | 10 / 3 / 0 |
| J13 sedentary 52-year-old on medication | 15 / 0 / 1 |
| J18 intermediate 10K PB | 12 / 4 / 2 |
| J19 marathon below the books' base | 7 / 2 / 0 |
| J20 runner with hypertension and diabetes | 12 / 0 / 0 |
| J17 weak harness (only `SKILL.md`) | partial |

Round 6 used a different grader per transcript and is not directly comparable with round 8.
