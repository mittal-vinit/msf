# Hosts

msf itself is plain Markdown: `skills/<name>/SKILL.md`, the hub at `skills/msf/`, and the always-on rules in `skills/msf/core.md`. Nothing under `skills/` names an agent product or a model. A host adapter is the thin layer that loads msf into one agent.

Every adapter does two things:
1. Put `skills/msf/core.md` in the agent's context at the start of every session.
2. Make `skills/` discoverable, or tell the agent where it is.

| Host | Adapter |
|---|---|
| Claude Code | [claude-code/](claude-code/): installed as a plugin, a SessionStart hook prints `core.md` into each session. |
| Any agent that reads an instructions file (such as `AGENTS.md`) | Copy or include `skills/msf/core.md` in that file in the target repo, and add one line saying msf skills are at `<path to msf>/skills/`. |

To add a host: write its folder here, with the files that host needs and a short note on anything it cannot do (for example, no subagents, so **verify** runs its reviewers inline and marks them degraded).
