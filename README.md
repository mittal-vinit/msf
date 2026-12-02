# msf

A development factory: one entry point, gated playbooks, and a small set of methods that take a task from discovery to a merged PR with proof at every stage.

It is assembled from MIT-licensed skills (see [SOURCES.md](SOURCES.md) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)) folded into one flow: one vocabulary, one setup, one place for every kind of artifact.

## Use it

Install as a plugin and start with the `factory` skill (in Claude Code, `/msf:factory <task>`), or just describe the task.

- **A whole task:** `factory` classifies it by type and risk, picks a playbook, and runs it with gates and proof.
- **One activity:** say "just grill me" or "only review this". Only that method runs, and then it stops.
- **Direct commands:** `/grill`, `/spec`, `/tickets`, `/tdd`, `/diagnose`, `/review`, `/ship`, `/setup`. Each runs one method or playbook and nothing else.
- **First time in a repo:** the factory runs the `setup` playbook by itself when a step needs commands, the tracker, or the glossary and the profile is missing. A pure interview or explanation never triggers it.

## How it fits together

| Layer | What it is | Where |
|---|---|---|
| Playbooks | Procedures. The only place a sequence lives | `skills/factory/playbooks/` |
| Methods | Single techniques, one owner per job. A method never starts another | `skills/factory/methods/` |
| Rules | Short rules that playbook steps cite by id | `skills/factory/rules.md` |
| Map | Every stage, method, playbook, command, and artifact location | `skills/factory/map.md` |

Stages: Setup, Discover, Align, Spec, Plan, Build, Prove, Verify, Ship, Learn.

Only `factory` and eight tiny shims are registered skills. Everything else is a file the factory reads when a step points to it, so the always-loaded footprint stays small and one folder (`skills/factory/`) is enough to use it in any agent. See [docs/consume.md](docs/consume.md).

## Provider-neutral

Playbooks name capabilities (task list, fresh-context worker, drive the real running thing) and roles, never products. `skills/factory/capabilities.md` says how to map them and what to do when one is missing. Host-specific mappings live in `adapters/`. The validator fails the build if a playbook names a model, host, forge, or tracker.

## Delegation

`delegate` hands tickets to workers. The lead writes a self-contained brief per ticket, scores six signals on the brief to pick a judgment level, a care level, and a kind, retries on a fresh worker by defect type, and caps returns at two rounds. Tickets with a large blast radius also get an independent check. Small changes are made by the lead directly. Details: `skills/factory/delegation.md`.

## Layout

| Path | What it is |
|---|---|
| `skills/factory/` | The factory: router, playbooks, methods, rules, map, capabilities, delegation reference, profile template |
| `skills/<command>/` | Direct-command shims |
| `adapters/` | Host adapters (Claude Code) and tracker operation sheets |
| `skills-staging/` | Parked material, not loaded: `needs-adaptation/`, `alternatives/`, `superseded/` |
| `docs/` | Funnel, porting notes, consuming the factory |
| `evals/` | The loop for improving it: task set, baselines, results, tiering log |
| `scripts/check_skills.py` | Validator, run in CI |

## Status

v0.4. Phase 1 of harmonization: the structure is one flow, and the method text is still mostly upstream text with references rewired. Phase 2 folds overlapping guides inside each method into one house style. Nothing has been evaluated end to end yet; the first job is the eval task set in `evals/`, including which playbook or method each task should route to.

## Changing it

1. Change one method or playbook at a time.
2. Run `python3 scripts/check_skills.py`.
3. Re-run the eval tasks and record the result in `evals/results/`.
4. Update `SOURCES.md` if you copied something new or changed upstream text.
