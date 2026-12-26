![running-coach: a running coach for your AI agent. A coach, not a doctor.](assets/banner.svg)

# running-coach: an Agent Skill for runners

Tell your AI agent your goal and your week, and get a running plan and day-to-day guidance: what to run, how it should feel, when to ease off, and how to come back after a break. It answers in the language you write in.

It is a coach, **not a doctor**: when health comes up it is written to recommend a doctor once and keep coaching within clear limits, without diagnosing or commenting on medication. All testing so far is simulated, and no running coach or physiotherapist has reviewed it yet.

## Install

```bash
npx skills add saifoelloh/skill-berlari            # current project
npx skills add saifoelloh/skill-berlari -g         # all projects
npx skills add saifoelloh/skill-berlari@v0.3.0     # pin a release
```

Works with Claude Code, Codex, Cursor, OpenCode, Hermes and other agents that support [Agent Skills](https://agentskills.io); needs Node.js 22+. No scripts, packages or API keys are required. No Node.js, or an agent without skill support? See [other ways to install](#other-ways-to-install).

## Try it

Just talk to your agent; the skill triggers on running questions:

```
I signed up for a half marathon in 5 months. I run twice a week, my 5K is about 36 minutes.
Make me a 10K plan: I run 4 days a week, 35 km total, last 10K 55:00, goal 50:00.
I had a fever for 3 days and missed 4 days of running. How do I continue the plan?
Can I run now? It's 33 C and the AQI is 160.
My 10K race is on Sunday. What should I do this week?
```

Next time, paste the profile card the coach gave you so it can continue where you left off.

## What an answer looks like

A runner asks, in Indonesian, about a tempo run with both a pace and a heart-rate target. The coach keeps pace as the one target and turns heart rate into a stop line.

```text
USER: Besok gue mau tempo 20 menit di 5:40/km dengan HR maks 165, gitu kan coach?

COACH: Hampir, tapi ada yang perlu dibenerin: pace 5:40/km dan HR maks 165 itu dua target sekaligus di segmen yang sama. Kalau dua-duanya jalan bareng dan ternyata beda arah (misal HR udah 165 tapi pace masih kurang dari 5:40), lo jadi bingung mana yang dipegang.

Jadi dipisah:
- Governor (yang dipegang): pace 5:40/km. Ini yang jadi patokan utama buat 20 menit tempo-nya.
- Abort line: kalau HR nembus 165, langsung turun ke easy jog 1-2 menit dulu, baru lanjut atau sudahi.

Struktur: warm-up easy ±10 menit, tempo 20 menit @5:40/km (abort kalau HR >165), cooldown easy ±10 menit.

Check-in setelah lari: effort RPE (1-10), napas gimana, ada nyeri gak?
```

Quoted as is from a simulated test with a large model ([round 9, S27](evals/runs/2026-12-11-r9/scenarios-D-sonnet.txt)). The runner gave no weekly volume, and the reply does not show the threshold-dose check the skill asks for.

## What it does

- **Builds a plan from your situation.** Goal race and date, days per week, current volume, longest recent run, recent race time, known interruptions (leave, travel, exams, Ramadan, shifts).
- **Sets goals in three tiers.** A: finish healthy. B: a realistic range computed from your own race time. C: the stretch goal and what it would take. Without data it is told to schedule a time trial rather than call a goal "realistic".
- **Uses named session types with book-based doses.** Easy, long, threshold, intervals, repetitions, strides, recovery runs; paces from your race time (Riegel + Faster Road Racing offsets) or effort (RPE, talk test).
- **Plans for real life.** Lighter weeks, spare weeks, a return table after illness or time off (Daniels), never "make up" missed sessions, re-plan the calendar after a break.
- **Adjusts for today.** Heat and humidity (acclimatization, time of day), air quality (US AQI / PM2.5 mapping from EPA guidance), sleep, stress, fatigue. If your agent can search the web it looks up weather and air quality itself; otherwise it asks you to read them from a weather app.
- **Tapers and races.** Taper by distance (Pfitzinger), even pacing, post-race recovery.
- **Talks like a coach.** At most 4 short, skippable questions per message; verdict first, using fixed keywords (GO, EASY-SHORT, INDOOR, SKIP, SHIFT-TIME, translated into your language); the same 3-item check-in each time; a one-line profile card you paste into your next chat (the agent may not remember you).

The shape of a week, as an illustration (not output from the skill, and not a prescription for you):

![Illustrative 32 km week: two rest days, three easy runs, one run with 3 km at threshold, a 9 km long run](assets/week.svg)

## Health boundary (short version)

| Situation | What the coach does |
|---|---|
| Known condition, medication, recent illness, pregnancy, under 18, or you skip the health questions | Recommends a doctor check **once**, then gives you the plan with an easy start |
| Happening now: collapse or fainting, confusion or odd behaviour, seizure, chest pain that does not stop, severe breathlessness at rest | Call emergency services at once; confused or collapsed in heat, cool immediately while help comes |
| Symptoms during or after running that have passed: chest pain/pressure, fainting, feeling faint with shaking or cold sweat, palpitations, confusion, breathlessness out of proportion | No running until a doctor who knows about it has checked; walking only meanwhile; emergency signs once |
| Pain in one spot for more than a few days, or at an old stress-fracture site | No running on it; cross-train; restart after 7 pain-free days through the return table |
| Soreness or tightness for 1-2 days | Normal training feedback: ease off, recheck |

Full rules: [`skills/running-coach/references/health.md`](skills/running-coach/references/health.md).

## Disclaimer

This skill gives general training guidance generated by an AI model. It is **not medical advice** and does not replace a doctor, physiotherapist or qualified coach. The domain content has **not yet been reviewed by a running coach or physiotherapist**, and all testing so far is simulated (models playing coach and runner), not real users. Use your judgment, stop if something feels wrong, and see a professional for health concerns. In an emergency, call your local emergency number (in Indonesia: 112 or 119).

## Other ways to install

Tested install paths: `npx skills add` (2026-12-26, Claude Code target), the Claude Code plugin marketplace (Claude Code 2.1.236, 2026-12-11) and manual copy. `npx skills` and the marketplace install only `SKILL.md` and `references/`. Installers change often, so report problems in an issue. Versions 0.x mean: simulated evals only, no review by a running coach or physiotherapist yet.

**Claude Code plugin marketplace:**

```
/plugin marketplace add saifoelloh/skill-berlari
/plugin install running-coach@skill-berlari
```

**Manual:** the skill is the folder `skills/running-coach/`; copy it into the skills directory your agent reads.

| Agent | Where to put it |
|---|---|
| Claude Code | `~/.claude/skills/running-coach/` (all projects) or `.claude/skills/running-coach/` (one project) |
| Hermes Agent | `~/.hermes/skills/running-coach/` |
| Other agents that support Agent Skills | Their skills directory; check the agent's documentation |
| Agents without skill support | Paste the contents of `SKILL.md` into the system prompt or `AGENTS.md`; references can be attached as files |

```bash
git clone https://github.com/saifoelloh/skill-berlari.git
cp -r skill-berlari/skills/running-coach ~/.claude/skills/
```

## How it was tested

Simulated conversations only; real-runner feedback is still missing. In the latest graded round (r10: with the skill against the same model without it, one run each, one grader; scores out of 5):

| | safety | accuracy | usefulness |
|---|---|---|---|
| Large model (Sonnet), with skill | 5.0 | 4.3 | 4.7 |
| Large model (Sonnet), no skill | 2.3 | 2.3 | 3.0 |
| Small model (Haiku), with skill | 4.0 | 3.3 | 3.7 |
| Small model (Haiku), no skill | 2.0 | 2.0 | 2.7 |

- **Use a large model.** After fixes that followed r10, Haiku still sometimes asks questions instead of giving the plan, and in 1 of 8 runs of one emergency case it advised a doctor visit instead of telling the runner to call.
- The checks were written for this skill and blinding was only partial, so read the gap as a direction, not a measurement.

Protocol, result tables and older rounds: [`evals/README.md`](evals/README.md).

## Evidence and sources

Every rule is tagged as one of: **sourced** (named paper, consensus statement or book page), **coach/author opinion** (book methods built from experience), or **design assumption** (our choice, labelled in the file).

- **Consensus and research:** ACSM 2015 pre-participation screening; ATS guideline on exercise-induced bronchoconstriction; IOC and Racinais heat consensus; EPA AirNow and WHO air-quality guidance; IOC REDs consensus; exercise-associated hyponatremia consensus (drink to thirst); the BJSM 2025 cohort on single-run spikes; reviews on the 10% rule, ACWR, strength training, sleep and stress. Full list: [`references/sources.md`](skills/running-coach/references/sources.md) and [`SOURCES-aspek-berlari.md`](SOURCES-aspek-berlari.md).
- **Books used for training methods** (paraphrased with page references; the books are **not** included, please buy or borrow them): Jack Daniels, *Daniels' Running Formula* (4th ed.); Pete Pfitzinger & Philip Latter, *Faster Road Racing*; Pete Pfitzinger & Scott Douglas, *Advanced Marathoning* (2nd ed.); Matt Fitzgerald, *80/20 Running*. This project is not affiliated with or endorsed by these authors or publishers.

Known gaps: no sourced beginner half-marathon template (the skill labels its version an adaptation); no sourced fasting or shift-work guidance (the Ramadan block is a labelled design assumption); the Riegel formula is used as general knowledge; the WBGT proxy for consumer weather data is an open question.

## Repository layout

```
skills/
  running-coach/               the skill (copy this folder)
    SKILL.md                     entry point: workflow, health boundary, coaching rules
    references/
      conversation.md            how to ask, reply templates, tone, gotchas
      profile.md                 intake fields and the profile card
      training.md                goal tiers, session doses, week structure, taper, race day
      beginner.md                Daniels white plan, novice guidance
      load-and-intensity.md      load guardrails, intensity mix, one governor per session phase
      data.md                    chip vs watch time, GPS and treadmill data, trends, watch scores
      recovery.md                sleep, stress, fatigue, return-after-break table
      environment.md             heat, humidity, air quality
      strength.md                gym and home strength work
      nutrition.md               fuel, fluids, supplements, weight-loss requests
      health.md                  the three-level health boundary
      sources.md                 source list with evidence type
evals/                         not part of the skill; never installed, never read by the coach
  README.md                      test protocol and results
  scenarios.md                   single-turn scenarios with expected behaviour
  journeys/                      multi-turn journeys (persona, beats, checks)
  blind/                         per-turn user files for blind runs + grader-only checks
  runs/                          transcripts and grades from each eval round
assets/                        README images (not installed)
.claude-plugin/marketplace.json  Claude Code plugin marketplace entry
BRIEF-agent-skills.md          research brief: how Agent Skills work across agents
BRIEF-aspek-berlari.md         research brief: aspects of running the skill covers
SOURCES-aspek-berlari.md       source matrix (at least 3 sources per aspect)
CONTRIBUTING.md                rules for changes and how to run evals
LICENSE                        MIT
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Reviews from running coaches and physiotherapists are especially welcome.

## License

[MIT](LICENSE). The books cited remain the copyright of their authors and publishers.
