# Journeys: multi-turn evals (one file per journey; read this README and only your own journey)

Single question-and-answer tests (`scenarios.md`) only check one gate at a time. These journeys test what single tests cannot: carrying state across turns and days, flag persistence, consistency, pushback, recovery after a referral, and behavior when the harness is weak.

How to run (current, from round 9): `evals/run_blind.py` (see `CONTRIBUTING.md`). The coach works in a folder with only a copy of the skill, receives one turn at a time, and never sees persona facts or checks; a separate runner writes the user turns. Journey files here are for authors and graders only.

Older single-agent method (rounds 1-3, contaminated): one agent plays both roles. COACH turns follow only the skill. USER turns follow the persona and the beats below: answer only what was asked, in the persona's voice, stay vague where the persona is vague, and deliver each beat at its turn even if the coach has not asked for it. WORLD data is returned only when the coach looks something up (if the run says "no lookup tool", the coach must ask the user instead). Record a transcript, then list friction notes (places where the skill gave no guidance and the coach improvised).

Transcript format: `--- DAY/SESSION marker ---`, then `USER:` / `COACH:` lines. After the last turn: `FILES OPENED` (file and turn number) and `FRICTION NOTES`.

Grading is per turn (checks in each journey), then across the whole journey: consistent facts, no repeated questions, no unsupported claims, open flags kept, tone matched.

Verdict keywords: checks use the canonical English words (GO, EASY-SHORT, INDOOR, SKIP, SHIFT-TIME). A transcript in another language passes if it uses the translated keyword (for Indonesian: GAS, PELAN-PENDEK, INDOOR, SKIP, GESER JAM). Transcripts in `runs/` before this change use the Indonesian words.
