# msf operating contract

## Entry point
For any development task, use the `factory` skill (`skills/factory/SKILL.md`). It picks a playbook from `skills/factory/playbooks/`, or runs one method when only one activity is asked for, and you follow it in order. If your environment has no skills support, read that file directly. [skills/factory/map.md](skills/factory/map.md) lists every stage, method, playbook, and direct command. Capabilities and their fallbacks are in `skills/factory/capabilities.md`.

## Setup
One profile per repo: `.msf/project.md`, plus `.msf/tracker.md` for tracker operations. The `setup` playbook writes both, and `factory` runs it by itself when a step needs the profile and it is missing.

## Where things live
See "Where things live" in the map. In short: specs and tickets in the tracker (or `.msf/issues/`), vocabulary in `GLOSSARY.md`, decisions in `docs/adr/`, plans in `.msf/plans/`, run logs in `.msf/runs/`. Before exploring an area, read the glossary and the decision records that touch it. If they are absent, proceed silently.

## Human gates (and only these)
1. After alignment: the human confirms shared understanding (large features).
2. After spec and tickets: the human approves the breakdown.
3. Before merge: the human reviews the PR.
Irreversible actions (force-push, deleting data, sending external messages) always need confirmation. Between the gates, work runs unattended.

## Rules
- Do what was asked. One activity asked for means one method runs, then stop and offer the next step.
- One owner per job. A job has exactly one method. Alternatives that overlap one are parked in `skills-staging/alternatives/` and are not loaded.
- Never weaken a check to make it pass: do not edit linter, test, or CI configuration to get green. Fix the code or raise it.
- Smallest diff that fully solves the ticket. Simplification is a separate, behavior-preserving commit.
- "Done" needs evidence from the real thing. A performance claim must pass the measure method's number check before it appears in a PR.
- Fix root causes, not symptoms. Use `diagnose` for anything that is not an obvious one-line fix.
- Security: threat-model at spec time; treat always, ask-first, and never as binding.
- Cross-verify before opening a PR. Use `attack` for anything with a large blast radius.
- Repeated mistakes get encoded as lint, a check, or a script, not another sentence in a prompt.
