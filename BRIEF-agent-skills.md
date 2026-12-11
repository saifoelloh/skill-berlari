# Brief: Agent Skills and their portability

## Bottom line

A skill is a folder format, not a feature of the model. It is now an open standard (Agent Skills), so one skill can be used across agents and models, with some limits at the harness level.

## What it is

- Skill = a folder containing `SKILL.md` (YAML frontmatter + Markdown body), optionally `scripts/`, `references/`, `assets/`.[1]
- Required fields: `name` (max 64 characters, lowercase letters/digits/hyphens) and `description` (max 1024 characters, explains what the skill does + when to use it). Optional: `license`, `compatibility`, `metadata`, `allowed-tools` (experimental).[1]
- Anthropic created the format (October 2025), then released it as an open standard at agentskills.io on 18 December 2025.[2] According to one secondary source, the standard was later handed over to the Agentic AI Foundation (Linux Foundation) and adopted by 70+ platforms.[6] I have not yet verified this claim against a primary source.

## How it works: progressive disclosure

1. At startup, the agent loads only the `name` + `description` of every skill into the system prompt.[2]
2. If a task matches, the agent reads the full `SKILL.md`.[2]
3. Additional files are read only when needed.[2]

The spec recommends keeping `SKILL.md` under 500 lines and about 5,000 tokens.[5] One source estimates ~100 tokens per skill for stage 1.[3]

## Tied to a model or agent?

- Model: no. What makes a skill work is the loader in the harness, not the model. The spec deliberately does not define where skills are stored or how an agent loads them.[7]
- Agent: the file format is uniform, but operational details differ.

Agents that read this format (per vendor documentation, checked against secondary sources Oct–Dec 2026): Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot/VS Code, OpenCode.[4] Chat apps (ChatGPT, Gemini app) also support it via upload, on certain plans.[6]

## Parts that are NOT portable

- Folder location. `.agents/skills/` is read by Codex, Gemini CLI, Copilot, Cursor, OpenCode.[3] Claude Code only documents `.claude/skills/`, and Codex/Gemini CLI do not read `.claude/skills/`.[5] So no single folder is read by every agent; the workaround is to place the skill in two locations or use a symlink.[6]
- Manual invocation syntax: `/`, `@`, `$` differ per product. The spec does not define it.[3]
- Extra frontmatter fields (`paths`, `disable-model-invocation`, `user-invocable`, `context: fork`) are vendor-specific.[4] Support for `allowed-tools` varies.[7]
- Environment limits: Claude API has no network access or package installation; Codex caps the skill list at ~2% of the context window.[5]
- Gemini CLI asks the user for approval before loading a skill.[5]

## Generic skill recipe

1. Frontmatter contains only spec fields: `name` (must match the folder name), `description`.[1][7]
2. The description starts with a "Use when ..." pattern, with trigger words up front. This is the only thing the agent sees before deciding whether to load the skill.[3]
3. Do not hard-code sigils or tool names (write "use the pdf skill", not "run /pdf").[3]
4. Keep the body short; move details to `references/` one level deep, with notes on when to read them.[7]
5. Use portable scripts (bash/python stdlib), and write environment requirements in `compatibility`.[1]
6. Store in `.agents/skills/<name>/`, plus a copy or symlink in `.claude/skills/` if Claude Code is also used.[5][6]
7. Validate with `skills-ref validate` from the agentskills repo, then test on each target agent, because trigger and tool behavior differ.[6]

## Research caveats

- The spec document and Anthropic's docs are primary sources. The per-agent support table comes from third-party blogs citing vendor documentation; this area changes monthly, so check vendor docs before relying on it.
- I read search result snippets, not every full page.

## Sources

[1] https://agentskills.io/specification
[2] https://anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
[3] https://www.legendu.net/articles/2026/12/how-ai-coding-agent-clis-discover-and-invoke-skill/
[4] https://claudeskills.page/guides/agent-skills-in-other-tools
[5] https://9io.ai/blog/agent-skills-guide
[6] https://www.prompthackers.co/blog/agent-skills
[7] https://developers.cloudflare.com/agents/concepts/agent-skills
