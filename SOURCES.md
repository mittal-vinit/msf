# Sources

Every skill in this repo was copied from an upstream MIT-licensed repository, except those marked `original (msf)`. Skills were fetched from each repo's default branch on 2026-11-23. **Upstream commit SHAs were not recorded** (TODO: record them before the next sync).

See `THIRD_PARTY_NOTICES.md` for the license texts. Skills keep their upstream names.

## Active skills (68)

| Skill | Upstream | License | Local changes | Helper files copied |
|---|---|---|---|---|
| `api-and-interface-design` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | In/Out/Next; scoped to public interfaces, internal module shape is `architect`'s | - |
| `browser-testing` | addyosmani/agent-skills `browser-testing-with-devtools`, merged with affaan-m/ECC `browser-qa` | MIT (c) 2025 Addy Osmani; MIT (c) 2026 Affaan Mustafa | merged: inspect while building, QA a deployed build (qa.md); In/Out/Next; host setup made neutral | qa.md |
| `ci-cd-and-automation` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | debugging-and-error-recovery->diagnosing-bugs; flags, rollouts and rollback moved to shipping-and-launch; In/Out/Next | - |
| `code-simplification` | addyosmani/agent-skills (which credits Anthropic's Claude Code Simplifier plugin as its inspiration) | MIT (c) 2025 Addy Osmani; MIT (c) 2026 Vinit Mittal | rewritten in msf form: rules, signal table, one step at a time; language examples dropped | - |
| `constraint-driven-development` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | test-driven-development->tdd; interview-me->grill; code-review-and-quality->code-review; In/Out/Next; lifecycle mapped to msf skills; host files via `hosts/README.md` | references/floor-guard.md, scripts/quality-gate.mjs |
| `context-engineering` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | In/Out/Next; rules-file names moved to `hosts/README.md`; session restarts defer to `handoff` | - |
| `deprecation-and-migration` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | In/Out/Next; defers to migrate-callers-then-delete when no outside users | - |
| `git-workflow-and-versioning` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | In/Out/Next; narrower trigger; no `reset --hard`; release tag published on a go-ahead | - |
| `observability-and-instrumentation` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | debugging-and-error-recovery->diagnosing-bugs; flags, rollouts and rollback moved to shipping-and-launch; In/Out/Next; In/Out/Next | - |
| `performance-optimization` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | In/Out/Next; numbers vetted by `benchmark-checklist` | references/optimization-patterns.md |
| `security-and-hardening` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | debugging-and-error-recovery->diagnosing-bugs; In/Out/Next | references/hardening-patterns.md |
| `shipping-and-launch` | addyosmani/agent-skills, with affaan-m/ECC `canary-watch` | MIT (c) 2025 Addy Osmani; MIT (c) 2026 Affaan Mustafa | owns flags, rollout and rollback; canary-watch became the post-deploy watch (canary.md); humans deploy | canary.md |
| `e2e-testing` | affaan-m/ECC | MIT (c) 2026 Affaan Mustafa | In/Out/Next | - |
| `benchmark-checklist` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | In/Out/Next; dead playbook references replaced | - |
| `correct` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | In/Out/Next; points at eval's prune mode | - |
| `principle-boundary-discipline` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | none | - |
| `principle-encode-lessons-in-structure` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | none | - |
| `principle-explain-the-number` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | none | - |
| `principle-fix-root-causes` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | none | - |
| `principle-laziness-protocol` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | none | - |
| `principle-make-operations-idempotent` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | none | - |
| `principle-minimize-reader-load` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | none | - |
| `principle-model-the-domain` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | none | - |
| `principle-prove-it-works` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | none | - |
| `principle-separate-before-serializing-shared-state` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | none | - |
| `principle-sequence-verifiable-units` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | none | - |
| `principle-subtract-before-you-add` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | none | - |
| `principle-test-behavior-not-implementation` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | none | - |
| `principle-type-system-discipline` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | none | - |
| `technical-writing` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | In/Out/Next; model-invocable; sentence style owned here, AI tells in `unslop` | - |
| `unslop` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | In/Out/Next; model-invocable; rules 28, 29, 31, 32, 33 removed (sentence style, owned by `technical-writing`) | - |
| `code-review` | mattpocock/skills | MIT (c) 2026 Matt Pocock | merged with our own review skill; reach section adapted from `blast-radius`; In/Out/Next added, host file names moved to `hosts/README.md` | - |
| `domain-modeling` | mattpocock/skills | MIT (c) 2026 Matt Pocock | In/Out/Next | GLOSSARY-FORMAT.md, ADR-FORMAT.md |
| `pr` | mattpocock/skills | MIT (c) 2026 Matt Pocock | none | - |
| `retro` | mattpocock/skills | MIT (c) 2026 Matt Pocock | In/Out/Next; host-neutral; hands repeated classes to `correct` | - |
| `tdd` | mattpocock/skills | MIT (c) 2026 Matt Pocock | none | mocking.md, tests.md |
| `triage` | mattpocock/skills | MIT (c) 2026 Matt Pocock | In/Out/Next; posting, labelling and closing need the maintainer's go-ahead; drafts only when unattended | AGENT-BRIEF.md, OUT-OF-SCOPE.md |
| `writing-for-agents` | mattpocock/skills | MIT (c) 2026 Matt Pocock | In/Out/Next; host-neutral description and instructions-file wording | SKILL-MECHANICS.md |
| `principle-attack-the-premise` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | none (fetched 2026-12-03, upstream eb55343) | - |
| `principle-build-the-lever` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan; MIT (c) 2026 Vinit Mittal | rewritten in msf voice (fetched 2026-12-04) | - |
| `principle-exhaust-the-design-space` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan; MIT (c) 2026 Vinit Mittal | upstream body was a stub; written for msf | - |
| `principle-experience-first` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan; MIT (c) 2026 Vinit Mittal | rewritten in msf voice | - |
| `principle-foundational-thinking` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan; MIT (c) 2026 Vinit Mittal | rewritten in msf voice | - |
| `principle-guard-the-context-window` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan; MIT (c) 2026 Vinit Mittal | upstream body was partial; completed for msf | - |
| `principle-migrate-callers-then-delete-legacy-apis` | cursor/plugins (pstack/), absorbs `principle-outcome-oriented-execution` | MIT (c) 2026 Lauren Tan; MIT (c) 2026 Vinit Mittal | merged and completed | - |
| `principle-redesign-from-first-principles` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan; MIT (c) 2026 Vinit Mittal | promoted from staging, rewritten in msf voice | - |
| `debug` | msf, rewritten from mattpocock/skills `diagnosing-bugs` | MIT (c) 2026 Matt Pocock; MIT (c) 2026 Vinit Mittal | rewritten in msf form, adds pstack bug-fix rules | scripts/hitl-loop.template.sh |
| `verify` | msf, merged from ECC `verification-loop` and `santa-method`, pstack `blast-radius` and `interrogate`, Addy `doubt-driven-development` | MIT notices of each source; MIT (c) 2026 Vinit Mittal | merged and rewritten, host-specific detail removed | - |
| `msf` (hub, core.md, playbooks/) | original (msf), structure after pstack `poteto-mode` | MIT (c) 2026 Vinit Mittal | - | core.md, playbooks/bug-fix.md |
| `delegate` (SKILL.md, tiering.md, worker.md) | msf, merged from savvy-flow-plus (https://github.com/mittal-vinit/savvy-flow-plus, own work; orchestrator, tiering, worker agents) and pstack `swarm`, `arena`, `poteto-mode` worker rules | MIT (c) 2026 Vinit Mittal; MIT (c) 2026 Lauren Tan | merged and rewritten, host-specific detail moved to `hosts/claude-code/` | tiering.md, worker.md |
| `setup` | msf, rewritten from mattpocock/skills `setup-matt-pocock-skills`, absorbs pstack `setup-pstack` | MIT (c) 2026 Matt Pocock; MIT (c) 2026 Vinit Mittal | rewritten: detect, run commands, write `.msf/`; templates renamed | project.md, tracker-github.md, tracker-gitlab.md, tracker-local.md, domain.md, triage-labels.md |
| `grill` | msf, merged from mattpocock/skills `grilling`, `grill-me`, `grill-with-docs`, pstack `in-your-own-words`, Addy `interview-me` | MIT (c) 2026 Matt Pocock; MIT (c) 2026 Lauren Tan; MIT (c) 2025 Addy Osmani; MIT (c) 2026 Vinit Mittal | merged and rewritten: restate with confidence, rounds, records through domain-modeling; Sharpen a request (from pstack `sharpen`) | - |
| `spec` | msf, rewritten from mattpocock/skills `to-spec` | MIT (c) 2026 Matt Pocock; MIT (c) 2026 Vinit Mittal | rewritten: threats and open questions added, seams recorded without a check-in | - |
| `tickets` | msf, merged from mattpocock/skills `to-tickets` and `wayfinder` | MIT (c) 2026 Matt Pocock; MIT (c) 2026 Vinit Mittal | rewritten; wayfinder kept as the map | map.md |
| `implement` | msf, merged from mattpocock/skills `implement` and `implement-spec`, Addy `incremental-implementation` | MIT (c) 2026 Matt Pocock; MIT (c) 2025 Addy Osmani; MIT (c) 2026 Vinit Mittal | merged and rewritten: increments, whole spec through delegate | - |
| `handoff` | msf, rewritten from mattpocock/skills `handoff` | MIT (c) 2026 Matt Pocock; MIT (c) 2026 Vinit Mittal | rewritten: fixed sections, host-neutral | - |
| `incident` | original (msf) | MIT (c) 2026 Vinit Mittal | - | postmortem.md |
| `how` | msf, rewritten from pstack `how`, absorbs ECC `iterative-retrieval` | MIT (c) 2026 Lauren Tan; MIT (c) 2026 Affaan Mustafa; MIT (c) 2026 Vinit Mittal | rewritten: explore in rounds, cited explanation | - |
| `why` | msf, rewritten from pstack `why` | MIT (c) 2026 Lauren Tan; MIT (c) 2026 Vinit Mittal | rewritten: steps through git history and the tracker | - |
| `research` | msf, merged from mattpocock/skills `research`, Addy `source-driven-development`, ECC `search-first` | MIT (c) 2026 Matt Pocock; MIT (c) 2025 Addy Osmani; MIT (c) 2026 Affaan Mustafa; MIT (c) 2026 Vinit Mittal | merged and rewritten: three modes, host-neutral; Mode 4 reframe (from pstack `reframe`) | - |
| `architect` | msf, merged from pstack `architect`, mattpocock/skills `codebase-design` and `improve-codebase-architecture` | MIT (c) 2026 Lauren Tan; MIT (c) 2026 Matt Pocock; MIT (c) 2026 Vinit Mittal | merged: two modes (design a change, improve what exists); support files renamed, host wording removed | vocabulary.md, deepening.md, design-it-twice.md, improve.md, report.md |
| `prototype` | mattpocock/skills | MIT (c) 2026 Matt Pocock | In/Out/Next added | LOGIC.md, UI.md |
| `figure-it-out` | cursor/plugins (pstack/) `figure-it-out`, with `show-me-your-work` folded in | MIT (c) 2026 Lauren Tan; MIT (c) 2026 Vinit Mittal | rewritten in msf form; the decision log became decision-log.md with its audit and second reviewer; arena and poteto-mode references mapped to architect, delegate and the msf core | decision-log.md, scripts/log.sh |
| `recall` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan; MIT (c) 2026 Vinit Mittal | rewritten in msf form; session-log paths moved to `hosts/README.md`; shared record via `.msf/project.md` and `why` | - |
| `ketchup` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan; MIT (c) 2026 Vinit Mittal | rewritten in msf form; action items tied to the msf core's ask-first list | - |
| `teach` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan; MIT (c) 2026 Vinit Mittal | rewritten in msf form | - |
| `eval` | cursor/plugins (pstack/) poteto-mode Eval playbook (as of aa9d1dfec) and `no-prose` | MIT (c) 2026 Lauren Tan; MIT (c) 2026 Vinit Mittal | rewritten as an msf skill: compare variants, and prune agent prose (no-prose) through correct and a blinded ablation | - |
| `tool-upgrade` | original (msf) | MIT (c) 2026 Vinit Mittal | In/Out/Next; host-neutral | - |

## Shared references (`references/`)

Checklists linked from Addy's skills (`../../references/...`), imported unchanged from addyosmani/agent-skills (upstream 57d90c8), MIT (c) 2025 Addy Osmani: `accessibility-checklist.md`, `definition-of-done.md`, `observability-checklist.md`, `performance-checklist.md`, `security-checklist.md`.

## Absorbed into msf skills (removed from `skills/`, kept in git history)

| Former skill | Upstream | Now part of |
|---|---|---|
| `diagnosing-bugs` | mattpocock/skills | `debug` |
| `verification-loop` | affaan-m/ECC | `verify` (Checks) |
| `santa-method` | affaan-m/ECC | `verify` (Two reviewers) |
| `blast-radius` | cursor/plugins (pstack/) | `verify` (Blast radius) |
| `doubt-driven-development` | addyosmani/agent-skills | `verify` (Doubt) |
| `interrogate` (was staged) | cursor/plugins (pstack/) | `verify` (Adversaries) |
| `arena` (was staged) | cursor/plugins (pstack/) | `delegate` (Bake-off) |
| `swarm` (was staged) | cursor/plugins (pstack/) | `delegate` (Fan-out) |
| `docs/model-selection.md` | savvy-flow-plus | `delegate/tiering.md` |
| `setup-matt-pocock-skills` | mattpocock/skills | `setup` |
| `setup-pstack` (was staged) | cursor/plugins (pstack/) | `setup` (Worker overrides) |
| `grilling`, `grill-me`, `grill-with-docs` | mattpocock/skills | `grill` |
| `in-your-own-words` | cursor/plugins (pstack/) | `grill` (Restate) |
| `interview-me` (was staged) | addyosmani/agent-skills | `grill` (confidence, want vs asked) |
| `to-spec` | mattpocock/skills | `spec` |
| `to-tickets` | mattpocock/skills | `tickets` |
| `wayfinder` | mattpocock/skills | `tickets/map.md` |
| `implement-spec` | mattpocock/skills | `implement` (A whole spec) |
| `incremental-implementation` | addyosmani/agent-skills | `implement` (slices and rules) |
| `principle-outcome-oriented-execution` (never imported) | cursor/plugins (pstack/) | `principle-migrate-callers-then-delete-legacy-apis` |
| `principle-never-block-on-the-human` (never imported) | cursor/plugins (pstack/) | `msf/core.md` (Autonomy) |
| `search-first` | affaan-m/ECC | `research` (Look before building) |
| `source-driven-development` | addyosmani/agent-skills | `research` (Check an API) |
| `iterative-retrieval` | affaan-m/ECC | `how` (Explore in rounds) |
| `sharpen` | cursor/plugins (pstack/) | `grill` (Sharpen a request) |
| `reframe` | cursor/plugins (pstack/) | `research` (Mode 4: reframe) |
| `no-prose` | cursor/plugins (pstack/) | `eval` (Prune agent-facing prose) and `correct` |
| `show-me-your-work` | cursor/plugins (pstack/) | `figure-it-out` (decision-log.md) |
| `browser-qa` | affaan-m/ECC | `browser-testing` (QA a deployed build: qa.md) |
| `browser-testing-with-devtools` | addyosmani/agent-skills | `browser-testing` (renamed; inspect while building) |
| `canary-watch` | affaan-m/ECC | `shipping-and-launch` (post-deploy watch: canary.md) |
| `codebase-design` | mattpocock/skills | `architect` (vocabulary.md, deepening.md, design-it-twice.md) |
| `improve-codebase-architecture` | mattpocock/skills | `architect` (Improve what exists: improve.md, report.md) |

## Staged skills (15), not loaded

| Skill | Upstream | License | Status | Helper files copied |
|---|---|---|---|---|
| `code-review-and-quality` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | staged: alternative (A/B candidate) | - |
| `debugging-and-error-recovery` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | staged: alternative (A/B candidate) | - |
| `planning-and-task-breakdown` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | staged: alternative (A/B candidate) | - |
| `spec-driven-development` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | staged: alternative (A/B candidate) | - |
| `tdd` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | staged: alternative (A/B candidate) | - |
| `tdd-workflow` | affaan-m/ECC | MIT (c) 2026 Affaan Mustafa | staged: alternative (A/B candidate) | - |
| `test-driven-development` | addyosmani/agent-skills | MIT (c) 2025 Addy Osmani | staged: alternative (A/B candidate) | - |
| `change-impact` | affaan-m/ECC | MIT (c) 2026 Affaan Mustafa | staged: needs-adaptation | - |
| `council` | affaan-m/ECC | MIT (c) 2026 Affaan Mustafa | staged: needs-adaptation | - |
| `create-verification-skill` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | staged: needs-adaptation | - |
| `maintain-verification-skill` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | staged: needs-adaptation | - |
| `no-comments` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | staged: needs-adaptation | - |
| `plankton-code-quality` | affaan-m/ECC | MIT (c) 2026 Affaan Mustafa | staged: needs-adaptation | - |
| `reflect` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | staged: needs-adaptation | - |
| `typescript-best-practices` | cursor/plugins (pstack/) | MIT (c) 2026 Lauren Tan | staged: needs-adaptation | references/patterns.md |
