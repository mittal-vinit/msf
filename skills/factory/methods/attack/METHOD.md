---
name: attack
stage: Verify
summary: "Try to break the change before anyone else does."
---
# Attack

Try to break the change before anyone else does.

> **Scope:** do only this method. Do not start another method or a playbook. When done, offer the next step and stop.

## Modes

| When | Read |
|---|---|
| Two independent reviewers must both pass a deliverable before it ships | [two-reviewers](two-reviewers/GUIDE.md) |
| A fresh-context challenge of each non-trivial decision while you work | [doubt](doubt/GUIDE.md) |
| Find what else could break outside the diff and prove the one safety fact | [blast-radius](blast-radius/GUIDE.md) |

## Rules

- A finding counts only if a run proves it.
- Report findings. Do not fix them.

## Done when

Every kept finding has a command and output, or none survived and the dropped count is stated.

## Reply

The intent, the verified findings, the dropped count with reasons, and the blast-radius fact.
