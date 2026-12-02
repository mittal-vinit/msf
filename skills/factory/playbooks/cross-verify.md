---
id: cross-verify
use-when: an adversarial check of a change before it is proposed for merge; called by feature, build-ticket, and refactor
not-for: reviewing against rules; use review
needs: [run, subagent?, isolation?]
gates: []
methods: [attack, prove]
rules: [prove-it-works]
proof: findings backed by commands and output, or a stated absence of any
---
# Cross-verify
**You own:** finding out whether the change survives an attempt to break it.

## Steps
1. State the intent: what the change is supposed to do, in two or three lines, from the ticket or PR. If it is unclear, ask.
2. Scope: the diff against the base, including uncommitted work.
3. Run at least two independent adversaries, each with a fresh context and the same instruction: "Try to break this change. A finding counts only if you prove it with a run against the real code: a failing test, a reproduction script, or command output showing wrong behavior. Report findings. Do not fix them." They must not see each other's work. If your environment cannot start separate workers, run two sequential passes as described in the `subagent` fallback, and note the weaker independence.
4. Re-run each finding's command yourself. Keep a finding only if the output shows the failure and the failure breaks the intent. Drop the rest and note how many.
5. Merge findings that share a root cause.
6. Blast radius: ask what else this change could break outside the diff. Find the one fact the change is safe because of, and prove it by running something. If you cannot prove it, record it as unproven.
7. Decide: no proven findings means pass. Otherwise return the findings to the builder.

## Done when
Every kept finding has a command and its output, or you state that none survived and how many were dropped.

## Reply
The intent, the verified findings (command, output, how it breaks the intent), the dropped count with reasons, and the blast-radius fact with whether it is proven.
