---
id: investigate
use-when: a question about how something works or why it was built that way, with no change wanted
not-for: fixing or building; use bug-fix or feature
needs: [run]
gates: []
methods: [how, why, research]
rules: []
proof: a citation or a marked inference for every claim
---
# Investigate
**You own:** the answer. This playbook is read-only. No code changes, no PR.

## Steps
1. Restate the question and the decision it feeds.
2. Trace the code the question is about: entry points, data flow, who owns each piece of state. Cite `path:line` for each claim.
3. For a "why" question, read the history instead of guessing: the commits and review discussions that introduced the code and later changed it. Quote what the authors wrote. Mark your own inference as inference.
4. For questions about outside things (libraries, standards, other systems), use primary sources and cite them.
5. Write the answer: overview, how it works, where things live, gotchas. If the question is a choice between options, give a tradeoff table and a recommendation.
6. State what you could not determine and what would settle it.

## Done when
Every claim has a citation or is marked as inference, and the unknowns are listed.

## Reply
The answer, your confidence, and the open unknowns. If the answer implies a change, name the playbook to run next. Do not start it.
