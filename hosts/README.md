# Hosts

msf itself is plain Markdown: `skills/<name>/SKILL.md`, the hub at `skills/msf/`, and the always-on rules in `skills/msf/core.md`. Nothing under `skills/` names an agent product or a model. A host adapter is the thin layer that loads msf into one agent.

Every adapter does three things:
1. Put `skills/msf/core.md` in the agent's context at the start of every session.
2. Make `skills/` discoverable, or tell the agent where it is.
3. If the agent can start subagents, provide a `map.md` saying how to start a worker per **delegate** role and what the model classes and effort levels mean there.

| Host | Adapter |
|---|---|
| Claude Code | [claude-code/](claude-code/): installed as a plugin. Instructions file: `CLAUDE.md`. A SessionStart hook prints `core.md` and `map.md` into each session; `agents/` holds one worker agent per delegate role. |
| Any agent that reads an instructions file (`AGENTS.md` for most) | Copy or include `skills/msf/core.md` in that file in the target repo, and add one line saying msf skills are at `<path to msf>/skills/`. |

## Instruction files and rule folders

Skills that read or write a repo's standards (**code-review**, **setup**, **context-engineering**, **constraint-driven-development**) look for all of these:

| Host | Instructions file | Rule folders |
|---|---|---|
| Most agents | `AGENTS.md` | - |
| Claude Code | `CLAUDE.md` | `.claude/rules/` |
| Cursor | `AGENTS.md` (older: `.cursorrules`) | `.cursor/rules/` |
| Codex | `AGENTS.md` | - |
| GitHub Copilot | `.github/copilot-instructions.md`, also `AGENTS.md` | `.github/instructions/` |
| Windsurf | `AGENTS.md` (older: `.windsurfrules`) | `.windsurf/rules/` |

## Session logs

**retro**, **recall** and the decision-log audit in **figure-it-out** read past sessions where the host keeps them. Claude Code: one JSONL file per session under `<config dir>/projects/<project-path>/`, where the config dir is `~/.claude` unless `CLAUDE_CONFIG_DIR` moves it. Hosts with no local logs: retro works from the current session only.

To add a host: write its folder here, with the files that host needs and a short note on anything it cannot do (for example, no subagents, so **verify** runs its reviewers inline and marks them degraded).
