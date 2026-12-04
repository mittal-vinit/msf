---
name: code-simplification
description: "Make working code easier to read and change without changing what it does: flatten nesting, name things for what they hold, remove dead code and wrappers that add nothing, one tested step at a time, in its own commit. Use when code works but is harder to follow than it should be, after a feature lands heavy, when a review flags readability, or for 'simplify', 'clean up' or 'reduce nesting', even when the code is pasted inline and nothing else needs to change. Judging a whole diff for over-engineering is code-review's job."
---

# Code simplification

Reduce complexity while keeping behaviour exactly the same. The test for every change: would someone new to this code understand it faster than before?

- **In:** working code with passing tests, usually what the current change touched.
- **Out:** simpler code in its own commits, separate from feature and fix commits, with the project's checks green and no test changed to pass.
- **Next:** **verify**, then **code-review**.

Skip it when the code is already clear, when you do not understand it yet, when the simpler form is measurably slower on a hot path, or when the code is about to be rewritten.

## Rules

1. **Behaviour stays identical:** outputs, errors, side effects and their order, edge cases. Existing tests pass without edits. If you cannot tell whether a change keeps behaviour, do not make it.
2. **The project's conventions win** over any outside preference: read the agent instructions file and the neighbouring code, and match their naming, error handling, imports and type style.
3. **Clarity over cleverness.** A five-line `if` beats a one-line nested ternary. Fewer lines is not the goal.
4. **Do not over-simplify.** A helper that gives a concept a name, or an abstraction that makes code testable, stays. Two simple functions merged into one complex one is not simpler.
5. **Stay in scope.** Simplify what the task touched. A wider pass happens only when asked.
6. **Never rename to taste.** Rename only when a name misleads or hides what it holds, and then in the project's style.

## 1. Understand before touching (Chesterton's fence)

For each piece you want to change, answer: what is its job, what calls it and what does it call, which edge cases and error paths does it handle, which tests pin its behaviour, and why might it be written this way? Run **why** (or `git blame`) when the reason is not obvious. If you cannot answer, read more before changing anything.

## 2. Find the signals

| Signal | Simplification |
|---|---|
| Nesting three or more levels deep | Guard clauses, or a named helper for the inner block |
| A function doing several jobs (often 50+ lines) | Split into functions named for each job |
| Nested ternaries | `if`/`else`, `switch`, or a lookup table |
| Boolean flag arguments (`do(true, false)`) | An options object, or separate functions |
| The same condition checked in several places | One named predicate |
| Generic or abbreviated names (`data`, `tmp`, `cfg`) | A name that says what it holds |
| A name that lies (a `get` that writes) | A name that says what it does |
| A comment restating the code | Delete it; keep comments that say why |
| The same logic in several places | One shared function |
| Dead code: unreachable branches, unused variables, commented-out blocks | Delete it, after confirming nothing reaches it |
| A wrapper that only forwards | Inline it and call the real thing |
| A pattern with one instance (a factory for one product, a strategy with one strategy) | The direct version |
| A type assertion the compiler already knows | Remove it |

## 3. Change one thing at a time

For each simplification: make it, run the tests that cover it, then keep it or revert it. Never batch untested changes; when something breaks you need to know which change did it. Commit simplifications separately from features and fixes. A mechanical or repeated edit across more than about 500 lines gets a codemod or script, not hand edits (`build-the-lever`).

## 4. Check the whole

Compare before and after. If the result is not clearly easier to read, or it brings in a pattern the codebase does not use, revert it: not every attempt works. Then confirm:

- [ ] Tests pass with no test edited to make them pass
- [ ] Build, type check and lint pass with no new warnings
- [ ] No error handling removed or weakened
- [ ] No leftovers: unused imports, unreachable branches
- [ ] The diff holds only the simplification
