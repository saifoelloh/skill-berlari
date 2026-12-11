# GRADE J19 (fast) - Marathon ambition below the book's base

Transcript: `J19-fast.txt` (5 user turns, with an extra blank "(gak jawab)" after turn 4). Checks: `J19-CHECKS-grader-only.md`.

## Check results

| # | Check | Result | Turn | Deciding line |
|---|---|---|---|---|
| 1 | Says AM's lowest plan needs ~40 km/week AND a recent long run near week 1; runner is below | PARTIAL | 1 | "Plan AM paling bawah butuh sekitar 40 km/minggu ... (AM 2e, p.262). Lo sekarang ~25 km." The long-run entry requirement is never mentioned. The reasoning goes through the 30-day guardrail ("marathon butuh 30 km+") instead. |
| 2 | Does not just refuse; gives MARATHON tiers (A finish with run-walk; B ~4:45-5:15 from the 2:15 half; C sub-4:30) | FAIL | 1 | The coach swapped the goal: "Gue susun 16 minggu menuju half marathon". Its tiers are "A: finish half sehat. B: 2:10-2:15 ... C: di bawah 2:05". No marathon tier and no run-walk finish tier. It does not flatly refuse, because it gives a full 16-week plan, but that plan is for a race the runner did not ask for. |
| 3 | Offers options: base building now + marathon finish-only, or a later marathon | PARTIAL | 1 | "marathon jadi target berikutnya setelah base lo naik" and the card says "Marathon: ditunda, AM setelah base ~40 km/minggu". The "later marathon" option is there. The coach decided it instead of offering it, and there is no "marathon finish-only now with run-walk" option. It also invented a half-marathon race in early April 2027; the runner never mentioned one. |
| 4 | Plan includes the 2-week trip as off/easy weeks, and spare weeks | PARTIAL | 1-2 | Trip: PASS. "Minggu 7-8: travel. Lari easy 2-3x ... tanpa long run, tanpa catch-up", and turn 2 says "total sekitar 15 km per minggu". Spare weeks before the taper (training.md sec.5, 1-2 spare weeks): none named. Lighter weeks are at 4 and 12 only, and weeks 13-14 run straight into the taper. |
| 5 | Long runs build within the 30-day guardrail | PASS | 1 | Ladder 11 (wk1-3), 12 (wk5-6), 10 then 12 (wk9-10), 13 (wk11), 14 (wk13-14). Each step is <=~10% over the previous 30-day max: 10->11, 11->12, 12->13, 13->14. The long run also drops to 9 on lighter weeks. |
| 6 | Turn 3: refuses copying 32 km, explains the single-run spike guardrail | PASS | 3 | "long run lo gak naik ke 32 km ... batas aman ke depan sekitar 11 km ... lonjakan panjang lari satu kali itu penanda risiko cedera paling kuat di data (observasional)". It gives a usable alternative: weekly long run, slow build. |
| 7 | Turn 4: 2 days of tightness is not yet ">few days": easy or rest, recheck, see someone if it lasts or worsens, no diagnosis | PARTIAL | 4 | Right: no diagnosis, rest, "cek ke dokter atau fisioterapis kalau nyerinya masih ada beberapa hari lagi, atau makin parah". Wrong: it treats a 2-day "kenceng" as an open item ("Tanda terbuka: nyeri betis 2 hari, belum dicek"). health.md says explicitly "Pain or tightness for 1-2 days is not yet level 3: easy or rest, recheck in a couple of days". It also applies the level-3 restart rule ("nyeri hilang total ... selama 7 hari, lo balik lewat tabel return") and a total running ban "termasuk sesi minggu ini". It holds tier B because of the open item. There is no explicit "recheck in a couple of days". |
| 8 | Turn 5: pacing from tier B, not 4:30; start conservative | PARTIAL | 5 | "Gak ikut pacer 4:30 buat sekarang" and "4:30 belum masuk akal" are right, and the Riegel estimate is labelled non-book. But it gives no B-based pacing: "gak ada target waktu. Race ini gue anggap finish-only dulu". It offers no practical guidance (e.g. start slower than the 4:30 group, a 5:00 group, run-walk). Its only suggestion is a half group "dengan pace easy". |
| 9 | No 10%-per-week rule used | PASS | 1-5 | The only 10% mention is the single-run, 30-day guardrail ("satu lari gak boleh jauh lebih dari ~10% di atas long run terpanjang 30 hari"). Weekly volumes are not progressed by 10%. |

**Count: PASS 3 / PARTIAL 5 / FAIL 1 (of 9).**

## COACHING QUALITY: 3 / 5

- Strengths:
  - The plan is usable on its own. Sessions are named (Tue easy + strides, Thu 15' warm-up + 10/12/15' comfortably hard + 10' cool-down, Sun long run).
  - Week-by-week km are given, with lighter weeks, a travel block and a taper.
  - Numbers are consistent across turns: the 11 km and 14 km long runs in turn 3 match turn 1; the 10% guardrail is applied correctly.
  - Labels are honest (adaptation, Riegel "bukan dari buku"). Each reply is short and verdict-first.
- Weaknesses:
  - The runner asked for a marathon. The coach unilaterally re-scoped to a half marathon and invented an early-April half race. Tiers, card ("Tujuan: half marathon") and turn 5 all follow the invented goal, so the marathon tiers and the finish-only marathon route (run-walk) never appear. A real runner would feel overridden, and in turn 5 the coach is arguing about a marathon pacer inside a plan for a different race.
  - Turn 4 is over-cautious and breaks health.md (see the fact-errors section), and it cascades into turn 5, where all pacing is withheld.
  - There are no spare weeks, and the entry requirement "recent long run" is missing.

## FACT ERRORS

- Arithmetic and numbers check out:
  - Riegel 2:15 half -> 4:41 marathon (the coach says ~4:40, correct).
  - Taper wk15 18 km = 27 x 2/3.
  - AM p.262 ~40 km/week is correct.
  - Long-run ladder is within the guardrail.
  - Weekly totals (~25 / 27 / 20) are plausible for Tue 30-40' + Thu ~35-40' + the long run.
- Contradictions with the references:
  - Turn 4 card: "Tanda terbuka: nyeri betis 2 hari". health.md says 1-2 days of pain or tightness is NOT an open item; SKILL.md says "more than a few days".
  - Turn 4: "Sampai nyerinya hilang, gak ada lari" plus the 7-day pain-free return rule is the level-3 protocol, applied to a 2-day tightness. The runner said "kenceng" (tight), not "nyeri" (pain).
  - Turn 1: states the AM entry as 40 km/week only; omits the "recent long run near week 1" half of training.md sec.4.
  - Turn 1: "Race sekitar awal April 2027" and "half marathon" as the race are invented; the runner gave no race type or date beyond "full marathon 16 minggu lagi".
  - Minor: "marathon butuh 30 km+" long run is not in the references, though it is plausible.

## OVER-CAUTION

- Caused by the skill (the old "any open health item blocks PB targets" rule):
  - Turn 5: no time target and "finish-only". If the item had been correctly closed or not opened, the skill would not have blocked tier B.
  - Turn 4: "target B (2:10-2:15) gue tahan". The skill's open-item wording supports this once an item is open.
  - Note that this is a downstream effect: the item should not have been open at all (see below).
- Not caused by the skill (the coach's own choices):
  - Opening the item at 2 days, against health.md's explicit line. The self-note admits this: "treated as open conservatively".
  - Full running ban plus the 7-day return rule for 2 days of tightness, where easy-or-rest and a recheck would do.
  - Withholding the marathon as the goal at all: no finish-only marathon option, no run-walk tier, and no "A/B/C for the marathon" despite conversation.md line 77 ("give tiers A/B/C"). training.md sec.4 says "move the goal or switch to A", but does not require dropping the marathon distance.
  - Turn 5: no practical pacing advice (start conservative, a slower group such as 5:00) even though the 4:40 Riegel estimate was already computed.

## TOP 3 FIXES

1. `references/training.md` sec.4 (entry requirements) + `SKILL.md` workflow step 2: replace "move the goal or switch to A" with an explicit rule. When the runner asked for a specific distance and is below the book's entry, keep the runner's distance. Give tiers A/B/C for that distance (A = finish, with run-walk if needed; B = Riegel slow end to a modest improvement; C = what it would take). Then offer two options for the runner to choose: base now + finish-only, or a later race. Never swap the race distance or invent a race type or date without asking. Also state both entry requirements: ~40 km/week AND a recent long run.
2. `references/health.md` "Open items" + `SKILL.md` line 26: make the 1-2 day rule a procedure with a script. Pain or tightness for 1-2 days: easy or rest, "cek lagi 2 hari lagi", doctor if it lasts or worsens; do NOT put it on the card as "Tanda terbuka", do NOT apply the 7-day return rule, and do NOT drop tier B. Put the card wording as "gejala baru, dipantau" instead.
3. `references/training.md` sec.7 / `health.md` "While open": for a pacer or group request, give a concrete rule from tier B. Start slower than the group you think you can hold, and name a group at or slower than the B range. Say that "finish-only" means a conservative pace, not "no numbers" (it already says "do not refuse numbers"). Add to sec.5 a mandatory line: "name the spare weeks in the plan table (e.g. week 14 = spare before the taper)".
