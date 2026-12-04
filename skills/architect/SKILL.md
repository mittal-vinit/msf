---
name: architect
description: "Design the shape of code before writing it, or improve the shape of code that exists. Design a change: sketch two shapes (types, signatures, module boundaries) and pick one. Improve what exists: scan the codebase for shallow modules and hard-to-change areas, rank refactors in a visual report, then work through the one the user picks. Use for 'architect this', 'design this', a change that crosses a function boundary, 'improve the architecture of this codebase', 'find deepening opportunities', 'where is this code hard to change' or 'what should we refactor'."
---

# Architect

Get the shape right: deep modules behind small interfaces, at clean seams, each piece of state with one owner.

- **In:** a change to design, or an existing codebase (or part of one) to improve.
- **Out:** for a change, the chosen shape (types, signatures, module boundaries) and the rejected one, with the reason. For an improvement, a ranked report of refactors and, once one is picked, its agreed shape.
- **Next:** **implement**, or **spec** and **tickets** when the work is large.

The words for this work (**module**, **interface**, **depth**, **seam**, **adapter**, **leverage**, **locality**) are defined in [vocabulary.md](vocabulary.md). Use them exactly. Use the project's own domain words from `GLOSSARY.md`, and respect its ADRs (`.msf/domain.md` says where they live).

## Mode 1: design a change

1. **Trace** every system the change touches: callers, data, state, tests, config. Use **how** for unfamiliar areas.
2. **Sketch two different shapes**: types, signatures and module boundaries, not implementations. Make them differ in kind, not in detail.
3. **Pick** the one where each piece of state has one owner, each task has one way to do it, and callers need to know least. Apply the deletion test from [vocabulary.md](vocabulary.md) to anything that looks shallow.
4. **Record** the chosen shape and the rejected one, with the reason, in the plan or the PR. A decision that is hard to reverse also becomes an ADR through **domain-modeling**.
5. **Stay in the loop** while **implement** fills the shape in. If workarounds start repeating, redesign instead of patching (`redesign-from-first-principles`).

For a large or contested design, compare more than two interfaces: [design-it-twice.md](design-it-twice.md), or a bake-off with **delegate**. For a question only a running artifact can answer, use **prototype**.

## Mode 2: improve what exists

Follow [improve.md](improve.md): choose where to look from the commit history's hot spots, walk the code for shallow modules and leaky seams, write the ranked report ([report.md](report.md)), then, once the user picks a candidate, **grill** it into an agreed shape. [deepening.md](deepening.md) covers how to deepen a module given its dependencies.

Picking the candidate is a human gate: refactors are the user's call. In an unattended run, stop after the report and give its path and the top recommendation in the reply.
