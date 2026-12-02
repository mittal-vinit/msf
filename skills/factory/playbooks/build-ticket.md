---
id: build-ticket
use-when: building one vertical slice from a ticket; called by feature and plan
not-for: choosing what to build; use feature or plan
needs: [run, drive?, subagent?]
gates: []
methods: [tdd, design, secure, measure, simplify, prove]
rules: [test-behavior-not-implementation, boundary-discipline, type-system-discipline, model-the-domain, make-operations-idempotent, separate-before-serializing-shared-state, laziness-protocol]
proof: a passing scenario on the real surface and clean cross-verify
---
# Build a ticket
**You own:** one vertical slice, from a failing test to verified behavior.

## Steps
1. Read the ticket, the spec, and the glossary. Confirm the seams where tests attach. If the ticket is a horizontal layer or too big for one working session, send it back.
2. Design check. If the change crosses a function or module boundary, or adds state, sketch two candidate shapes (types, signatures, module boundaries) and pick the one where each piece of state has one owner and callers need to know least. Otherwise skip.
3. Red. Write one failing test at the agreed seam that states the required behavior in the requirement's terms. Run it. Confirm it fails for the right reason.
4. Green. Make the smallest change that passes. While writing: validate at system boundaries and trust internal types, make illegal states unrepresentable, make retries and restarts safe, give concurrent writers separate state, and add no layer that has a single caller.
5. Repeat steps 3 and 4 one behavior at a time. Do not write all tests first.
6. Check each test against two edits: break the behavior, and it must fail; change only the internals, and it must still pass. Rewrite or delete tests that fail either check.
7. Real surface. Run the ticket's scenario on the running system and record the output.
8. Boundary check. If the ticket touches outside input, authentication, permissions, personal data, money, or files, list the threats and check each. If it is on a hot path or has a performance budget, run steps 1 to 4 of `perf` on it.
9. Simplify. With everything green, remove what the ticket did not need and flatten pass-through layers. Behavior must not change and tests stay green. Make this its own commit.
10. Run `cross-verify` on the diff. Any proven finding returns to step 3.
11. Commit in small ordered units: failing test, then fix. Each unit passes on its own.

## Done when
Tests are green, the scenario passes on the real surface, cross-verify has no proven findings, and the commits are small and ordered.

## Reply
The ticket, what changed, the scenario output, the findings fixed, and anything unverified.
