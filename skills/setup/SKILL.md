---
name: setup
description: "Prepare a repo for msf: detect its stack, build and test commands, issue tracker, domain docs and runtime sources, check the commands by running them, and write the project profile in .msf/ that the other msf skills read. Safe to re-run. Use on first use of msf in a repo, when a skill finds .msf/project.md missing, when commands or the tracker change, or for 'set up msf' and 'configure this repo'."
---

# Setup

Write the files the other msf skills read, so no skill has to guess a command, a tracker or a path. Detect everything you can, decide the rest with the defaults below, and record what you decided. Do not stop to ask: the human reviews the result in the PR.

- **In:** a repo, or a workspace: a folder that is not a git repo and holds several.
- **Out:** `.msf/project.md`, `.msf/tracker.md`, `.msf/domain.md`, `.msf/triage-labels.md` when **triage** is installed, an `## msf` block in the repo's agent instructions file, and older setup output moved into `.msf/`. Setup writes nothing to the tracker and creates no labels. Its only remote step is shipping its own commit (step 5).
- **Next:** the task that needed setup, or nothing.

Setup never starts setup. If it cannot finish, it still writes `.msf/project.md` with what it found: "unknown" for facts it did not find, and "not run: setup stopped" for commands it found but did not run. Later steps then do not run it again.

## Workspace

In a workspace, write one `.msf/` and one instructions file at its root, and nothing inside the repos.

- Detect and check commands per repo. `project.md` gets a section per repo, with its default branch and commands. Where a repo's own instructions file already says something, point at it instead of copying it.
- Record how the repos depend on each other, in the **Repos** table. This is why the repos share a profile. Look for calls to another repo's API, packages or images it publishes, shared schemas and contracts, and deploy config naming it. Each link cites the file that shows it. A link you infer without one is marked "guess".
- There is nothing to commit and no PR. The reply is the human's review.

## 1. Detect

Read what exists. Assume nothing.

- **Stack:** manifests and lock files (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `Gemfile`, `pom.xml` and so on), the default branch (`git symbolic-ref refs/remotes/origin/HEAD`, else `main`).
- **Commands:** the project's own scripts first (`package.json` scripts, `Makefile`, `justfile`, `Taskfile`, `tox.ini`, `noxfile.py`), then what CI runs (`.github/workflows/`, `.gitlab-ci.yml` and similar), then the README. Take the command the team uses, not a generic one.
- **Tracker:** `git remote -v`. A `.scratch/` folder means local markdown is already in use.
- **Domain docs:** `GLOSSARY.md`, `GLOSSARY-MAP.md`, the older `CONTEXT.md` and `CONTEXT-MAP.md`, `docs/adr/`, `src/*/docs/adr/`. Monorepo signals: `pnpm-workspace.yaml`, a `workspaces` field in `package.json`, several `packages/*` with their own source.
- **Runtime:** config, env var names and docs that point at logs, metrics, error tracking, tracing, deploys, runbooks and on-call or security contacts. Record where they are and how to reach them read-only. Never copy a secret value: note the variable name only.
- **Quality bar:** `CONSTRAINTS.md`.
- **Earlier setup output:** `.msf/` (a re-run), or `docs/agents/` from the older setup (moved in step 4).
- **Instructions files:** `AGENTS.md` and the file your host loads as its own (the known names are in `../../hosts/README.md`) at the root, whether one is a symlink to the other, and which holds an `## msf` or older `## Agent skills` block.
- **Tracker target:** for GitHub, `gh repo view --json nameWithOwner,isFork,parent`; for GitLab, `glab repo view`. If the command cannot print the project, record the tracker as unreachable.

## 2. Decide

Use these defaults. Record each one you applied in the PR.

| Question | Default |
|---|---|
| Tracker | The remote's host: GitHub gives GitHub (`gh`), GitLab gives GitLab (`glab`). No remote gives local markdown under `.scratch/`. A tracker named in the repo's docs (Jira, Linear and so on) wins: describe its workflow in `tracker.md` in one paragraph from what the docs say. |
| Triage labels | Only when **triage** is installed: the five default roles, label equal to role. If the tracker already has labels with other names for these roles, map to them instead of creating duplicates. |
| Domain layout | Single-context: `GLOSSARY.md` and `docs/adr/` at the root. Multi-context only when there are monorepo signals. Do not create a glossary or ADRs: **domain-modeling** creates them when terms or decisions get settled. |
| Instructions file | The one that already holds an `## msf` or `## Agent skills` block. Else the file your host reads, if it exists. Else `AGENTS.md`, created if missing. Follow symlinks to the real file. Never leave two blocks. |
| Fork | Issues go to the fork itself, never the upstream parent. Record the target in `tracker.md`. |

## 3. Check the commands

Run commands only in a repo the user is developing in, the one msf was asked to work on. In a repo you were only asked to read or review, run nothing and write nothing: give the profile in your reply instead, and stop after this step.

Run each command you found once, from the repo root, with a time limit of a few minutes, so the profile states facts, not hopes.
- Do not run commands that do not finish on their own (a dev server, a watcher), commands with placeholders, or anything that deploys, publishes, migrates a shared database or needs a secret you do not have. Record why each was not run.
- Install dependencies only if the build or tests need them, with the project's lock-file install (for example `npm ci` rather than `npm install`).
- Record the date and the result: ok, or fails with a one-line summary in your own words. Never paste raw output: it can carry tokens, connection strings and private paths. A failing command is still the right one to record.
- Afterwards, restore any tracked file the commands changed (lock files, generated files), so the setup change holds only `.msf/` and the instructions file.

## 4. Write

Name a file or folder in `.msf/` only if it exists now. Write "none yet" for what is missing. On a re-run, remove a path that no longer resolves, and say so.

Existing files are edited, never regenerated. On a re-run, change only the detected facts: the stack line, the default branch, the commands and their last-run results, and the tracker target. Keep every other line a person may have edited: Runtime links, the PR flag, label mappings, domain rules, Worker overrides, Notes. Keep a recorded command when it still exists in the project's scripts, and update only its result.

1. **Move older output first.** If `docs/agents/` holds the older setup output, `git mv` each file into `.msf/` (`issue-tracker.md` becomes `tracker.md`). If the target already exists, merge the two by hand, keeping the human-edited lines. Find every link to `docs/agents/` in the instructions files and docs, and point it at `.msf/`.
2. `.msf/project.md`, from [project.md](project.md) if it does not exist.
3. `.msf/tracker.md`, from [tracker-github.md](tracker-github.md), [tracker-gitlab.md](tracker-gitlab.md) or [tracker-local.md](tracker-local.md) if it does not exist. For another tracker, write it from the repo's description. Put the confirmed target (`owner/name`, and "fork of ..." when it is one) at the top. New files keep the "PRs as a request surface" flag off.
4. `.msf/domain.md`, from [domain.md](domain.md) if it does not exist, with the layout you chose. On a re-run, keep the recorded layout unless the monorepo signals changed. If the repo still uses `CONTEXT.md`, say so in the PR: renaming it is **domain-modeling**'s job.
5. `.msf/triage-labels.md`, from [triage-labels.md](triage-labels.md) if **triage** is installed and the file does not exist. Do not create labels in the tracker. List the ones it lacks in the PR, and **triage** creates them when it first applies one.
6. The `## msf` block in the instructions file you chose. Replace only the text from the old block's heading to the next `##` heading, and remove a block left in the other file:

   ```markdown
   ## msf

   Project profile: `.msf/project.md` (commands, tracker, domain docs, runtime). Tracker operations: `.msf/tracker.md`.
   ```

7. Write `<REDACTED>` for anything secret-shaped, and search `.msf/` for keys, tokens, passwords and URLs with credentials before you commit. Record runtime sources by name and location, never by credential-bearing URL.

## 5. Finish

In every case, the reply lists each file written by its full path (`.msf/` is hidden from a normal listing) and each file skipped with the reason.

When another task triggered setup, commit its files on that task's branch, in their own commit, and they ship in that task's PR. When setup ran on its own, commit on a new branch and ship it under the msf core rules. In the PR, list each default you applied, every command that failed or was not run and why, and each runtime source you could not find.
