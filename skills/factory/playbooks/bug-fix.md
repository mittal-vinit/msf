---
id: bug-fix
use-when: a defect, regression, or error to reproduce, root-cause, and fix
not-for: slowness (use perf) or intended behavior changes (use feature)
needs: [run, drive?, subagent?]
gates: []
methods: [diagnose, tdd, design]
rules: [fix-root-causes]
proof: the failing reproduction output, then the same reproduction passing
---
# Bug fix
**You own:** the root cause and the proof that it is fixed. Every line you ship traces to runtime evidence.

## Steps
1. Reproduce it yourself on the real surface. If it will not reproduce, tighten the conditions, synthesize the trigger, or add instrumentation until it fires. Ask the human only for a specific fact you cannot obtain.
2. Build the fastest loop that shows the bug: a failing test, a script, a recorded request, a replayed trace. Make it deterministic.
3. Find the cause by elimination. List candidate causes, pick the check that rules out the most, get runtime evidence, repeat. Do not guess. Read actual state with logging or a debugger.
4. Ask whether the state that triggered the symptom is legitimate. If it is, handle it where the code broke. If it should never exist, a check at the symptom hides the bug. Find what produced it.
5. If the fix crosses a function or module boundary, sketch two candidate shapes and choose the one with a single owner for each piece of state.
6. Write the failing test first when a cheap local test path exists. Otherwise keep the closest runnable reproduction. Do not build expensive test infrastructure for a small fix.
7. Make the smallest change the evidence justifies. Anything that "might also help" is a hypothesis. It does not ship.
8. Verify on the same surface as step 1: the original reproduction now passes. Unit tests show branch behavior, not that the bug is gone.
9. Find siblings: search for the same faulty pattern elsewhere and fix the pattern, not just the instance.
10. Commit the failing reproduction before the fix. Continue with `ship`.

## Done when
The reproduction fails before the fix and passes after, on the real surface, and the root cause is named.

## Reply
What was broken, the root cause, the fix, and the verification. Paste the failing and passing output verbatim.
