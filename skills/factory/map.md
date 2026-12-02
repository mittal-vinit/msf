# Map

One flow, one vocabulary. Playbooks sequence. Methods are single techniques with exactly one owner per job. Rules are cited by id.

## Stages and methods

| Stage | Method | What it does | Used by playbooks | Direct command |
|---|---|---|---|---|
| Setup | `setup` | Optional guides used by the setup playbook: quality bar and context. | setup |  |
| Discover | `how` | Explain how a subsystem works, its runtime flow, and where something should live. | investigate |  |
| Discover | `why` | Answer why something was built that way, from commits and review discussions, with citations. | investigate |  |
| Discover | `research` | Answer a question from primary sources, or check what already exists before building. | investigate, tool-upgrade |  |
| Align | `align` | Settle every open decision with the human and keep the shared vocabulary current. | feature, intake, setup | `/grill` |
| Spec | `spec` | Turn the conversation into a spec and publish it to the tracker. | feature, plan | `/spec` |
| Spec | `secure` | Harden code against vulnerabilities: threat model, trust boundaries, and controls. | build-ticket, feature |  |
| Spec | `contracts` | Design stable interfaces and APIs: contract first, clear errors, validated boundaries. | feature |  |
| Spec | `prototype` | Build a throwaway to answer a design or behavior question. | prototype |  |
| Plan | `tickets` | Turn an agreed spec into tickets that workers can carry out. | delegate, feature, plan | `/tickets` |
| Plan | `triage` | Move incoming issues through category and state roles into agent-ready briefs. | intake |  |
| Plan | `migrate` | Plan deprecation and migration: sunset old things and move users safely. | refactor, tool-upgrade |  |
| Build | `design` | Decide the shape of the code before writing it, and find where structure is fighting you. | bug-fix, build-ticket, design-a-run, refactor |  |
| Build | `tdd` | Build behavior test-first in thin vertical slices. | bug-fix, build-ticket | `/tdd` |
| Build | `diagnose` | Diagnose hard bugs and performance regressions with a feedback loop first. | bug-fix | `/diagnose` |
| Build | `simplify` | Reduce complexity without changing behavior. | build-ticket, refactor |  |
| Prove | `prove` | Show the change works on the real running thing, not only in tests. | build-ticket, cross-verify, feature |  |
| Prove | `measure` | Measure before and after, and trust only numbers you can explain. | build-ticket, perf |  |
| Verify | `attack` | Try to break the change before anyone else does. | cross-verify |  |
| Verify | `review` | Review changes for correctness, security, scale, tests, spec fit, standards, leanness, and what they break outside the diff. | delegate, review | `/review` |
| Ship | `ship` | Get a verified change reviewed, merged, and released. | ship | `/ship` |
| Learn | `handoff` | Compact a conversation into a document another agent can pick up. | resume |  |
| Learn | `improve` | Turn repeated mistakes into structure and keep the factory's instructions sharp. | improve-factory |  |

## Playbooks

| Playbook | Use when |
|---|---|
| `bug-fix` | a defect, regression, or error to reproduce, root-cause, and fix |
| `build-ticket` | building one vertical slice from a ticket; called by feature and plan |
| `cross-verify` | an adversarial check of a change before it is proposed for merge; called by feature, build-ticket, and refactor |
| `delegate` | tickets that workers will carry out, in parallel or in sequence; called by feature and plan |
| `design-a-run` | no other playbook fits, or the work is large, unusual, or will be reviewed after the human steps away |
| `feature` | new or changed behavior to build |
| `improve-factory` | changing this factory's methods, playbooks, or rules |
| `intake` | new issues, requests, or pull requests need sorting into ready work |
| `investigate` | a question about how something works or why it was built that way, with no change wanted |
| `long-run` | work that runs unattended or repeats until a condition holds |
| `perf` | something is slow or heavy, or a measurable metric must improve |
| `plan` | work that spans several PRs or phases, or too big to hold in one session |
| `prototype` | a design or behavior decision is unclear and cheap to test by building a throwaway |
| `refactor` | the structure should change while behavior stays exactly the same |
| `resume` | continuing earlier work, or stopping work safely |
| `review` | reviewing a diff or PR, your own or someone else's |
| `setup` | first use in a repo, or the tracker, labels, glossary layout, commands, or worker levels change |
| `ship` | opening a PR and getting a verified change merged and released |
| `tool-upgrade` | replacing one dev tool with another, moving a tool across a breaking version, or deciding whether to switch |

## Direct commands

Each runs one method or playbook and nothing else. They exist only for convenience; `factory` reaches everything.

| Command | Runs |
|---|---|
| `/grill` | method `align` |
| `/spec` | method `spec` |
| `/tickets` | method `tickets` |
| `/tdd` | method `tdd` |
| `/diagnose` | method `diagnose` |
| `/review` | method `review` |
| `/ship` | method `ship` |
| `/setup` | playbook `setup` |

## Where things live

| What | Where |
|---|---|
| Project settings | `.msf/project.md` (commands, tracker kind, label mapping, glossary layout, worker levels) |
| Tracker operations | `.msf/tracker.md` |
| Specs and tickets | The tracker. With local files: `.msf/issues/<feature>/` |
| Domain vocabulary and decisions | `GLOSSARY.md` and `docs/adr/`, or as the profile says |
| Plans | `.msf/plans/<slug>.md` |
| Run logs, resume notes, tiering records | `.msf/runs/<date>-<slug>/` |
| Quality bar (optional) | `CONSTRAINTS.md` |
| PR text when there is no forge | `.msf/pr.md` |

## Rules

`boundary-discipline`, `type-system-discipline`, `model-the-domain`, `make-operations-idempotent`, `separate-before-serializing-shared-state`, `sequence-verifiable-units`, `fix-root-causes`, `test-behavior-not-implementation`, `prove-it-works`, `explain-the-number`, `laziness-protocol`, `subtract-before-you-add`, `minimize-reader-load`, `encode-lessons-in-structure`. See [rules.md](rules.md).
