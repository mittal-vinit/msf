---
name: principle-redesign-from-first-principles
description: "Apply when a new requirement has to fit into an existing design. Redesign as if the requirement had been there from the start, instead of bolting it on, then deliver the redesign in increments."
disable-model-invocation: true
---

# Redesign From First Principles

When a change has to fit into an existing design, do not bolt it on. Redesign as if the requirement had been a founding assumption.

- Read every affected file and understand the current design first.
- Ask: if we were writing this from scratch, with this requirement, what would we build?
- Carry the change through every reference: types, docs, examples, rationale.
- Redesign only what the requirement reaches. `laziness-protocol` still sizes the diff: the smallest change that leaves the design as if the requirement had always been there.
- Think through the whole redesign, then deliver it in small verified steps (`sequence-verifiable-units`).

This keeps the design able to absorb the next change, instead of collecting special cases.
