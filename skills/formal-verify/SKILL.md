---
name: formal-verify
description: "Prove a promise the code makes for every case in a stated scope, not only the cases a test names: every order of steps, every input up to a bound, or every input. Creates a check for the riskiest promise and a project skill that reruns it, or brings an existing check back in line after the code changed. Use for 'formal-verify', 'model-check this race', 'prove this invariant', or when retries, concurrency, state machines, parsers or unsafe code need more than tests."
disable-model-invocation: true
---

# Formal verify

A test checks the cases someone thought to write. Formal verification checks every case in a stated scope. Use it where a break harms users and tests rarely reach the case that breaks it.

- **In:** a repo, and optionally the area, bug or promise the user named; for maintain mode, an existing verify skill.
- **Out:** one verified property with its tool, bounds and findings, and a project skill that reruns the check; in maintain mode, an outcome per check. Unattended without a tool go-ahead: the chosen target, property and tool, and what was not run.
- **Next:** findings go to **debug** or **tdd** as bugs; the check joins **verify**'s Checks for changes that touch the code it covers.

Two modes: **create** a check (below), or **maintain** one after the code changed ([maintain.md](maintain.md)).

## Rules for both modes

- **True to the code.** Every part of the model or proof points to code a reviewer can open. One indivisible step in the code is one step in the model, and names come from this repo.
- **Able to fail.** A check never seen failing proves nothing. Show each property failing on a broken variant of the code it guards: a removed check, a reordered step.
- **Findings stay findings.** When the code breaks the property, report the counterexample in the code's terms. Never weaken the property or the model until it passes, and change product code only if the user asks.
- **Honest about scope.** Say what is verified, under which bounds and assumptions, and what is left out. A pass covers the model or the bound, not the system.
- **Readable without the tool.** State the property and the harm in one plain sentence each. Tell a counterexample as a short numbered sequence of steps in the code's words; draw it as a sequence or state diagram when it has more than three steps.
- **Cheap to rerun.** One command, a pinned tool version, and a run short enough to use on every relevant change.
- **Installing a tool needs a go-ahead.** Name the tool, its size and what it pulls (a JVM, a solver), and wait for a yes. Unattended, stop at the choice, mark the rest "not run", and say which tool you would install.
- **Say what runs.** A model checker runs only the model. A code-level verifier or generated-input test runs product code: run it the way the project's own tests run, never against shared or production data or services, and say so in the reply.
- **Breaks are scratch.** Every deliberate break (to show a check can fail) happens in a throwaway worktree or on a tree you restore with `git stash` or `git restore` afterwards; confirm `git status` matches where you started before you report.

## Create

### 1. Choose the target from the code

Answer from the codebase; ask only what you cannot observe. Start where the user pointed, if they did. A good target is a promise the code makes, where a break harms users and tests rarely reach the case that breaks it: a retried job that must not charge twice, a workflow that must never reach two final states, two requests racing on one record, a parser that must never accept malformed input. Choose the strongest such target, not the easiest to verify.

### 2. Let the question choose the tool

Pick the tool that answers the question at the lowest cost:

| Question | Usual tool |
|---|---|
| Can events happen in a bad order? (retries, concurrency, distributed steps, state machines) | A model checker over a small model of the design; TLA+ is the default in any language |
| Does the code itself behave for every input? (memory safety, overflow, a data-structure invariant) | A verifier that runs on the code (an SMT-backed verifier or a bounded model checker for the language) |
| No verifier runs on this language | Say so, and test the real code with generated inputs (property-based testing), not a hand model of the function |
| The property must hold at every size, and a bound is not enough | A proof assistant |

Prefer a tool the repo's developers can install and run. Tell the user why you chose it.

### 3. Verify the property

Write the model or harness from the code, state the property, run it, and show it failing on a broken variant. Report any failure on the current code as a finding.

### 4. Write the project skill

Write a skill in the repo for the next agent, who reads it cold mid-change: where the repo already keeps project skills, or else `.msf/skills/<area>-verify/SKILL.md` with one line pointing at it in the instructions file, chosen by **setup**'s rule (the file holding the `## msf` block, else the file your host reads, else `AGENTS.md`). No host loads `.msf/skills/` by itself, so that line is the only way the next agent finds it. Give it frontmatter that names the area and says when to use it; without frontmatter it never registers. From the skill alone, the next agent must be able to:

- tell whether a change touches the verified code (list the files and functions each check covers);
- run the check (the real command, the pinned tool version);
- tell a real bug from a modeling error (replay the counterexample against the code);
- update the verification when a change is intended (point at [maintain.md](maintain.md)'s steps, copied in, since the next repo may not have msf);
- install nothing without asking, carrying over the go-ahead rule above.

Record the **sync commit**: the commit at which you last confirmed the verification describes the code. Tell the next agent to move it forward only after confirming that again. Use this repo's commands, paths and nouns, with no placeholders.

### 5. Prove it before you hand off

Follow the new skill once, as the next agent would, on a scratch change that breaks the property in the real code. It must catch the break. Drop the scratch change and confirm the check is back where it started: passing, or failing only on the findings you will report. If it misses the break, fix the skill or the verification, not the scratch change. A verify skill never run is a draft.

## Reply

What you verified, the tool and why, the bounds, what it found (each counterexample as steps in the code's words, and the harm), how to run it, and what it does not cover. Suggest a second target only if you found a close one. The verification, the project skill and the instructions-file line land in a change of their own, separate from any product fix, and the reply lists each file written.
