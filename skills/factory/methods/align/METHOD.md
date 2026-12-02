---
name: align
stage: Align
summary: "Settle every open decision with the human and keep the shared vocabulary current."
---
# Align

Settle every open decision with the human before building, and keep the project's shared vocabulary current.

> **Scope:** do only this method. Do not start another method or a playbook. When done, offer the next step and stop.

## Modes

| When | Read |
|---|---|
| Interview the human about a plan, idea, or design until every branch is settled (the default) | [interview](interview/GUIDE.md) |
| Record domain terms and hard-to-reverse decisions as you go (glossary and decision records) | [glossary-and-adrs](glossary-and-adrs/GUIDE.md) |
| Restate the human's goal and problem in one line before starting | [restate](restate/GUIDE.md) |

## Rules

- Default to the interview alone. Add the glossary and decision-record guide only when the human asks for it or the project profile names a glossary location. A plain interview edits no documents.
- Look facts up in the code instead of asking the human.
- Layout rules for the glossary and decision records are in [glossary-and-adrs/layout.md](glossary-and-adrs/layout.md).

## Done when

No branch of the decision tree is open and the human has confirmed shared understanding.

## Reply

The decisions reached, the ones deferred, and any terms or decisions recorded.
