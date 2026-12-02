# Using the factory in any project

`skills/factory/` is plain Markdown with no dependency on any agent host, model, forge, or tracker. It is self-contained: the router, playbooks, methods, rules, map, capabilities, and delegation reference are all inside it.

## 1. As a plugin
Install msf and use `factory` (in Claude Code, `/msf:factory <task>`), or describe the task. The direct commands (`/grill`, `/spec`, `/tickets`, `/tdd`, `/diagnose`, `/review`, `/ship`, `/setup`) are optional shims.

## 2. As a skill folder in any agent that supports skills
Copy `skills/factory/` into the agent's skills directory. Only `factory` is registered. Methods are read as files when a step points to them.

## 3. In an agent without skills support
Put the folder anywhere in the repo (for example `.msf/factory/`) and add this to the agent's instruction file:

```
For development tasks, read .msf/factory/SKILL.md and follow it. Pick a playbook from
.msf/factory/playbooks/, or run one method from .msf/factory/methods/ if only one activity
is asked for. Capabilities and fallbacks are in .msf/factory/capabilities.md.
```

## 4. Per project
The `setup` playbook creates `.msf/project.md` (commands, tracker kind, label mapping, glossary layout, how to bring up the stack, risk areas, worker levels) and `.msf/tracker.md` (tracker operations). Run `/setup`, or let the factory run it when a step needs the profile. Commit both files. Add `.msf/runs/` to `.gitignore`.

If a command is unknown, the profile says "unknown", and the playbooks treat anything that depends on it as unverified.

## 5. For one host
Copy the "Worker levels" block from the matching file in `adapters/` into `.msf/project.md`. Without one, `delegate` runs workers on whatever the lead runs on and says so. Tracker operation sheets for common trackers are in `adapters/trackers/`; `setup` copies the right one into `.msf/tracker.md`.

## What the playbooks assume
- The agent can run commands in the project (`run`). Everything else has a fallback; see `skills/factory/capabilities.md`.
- A human is reachable at the three gates: alignment on large features, plan approval, and merge approval.

## Changing it
Edit one method or playbook at a time. Run `python3 scripts/check_skills.py`. It rejects playbooks that name a model, host, forge, or tracker, methods that call other methods, orphaned methods, and any method missing from the map. Then re-run the eval task set before keeping the change.
