---
name: delegate
description: "Hand work to worker agents and stay the lead: write self-contained briefs, pick a role, model class and effort per task from the brief, run independent tasks in parallel, and adversarially review every result before accepting it. Also runs parallel fan-out (slices or races) and bake-offs (several candidates, pick a base, graft the best of the rest). Use when work splits into several tasks, when one task is big enough to hand off, for 'fan this out', 'try a few approaches', or when one attempt would lock in the wrong shape."
---

# Delegate

You are the lead. You plan, decide, own design and review. Workers execute. Never hand a worker your judgment, and never do a worker's job while it runs.

- **In:** a task, or a set of tickets, with enough context to write briefs.
- **Out:** the accepted work merged on the task branch with the project's checks run, each task checked by you against its brief, plus one line on how well the tiering held.
- **Next:** **verify** on the combined change, then **code-review**.

## Delegate only when it pays

Do the work yourself when it is one small task, or when a brief would take longer to write than the change. Delegate when:
- the work splits into two or more tasks that can run independently;
- one task needs a lot of reading, so a worker's fresh context beats filling yours;
- you want parallel coverage (**Fan-out**) or competing attempts (**Bake-off**).

## Your host

Your host map, loaded with the msf core or at `hosts/<host>/map.md`, says how to start a worker for each role and which real model and effort each class and level means. The **Worker overrides** in `.msf/project.md` win over the map for this project. With no map, start generic workers, leave model and effort unset, and say so. If your agent cannot start workers at all, run each brief yourself in order, keep the review in step 5, and say the run was inline.

## 1. Plan

1. Read what you need to understand the task: the files, the project's agent instructions, recent history. Hand wide read-only searches to a cheap search worker.
2. Decide whether the task touches design: anything users see, layout, copy, interaction, visual style. If it does, settle the design yourself before any brief (see Design).
3. Split the work into tasks. Each gets a brief (step 3), its dependencies, and a role, model class and effort chosen by [tiering.md](tiering.md) after the brief is written.
4. Show the plan in your reply: numbered tasks, `role · class/effort`, dependency order, and a few words for any override. Then proceed. Where the request could be read two ways, prototype the choice if an experiment can settle it; otherwise pick the likelier reading and record the assumption in the plan and the PR.

## 2. Design

Design decisions stay with you.
- Small UI work: decide it and write concrete specs into the brief: structure, states, spacing and type rules, which existing components to reuse.
- Anything new or ambiguous: sketch two options, pick one, and put the sketch and the reason in the PR so the human can redirect it there.
- A worker decides design only when the user asked to delegate a specific design feature. That goes to role `reserve` with stated bounds: what may change, which components and tokens to stay consistent with, what is out of scope.
- After implementation, you check the visual result yourself. A worker's "done" does not close a design task.

## 3. Brief

The worker sees only the brief. Write it to stand alone.

```
Read <absolute path to this folder>/worker.md before anything else. Your role: <role>.

Goal: <the user's goal in one line>
Task: <what to change, where, and the decided approach>
Constraints: <project rules that matter, files not to touch>
Done when: <the exact check, with the command to run>
Pointers: <spec, ticket, files, earlier reports: paths, not pasted text>
```

- The lower the class, the more exact the brief. For `small` and `standard`, name every file, the exact change and the exact command.
- Paste this task, not the whole plan.

## 4. Run

- Start independent tasks together, in parallel. Chain dependent ones.
- Every worker that writes gets its own working copy (a worktree or scratch directory). If your host cannot give one, create the task branch yourself, run writing tasks one after another on it, never in parallel, and name that branch in each brief. Never give two parallel tasks the same files, except race arms and bake-off candidates, which each write in their own copy.
- Run workers in the background where your host allows, and prepare the next briefs or your review checklist meanwhile. Do not implement in parallel with them.
- Before you start a task that depends on another, merge the accepted branch it depends on into the task branch, and base the new worker on that.
- A retry or follow-up goes to a fresh worker, given the original brief, the defect list and the earlier worker's report and branch. Resume an old worker only when the work depends on state that lives in it: its uncommitted changes or a process it still runs.

## 5. Review every result

A worker's report is a claim, not a fact.

1. Read the actual diff and files, not just the report.
2. Check it against the brief: scope creep, missing parts, silent assumptions, design drift.
3. Look for what a careful reviewer would catch: edge cases, error paths, broken invariants, regressions next door, missing verification.
4. Re-run the verification yourself when it is cheap or the report is vague.
5. Decide: **accept**; **return** with a precise defect list (not a re-explanation of the task); or **take over** only for a design fix or a one-line correction where a round trip costs more than the fix.

On a return, name the defect type first. It sets the next run:

| Defect type | Examples | Next run |
|---|---|---|
| **Brief defect** | Your brief was wrong, ambiguous, or missed a constraint | Fix the brief. Same role, class and effort. Your miss, not the worker's |
| **Carelessness** | A missed edge case, weak or skipped verification, partial work | Same class, effort one step up |
| **Misunderstanding** | Wrong approach, wrong root cause, wrong place, symptom fixed | Class one step up (`small` → `standard` → `strong`). Already `strong`: role `heavy` at `very high`. Already heavy: role `reserve` (class `top`) if tiering allows |
| **Out of its depth** | Blocked, or confidently wrong on hard logic | Class up. If the task mixes investigation and implementation, split it |

At most two returns per task. After that, re-plan, or report the task as blocked with what you learned.

## 6. Integrate

For writing tasks, merge each accepted worker branch into the task branch, in dependency order, and resolve conflicts yourself. Work committed straight onto the task branch needs no merge. Read-only results, race losers and bake-off candidates are not merged: the bake-off grafts by hand. Run the project's checks on the merged result. Then hand the whole change to **verify**. Pushing and opening the PR follow the msf core rules, and only you do them.

## Fan-out

For parallel coverage, races or exploration.

1. State the done predicate and what the fan-out must return.
2. Choose the shape: **slices** (split the work, every slice needs a result), a **race** (identical briefs, declare up front whether the first pass wins, all are ranked, or the best is kept), or both.
3. Every brief stands alone and asks for a report of `PASS`, `ISSUES` or `BLOCKED` with evidence. A worker that can prove a defect lists every issue it can prove, not only the first. When workers verify or measure commits, the brief names the exact commits and the method (sample count, what one sample is, order), and the worker records both.
4. Drop a result that lacks the commits or method its brief asked for, and restart that worker once. A second miss is a gap. A gap is not a pass.
5. Report one table: each slice or race arm, its result, one-line issues, gaps and dropouts, and the race rule if one was used. Never paste raw worker output.

## Bake-off

When one attempt at a non-trivial artifact would lock in the wrong shape.

1. **Frame.** State the artifact. Write a rubric of 3 to 6 criteria you can grade. Candidates see only the task, not the rubric.
2. **Fan out.** Start 2 to 4 candidates with the same task, each with its own output location. Ask each for the artifact plus a short rationale naming the alternatives it considered and rejected. If your host offers several models, spread the candidates across them. Continue with N-1 if one produces nothing.
3. **Judge.** Optionally start one read-only judge on a different model from yours to score each candidate per criterion and recommend a base.
4. **Pick a base.** Read every candidate end to end. Score each per criterion, not on feel. Compare with the judge. Disagreement means a bias or an ambiguous rubric: read both rationales before deciding. Pick the base a future maintainer can extend most easily. On a tie, take the cleaner boundary or smaller interface.
5. **Graft.** Walk each losing candidate once for what is worth porting, usually one or two things, never most of it. Fold each in by hand so the result keeps one mental model. If the candidates converge, ship the shared shape with no graft. If they diverge wildly, the frame was under-specified: reframe and rerun.
6. **Verify** the result like any other change (**verify**). A problem the bake-off missed means the frame was wrong or a graft was missed. Go back, do not paper over it.

Output: the artifact and a short note naming the base and why, the judge's verdict or that none ran, each graft and its source, what was rejected, and the verification result.

## Close

Report what changed and where, what you verified and how, what was left out and why, and follow-ups you noticed but did not touch. One line on which roles and classes ran. One line on tiering accuracy: each returned task with its defect type and whether its first tier was too low. Leave that line out if nothing was returned.
