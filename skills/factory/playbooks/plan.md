---
id: plan
use-when: work that spans several PRs or phases, or too big to hold in one session
not-for: one or two files with an obvious approach; use feature small
needs: [ask, tracker?, record]
gates: [plan approval]
methods: [spec, tickets]
rules: []
proof: an approved plan where every ticket has its proof boxes
---
# Plan
**You own:** the plan, not the code. The plan is a checklist an owner runs box by box and a human can audit from the evidence. Do not implement.

## Steps
1. If the change is one or two files with an obvious approach, say so and stop.
2. Settle open questions by prototype (see `prototype`) before you write. Ask the human only about product or preference calls that no run can settle.
3. Write the plan in the tracker, or in `.msf/plans/<slug>.md`: the goal, the tickets in landing order, the dependency graph (which are independent, which wait for which, and which files each may touch), and what is out of scope.
4. Cut tickets as vertical slices: each delivers behavior a user or a test can see end to end, and fits one worker session (a handful of files at most). Split anything that touches many files or modules. A horizontal layer is acceptable only for a scaffold or a mechanical change that must be wide.
5. For each ticket record what blocks it and what it blocks, and the files it may touch. Two tickets that can run in parallel must not share files. A ticket is ready only if you can name the files, the change, and the check. If not, add an investigation ticket first whose output is the brief.
6. Give each ticket three proof boxes: behavior tests; a live scenario on the real surface with a concrete scenario and a pass condition; and a performance check when it matters, with metric, baseline, and budget.
7. Put the riskiest and least known tickets first. Put scaffolding and the verification harness before features. Give hard-to-reverse tickets their own gate.
8. **Gate:** ask the human to approve the plan. Briefs are written later, at delegation (`delegate`), because a worker's level is chosen from its brief.

## Done when
The human has approved a plan in which every ticket has its proof boxes and a position in the order.

## Reply
The plan summary, the order and why, the risks, and the gates.
