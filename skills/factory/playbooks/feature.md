---
id: feature
use-when: new or changed behavior to build
not-for: behavior-preserving restructuring (use refactor) or defects (use bug-fix)
needs: [run, task-list, ask, drive?, subagent?, isolation?]
gates: [alignment (large), plan approval (large), merge (in ship)]
methods: [align, spec, tickets, secure, contracts, prove]
rules: []
proof: the spec's acceptance scenarios passing on the real running system
---
# Feature
**You own:** the design and the proof that it works.

## Pick a tier
| Tier | When | Steps |
|---|---|---|
| Small | Clear behavior, at most two files, no new interface | 1, 5, 7, 8 |
| Standard | Several files or a new interface, some ambiguity | 1 to 3, 5 to 8 |
| Large | Cross-cutting, new contract, data, authentication, money, unclear requirements, or several PRs | All steps, with gates |

When unsure, take the higher tier.

## Steps
1. **Discover.** Read the code area and its history. Search for existing code, libraries, and conventions that already solve part of it. Do not add a dependency when existing code or the standard library does the job.
2. **Align.** Interview the human until every open decision is settled. In each round, ask every question whose answer does not depend on another unanswered one, numbered, each with your recommended answer. Look facts up yourself instead of asking. Keep a glossary of domain terms. Large: **gate** where the human confirms shared understanding.
3. **Spec.** Write the problem, the solution, user stories, implementation decisions (no file paths or code), testing decisions with the seams where tests attach, and what is out of scope. Large: add the trust boundaries, abuse cases, and the rules for what is always done, asked first, and never done.
4. **Plan.** Run `plan`. Large: **gate** where the human approves the spec and the breakdown.
5. **Build.** Do small tickets yourself with `build-ticket`. Hand independent or larger tickets to workers with `delegate`, which writes a self-contained brief per ticket, chooses the worker level, isolates each worker, and reviews what returns.
6. **Integrate.** Combine on one branch. Run the full build, type, lint, and test commands.
7. **Prove.** Run the spec's acceptance scenarios on the real running system, not only in tests. Record the output.
8. **Verify and ship.** Run `cross-verify` on the integrated change, then `ship`.

## Done when
The acceptance scenarios pass on the real running system, cross-verify has no proven findings, and a PR is open with the evidence.

## Reply
What was built, the decisions made and why, the scenario output, open decisions, and what is unverified.
