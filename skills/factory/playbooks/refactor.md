---
id: refactor
use-when: the structure should change while behavior stays exactly the same
not-for: adding behavior (feature) or correcting it (bug-fix)
needs: [run, drive?]
gates: []
methods: [design, simplify, migrate]
rules: [subtract-before-you-add, model-the-domain, prove-it-works, minimize-reader-load]
proof: an equivalence check showing old and new behave the same
---
# Refactor
**You own:** the behavior contract. The structure changes. The behavior does not.

## Steps
1. Pin the current behavior first. Write a characterization test, snapshot, or comparison harness that captures what the code does today, before moving anything. If the area has no coverage, write the pin before the first change.
2. Name what the code is missing: a state machine instead of scattered booleans, a table instead of branching spread across files, a typed model instead of repeated shape assumptions. The reshape must delete branches or invalid states. It must not add indirection.
3. State the target shape: the module layout, types, and call graph you would build today.
4. Subtract first. Delete dead code, collapse wrappers with one caller, drop redundant validation, and remove orphaned references before introducing the new shape.
5. Move in small steps, each keeping the pin green. When an interface changes, migrate every caller and delete the old interface in the same change. Leave no compatibility shims.
6. If you find a real bug or a missing feature, split it out. Ship the structural change first against the pin.
7. Prove nothing changed on the real artifact: a script that diffs old and new outputs, a recorded baseline replayed against the new code, or a smoke run of the real thing.
8. Run `cross-verify`, then `ship`.

## Done when
The pin and the equivalence check are green, no old interface or shim remains, and the diff is smaller or simpler than what it replaced.

## Reply
The contract you pinned, the target shape, the equivalence evidence, and anything split out.
