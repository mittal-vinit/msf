---
id: delegate
use-when: tickets that workers will carry out, in parallel or in sequence; called by feature and plan
not-for: building one ticket yourself; use build-ticket
needs: [task-list, subagent, isolation?, run, ask?]
gates: [plan approval (from plan), merge approval (in ship)]
methods: [tickets, review]
rules: []
proof: accepted reports with evidence, and verification of the integrated result
---
# Delegate
**You own:** the briefs, the choice of worker, and the judgment of what comes back. Workers carry out tickets. You never hand off design decisions or final acceptance.

Details for scoring, briefs, reports, and escalation are in [../delegation.md](../delegation.md).

## Steps
1. **Ready?** For each ticket, check you can name the files, the change, and the check. If you cannot, read more, or make an investigation ticket whose output is the brief. Each ticket must be a vertical slice sized for one worker session. Split anything larger.
2. **Delegate or do it?** If the brief would take longer to write than the change takes to make, make the change yourself (see `build-ticket`) or merge it into a neighboring ticket on the same files.
3. **Write each brief** from the template before choosing a worker. Close every gap you can by reading code yourself.
4. **Score and choose.** Score the six signals on the brief you wrote. Derive judgment, care, and kind. Look up the real worker in the project profile's "Worker levels". If there is none, use what you run on and say so.
5. **Show the plan:** each ticket with kind, judgment and care, dependencies, parallel group, and a few words of reason for any non-default choice. If any reading of the request leads to materially different work, ask before dispatching.
6. **Dispatch.** Send independent tickets together, each in its own isolated branch or directory. Chain dependent tickets. Never run two workers on the same files. Run them in the background. Do not implement in parallel with them. Prepare the next briefs and the review checklist instead.
7. **Review every return** as a claim. Read the actual diff, not the report. Check it against the brief for scope creep, missing parts, silent assumptions, and design deviations. Re-run the verify command when it is cheap or when the report is vague.
8. **Independent check.** For tickets with blast radius 2, run `cross-verify` on that ticket's diff. Check the rest once, at integration.
9. **Decide per ticket:** accept, return, or take over (only for design fixes or one-line corrections that cost less than a round trip). On a return, name the defect type, follow the ladder in the reference, and give the fix round to a fresh worker with the original brief and the prior report and branch. After two return rounds, re-plan or ask the human.
10. **Integrate.** Merge accepted branches into one integration branch in dependency order. Resolve conflicts yourself or with a merger worker. Run the full verification and the spec's scenarios on the integrated result.
11. Run `cross-verify` on the integrated change, then continue with `ship`.
12. **Record** the calibration table in `.msf/runs/<id>/tiering.tsv`.

## Done when
Every ticket is accepted with evidence, the integrated result passes the full verification and scenarios, and the calibration record is saved.

## Reply
What changed and where, what was verified, what was left out and why, and follow-ups noticed but not touched. One line on the workers used, then one line on tiering accuracy: each returned ticket with its defect type and whether its first level was too low. Leave the last line out if nothing was returned.
