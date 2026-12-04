---
name: figure-it-out
description: "Design the order of work when no playbook fits: a large migration, a multi-part change, a long unattended run, or anything a human will review after stepping away. Frames done as a test that can fail, sequences the riskiest unknown first, runs each unit as an experiment and keeps a decision log. Use for 'figure it out', or a large task with no spec or tickets that fits neither the bug-fix nor the feature playbook. Not for work that already has a spec or tickets (that is implement)."
---

# Figure it out

When the task matches neither playbook, design one. The first deliverable is the workflow itself: phases that scale rigor to the task, run each unit as an experiment, and leave a trail a human can audit later.

- **In:** a task too large or too unusual for the bug-fix or feature playbook.
- **Out:** the designed phase list, the work done unit by unit against a falsifiable definition of done, and a decision log ([decision-log.md](decision-log.md)).
- **Next:** **verify** on the whole, then **pr** with the log's path and the phase list.

Copy the phases below into your task list.

## A. Frame

Read the code and history first, then state:

- **Done**, as a predicate that can fail (`prove-it-works`): "every call site of `oldClient` is gone and the suite is green", not "migrated".
- **Scope**, counted: rough units and effort, and the blockers the reading surfaced.
- **Rigor**, biased high. One-way doors and a wide blast radius get more gates and artifacts; reversible, low-stakes steps get fewer. Rigor is gates and artifacts, not effort.

Present the framing before a long run. When attended, this is the one checkpoint; when unattended, go on with it marked "assumed" (the msf core).

## B. Design the workflow

- Split the work into units that land on their own. Riskiest unknown first; scaffolding and checks before features (`foundational-thinking`).
- Build the verification harness before the work, with a baseline taken from the unchanged code, so each check reads "old value against new value".
- A one-way-door design decision goes through **architect**. Skip it for mechanical work whose shape is already clear.
- Fan out only across seams, each worker in its own worktree (`separate-before-serializing-shared-state`), through **delegate**.
- Write the phase list down. It is what the human reviews.
- Do not run a second design round over a settled design.

Then run it: add the designed units to the task list between C and E, run each under C, and log each as it lands (D), not at the end.

## C. Run the loop

Each unit is an experiment: state the hypothesis, make the smallest change, measure against the predicate on the real artifact, keep it if it moved forward and revert it if not. Verify each unit before the next (`sequence-verifiable-units`).

- Inspect the artifact, never a self-report. When something passes too easily, suspect the check before the system.
- Review delegated work before accepting it (delegate's step 5). A worker that games the gate gets a reset and a harder contract; a wrong gate gets fixed in its own change.
- Each verdict is VERIFIED, NOT VERIFIED or INCONCLUSIVE. Inconclusive is not a pass, and a negative result is reported, never hidden.

## D. Keep the decision log

Log as you go, a row as each decision lands, following [decision-log.md](decision-log.md). Work this size usually commits its log so the reviewer can read it in the PR.

## E. Verify and hand back

Check the whole against the predicate from A on the real product, not only the harness. Turn any correction you made twice into a check (`encode-lessons-in-structure`, **correct**).

**Reply:** the phase list, the rigor level and why, the log's path, what is verified against the predicate, and what is still open, ending with the log's Attention section.
