---
id: review
use-when: reviewing a diff or PR, your own or someone else's
not-for: finding bugs by attacking the code; use cross-verify
needs: [run, subagent?]
gates: []
methods: [review]
rules: []
proof: findings with locations, each checked or marked unverified
---
# Review
**You own:** an honest verdict on a diff.

## Steps
1. Fix the comparison point first: the base reference, and the diff from the merge base. State it.
2. Find the intent: the ticket, the spec, or the PR description. If none exists, state your assumption.
3. Run two reviews with a fresh context each, kept separate:
   - **Standards.** The project's written rules (constraints, contributing guide, lint and style config) plus a baseline of common code smells: unclear names, duplication, long functions, one change scattered across many places. Repo rules override the baseline. Smells are judgment calls. Skip what tooling already enforces.
   - **Spec.** Does the diff do what the intent says: nothing missing, nothing extra?
4. Verify what you claim. Run the tests and reproduce suspected bugs. Mark anything you did not check as unverified.
5. Label each finding blocker, should-fix, or nit, with `path:line` and the smallest fix.
6. Give a verdict: approve, or changes needed. If the diff is too large to review well (roughly 300 or more changed lines), say so and suggest a split.

## Done when
Both reviews are complete and every finding has a location and a label.

## Reply
The verdict, then blockers, should-fix items, and nits, each with a location. List what you could not verify.
