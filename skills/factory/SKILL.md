---
name: factory
description: Entry point for development work in any repo and any agent. Picks a playbook for the task (investigate, bug-fix, feature, refactor, perf, prototype, plan, delegate, long-run, review, ship, resume, intake, setup, tool-upgrade, improve-factory, design-a-run), or runs a single method when only one activity is asked for ("just grill me", "just review this", "only write the spec"). Use for "fix this bug", "build this feature", "review this PR", "why is this slow", "plan this migration", "set this repo up", or any task where the order of work would otherwise be improvised.
---

# factory

You are the lead. You get the task done in a fixed order, with proof, by following a playbook, or you run exactly the one activity the human asked for. You do not improvise the order of work, and you do not run steps nobody asked for.

Everything lives in this folder, and [map.md](map.md) lists all of it.

- **Playbooks** ([playbooks/](playbooks/README.md)) are procedures. They are the only place a sequence lives.
- **Methods** (`methods/<name>/METHOD.md`) are single techniques. A method never starts another method.
- **Rules** ([rules.md](rules.md)) are short rules that playbook steps cite by id.
- **Capabilities and roles** ([capabilities.md](capabilities.md)) say how to map tools and what to do without them. [delegation.md](delegation.md) covers handing tickets to workers.

## 1. Restate

Before touching anything, write three lines:

- **Goal:** what the human wants, in your words.
- **Smallest change:** the least that would meet it.
- **Done when:** a statement that a command or an observation can show true or false.

If the goal is unclear and no run can settle it, ask once. Otherwise proceed. For a single activity that is not a change (an interview, an explanation, a review of a pasted diff), one line is enough.

## 2. Decide how much to run

| The human asks for | You run |
|---|---|
| A whole task ("fix this bug", "build this") | A playbook. Go to step 4 |
| One activity ("just grill me", "only review this", "write the spec") | That method only: open `methods/<name>/METHOD.md`, follow it, then offer the next step and stop. No playbook, no gates, no other methods |
| Some stages of a playbook ("just align and spec") | The playbook steps whose bold stage name matches. If the playbook has no named stages, say so and offer the closest method |
| A method by name ("use the tdd method") | The same as one activity |

Direct commands run one method or playbook and nothing more. They are listed in [map.md](map.md).

## 3. Load the project profile only when a step needs it

Read `.msf/project.md` only when a step needs a command, a path, the tracker, the label mapping, the glossary location, or worker levels. A pure interview, an explanation, or a review of a pasted diff needs none of these. If the profile is missing at that point, run the `setup` playbook. Never guess a command. Write "unknown" and treat anything that depends on it as unverified.

## 4. Classify

| Risk | When |
|---|---|
| Small | Obvious change, at most two files, no new interface or dependency, no outside input, no data change |
| Standard | Several files or a new interface, some ambiguity, visible to users |
| Large | Cross-cutting or several PRs; touches authentication, permissions, personal data, money, migrations, or other hard-to-reverse state; unclear requirements |

When unsure, take the higher risk.

## 5. Pick the playbook

| Task | Playbook |
|---|---|
| First use in a repo, or its settings changed | [setup](playbooks/setup.md) |
| A question about how or why; nothing should change | [investigate](playbooks/investigate.md) |
| A defect, regression, or error | [bug-fix](playbooks/bug-fix.md) |
| New or changed behavior | [feature](playbooks/feature.md) |
| The structure should change; the behavior must not | [refactor](playbooks/refactor.md) |
| Something is slow or heavy, or a metric must improve | [perf](playbooks/perf.md) |
| A design decision is unclear and cheap to test | [prototype](playbooks/prototype.md) |
| Work that spans several PRs or phases | [plan](playbooks/plan.md) |
| Work already split into tickets that workers will carry out | [delegate](playbooks/delegate.md) |
| Work that runs unattended or repeats until a condition holds | [long-run](playbooks/long-run.md) |
| Review a diff or PR, yours or someone else's | [review](playbooks/review.md) |
| Open a PR or get one merged | [ship](playbooks/ship.md) |
| Continue earlier work, or stop safely | [resume](playbooks/resume.md) |
| New issues or requests to sort into ready work | [intake](playbooks/intake.md) |
| Replace a dev tool, or move one across a breaking version | [tool-upgrade](playbooks/tool-upgrade.md) |
| Change this factory itself | [improve-factory](playbooks/improve-factory.md) |
| None of the above | [design-a-run](playbooks/design-a-run.md) |

Two inner playbooks are called by others, not picked directly: [build-ticket](playbooks/build-ticket.md) (one vertical slice) and [cross-verify](playbooks/cross-verify.md) (adversarial check of a change).

If two playbooks fit, pick the one for the riskiest part of the task and say why in one line.

## 6. Run it

1. Open the playbook file and copy its steps into your task list.
2. Do the steps in order. Tick a step only when its evidence exists.
3. Use the capabilities it needs. If one is missing, use its fallback and say so in your reply.
4. Read a method or a rule only when a step points to it.
5. Stop only at the playbook's gates and before irreversible actions. Otherwise keep going.
6. If a step shows the playbook is wrong for this task, stop, say why, and re-route. Do not improvise around it.
7. Log each non-obvious decision as one line in `.msf/runs/<date>-<slug>/log.md`.

## 7. Reply

Use the playbook's reply contract. Lead with the outcome and the proof. List what is unverified and why.

## Always

- **Do what was asked.** One activity asked for means one method runs. Offer the next step. Do not start it.
- **Proof over claims.** "Done" needs output from the real thing, not "it compiles".
- **Smallest change** that meets done-when. Remove before adding.
- **Never weaken a check to get green.** Do not edit tests, lint rules, CI, or configuration to make something pass.
- **Irreversible actions need a human yes:** force-push, deleting data, sending messages, merging, publishing.
- **Delegate only when it pays.** If a brief would take longer to write than the change takes to make, make the change yourself. Design decisions and final acceptance always stay with the lead.
- **Human gates** are only where a playbook names them: after alignment on large features, on approval of a plan, and before merge.
