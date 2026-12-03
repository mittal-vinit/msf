# Tiering: role, model class and effort per task

Every delegated task gets three separate choices:

- **Role**: which rules the worker follows (what kind of task it is).
- **Model class**: the ceiling of judgment. Can the worker work out the right thing on its own?
- **Effort**: how much the worker checks itself. Will it catch its own mistakes before you do?

Model classes, smallest to largest: `small`, `standard`, `strong`, `top`. Effort levels: `low`, `medium`, `high`, `very high`. Your host map turns these into real model names and effort settings. With no map, leave model and effort unset and say so.

Goal: the cheapest class and effort that gets the task accepted at the first review. A return round costs a second full run plus your review, so a cheap choice that fails is not cheap.

## Tier the brief, not the request

A one-line request can hide a large task, and a long one can describe a small one. Never tier from the size or tone of the request.

1. Write the brief first. Close every gap you can by reading code yourself: exact files, the pattern to copy, the decided approach, the check to run.
2. If you cannot write down the files, the change and the check, the task is not ready. Read more, or split off an investigation task (role `heavy`) whose output is the brief for the implementation task.
3. Score the brief you wrote. The worker sees only the brief, so only the gaps left in it count.

## Score six signals

Score each 0, 1 or 2. The first three set the model class, the last three set the effort.

| Signal | 0 | 1 | 2 |
|---|---|---|---|
| **Open decisions**: what the worker still has to decide | Nothing: exact files and exact change | Local choices: naming, structure inside a function, which helper to reuse | Approach or root cause unknown |
| **Reasoning depth** | Mechanical | Ordinary logic, a few branches | Algorithms, concurrency, ordering, many interacting states, subtle invariants |
| **Code familiarity** | Brief names the file and the pattern to copy | Known area, some reading needed | Unfamiliar, messy or undocumented code; crosses modules; needs much context |
| **Breadth** | One file | 2-5 files in one module | Many files or modules |
| **Blast radius** | Local, trivially reverted | User-visible behaviour, shared code | Data or migrations, auth and permissions, tenant scoping, money, deletion, public API, production concurrency |
| **Feedback loop** | Fast tests or the compiler catch mistakes | Partial tests, or a manual check the worker can run | No tests, hard to reproduce; only review catches mistakes |

**Model class**, from the first three signals:

| Model signals | Class |
|---|---|
| All 0 | `small` |
| Total 1-2, no signal at 2 | `standard` |
| Any signal at 2, or total 3-4 | `strong` |
| Reasoning depth 2 **and** open decisions 2, or a `heavy` attempt already failed on it | `top` (role `reserve` only) |

**Effort**, from the last three signals:

| Effort total | Effort |
|---|---|
| 0-1 | `low` |
| 2-3 | `medium` |
| 4 | `high` |
| 5-6 | `very high` |

Floors: blast radius 2 means at least `high`. Feedback loop 2 means at least `medium`. Go above `very high` only when the user asks.

## Pick the role

Pick the role by the kind of task, not by the scores. Each role carries different rules in [worker.md](worker.md).

| Role | Default | Pick it when | What its rules add |
|---|---|---|---|
| `light` | strong / low | Mechanical edits, renames, config, boilerplate, running builds and tests and reporting | Shortest report |
| `medium` | strong / medium | Standard feature work, a bug with a known cause, tests for understood code | - |
| `careful` | strong / high | The approach is clear but execution is delicate: multi-file refactors, fixes that must keep invariants, many edge cases | Lists invariants and edge cases before editing, checks each after |
| `heavy` | strong / very high | Insight needed: root cause unclear, unfamiliar architecture, an investigation with an unclear outcome | - |
| `reserve` | top / high | Very hard logic, bugs that survived a `heavy` attempt, a design feature the user asked to delegate | Reproduce first, fix the cause; may decide design within stated bounds |

Compare the role's default with the scored class and effort, and pass only what differs.

- `reserve`: never lower its class. Effort may go to `very high`.
- `small`: only on `light`, only when every model signal is 0.
- `standard`: fine on `light` and `medium`; on `careful` only when the brief lists the edge cases.
- `heavy` below `strong` is a contradiction. If the score says `standard`, the task is not heavy.
- If the result differs from the role default by more than one class step **and** more than one effort step, recheck the role first.

## Common shapes

Starting points. Score the task anyway.

| Task shape | Role · class / effort |
|---|---|
| Rename, move, version bump, add a field following a named pattern | light · small |
| Run build, tests or lint and report failures, no fixes | light · small |
| Small isolated fix where the brief names the line and the change | light · standard / low |
| Docs or config written from content you already decided | light · standard / low |
| Feature in a known module, clear spec, tests exist | medium · standard / medium |
| Bug with a known cause, fix in one place | medium · standard / medium |
| Feature touching shared code or user-visible flows, weak tests | medium · strong / medium |
| Multi-file refactor that must preserve behaviour | careful · strong / high |
| Migration, permission or tenant-scoping change, money path | careful · strong / high (very high with no tests) |
| Root cause unknown, or unfamiliar code to understand first | heavy · strong / very high |
| Concurrency or algorithm bug a heavy attempt did not fix | reserve · top / high |

## Tie-breakers

- Unsure between two classes: take the higher. A wrong class produces a wrong approach and a full redo.
- Unsure between two efforts: take the lower, unless blast radius is 2. Missing self-checks usually cost one cheap return, and you review anyway.
- Effort does not buy judgment. A clear but risky task is `standard/high` or `strong/high`, not a class jump.
- A class does not replace verification. For a risky task, raise effort and write the exact check into the brief.
- Large context (many files to read first) means `strong` at least. Smaller models degrade on long context.
- `top` is a reserve. Pick it only when the table says so.
- Heavy or careful depends on the kind of difficulty: insight is heavy, thoroughness is careful. A task that needs both is two tasks: heavy investigates and writes the brief, careful implements it.
- If the brief would be longer than the change, merge it with a neighbouring task on the same files, or do it yourself if nothing else is being delegated.
- Never put two parallel tasks on the same files.
- Read-only wide searches go to a cheap search worker (`light · small`), not a tier worker.

## Show the choice

In the plan, give each task `role · class/effort`, and for an override a few words naming the deciding signals:

```
1. Add retry to webhook sender          medium · standard/medium  (known pattern, tests exist)
2. Backfill tenant_id on old rows       careful · strong/very high (blast 2, no tests)
3. Run full test suite, report          light · small
```
