# Delegation reference

Used by the `delegate` playbook. The lead scores each ticket, picks a worker level, writes a brief, and judges what comes back. `SOURCES.md` says where the scoring and escalation ideas come from.

## Two dials and a kind

- **Judgment level:** can the worker work out the right thing on its own? J1 basic, J2 standard, J3 strong, J4 reserve.
- **Care level:** how much does the worker check itself before reporting? C1 low, C2 medium, C3 high, C4 maximum.
- **Kind:** which rules the worker follows (below).

The project profile maps levels and kinds to real workers (`.msf/project.md`, "Worker levels"). Playbooks never name a model. When the profile has no mapping, workers run on whatever the lead runs on, and the lead says so.

Goal: the cheapest worker that gets the ticket accepted on first review. A return round costs a second full run plus a review, so a cheap choice that fails is not cheap.

## Score the brief, not the request

A one-line request can hide a large task, and a long one can describe a small task. Never tier from the size or tone of the request.

1. Write the brief first. Close every gap you can by reading code yourself: exact files, the pattern to copy, the decided approach, the check to run.
2. If you cannot name the files, the change, and the check, the ticket is not ready. Read more, or make an investigation ticket whose output is the brief.
3. Then score the brief you wrote. The worker sees only the brief, so only the gaps left in it count.

Score each signal 0, 1, or 2.

| Signal | 0 | 1 | 2 |
|---|---|---|---|
| Open decisions: what the worker still has to decide | Nothing: exact files and exact change | Local choices: names, structure inside a function, which helper to reuse | Approach or root cause unknown |
| Reasoning depth | Mechanical | Ordinary logic, a few branches | Algorithms, concurrency, ordering, many interacting states, subtle invariants |
| Code familiarity | Brief names the file and the pattern to copy | Known area, some reading needed | Unfamiliar, messy, or undocumented code; crosses modules; needs much context |
| Breadth | One file | A few files in one module | Many files or modules |
| Blast radius | Local, trivially reverted | User-visible behavior, shared code | Data or migrations, authentication, permissions, tenant scoping, money, deletion, public interfaces, production concurrency |
| Feedback loop | Fast tests or the compiler catch mistakes | Partial tests, or a manual check the worker can run | No tests, hard to reproduce; only review catches mistakes |

**Judgment** comes from the first three signals:

| First three signals | Judgment |
|---|---|
| All 0 | J1 |
| Total 1 or 2, no signal at 2 | J2 |
| Any signal at 2, or total 3 or 4 | J3 |
| Reasoning depth 2 and open decisions 2, or a J3 attempt already failed | J4 (reserve kind only) |

**Care** comes from the last three signals:

| Last three, total | Care |
|---|---|
| 0 or 1 | C1 |
| 2 or 3 | C2 |
| 4 | C3 |
| 5 or 6 | C4 |

Floors: blast radius 2 means at least C3. Feedback loop 2 means at least C2. Never use an unbounded setting unless the human asks for it.

## Kinds

| Kind | Use when | Rules it adds |
|---|---|---|
| mechanical | Renames, moves, config, boilerplate, running builds or tests and reporting | Shortest report. Allowed at J1 |
| standard | Standard feature work, a bug with a known cause, tests for understood code | Follows `build-ticket` |
| careful | The approach is clear but execution is delicate: multi-file refactors, fixes that must preserve invariants, many edge cases | Lists invariants and edge cases before editing and checks each afterward |
| investigator | Root cause unclear, unfamiliar architecture, an outcome that is itself unknown | Output is a finding or the brief for an implementation ticket. No product edits unless the brief says so |
| reserve | The hardest logic, or a bug that survived an investigator | Reproduces first and fixes the cause. Only kind allowed at J4. Never run it below J4 |

Pairing rules: J1 only on mechanical. An investigator below J3 is a contradiction: if judgment scores J2, it is not an investigator ticket. If the chosen level differs from the kind's default by more than one judgment step and more than one care step, recheck the kind first.

## Tie-breakers

- Unsure between two judgment levels: take the higher. A wrong approach costs a full redo.
- Unsure between two care levels: take the lower, unless blast radius is 2.
- Care does not buy judgment. A clear but risky ticket needs more care, not a stronger worker.
- A stronger worker does not replace verification. For a risky ticket, raise care and write the exact check into the brief.
- Many files to read before editing: at least J3.
- A ticket that needs both insight and thoroughness is two tickets: an investigator writes the brief, a careful worker implements it.
- If the brief would be longer than the change, make the change yourself, or merge it with a neighboring ticket on the same files.
- Never run two parallel workers on the same files.
- Wide read-only searches go to a cheap read-only helper, not to a tier worker.
- Design decisions and final acceptance stay with the lead.

## Brief template

The worker has no access to the conversation. The lower the judgment level, the more exact the brief: name every file, the exact change, and the exact command to verify.

```markdown
Goal: <what and why, one or two lines>
Scope: <files to change; files not to touch>
Method: <standard and above: follow playbooks/build-ticket.md. Mechanical: make the exact edit>
Decided design: <the choices already made>
Constraints: <project rules that matter here>
Done when: <a statement a command or observation can show true or false>
Verify: <exact commands and the expected output>
Pointers: <paths to the spec section, glossary, and related files. Paths, not pasted content>
Report: <use the report contract below>
```

Do not paste the whole plan. Paste this ticket.

## Report contract

Workers report in under about 300 words:

1. Result: done, partially done, or blocked.
2. Files changed, one line each.
3. Verification performed: the command and a summary of its output.
4. Open questions or risks ("none" if none).
5. The commit or branch.

Verification workers report `PASS`, `ISSUES`, or `BLOCKED` with evidence. A worker that can prove a defect reports every issue it can prove, not only the first.

## When a result comes back

Treat every report as a claim, not a fact. Name the defect type first; it decides the next run.

| Defect type | Examples | Next run |
|---|---|---|
| Brief defect | The brief was wrong, ambiguous, or missed a constraint | Fix the brief. Same level. This was the lead's miss |
| Carelessness | A missed edge case, weak or skipped verification, partial work, small slips | Same judgment, care up one step |
| Misunderstanding | Wrong approach, wrong root cause, wrong place in the code, fixed the symptom | Judgment up one step. After J3, use an investigator at C4, then reserve if scoring allows |
| Out of its depth | Blocked, or confident but wrong on hard logic | Judgment up. If the ticket mixes investigation and implementation, split it |

Give each fix round to a fresh worker with the original brief, every later directive, and the prior report and branch. Resume an existing worker only when the work needs state that lives in it and is costly to move (its checkout, uncommitted changes, or a running process). Cap at two return rounds per ticket, then re-plan or ask the human.

## Calibration record

At the end of a delegated run, save one row per ticket to `.msf/runs/<id>/tiering.tsv`. The columns are the same as `evals/tiering-log-template.tsv`: `run`, `ticket`, `kind`, `judgment`, `care`, six signal scores, `first_pass_accepted`, `defect_type`, `final_level`, `note`. Review it with `improve-factory` to tune the thresholds above.
