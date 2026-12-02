---
name: prove
stage: Prove
summary: "Show the change works on the real running thing, not only in tests."
---
# Prove

Show that the change works on the real running thing, not only in tests.

> **Scope:** do only this method. Do not start another method or a playbook. When done, offer the next step and stop.

## Modes

| When | Read |
|---|---|
| UI behavior in a browser: DOM, console, network, performance | [browser](browser/GUIDE.md) |
| Scenario tests that drive the whole system | [end-to-end](end-to-end/GUIDE.md) |
| One pass over build, types, lint, tests, security scan, and diff review | [mechanical-gates](mechanical-gates/GUIDE.md) |
| Verifying a deployed UI after release | [post-deploy-checks](post-deploy-checks/GUIDE.md) |

## Rules

- Prefer the real surface to a proxy.
- If a check fails, suspect the observation method before the system.

## Done when

The scenario ran on the real surface and its output is recorded.

## Reply

What was exercised, the output, and anything unverified.
