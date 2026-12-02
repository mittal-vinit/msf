---
id: long-run
use-when: work that runs unattended or repeats until a condition holds
not-for: a single fix or change; use bug-fix or feature
needs: [run, record, schedule?]
gates: [any irreversible action]
methods: []
rules: [sequence-verifiable-units, prove-it-works]
proof: the exit condition's own output
---
# Long run
**You own:** the exit condition and the integrity of the loop.

## Steps
1. State the exit condition as a predicate that can pass or fail: tests green, N changes merged, metric under budget. Not a duration.
2. Set limits: a maximum number of iterations, a time or cost budget, and a no-progress rule. If N iterations do not move the predicate, stop and hand back.
3. Each iteration: choose the smallest change the evidence justifies, make it, check the predicate, keep the change if it advanced it, revert it if not. Commit each kept step.
4. Claim progress only from the predicate's output, never from reading code.
5. Waking up: if the environment can schedule or loop, use it with a watcher on the event you wait for (a CI result, a merge) and a long timer as the fallback. Otherwise run iterations in the current session, and when you must stop, write the exact command that resumes.
6. Log every iteration: id, hypothesis, change, before, after, verdict.
7. Stop when the predicate passes, a limit is hit, or the next step is irreversible. For an irreversible step, ask the human first.

## Done when
The predicate passes, or a limit stopped the run and the log says why.

## Reply
The exit condition, the iterations run, what was kept and reverted, and the final predicate output.
