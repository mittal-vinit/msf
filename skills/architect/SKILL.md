---
name: architect
description: "Improve the architecture of existing code, or design the shape of a new module before writing it. Use for 'improve the architecture of this codebase', 'find deepening opportunities', 'where is this code hard to change', 'what should we refactor', 'make this module testable', 'where should the seam go', 'architect this', or a change that adds or reshapes a module, interface or data model. Not for ordinary changes inside an existing shape."
---

# Architect

Get the shape right: deep modules behind small interfaces, at clean seams, each piece of state with one owner.

- **In:** a change that adds or reshapes a module, interface or data model; or existing code to improve, the whole codebase or one named module.
- **Out:** for a change, the chosen shape (types, signatures, module boundaries) and the rejected one, with the reason. For an improvement, a ranked report of refactors and, once one is picked, its agreed shape.
- **Next:** **implement**, or **spec** and **tickets** when the work is large.

The words for this work (**module**, **interface**, **depth**, **seam**, **adapter**, **leverage**, **locality**) are defined in [vocabulary.md](vocabulary.md). Use them exactly. Use the project's own domain words from `GLOSSARY.md`, and respect its ADRs (`.msf/domain.md` says where they live).

## Mode 1: design a change

1. **Trace** every system the change touches: callers, data, state, tests, config. Use **how** for unfamiliar areas.
2. **Sketch two different shapes**: types, signatures and module boundaries, not implementations. Make them differ in kind, not in detail.
3. **Pick** the one where each piece of state has one owner, each task has one way to do it, and callers need to know least. Apply the deletion test from [vocabulary.md](vocabulary.md) to anything that looks shallow.
4. **Record** the chosen shape and the rejected one, with the reason, in the plan or the PR. Offer an ADR through **domain-modeling** when the decision meets its criteria.
5. **Stay in the loop** while **implement** fills the shape in. If workarounds start repeating, redesign instead of patching (`redesign-from-first-principles`).

For a large or contested design, compare more than two interfaces with [design-it-twice.md](design-it-twice.md). To compare competing implementations rather than interfaces, run a bake-off with **delegate**. For a question only a running artifact can answer, use **prototype**.

## Mode 2: improve what exists

**One named module or seam** ("make this module testable", "where should the seam go"): skip the scan and the report. Read the module and its callers, classify its dependencies with [deepening.md](deepening.md), then **grill** the deepened shape with the user, or use [design-it-twice.md](design-it-twice.md) to compare interfaces.

**The whole codebase, or an area:** follow [improve.md](improve.md): choose where to look from the commit history's hot spots, walk the code for shallow modules and leaky seams, write the ranked report ([report.md](report.md)), then, once the user picks a candidate, **grill** it into an agreed shape. [deepening.md](deepening.md) covers how to deepen a module given its dependencies.

Picking the candidate is a human gate: refactors are the user's call. This overrides the msf core's default of going on with the recommended answer: in an unattended run, stop after the report (or, for one named module, after naming the deepened shape and its candidate interfaces), implement nothing, and give the result and your recommendation in the reply.
