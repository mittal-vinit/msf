---
name: handoff
description: "Compact the current session into a handoff document a fresh agent can pick up: goal, state, decisions, next steps and the skills to use, pointing at specs, tickets and commits instead of copying them. Use when you stop with work unfinished, when the context is nearly full, or when the user asks for a handoff."
argument-hint: "What will the next session be used for?"
---

# Handoff

Let a fresh session carry on without this conversation.

- **In:** the current session, and optionally what the next session will focus on.
- **Out:** one handoff document in the OS temporary directory (`$TMPDIR`, else `/tmp`; `%TEMP%` on Windows), never in the repo, with a unique name (`mktemp` or the platform's equivalent) and readable only by the user. Its path in your reply.
- **Next:** the next session reads it first.

Write these sections, tailored to the next session's focus when the user gave one:

1. **Goal:** the user's goal in their words, and what done looks like.
2. **State:** the branch, the last commit, uncommitted changes and the files they touch, what works, what is broken, and the exact check commands with their last results.
3. **Decisions:** what was decided and why, in one line each. Link the spec, ticket or ADR when one holds it.
4. **Next steps:** in order, each with the check that shows it is done.
5. **Skills to use:** the msf skills the next session should run, and the playbook if one fits.
6. **Open questions:** anything the user still has to decide, and approvals: which were given (and where they are recorded) and which are still needed.

Point at what already exists (specs, tickets, ADRs, commits, diffs) by path or URL instead of copying it. Write `<REDACTED>` for keys, passwords, tokens and personal data, in pasted command output as well as in your own words.
