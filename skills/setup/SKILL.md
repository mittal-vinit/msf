---
name: setup
description: "Prepare a repo for msf: detect its stack, build and test commands, issue tracker, domain docs and runtime sources, check the commands by running them, and write the project profile in .msf/ that the other msf skills read. Safe to re-run. Use on first use of msf in a repo, when a skill finds .msf/project.md missing, when commands or the tracker change, or for 'set up msf' and 'configure this repo'."
---

# Setup

Write the files the other msf skills read, so no skill has to guess a command, a tracker or a path. Detect everything you can, decide the rest with the defaults below, and record what you decided. Do not stop to ask: the human reviews the result in the PR.

- **In:** a repo.
- **Out:** `.msf/project.md`, `.msf/tracker.md`, `.msf/domain.md`, `.msf/triage-labels.md` when **triage** is installed, and an `## msf` block in the repo's agent instructions file.
- **Next:** the task that needed setup, or nothing.

## 1. Detect

Read what exists. Assume nothing.

- **Stack:** manifests and lock files (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `Gemfile`, `pom.xml` and so on), the default branch (`git symbolic-ref refs/remotes/origin/HEAD`, else `main`).
- **Commands:** the project's own scripts first (`package.json` scripts, `Makefile`, `justfile`, `Taskfile`, `tox.ini`, `noxfile.py`), then what CI runs (`.github/workflows/`, `.gitlab-ci.yml` and similar), then the README. Take the command the team uses, not a generic one.
- **Tracker:** `git remote -v`. A `.scratch/` folder means local markdown is already in use.
- **Domain docs:** `GLOSSARY.md`, `GLOSSARY-MAP.md`, the older `CONTEXT.md` and `CONTEXT-MAP.md`, `docs/adr/`, `src/*/docs/adr/`. Monorepo signals: `pnpm-workspace.yaml`, a `workspaces` field in `package.json`, several `packages/*` with their own source.
- **Runtime:** config, env var names and docs that point at logs, metrics, error tracking, tracing, deploys and runbooks. Record where they are and how to reach them read-only. Never copy a secret value: note the variable name only.
- **Quality bar:** `CONSTRAINTS.md`.
- **Earlier setup output:** `.msf/` (re-run: refresh it), or `docs/agents/` from the older setup (move it, step 4).
- **Instructions file:** `CLAUDE.md` and `AGENTS.md` at the root, and any `## msf` or `## Agent skills` block in them.

## 2. Decide

Use these defaults. Record each one you applied in the PR.

| Question | Default |
|---|---|
| Tracker | The remote's host: GitHub gives GitHub (`gh`), GitLab gives GitLab (`glab`). No remote gives local markdown under `.scratch/`. A tracker named in the repo's docs (Jira, Linear and so on) wins: describe its workflow in `tracker.md` in one paragraph from what the docs say. |
| Triage labels | Only when **triage** is installed: the five default roles, label equal to role. If the tracker already has labels with other names for these roles, map to them instead of creating duplicates. |
| Domain layout | Single-context: `GLOSSARY.md` and `docs/adr/` at the root. Multi-context only when there are monorepo signals. Do not create a glossary or ADRs: **domain-modeling** creates them when terms or decisions get settled. |
| Instructions file | Edit `CLAUDE.md` if it exists, else `AGENTS.md`. If neither exists, create `AGENTS.md`. Never create one when the other exists. |

## 3. Check the commands

Run each command you found once, from the repo root, so the profile states facts, not hopes.
- Skip a command that takes more than a few minutes, needs a secret you do not have, or changes anything outside the working copy (a deploy, a publish, a migration against a shared database). Record why it was not run.
- Record the date and the result: ok, or fails with its first error line. A failing command is still the right command to record. Its failure is a fact the next task needs.
- Install dependencies first if the build needs them, using the project's own install command.

## 4. Write

1. Write `.msf/project.md` from [project.md](project.md). On a re-run, refresh every section except **Notes**, and keep a **Worker overrides** entry unless it names something that no longer exists.
2. Write `.msf/tracker.md` from [tracker-github.md](tracker-github.md), [tracker-gitlab.md](tracker-gitlab.md) or [tracker-local.md](tracker-local.md). For another tracker, write it from the repo's description. Leave the "PRs as a request surface" flag off.
3. Write `.msf/domain.md` from [domain.md](domain.md), with the layout you chose.
4. When **triage** is installed, write `.msf/triage-labels.md` from [triage-labels.md](triage-labels.md). On GitHub or GitLab, create each label the tracker lacks (`gh label create`, `glab label create`).
5. If `docs/agents/` holds the older setup output, move its files into `.msf/` with `git mv`, rename `issue-tracker.md` to `tracker.md`, and replace the old `## Agent skills` block.
6. If `CONTEXT.md` or `CONTEXT-MAP.md` exists, `git mv` it to `GLOSSARY.md` or `GLOSSARY-MAP.md`.
7. Add or update this block in the instructions file. Update an existing block in place, and leave the rest of the file alone:

   ```markdown
   ## msf

   Project profile: `.msf/project.md` (commands, tracker, domain docs, runtime). Tracker operations: `.msf/tracker.md`.
   ```

   If msf's core rules are not loaded into sessions by a host adapter in this repo, add one more line: `Follow the msf core rules in <path to msf>/skills/msf/core.md.`

## 5. Finish

Commit on a branch and ship it under the msf core rules. In the PR, list each default you applied, every command that failed or was not run and why, and each runtime source you could not find.
