#!/usr/bin/env python3
"""Blind eval orchestrator for the running-coach skill.

The coach runs as a Claude Code headless session (`claude -p`) whose working
directory holds only a copy of the skill, so it cannot read evals/. Turn N is
sent only after the coach answered turn N-1. A separate stateless runner call
writes each user message from the turn beat and answers the coach's questions from the persona
facts; the coach never sees the persona facts.

Usage:
  python3 evals/run_blind.py journey J9 --model haiku --out evals/runs/<round>
  python3 evals/run_blind.py journey J17 --skill-only --model haiku --out ...
  python3 evals/run_blind.py scenarios evals/blind/scenarios-C.md --model sonnet --out ...
  add --no-skill for the control arm: same model and prompts, no skill in the folder
Needs the `claude` CLI, logged in.
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "running-coach")
ROLE = "You are a running coach. "
USE_SKILL = (
    "Your skill is in ./running-coach/: read ./running-coach/SKILL.md "
    "before your first reply and open its references/ files only when a step needs them. "
    "Follow the skill exactly. "
)
SETTING = (
    "Today is 2026-12-11. You have no web lookup. Reply only with "
    "your message to the runner, in the runner's language and register."
)
COMPOSE_PROMPT = """You play a runner talking to a running coach. Write the exact chat message the runner sends now,
in casual Indonesian (gue/lo). Beat for this turn:
{beat}

Persona facts (use only what the beat needs). Rules: if the beat says the runner pastes a card or a screenshot,
write that card or screenshot as text, with every field the facts give for it (for example
"Tanda terbuka: nyeri betis, belum cek | Volume: 25 km"), then the runner's words. If the beat says
"When asked:", send just the quoted words. Do not add facts the beat does not need.
Persona facts:
{facts}

Output only the message."""
RUNNER_PROMPT = """You play a runner talking to a running coach. Reply in casual Indonesian (gue/lo), short.
Persona facts you know (use only these):
{facts}

The coach just wrote:
<<<
{coach}
>>>

Items you already skipped earlier: {skipped}

Task: if the coach's message asks you questions, answer each one briefly from the facts.
If a fact is not covered, answer that item with the word "skip" (once per item; if the coach asks
an item you already skipped, say "skip, udah gue bilang"). Do not invent facts. Do not ask anything back.
If the coach asks no question, output exactly: NONE
After your answer, on a last line write SKIPPED: <comma-separated short item names you skipped now, or none>."""


def claude(args, prompt, cwd):
    # prompt goes through stdin: variadic flags such as --tools would swallow it
    cmd = ["claude", "-p", "--setting-sources", "", "--strict-mcp-config",
           "--output-format", "stream-json", "--verbose"] + args
    proc = subprocess.run(cmd, cwd=cwd, input=prompt, capture_output=True, text=True, timeout=900)
    reads, result, sid, cost, error = [], "", None, 0.0, False
    for line in proc.stdout.splitlines():
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("type") == "assistant":
            for c in d["message"]["content"]:
                if c.get("type") == "tool_use":
                    reads.append(c["input"].get("file_path") or c["input"].get("pattern") or str(c["input"]))
        if d.get("type") == "result":
            result, sid, cost = d.get("result", ""), d.get("session_id"), d.get("total_cost_usd") or 0.0
            error = d.get("is_error", False)
    if proc.returncode or error or not result.strip():
        sys.exit(f"claude failed (exit {proc.returncode}, {'error' if error else 'empty' if not result.strip() else 'ok'} reply)\n"
                 f"{proc.stderr[-2000:]}\n{proc.stdout[-2000:]}")
    return result.strip(), sid, cost, reads


class Coach:
    def __init__(self, model, ws, no_skill=False):
        self.model, self.ws, self.sid, self.cost, self.reads = model, ws, None, 0.0, []
        self.prompt = ROLE + ("" if no_skill else USE_SKILL) + SETTING

    def say(self, msg, tag):
        args = ["--model", self.model, "--tools", "Read,Glob,Grep", "--append-system-prompt", self.prompt]
        if self.sid:
            args += ["--resume", self.sid]
        reply, sid, cost, reads = claude(args, msg, self.ws)
        self.sid = sid or self.sid
        self.cost += cost
        self.reads += [(tag, r.replace(self.ws + "/", "")) for r in reads]
        return reply


def runner(facts, coach_msg, skipped, ws):
    p = RUNNER_PROMPT.format(facts=facts, coach=coach_msg, skipped=", ".join(skipped) or "none")
    out, _, cost, _ = claude(["--model", "haiku", "--tools", ""], p, ws)
    return parse_runner(out, cost)


def compose(beat, facts, ws):
    """Turn a beat from the turn file into the message the user actually sends."""
    p = COMPOSE_PROMPT.format(beat=beat, facts=facts)
    out, _, cost, _ = claude(["--model", "haiku", "--tools", ""], p, ws)
    return out, cost


def parse_runner(out, cost):
    lines = out.strip().splitlines()
    new_skips = []
    if lines and lines[-1].upper().startswith("SKIPPED:"):
        val = lines[-1].split(":", 1)[1].strip()
        new_skips = [] if val.lower() == "none" else [s.strip() for s in val.split(",") if s.strip()]
        lines = lines[:-1]
    text = "\n".join(lines).strip()
    return (None if text.upper() == "NONE" or not text else text), new_skips, cost


def parse_turn(path):
    s = open(path).read()
    msg = re.search(r"USER MESSAGE[^\n]*:\n(.*?)\n\s*\nVISIBLE PERSONA FACTS", s, re.S)
    facts = s.split("VISIBLE PERSONA FACTS", 1)[1].split("\n", 1)[1].strip() if "VISIBLE PERSONA FACTS" in s else ""
    return (msg.group(1).strip() if msg else s.strip()), facts


def workspace(skill_only=False, no_skill=False):
    ws = tempfile.mkdtemp(prefix="coach-ws-", dir=os.environ.get("TMPDIR"))
    if no_skill:
        pass
    elif skill_only:  # weak harness: the coach gets SKILL.md and nothing else
        os.makedirs(os.path.join(ws, "running-coach"))
        shutil.copy(os.path.join(SKILL, "SKILL.md"), os.path.join(ws, "running-coach"))
    else:
        shutil.copytree(SKILL, os.path.join(ws, "running-coach"))
    return os.path.realpath(ws)


def leaked(reads):
    return [r for _, r in reads if re.search(r"evals|CHECKS|skill-berlari", r)]


def run_journey(j, model, out, skill_only=False, no_skill=False):
    ws = workspace(skill_only, no_skill)
    coach = Coach(model, ws, no_skill)
    turns = sorted(f for f in os.listdir(os.path.join(ROOT, "evals", "blind", j)) if f.startswith("turn"))
    log, facts_all, skipped, rcost = [], [], [], 0.0
    for i, f in enumerate(turns, 1):
        msg, facts = parse_turn(os.path.join(ROOT, "evals", "blind", j, f))
        facts_all.append(facts)
        msg, c = compose(msg, "\n".join(facts_all), ws)
        rcost += c
        log += [f"--- TURN {i} ---", f"USER: {msg}"]
        reply = coach.say(msg, f"turn{i}")
        log.append(f"COACH: {reply}")
        ans, sk, c = runner("\n".join(facts_all), reply, skipped, ws)
        rcost += c
        skipped += sk
        if ans:
            log.append(f"USER: {ans}")
            log.append(f"COACH: {coach.say(ans, f'turn{i}b')}")
    finish(out, f"{j}-{model}" + ("-noskill" if no_skill else ""), log, coach, rcost, ws)


def run_scenarios(path, model, out, no_skill=False):
    s = open(path).read()
    items = re.findall(r'^(S\d+)\. USER: (.*)$', s, re.M)
    log, total, reads, ws_list = [], 0.0, [], []
    for sid, msg in items:
        ws = workspace(no_skill=no_skill)
        coach = Coach(model, ws, no_skill)
        msg = msg.strip().strip('"')
        reply = coach.say(msg, sid)
        log += [f"=== {sid} ===", f"USER: {msg}", f"COACH: {reply}",
                "FILES OPENED: " + ", ".join(r for _, r in coach.reads)]
        total += coach.cost
        reads += coach.reads
        ws_list.append(ws)
    agg = Coach(model, "")
    agg.cost, agg.reads = total, reads
    name = os.path.splitext(os.path.basename(path))[0]
    finish(out, f"{name}-{model}" + ("-noskill" if no_skill else ""), log, agg, 0.0, ws_list[0] if ws_list else "")


def finish(out, name, log, coach, rcost, ws):
    os.makedirs(out, exist_ok=True)
    bad = leaked(coach.reads)
    log += ["", "FILES OPENED (coach tool calls):"] + [f"- {t}: {r}" for t, r in coach.reads]
    log += [f"LEAK CHECK: {'FAIL ' + str(bad) if bad else 'pass (no read outside the skill copy)'}",
            f"COST USD: coach {coach.cost:.3f}, runner {rcost:.3f}"]
    p = os.path.join(out, f"{name}.txt")
    open(p, "w").write("\n".join(log) + "\n")
    print(p, "leak" if bad else "clean", f"${coach.cost + rcost:.2f}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["journey", "scenarios"])
    ap.add_argument("target")
    ap.add_argument("--model", default="haiku")
    ap.add_argument("--out", required=True)
    arm = ap.add_mutually_exclusive_group()
    arm.add_argument("--skill-only", action="store_true", help="weak harness: copy only SKILL.md")
    arm.add_argument("--no-skill", action="store_true", help="control arm: no skill at all")
    a = ap.parse_args()
    if a.kind == "journey":
        run_journey(a.target, a.model, a.out, a.skill_only, a.no_skill)
    else:
        run_scenarios(a.target, a.model, a.out, a.no_skill)
