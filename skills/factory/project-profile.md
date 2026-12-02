# Project profile

Copy this to `.msf/project.md` in the target repo, fill it from the repo's own files, and commit it. Add `.msf/runs/` to `.gitignore`.

```markdown
# Project profile

## Commands
- build: <command or unknown>
- typecheck: <command or unknown>
- lint: <command or unknown>
- test (all): <command or unknown>
- test (one file): <command or unknown>
- run locally: <command or unknown>
- end-to-end / verify: <command or unknown>

## Environment
- How to bring up the whole stack for a branch: <steps>
- Can several branches run side by side? <yes/no, how they are isolated>
- Seed data / test accounts: <where>

## Tracker
- kind: <hosted tracker (name its command-line tool), local files, or other>
- project: <repository or project identifier, or n/a>
- operations: .msf/tracker.md
- pull requests as a request surface: <no | yes>

## Triage labels
| Role | Label in this tracker |
|---|---|
| needs-triage | needs-triage |
| needs-info | needs-info |
| ready-for-agent | ready-for-agent |
| ready-for-human | ready-for-human |
| wontfix | wontfix |

Categories: bug, enhancement.

## Domain docs
- layout: <single-context | multi-context>
- glossary: GLOSSARY.md (GLOSSARY-MAP.md when multi-context)
- decisions: docs/adr/
- Before exploring, read the glossary and the decision records that touch the area. If they are absent, proceed silently.

## Forge and conventions
- Pull requests are opened in: <forge, or write to .msf/pr.md>
- Branch and commit conventions: <rules>

## Risk areas
Places where a mistake costs the most (authentication, permissions, payments, personal data, migrations, shared infrastructure): <list with paths>

## Quality bar
- Written rules: <path to constraints, contributing guide, style guide>
- Performance budgets: <metric and budget, or none>

## Rollout
- How changes reach users: <steps>
- What to watch after release and the rollback trigger: <signals>

## Role hints (optional)
- reviewer and adversary should run in a different session than the builder: <yes/no>
- Anything that needs a human before it starts: <list>

## Worker levels
Map the dials in delegation.md to real workers. Write "inherit" to use whatever the lead runs on.
- judgment J1 (basic): <worker or setting>
- judgment J2 (standard): <worker or setting>
- judgment J3 (strong): <worker or setting>
- judgment J4 (reserve): <worker, or none>
- care C1 to C4: <setting for each, such as how much self-checking or reasoning effort>
- kinds: mechanical=<worker>, standard=<worker>, careful=<worker>, investigator=<worker>, reserve=<worker>
```
