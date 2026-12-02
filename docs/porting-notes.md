# Porting notes

## Principles
- **One flow.** One entry (`factory`), one setup (the project profile), one vocabulary (the stage names), one artifact map. No file names the project an idea came from.
- **Three layers with strict roles.** Playbooks are procedures and the only place a sequence lives. Methods are single techniques with one owner per job, and a method never starts another method. Rules are short rules that steps cite by id.
- **Pay only for what was asked.** One activity asked for runs one method and stops. The project profile loads only when a step needs it. Methods and rules are files read on demand, not registered skills.
- **Provider-neutral playbooks.** Playbooks name capabilities and roles. Product names live in `adapters/` only.
- **Fold by composition first.** Where two or more upstream skills did one job, they became one method with several guides. The upstream text is kept; only references and front matter changed. Normalizing the text is phase 2.

## What the fold looks like

| Method | Stage | Folds in (upstream skills) |
|---|---|---|
| `contracts` | Spec | `api-and-interface-design` |
| `diagnose` | Build | `diagnosing-bugs` |
| `handoff` | Learn | `handoff` |
| `how` | Discover | `how` |
| `migrate` | Plan | `deprecation-and-migration` |
| `prototype` | Spec | `prototype` |
| `review` | Verify | `code-review` |
| `secure` | Spec | `security-and-hardening` |
| `simplify` | Build | `code-simplification` |
| `spec` | Spec | `to-spec` |
| `triage` | Plan | `triage` |
| `why` | Discover | `why` |
| `align` | Align | `grilling`, `domain-modeling`, `in-your-own-words` |
| `attack` | Verify | `santa-method`, `doubt-driven-development`, `blast-radius` |
| `design` | Build | `architect`, `codebase-design`, `improve-codebase-architecture` |
| `improve` | Learn | `retro`, `correct`, `writing-for-agents` |
| `measure` | Prove | `performance-optimization`, `benchmark-checklist`, `observability-and-instrumentation` |
| `prove` | Prove | `browser-testing-with-devtools`, `e2e-testing`, `browser-qa`, `verification-loop` |
| `research` | Discover | `research`, `search-first`, `source-driven-development` |
| `setup` | Setup | `constraint-driven-development`, `context-engineering` |
| `ship` | Ship | `pr`, `git-workflow-and-versioning`, `shipping-and-launch`, `ci-cd-and-automation`, `canary-watch`, `technical-writing`, `unslop` |
| `tdd` | Build | `tdd`, `incremental-implementation` |
| `tickets` | Plan | `to-tickets`, `wayfinder` |

Rules (`rules.md`) merge 14 principle skills. Tracker operation sheets moved to `adapters/trackers/`. The three setup questions (tracker, labels, domain docs) became steps of the `setup` playbook and sections of `.msf/project.md`.

## Superseded
`grill-me`, `grill-with-docs` (wrappers over the interview and glossary guides), `implement` and `implement-spec` (now the `build-ticket` and `delegate` playbooks), `iterative-retrieval` (niche, unused), and the original setup skill (replaced by the `setup` playbook). They are kept in `skills-staging/superseded/` for phase 2.

## Edits made to upstream text
- Front matter replaced (methods) or removed (guides).
- Calls to a skill tool became "follow the `<method>` method", or "read the `<method>` guide" for vocabulary.
- "Run the original setup command" became "run the `setup` playbook"; settings now come from `.msf/project.md` and `.msf/tracker.md`.
- The local issue folder moved from a scratch folder to `.msf/issues/`.
- Ticket type "grilling" became "align" in the big-work guide and the local tracker sheet.
- One section from an upstream review skill ("Change Sizing") was added to `ship` as `commits/splitting.md`.
- The `pr` guide keeps a credit line to its upstream author.

## Local edits preserved
- `review` is the merged review skill kept in this repo (Matt's review combined with our own, reach section adapted from `blast-radius`). Only config references were rewired.
- `research` keeps the local wording; its link to `docs/model-selection.md` was replaced by "worker levels in the project profile" so the method works without that file.
- `tool-upgrade` was a standalone skill. It is a gated, seven-step procedure, so it is now a playbook, with its text kept and a "Done when" and "Reply" added.
- `docs/model-selection.md` was folded into `adapters/claude-code.md`. The scoring tables live once, in `skills/factory/delegation.md`; the Claude Code specifics (passing `model` and `effort`, the retry shortcut, the unavailable-model fallback, the one-line spawn format) moved to the adapter. The standalone file is removed.

## Decisions taken
- The lead makes changes whose brief would be longer than the change. Delegation is for everything above that.
- Direct commands exist for `grill`, `spec`, `tickets`, `tdd`, `diagnose`, `review`, `ship`, and `setup`. Other methods are reached through a playbook or "just <activity>".
- Provenance and credits live in `SOURCES.md` and `THIRD_PARTY_NOTICES.md`, not in the working files.

## Known gaps and follow-ups (phase 2)
- Inside composite methods, overlapping guides are not yet merged into one house style (for example the review checklists, the several test-first notes, and the release guides).
- Methods that were one upstream skill each still carry upstream wording and structure.
- Playbooks and methods have not been run on real tasks. Treat wording as a first draft and let the evals decide.
- Several staged skills still need adapting off one host, and multi-model adversarial review is not yet replaced.
- Upstream commit SHAs were not recorded.
