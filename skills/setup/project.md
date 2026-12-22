# Project profile

Written by msf **setup**. A re-run changes only detected facts: the stack line, the default branch, the commands and their last-run results, and the tracker target. Everything else is yours to edit.

## Stack
<one line: languages, frameworks and versions, package manager>

Default branch: `<main>`

## Repos
Workspace only; remove this section in a single repo. One row per repo.

| Repo | What it is | Depends on | Evidence |
|---|---|---|---|
| `<repo>` | <one line> | <repos, or none found> | <file that shows each link, or "guess"> |

## Commands
Each with the date setup last ran it and the result. "unknown" means no command was found: anything that depends on it is unverified.

| Job | Command | Last run |
|---|---|---|
| Install | `<cmd>` | <date: ok / fails: first error line / not run: why> |
| Build | `<cmd>` | |
| Type check | `<cmd>` | |
| Lint | `<cmd>` | |
| Test (all) | `<cmd>` | |
| Test (one file) | `<cmd with a placeholder>` | |
| Run locally | `<cmd>` | |

## Tracker
<one line>. Operations: `.msf/tracker.md`.

## Domain docs
<single-context or multi-context>, <the glossary and ADR paths that exist, or "none yet">. Rules: [domain.md](domain.md).

## Quality bar
<`CONSTRAINTS.md` exists | none yet: the **constraint-driven-development** skill writes one>

## Runtime
Where to look when something breaks in a deployed environment. Read-only access only.

- Logs: <where, and how to reach them read-only, or unknown>
- Metrics and dashboards: <...>
- Errors and traces: <...>
- Deploys: <how to see what was deployed when>
- Runbooks: <path or link>
- Contacts: <on-call and security contacts as roles or channels, or unknown>

## Worker overrides
Changes to the host map for **delegate** in this project, one per line as `<class or level> -> <class or level>`, for example `top -> strong/very high`. These win over the host map. Empty means none.

## Notes
<anything the team adds>
