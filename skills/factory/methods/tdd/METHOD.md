---
name: tdd
stage: Build
summary: "Build behavior test-first in thin vertical slices."
---
# Test-driven development

Build behavior test-first, one thin vertical slice at a time.

> **Scope:** do only this method. Do not start another method or a playbook. When done, offer the next step and stop.

## Modes

| When | Read |
|---|---|
| Any behavior you are about to build or fix | [test-first](test-first/GUIDE.md) |
| How to cut the work into increments that each stay green | [thin-slices](thin-slices/GUIDE.md) |

## Rules

- Tests attach at seams agreed beforehand.
- One slice at a time. Never write all the tests first.

## Done when

Each behavior has a test that failed for the right reason and now passes.

## Reply

The tests added, the behavior they pin, and the output of the run.
