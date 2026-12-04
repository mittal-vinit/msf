---
name: debug
description: "Find the real cause of a bug or performance regression: build a red feedback loop, reproduce and minimise, test ranked hypotheses, then fix with a regression test and clean up. Use when something is broken, throwing, failing, flaky or slow and the cause is not obvious, or for 'debug this' and 'diagnose this'."
---

# Debug

A method for hard bugs. Do the phases in order. Skip one only with a stated reason.

- **In:** a symptom, in the user's words where possible.
- **Out:** one red command you have run, a minimised repro, the cause confirmed by runtime evidence and the layer it sits in, the seam for a regression test (or "no correct seam"), and after Phase 5 a fix with its regression test, or the actions that fix a cause outside the code.
- **Next:** **tdd** for the regression test (Phase 5), then **verify**. Inside the bug-fix playbook, the playbook sets the order.

Read `GLOSSARY.md` and the ADRs for the area if they exist, so you name things the way the project does.

## Redact

You will show commands, output and captured artifacts. Replace every secret with `<REDACTED>` first. Keep credentials in environment variables so they never appear in what you show. Captured requests carry auth headers: quote only the lines that carry the signal. If the redacted output is not enough to diagnose, say so and ask the user.

## Phase 1: Build a feedback loop

This phase is most of the work. With a tight pass/fail signal that goes red on *this* bug, bisection, hypotheses and instrumentation all become mechanical. Without one, reading code will not save you. Spend the effort here and keep trying.

Ways to build one, roughly in this order:

1. A failing test at whatever seam reaches the bug: unit, integration or end to end.
2. An HTTP script against a running dev server.
3. A CLI run with a fixture input, diffing output against a known-good snapshot.
4. A headless browser script that drives the UI and asserts on the DOM, console or network.
5. A replay of a captured trace: a saved request, payload or event log run through the code path alone.
6. A throwaway harness: the smallest part of the system that reaches the bug with one call, with dependencies mocked.
7. A property or fuzz loop for "sometimes wrong": many random inputs, watching for the failure.
8. A bisection harness when the bug appeared between two known states (commit, dataset, version), so `git bisect run` can drive it.
9. A differential loop: the same input through the old and new version, or two configs, with the outputs diffed.
10. A human-in-the-loop script, last. If a person must click, drive them with [scripts/hitl-loop.template.sh](scripts/hitl-loop.template.sh) so the loop stays structured.

Reproduce on the surface where the user saw the bug. Ask the user to reproduce only after you have driven that surface as far as it goes, and say exactly what blocked you.

**Tighten the loop.** Make it faster (cache setup, narrow the scope), sharper (assert the exact symptom, not "did not crash") and deterministic (pin time, seed randomness, isolate the filesystem and network). A 30-second flaky loop is barely better than none.

**Flaky bugs.** Aim for a higher reproduction rate, not a clean repro. Loop the trigger, run it in parallel, add load, narrow timing windows. A bug that fails half the time is debuggable; one that fails 1% of the time is not yet.

**When you cannot build a loop**, stop and say so. List what you tried. Ask for access to an environment that reproduces it, a redacted captured artifact (HAR file, log dump, core dump, timestamped recording), or a human to add temporary production instrumentation (in a live incident, see **incident**). Do not start hypothesising without a loop.

**Done when** you can name one command, already run at least once with its redacted output shown, that is:
- red-capable: it drives the real bug path and asserts the user's exact symptom, so it goes red on this bug and green once fixed;
- deterministic: same verdict every run, or a pinned high rate for flaky bugs;
- fast: seconds, not minutes;
- agent-runnable: it runs unattended, or through the human-in-the-loop script.

If you notice yourself reading code to build a theory before this command exists, stop. That is the failure this skill exists to prevent.

## Phase 2: Reproduce and minimise

Run the loop and watch it go red. Confirm that:
- it shows the failure the user described, not a nearby different one;
- it reproduces across runs, or at a debuggable rate;
- you have captured the exact symptom (error, wrong output, timing) to check the fix against later.

Then shrink it. Remove inputs, callers, config, data and steps one at a time, re-running after each cut, and keep only what the failure needs. A minimal repro narrows the hypotheses and becomes the regression test. Done when removing any remaining element turns the loop green.

## Phase 3: Hypothesise

Write 3 to 5 ranked hypotheses before testing any. One hypothesis anchors you on the first plausible idea. Spread them across layers, not only the code:

- **Code:** logic, types, concurrency, error handling.
- **Config and flags:** a value, an environment difference, a flag state.
- **Data:** bad or unexpected records, a migration, encoding, size.
- **Environment and infrastructure:** versions, resources (disk, memory, connections), network, DNS, certificates, permissions, clock.
- **Dependencies:** a database, queue, cache or third-party service that is down, slow, rate-limiting or changed its behaviour.

A symptom that appears in one environment and not another usually points at the difference between them, not at the code they share. For a regression, seed them with the history: **why** on the area, `git log` since the last good state, recent deploys and config changes.

Each hypothesis states its prediction: "If X is the cause, then changing Y makes the bug disappear, and changing Z makes it worse." A hypothesis with no prediction is a hunch: sharpen it or drop it.

Show the ranked list to the user, then keep going. They may re-rank it at once ("we changed #3 yesterday") or rule some out. Do not wait for an answer.

## Phase 4: Instrument

Every probe tests one prediction from Phase 3. Change one variable at a time.

- Prefer a debugger or REPL. One breakpoint beats ten log lines.
- Otherwise add targeted logs at the boundaries that tell hypotheses apart. Never log everything and grep.
- Tag every debug log with a unique prefix such as `[DEBUG-a4f2]`, so cleanup is one search.
- For performance regressions, logs mislead. Take a baseline measurement (timing harness, profiler, query plan), then bisect. Measure first, fix second, and pass any number you report through **benchmark-checklist**.

When evidence refutes a hypothesis, revert every change it motivated. If two fixes built on the same assumption have failed the same check, write the assumption down and test it directly before a third (read `../principle-attack-the-premise/SKILL.md`).

**Done when** one hypothesis survives, runtime evidence confirms its mechanism, not only its symptom, and you have named the seam for the regression test using the rule in Phase 5, or recorded that none is correct.

## Phase 5: Fix and regression test

**The cause is outside the code** (a config value, infrastructure, a dependency that is down, bad data): fix it where it lives. Config or infrastructure kept in the repo is a change like any other, checked by the project's own tooling (a plan, a dry run, a schema check) instead of a unit test. Anything that changes a shared or production environment, or a service you do not own, is a list of actions for the human, each with its evidence, risk and undo. Then ask what code change would have caught it or softened it (a guard, a timeout, a retry, a clearer error, an alert) and treat that as the regression change below; when none is worth it, say so.

**The cause is in the code:**

Write the regression test before the fix, but only at a correct seam: one where the test exercises the real bug pattern as it happens at the call site. A seam that is too shallow (one caller when the bug needs several, a unit test that cannot reproduce the chain) gives false confidence.

If no correct seam exists, that is a finding. The architecture is stopping the bug from being locked down. Record it and pass it on.

With a correct seam:
1. Turn the minimised repro into a failing test there (**tdd**).
2. Watch it fail for the user's reason. If you forced the failure by editing code or a fixture, diff against a clean copy to prove the edit landed.
3. Fix the cause where the system first went wrong (read `../principle-fix-root-causes/SKILL.md`).
4. Watch the test pass.
5. Re-run the Phase 1 loop on the original, un-minimised scenario.

## Phase 6: Clean up

Before you call it done:
- [ ] The original repro no longer fails (Phase 1 loop re-run, output shown).
- [ ] The regression test passes, or the missing seam is recorded, or, for a cause outside the code, the actions taken or handed to the human are listed.
- [ ] No `[DEBUG-...]` logs remain (search for the prefix).
- [ ] Throwaway harnesses are deleted or moved to a clearly marked debug location.
- [ ] The hypothesis that turned out true is written in the commit message or PR, so the next person learns from it.
