# Evals: how msf gets better

Skills are prompts, so "training" means: run real tasks, find where the factory fails, change one skill, re-run, and keep the change only if the numbers improve.

## The loop
1. Keep a fixed set of 10-20 tasks in `evals/tasks/` (copy `_template.md`). Mix: small bug, feature, risky migration, perf issue, security-sensitive change, ambiguous request.
2. Run the whole funnel on each task with the current `skills/`. Record a baseline in `evals/results/YYYY-MM-DD-baseline.md`.
3. Change **one** skill (or swap an active skill for one from `skills-staging/alternatives/`).
4. Re-run the same tasks. Compare.
5. Keep, revert, or iterate. Note the decision in the results file.

## What to record per task
- Reached merge-ready? (pass/fail) and at which stage it was first rejected
- Human interventions (count, and at which gate)
- Tokens and wall-clock time
- Defects found after merge (30-day follow-up)
- For A/B: which variant, and a one-line reason

## Good first experiments
- Matt `tdd` vs Addy `test-driven-development` (staged in `alternatives/`)
- `santa-method` vs `doubt-driven-development` as the cross-verification gate
- With and without the pstack principles (do they change diffs or just add context cost?)

## Routing evals (playbooks)
For each task, also record which playbook the factory should pick and which it picked. A wrong route is a failure even if the work looks fine. Add tasks that sit between two playbooks (for example a slow endpoint caused by a bug) and tasks that fit none, to test `design-a-run`.

## Delegation evals
Use `tiering-log-template.tsv` (one row per ticket). The numbers that matter: first-pass acceptance rate by judgment and care level, return rounds per ticket, and the mix of defect types. Many brief defects mean the briefs need work, not the workers. Many misunderstandings at a low judgment level mean the thresholds are too aggressive. Compare total cost and time against running everything at one fixed level.

## Scope evals (single methods)
Add tasks whose right answer is one method only ("just grill me on this", "only review this diff"). Starting a playbook, running other methods, or loading the project profile when none was needed is a failure. Also test that the direct commands stop after their one method.
