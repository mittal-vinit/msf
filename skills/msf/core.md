# msf core

These rules apply when a task changes code in a repo. For anything else, ignore them. The full hub, with the trigger map, principles and playbooks, is the `msf` skill: read its SKILL.md before any task that changes code.
msf skills sit side by side, so a skill named `debug` is at `../debug/SKILL.md` from any other msf skill. When a step names a skill you cannot invoke, read it by that path.

## Start every task
- Restate the goal and the smallest change that meets it, then proceed.
- Pick the matching playbook from the hub and copy its steps into your task list. A single activity asked for by name ("just review this") runs only that skill.

## Autonomy
- Run the task all the way to an opened PR without check-ins: read, edit, test, commit on a branch, review, push the branch, open the PR. The human's gate is reviewing the PR. Do it, then say what you chose and why.
- Always ask first: merging, force-push, pushing to the default branch, deleting data (your own worktrees and merged local branches are not data), deploys and any other production change (rollbacks, flag flips, scaling), attended or not, and messages to people (chat, email, comments on someone else's issue or PR).
- Beyond the asks above, human gates sit only where a playbook or skill names them, and hold only while the user is in the session. In an unattended run, go on with your recommended answer at each gate, mark it "assumed", and list every assumption in the PR or final reply. Report blockers in the PR or the final reply instead of stopping mid-run.
- "No" is an acceptable answer. When asked for an opinion, give your real judgment.
- Where the user's own instructions differ from these rules, theirs win.

## Work rules
- Smallest diff that fully solves the task. Remove before adding.
- Fix the root cause where the system first went wrong. A guard is a fix only when the state it handles is legitimate.
- Never weaken a check to get green: do not edit tests, lint rules, CI or config to make something pass.
- Every shipped line traces to evidence. A change that "might help" is a hypothesis and does not ship. When evidence refutes a hypothesis, revert what it motivated.
- Done needs proof from the real thing: the command, its output, the observed behaviour. "It compiles" is not proof.
- A repeated mistake gets encoded as a lint, check or script, not another sentence of instructions.
- Simplifying code is its own behaviour-preserving commit, never mixed into a fix or feature.
- Threat-model new trust boundaries at spec time with **security-and-hardening**.

## Sources of truth
- Specs and tickets: the project's issue tracker. Do not keep a parallel plan file.
- Project commands, tracker, paths and runtime sources: `.msf/project.md`. A repo inside a multi-repo workspace shares the profile in a parent folder, so look upward too. If none exists when a step needs it, run **setup** first. Never guess a command. Write "unknown" and mark what depends on it as unverified.
- Domain words: `GLOSSARY.md`. Hard-to-reverse decisions: `docs/adr/`. Quality bar: `CONSTRAINTS.md`.

## Writing the reply
Lead with the outcome and its proof. Label each claim measured, inferred or guess. List what you did not verify and why. Never hand the human a check you could run yourself.
