---
name: principle-foundational-thinking
description: "Apply before writing logic: choosing core types and data structures, ordering scaffolding against features, and deciding what concurrent actors share. Get the data shape right so the code that follows becomes obvious."
disable-model-invocation: true
---

# Foundational Thinking

Get the data shape right before writing logic. Define the core types early, trace every way the data is read and written, and choose structures that fit the common paths. Remove duplication in the structure, not in every line.

- Before sharing state between actors, ask what happens if another one changes it at the same time. If the answer is not "nothing", isolate it (`separate-before-serializing-shared-state`).
- Scaffold first. What helps every later step (CI, test setup, shared types) goes first, right after removing dead code.
- Keep commits small and single-purpose, so each foundation can be reviewed and reverted alone.
