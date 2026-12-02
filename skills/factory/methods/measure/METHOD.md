---
name: measure
stage: Prove
summary: "Measure before and after, and trust only numbers you can explain."
---
# Measure

Measure before and after, and trust only numbers you can explain.

> **Scope:** do only this method. Do not start another method or a playbook. When done, offer the next step and stop.

## Modes

| When | Read |
|---|---|
| Making something faster or lighter, with budgets and keep-or-revert discipline | [optimize](optimize/GUIDE.md) |
| Before reporting or acting on any measured number | [vet-the-number](vet-the-number/GUIDE.md) |
| Adding logs, metrics, traces, and alerts so a system can be understood in production | [instrumentation](instrumentation/GUIDE.md) |

## Rules

- One change, one measurement, the same method as the baseline.

## Done when

Before and after, with run count, spread, and the named limiter, or a stated "inconclusive".

## Reply

The verdict first, then the numbers with units, run count, range, and limiter.
