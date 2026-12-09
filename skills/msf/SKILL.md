---
name: msf
description: "The msf hub: how to run any development task with msf. Restate the goal, pick a playbook (bug fix or feature), apply the right skill at each moment, and cite the principles that shaped each decision. Use at the start of any task that changes code, for 'fix this bug', 'something is broken', 'add a feature', 'build this', or when unsure which msf skill fits."
---

# msf

- **In:** any development task.
- **Out:** the goal restated, a playbook chosen (or the skill for the moment), and the work run through it to a reviewed PR or a direct answer.
- **Next:** the playbook's first step, or the skill the Moments table names.

The rules in [core.md](core.md) always apply. Read it first if it is not already in your context.

msf skills sit next to this folder, so a skill named `debug` is at `../debug/SKILL.md`. Read a skill by that path when a step names it, even if your agent cannot invoke it directly.

## Playbooks

A playbook is the order of work for a whole task. Open it and copy its steps into your task list.

| Task | Playbook |
|---|---|
| A defect, regression, crash, wrong output or failing test | [bug-fix](playbooks/bug-fix.md) |
| New behaviour, or a change to behaviour that is not a defect | [feature](playbooks/feature.md) |
| Neither, with no spec or tickets: a large migration, a multi-part change, a long unattended run | design one with **figure-it-out** |

No playbook fits yet: follow the moments below in order, and say in one line that no playbook covered the task.

## Moments

When the moment comes up, read and follow the skill.

| Moment | Skill |
|---|---|
| A production incident: an alert, a page, an outage, errors spiking in a deployed environment | **incident** |
| First use of msf in a repo, `.msf/project.md` missing, or commands or tracker changed | **setup** |
| A question about how code works or where something belongs | **how** |
| A question about why code is the way it is | **why** |
| Facts about a library, API or tool; using an API you are unsure of at the project's version; adding a dependency or building a utility that may exist; the user asks to reframe or to learn the field's vocabulary | **research** |
| Something is broken or slow and the cause is not obvious | **debug** |
| Writing a test, or fixing a bug test-first | **tdd** |
| The user asks to be grilled on a plan or design, to have their goal restated, or to sharpen a prompt | **grill** |
| Decided feature work to write up as a spec in the tracker | **spec** |
| A spec or plan to split into tickets, or an effort too big for one session with decisions still open | **tickets** |
| Before coding, a change that adds or reshapes a module, interface or data model whose shape is still undecided | **architect** (design a change) |
| The user wants existing code's architecture improved, or one module made testable | **architect** (improve what exists) |
| Decided work ready to code: a ticket, a spec, or a described change | **implement** |
| Work that splits into several tasks, one task big enough to hand off, parallel coverage, or competing attempts at one artifact | **delegate** |
| A number you measured | **benchmark-checklist** |
| Finding vulnerabilities in an existing feature that spans more than one repo or service and their infrastructure | **security-and-hardening** (audit) |
| Before you call a change done, or before a PR | **verify** |
| The user asks to prove a promise for every order of steps or every input (a retry, a race, a workflow), or to bring such a check back in line | **formal-verify** |
| Writing a PR description | **pr** |
| Reviewing a diff or PR | **code-review** |
| Building, changing, polishing or reviewing UI, or a UI that looks generic or feels off | **frontend** |
| Anything that renders in a browser: debugging it, verifying a UI fix, or QA on a deployed build | **browser-testing** |
| Preparing a deploy or release, planning a rollout or rollback, or checking a live URL after one | **shipping-and-launch** |
| Working code is harder to read than it should be, or the user asks to simplify or clean it up | **code-simplification** |
| Prose for people: docs, PR text, commit messages | **technical-writing**, then **unslop** |
| The same correction a second time | **correct** |
| You stop with work unfinished, or the user asks for a handoff | **handoff** |
| Starting or resuming work with no handoff document: "where did I leave off", "recall my work on X" | **recall** |
| The user returns, or asks to be caught up on this session | **ketchup** |
| Deciding whether a skill, instructions or prompt change helps; pruning agent docs | **eval** |
| The user wants to be taught a subsystem or change at their pace (one question about the code is **how**) | **teach** |

## Principles

Read the leaf file in full before you apply a principle, at `../principle-<name>/SKILL.md`. In your reply, name each principle that changed a decision and the choice it changed. Cite only principles you read this session.

**Core**
- `laziness-protocol`. Sizing a diff, or tempted to add a layer or abstraction. Bias to deletion and the smallest change.
- `subtract-before-you-add`. Sequencing an addition or refactor. Remove dead weight first.
- `minimize-reader-load`. Code that is hard to trace. Collapse one-caller wrappers, shrink mutable scope.
- `build-the-lever`. Non-trivial edits, migrations or checks. Build the small tool that does or proves it.
- `guard-the-context-window`. Large outputs, long files, wide searches. Send bulk to workers, keep summaries.

**Architecture**
- `foundational-thinking`. Before writing logic. Get the data shape and the scaffolding for new work right first.
- `model-the-domain`. Stateful logic, or branching that repeats a shape across files. Encode it in a structure.
- `redesign-from-first-principles`. A new requirement in an existing design. Redesign as if it had always been there.
- `migrate-callers-then-delete-legacy-apis`. A new internal API replacing an old one. Move every caller, delete the old one, no shims.
- `boundary-discipline`. Validation, error handling, adapters. Guards at system edges, pure logic inside.
- `type-system-discipline`. Designing types or signatures. Make illegal states unrepresentable.
- `make-operations-idempotent`. Steps that can crash or retry. Converge to the same end state.
- `separate-before-serializing-shared-state`. Concurrent writers to one thing. Remove the sharing first.

**Product**
- `experience-first`. Product, UX or scope tradeoffs. The user's experience over implementation convenience.
- `exhaust-the-design-space`. A novel interaction or structure with no precedent. Compare two or three prototypes first.

**Verification**
- `prove-it-works`. Before declaring done. Check the real artifact, not a proxy.
- `fix-root-causes`. Debugging. Fix where the system first went wrong.
- `attack-the-premise`. Two fixes that share one assumption failed the same check. Test the assumption before a third fix.
- `sequence-verifiable-units`. Multi-step work and commit order. Each unit ends in a check.
- `test-behavior-not-implementation`. Writing or keeping a test. Assert what users observe.
- `explain-the-number`. Before trusting a measured number. Find its limiter.

**Meta**
- `encode-lessons-in-structure`. Writing the same instruction twice. Make it a lint, check or script.

## Handing work between skills

Every reworked msf skill states what it needs (**In**), what it leaves behind (**Out**) and the skill that usually comes next (**Next**). Pass the Out of one skill as the In of the next. Skills not yet reworked have no such lines: take their result as it comes. Do not redo a step whose Out already exists.
