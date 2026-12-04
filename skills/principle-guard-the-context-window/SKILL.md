---
name: principle-guard-the-context-window
description: "Apply when context is filling up: large outputs, long files, repeated reads, wide searches or planning a fan-out. Send bulk work to fresh-context workers and keep summaries, not raw payloads, in the main thread."
disable-model-invocation: true
---

# Guard the Context Window

An agent reasons worse as its context fills: early instructions fade, summaries lose detail, and work stalls. Spend context like a budget.

- Read the part you need: search first, then read a range, not the whole file. Never read the same file twice without a change in between.
- Cap command output: filter, count, `head`, `tail`. Raw logs and full test output stay out of the main thread.
- Send wide searches and bulk reading to a fresh-context worker (**delegate**), and take back its conclusion with paths and line numbers, not the material it read.
- Size each phase of a long task to what one context holds. Write the state down (a commit, a ticket, **handoff**) before starting the next.
- Point at artifacts instead of pasting them: a path, a commit, a ticket link.
