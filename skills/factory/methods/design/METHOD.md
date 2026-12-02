---
name: design
stage: Build
summary: "Decide the shape of the code before writing it, and find where structure is fighting you."
---
# Design

Decide the shape of the code before writing it, and find where the structure is fighting you.

> **Scope:** do only this method. Do not start another method or a playbook. When done, offer the next step and stop.

## Modes

| When | Read |
|---|---|
| A change crosses a function or module boundary, or adds state: sketch two shapes first | [two-shapes](two-shapes/GUIDE.md) |
| You need the vocabulary and discipline for deep modules, or a place to attach tests | [deep-modules](deep-modules/GUIDE.md) |
| A scheduled scan for places where the structure could be deepened | [architecture-review](architecture-review/GUIDE.md) |

## Rules

- Pick the shape where each piece of state has one owner and callers need to know least.
- Redesign instead of patching when workarounds repeat.

## Done when

A named shape the builder can implement without making design decisions.

## Reply

The shapes considered, the one chosen, and why.
