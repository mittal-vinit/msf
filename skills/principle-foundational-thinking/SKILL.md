---
name: principle-foundational-thinking
description: "Apply before writing logic: choosing core types and data structures, and ordering scaffolding against features. Get the data shape right so the code that follows becomes obvious."
disable-model-invocation: true
---

# Foundational Thinking

Get the data shape right before writing logic. Define the core types early, trace every way the data is read and written, and choose structures that fit the common paths. Remove duplication in the structure, not in every line.

- Encode the domain in those structures (`model-the-domain`); for state that several actors share, see `separate-before-serializing-shared-state`.
- Scaffold first, for new work: what helps every later step (shared types, test setup) goes before the features, after any removal (`subtract-before-you-add`). Add only the scaffolding the task needs.
- Keep commits small and single-purpose, so each foundation can be reviewed and reverted alone.
