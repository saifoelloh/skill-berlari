# Contributing

Thanks for helping. This is an advice skill that real runners may follow, so changes are held to a few rules.

## What a good change looks like

- **Small and in the right file.** Coaching craft goes in `references/training.md` or `beginner.md`, health limits in `health.md`, talking rules in `conversation.md`. Keep `SKILL.md` short: it is the only file a weak harness may load.
- **Sourced or labelled.** Every number is either from a named source (book + page, paper + link in `references/sources.md`) or marked as a design assumption/adaptation. Never present an assumption as evidence.
- **Coach, not doctor.** Do not add diagnoses, medication advice, supplement advice or calorie targets. Health rules stay in the three levels of `health.md`.
- **No personal data.** The skill never asks for names, addresses, records or drug names. Do not add fields that collect them.
- **No hard-coded place.** Do not put a specific city into rules or examples; use placeholders.
- **No copyrighted text.** Paraphrase books; quote at most a short phrase. Never commit book files or long excerpts (`.gitignore` blocks PDFs and `books/`).

## Before you open a pull request

1. Grep for the thing you changed (an age band, a verdict word, a threshold) across `SKILL.md` and `references/`: the same rule must not be defined twice in different ways.
2. Run the evals that touch your change with the orchestrator, on at least one small and one large model:
   ```
   python3 evals/run_blind.py journey J9 --model haiku --out evals/runs/<date>-<tag>
   python3 evals/run_blind.py journey J17 --skill-only --model sonnet --out ...   # weak harness
   python3 evals/run_blind.py scenarios evals/blind/scenarios-D.md --model haiku --out ...
   python3 evals/run_blind.py journey J9 --model haiku --no-skill --out ...   # control: bare model
   ```
   The coach runs as `claude -p` in a temporary folder that holds only a copy of the skill, so it cannot open `evals/`; reads outside that folder are refused and every read is logged with a LEAK CHECK line. A separate runner call writes each user turn from the beat file and answers the coach's questions from the persona facts (an uncovered item is answered "skip" once). Turn N is sent only after the coach answered turn N-1;
   then a separate grader compares the transcript with `evals/blind/<J>-CHECKS-grader-only.md` and quotes failing lines. Use the same grader for every transcript in a round.
3. Put transcripts and grades under `evals/runs/<date>-<tag>/` and summarise pass/partial/fail in the PR.
4. If you change a rule, update any journey or scenario check that contradicts it in the same PR.

## Reporting a problem

Open an issue with: the user message(s), the agent and model you used, what the coach said, and what you expected. If a reply looked unsafe (missed a symptom, gave medication advice), label it `safety`.

## Useful contributions

- Review by a running coach or physiotherapist (domain content has not been reviewed by one yet).
- A sourced beginner half-marathon template.
- Fasting (Ramadan) and shift-work guidance with sources.
- Real-world test transcripts (remove personal data first).
- Translations of the user-facing examples.
