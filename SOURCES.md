# Sources

Everything in `skills/factory/methods/` and `rules.md` was copied from MIT-licensed upstream skills and folded into one structure, except what is marked original (msf). Files were fetched from each repo's default branch on 2026-11-23. **Upstream commit SHAs were not recorded** (TODO: record them before the next sync). License texts are in `THIRD_PARTY_NOTICES.md`.

Text kept from upstream is edited only to rewire references (names of methods and playbooks, the single project profile, the tracker file layout) and to replace front matter. Phase 2 will normalize the text into one house style.

## Provenance (file to upstream skill)

| File under `skills/factory/` | Upstream skill | Upstream repo | License | Local changes |
|---|---|---|---|---|
| `methods/contracts/METHOD.md` | `api-and-interface-design` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | front matter replaced; references rewired |
| `methods/diagnose/METHOD.md` | `diagnosing-bugs` | mattpocock/skills | MIT (c) 2026 Matt Pocock | front matter replaced; references rewired |
| `methods/handoff/METHOD.md` | `handoff` | mattpocock/skills | MIT (c) 2026 Matt Pocock | front matter replaced; references rewired |
| `methods/how/METHOD.md` | `how` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | front matter replaced; references rewired |
| `methods/migrate/METHOD.md` | `deprecation-and-migration` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | front matter replaced; references rewired |
| `methods/prototype/METHOD.md` | `prototype` | mattpocock/skills | MIT (c) 2026 Matt Pocock | front matter replaced; references rewired |
| `methods/review/METHOD.md` | `code-review` | mattpocock/skills | MIT (c) 2026 Matt Pocock | merged with our own review skill; reach section adapted from `blast-radius`; the local version is preserved and only config references were rewired |
| `methods/secure/METHOD.md` | `security-and-hardening` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | front matter replaced; references rewired |
| `methods/simplify/METHOD.md` | `code-simplification` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | front matter replaced; references rewired |
| `methods/spec/METHOD.md` | `to-spec` | mattpocock/skills | MIT (c) 2026 Matt Pocock | front matter replaced; references rewired |
| `methods/triage/METHOD.md` | `triage` | mattpocock/skills | MIT (c) 2026 Matt Pocock | front matter replaced; references rewired |
| `methods/why/METHOD.md` | `why` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | front matter replaced; references rewired |
| `methods/align/interview/GUIDE.md` | `grilling` | mattpocock/skills | MIT (c) 2026 Matt Pocock | front matter removed; references rewired |
| `methods/align/glossary-and-adrs/GUIDE.md` | `domain-modeling` | mattpocock/skills | MIT (c) 2026 Matt Pocock | front matter removed; references rewired |
| `methods/align/restate/GUIDE.md` | `in-your-own-words` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | front matter removed; references rewired |
| `methods/attack/two-reviewers/GUIDE.md` | `santa-method` | affaan-m/ECC | MIT (c) 2026 Affaan Mustafa | front matter removed; references rewired |
| `methods/attack/doubt/GUIDE.md` | `doubt-driven-development` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | front matter removed; references rewired |
| `methods/attack/blast-radius/GUIDE.md` | `blast-radius` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | front matter removed; references rewired |
| `methods/design/two-shapes/GUIDE.md` | `architect` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | front matter removed; references rewired |
| `methods/design/deep-modules/GUIDE.md` | `codebase-design` | mattpocock/skills | MIT (c) 2026 Matt Pocock | front matter removed; references rewired |
| `methods/design/architecture-review/GUIDE.md` | `improve-codebase-architecture` | mattpocock/skills | MIT (c) 2026 Matt Pocock | front matter removed; references rewired |
| `methods/improve/retro/GUIDE.md` | `retro` | mattpocock/skills | MIT (c) 2026 Matt Pocock | front matter removed; references rewired |
| `methods/improve/repeated-mistakes/GUIDE.md` | `correct` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | front matter removed; references rewired |
| `methods/improve/writing-skills/GUIDE.md` | `writing-for-agents` | mattpocock/skills | MIT (c) 2026 Matt Pocock | front matter removed; references rewired |
| `methods/measure/optimize/GUIDE.md` | `performance-optimization` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | front matter removed; references rewired |
| `methods/measure/vet-the-number/GUIDE.md` | `benchmark-checklist` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | front matter removed; references rewired |
| `methods/measure/instrumentation/GUIDE.md` | `observability-and-instrumentation` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | front matter removed; references rewired |
| `methods/prove/browser/GUIDE.md` | `browser-testing-with-devtools` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | front matter removed; references rewired |
| `methods/prove/end-to-end/GUIDE.md` | `e2e-testing` | affaan-m/ECC | MIT (c) 2026 Affaan Mustafa | front matter removed; references rewired |
| `methods/prove/post-deploy-checks/GUIDE.md` | `browser-qa` | affaan-m/ECC | MIT (c) 2026 Affaan Mustafa | front matter removed; references rewired |
| `methods/prove/mechanical-gates/GUIDE.md` | `verification-loop` | affaan-m/ECC | MIT (c) 2026 Affaan Mustafa | front matter removed; references rewired |
| `methods/research/cited-note/GUIDE.md` | `research` | mattpocock/skills | MIT (c) 2026 Matt Pocock | local edit preserved: background agent sized by worker levels (the original linked a model-selection doc) |
| `methods/research/existing-tools/GUIDE.md` | `search-first` | affaan-m/ECC | MIT (c) 2026 Affaan Mustafa | front matter removed; references rewired |
| `methods/research/official-docs/GUIDE.md` | `source-driven-development` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | front matter removed; references rewired |
| `methods/setup/quality-bar/GUIDE.md` | `constraint-driven-development` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | front matter removed; references rewired |
| `methods/setup/context/GUIDE.md` | `context-engineering` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | front matter removed; references rewired |
| `methods/ship/pr-body/GUIDE.md` | `pr` | mattpocock/skills | MIT (c) 2026 Matt Pocock | front matter removed; references rewired; structure credit to Dex Horthy (Humanlayer) show-me skill |
| `methods/ship/commits/GUIDE.md` | `git-workflow-and-versioning` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | front matter removed; references rewired |
| `methods/ship/release/GUIDE.md` | `shipping-and-launch` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | front matter removed; references rewired |
| `methods/ship/pipelines/GUIDE.md` | `ci-cd-and-automation` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | front matter removed; references rewired |
| `methods/ship/post-release-watch/GUIDE.md` | `canary-watch` | affaan-m/ECC | MIT (c) 2026 Affaan Mustafa | front matter removed; references rewired |
| `methods/ship/writing/GUIDE.md` | `technical-writing` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | front matter removed; references rewired |
| `methods/ship/unslop/GUIDE.md` | `unslop` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | front matter removed; references rewired |
| `methods/tdd/test-first/GUIDE.md` | `tdd` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | front matter removed; references rewired |
| `methods/tdd/thin-slices/GUIDE.md` | `incremental-implementation` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | front matter removed; references rewired |
| `methods/tickets/cut-tickets/GUIDE.md` | `to-tickets` | mattpocock/skills | MIT (c) 2026 Matt Pocock | front matter removed; references rewired |
| `methods/tickets/big-work/GUIDE.md` | `wayfinder` | mattpocock/skills | MIT (c) 2026 Matt Pocock | front matter removed; references rewired |
| `methods/align/glossary-and-adrs/layout.md` | `setup-matt-pocock-skills` | mattpocock/skills | MIT (c) 2026 Matt Pocock | domain-docs template; names rewired |
| `../../adapters/trackers/github.md` | `setup-matt-pocock-skills` | mattpocock/skills | MIT (c) 2026 Matt Pocock | tracker template; paths and names rewired |
| `../../adapters/trackers/gitlab.md` | `setup-matt-pocock-skills` | mattpocock/skills | MIT (c) 2026 Matt Pocock | tracker template; paths and names rewired |
| `../../adapters/trackers/local.md` | `setup-matt-pocock-skills` | mattpocock/skills | MIT (c) 2026 Matt Pocock | tracker template; paths and names rewired |
| `methods/ship/commits/splitting.md` | `code-review-and-quality` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | the "Change Sizing" section only |
| `rules.md (## boundary-discipline)` | `principle-boundary-discipline` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | merged into one file; references rewired |
| `rules.md (## type-system-discipline)` | `principle-type-system-discipline` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | merged into one file; references rewired |
| `rules.md (## model-the-domain)` | `principle-model-the-domain` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | merged into one file; references rewired |
| `rules.md (## make-operations-idempotent)` | `principle-make-operations-idempotent` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | merged into one file; references rewired |
| `rules.md (## separate-before-serializing-shared-state)` | `principle-separate-before-serializing-shared-state` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | merged into one file; references rewired |
| `rules.md (## sequence-verifiable-units)` | `principle-sequence-verifiable-units` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | merged into one file; references rewired |
| `rules.md (## fix-root-causes)` | `principle-fix-root-causes` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | merged into one file; references rewired |
| `rules.md (## test-behavior-not-implementation)` | `principle-test-behavior-not-implementation` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | merged into one file; references rewired |
| `rules.md (## prove-it-works)` | `principle-prove-it-works` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | merged into one file; references rewired |
| `rules.md (## explain-the-number)` | `principle-explain-the-number` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | merged into one file; references rewired |
| `rules.md (## laziness-protocol)` | `principle-laziness-protocol` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | merged into one file; references rewired |
| `rules.md (## subtract-before-you-add)` | `principle-subtract-before-you-add` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | merged into one file; references rewired |
| `rules.md (## minimize-reader-load)` | `principle-minimize-reader-load` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | merged into one file; references rewired |
| `rules.md (## encode-lessons-in-structure)` | `principle-encode-lessons-in-structure` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | merged into one file; references rewired |

## Superseded (not loaded, kept for reference in `skills-staging/superseded/`)

- `grill-me` (mattpocock/skills): wrapper over align
- `grill-with-docs` (mattpocock/skills): wrapper over align
- `implement` (mattpocock/skills): now the build-ticket or delegate playbook
- `implement-spec` (mattpocock/skills): now the build-ticket or delegate playbook
- `iterative-retrieval` (affaan-m/ECC): niche; unused
- `setup-matt-pocock-skills` (mattpocock/skills): replaced by the setup playbook and the profile

## Staged (not loaded)

| Skill | Status | Upstream |
|---|---|---|
| `arena` | staged: needs-adaptation | cursor/plugins (pstack/) |
| `change-impact` | staged: needs-adaptation | affaan-m/ECC |
| `code-review-and-quality` | staged: alternative (A/B candidate) | addyosmani/agent-skills |
| `council` | staged: needs-adaptation | affaan-m/ECC |
| `create-verification-skill` | staged: needs-adaptation | cursor/plugins (pstack/) |
| `debugging-and-error-recovery` | staged: alternative (A/B candidate) | addyosmani/agent-skills |
| `interrogate` | staged: needs-adaptation | cursor/plugins (pstack/) |
| `interview-me` | staged: alternative (A/B candidate) | addyosmani/agent-skills |
| `maintain-verification-skill` | staged: needs-adaptation | cursor/plugins (pstack/) |
| `no-comments` | staged: needs-adaptation | cursor/plugins (pstack/) |
| `plankton-code-quality` | staged: needs-adaptation | affaan-m/ECC |
| `planning-and-task-breakdown` | staged: alternative (A/B candidate) | addyosmani/agent-skills |
| `principle-redesign-from-first-principles` | staged: needs-adaptation | cursor/plugins (pstack/) |
| `reflect` | staged: needs-adaptation | cursor/plugins (pstack/) |
| `setup-pstack` | staged: needs-adaptation | cursor/plugins (pstack/) |
| `spec-driven-development` | staged: alternative (A/B candidate) | addyosmani/agent-skills |
| `swarm` | staged: needs-adaptation | cursor/plugins (pstack/) |
| `tdd` | staged: alternative (A/B candidate) | cursor/plugins (pstack/) |
| `tdd-workflow` | staged: alternative (A/B candidate) | affaan-m/ECC |
| `test-driven-development` | staged: alternative (A/B candidate) | addyosmani/agent-skills |
| `typescript-best-practices` | staged: needs-adaptation | cursor/plugins (pstack/) |

## Original to msf

Written for this repo, not copied. The playbook idea (route a task to an ordered step list) was inspired by pstack's `poteto-mode`; the delegation scoring and escalation ideas are adapted from the savvy-flow-plus plugin (`mittal-vinit/savvy-flow-plus`, MIT, based on savvy-flow by johnnyvizz, MIT). The text is original.

| Path | What it is |
|---|---|
| `skills/factory/SKILL.md` | Entry-point router |
| `skills/factory/map.md` | Stage, method, playbook, and direct-command map (generated) |
| `skills/factory/capabilities.md` | Capability and role vocabulary with fallbacks |
| `skills/factory/project-profile.md` | Template for `.msf/project.md` |
| `skills/factory/delegation.md` | Delegation reference: scoring, kinds, briefs, reports, escalation |
| `skills/factory/playbooks/*.md` | 19 playbooks and the playbook format. `tool-upgrade` is original (msf), carried over from the standalone skill of that name, with a wrapper for the playbook format |
| `adapters/claude-code.md` (Model selection section) | Original (msf). Folds in the standalone `docs/model-selection.md`, which is removed; the scoring tables live in `delegation.md` |
| `skills/factory/methods/*/METHOD.md` (composites) | Method routers that choose among folded guides |
| `skills/*/SKILL.md` (shims) | Eight direct-command shims |
| `adapters/` | Host adapters and tracker operation sheets (tracker sheets adapted from upstream, see above) |
| `scripts/check_skills.py` | Validator |
