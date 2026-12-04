# Porting notes

## Principles
- Copy whole skill folders (SKILL.md plus helper files), not just SKILL.md.
- Keep upstream skill names so cross-references stay valid. A `msf-` prefix is a later, mechanical rename.
- Only host-agnostic skills are active. Anything tied to one host or an external tool is staged.
- One skill per job. Overlapping upstream skills are staged as alternatives for A/B evals.

## Edits made to upstream text
- Addy skills: references to `test-driven-development` -> `tdd`; `debugging-and-error-recovery` -> `diagnosing-bugs` (now `debug`); `interview-me` -> `grilling` (now `grill`). In `constraint-driven-development` and `doubt-driven-development` only, `code-review-and-quality` -> `code-review`.
- pstack `how`: "Task subagent with `subagent_type: generalPurpose`" -> a generic read-only subagent.
- Everything else is unmodified. `SOURCES.md` lists exactly which skills changed.

## msf rewrites (v0.3, bug-fix slice)
- `debug`: Matt Pocock's `diagnosing-bugs`, rewritten in msf form (In/Out/Next), plus three pstack rules: reproduce on the user's surface yourself, seed hypotheses with regression history, revert what a refuted hypothesis motivated (and `attack-the-premise` after two failed fixes).
- `verify`: one owner for "try to break it". Merges ECC `verification-loop` (Checks, target acceptance), pstack `blast-radius` (Blast radius, proof levels), Addy `doubt-driven-development` (Doubt), ECC `santa-method` (Two reviewers) and pstack `interrogate` (Adversaries). Host-specific detail (named CLIs, Agent tool pseudocode) removed. An external AI tool is used only with the user's yes for that run.
- `msf` hub and `core.md`: msf's own. The structure follows pstack's `poteto-mode` (trigger map, principle index, playbooks). The bug-fix playbook adapts pstack's.
- The four absorbed skills were deleted from `skills/`. Git history keeps them.

## msf rewrites (v0.4, delegate slice)
- `delegate`: the lead-and-workers flow from savvy-flow-plus (brief first, six-signal tiering, five roles with their own rules, adversarial review, defect-type escalation, two-return cap, tiering-accuracy line), plus pstack's `swarm` (Fan-out), `arena` (Bake-off) and `poteto-mode` worker rules (never ask the human, no gates above the brief's bar, fresh worker for every retry). Generic model classes (small, standard, strong, top) and effort levels replace product names; `hosts/claude-code/map.md` maps them.
- Worker rules live once, in `skills/delegate/worker.md`. Every brief's first line points to it, so any host's subagents get them. The Claude Code agent files under `hosts/claude-code/agents/` carry only the role's model, effort and a fallback.
- Left out: savvy's greenfield flow (SPEC, PLAN, CLAUDE.md, filemap), which belongs to the coming `setup` and spec work and must not create a plan file beside the tracker; savvy's progress-bar tool, which is specific to one host.
- `delegate` runs only when it pays. Small tasks stay with the lead.

## msf rewrites (v0.5, setup slice)
- `setup`: replaces Matt Pocock's `setup-matt-pocock-skills` and pstack's `setup-pstack`. It detects instead of interviewing, applies stated defaults, runs each command once so `.msf/project.md` records facts, and lists every default in the PR. Output moved from `docs/agents/` to `.msf/` (a re-run migrates the old files). New: commands with last-run results, runtime sources (for incident work), and Worker overrides for `delegate`, which replace setup-pstack's per-role model rule.
- The tracker, domain and triage-label templates are Matt's, renamed `tracker-*.md`, with the upstream-repo line removed.

## msf rewrites (v0.6, define slice)
- `grill`: one skill for `grilling`, `grill-me`, `grill-with-docs`, `in-your-own-words` and staged `interview-me`. Keeps Matt's design tree and rounds. Adds the restatement with a confidence number and the asked-vs-wanted check from Addy, records terms and ADRs through `domain-modeling` every time, and refuses to answer its own questions when no person is present.
- `spec`: Matt's `to-spec`, with steps that run the threat model from security-and-hardening and contract design from api-and-interface-design (both still own those), and an Open questions section. Seams no longer need a check-in: grill settles them, or the spec states them for review.
- `tickets`: Matt's `to-tickets`, plus `wayfinder` kept whole as `tickets/map.md`. The `wayfinder:` labels stay so existing maps keep working. The approval step stays a human gate, skipped only when the user said to run without check-ins.

## msf rewrites (v0.7, build slice)
- `implement`: one skill for Matt's `implement` and `implement-spec` and Addy's `incremental-implementation`. Keeps Addy's slice orders (vertical, risk first, contract first) and rules (scope, green, safe defaults, revertable), cut to what changes behaviour. A whole spec runs through `delegate` on an integration branch, as `implement-spec` did.
- `handoff`: Matt's, with fixed sections (goal, state, decisions, next steps, skills, open questions) and no host-specific wording. It stays its own skill: passing work to a fresh session is a different job from building.
- Hub: a `feature` playbook joins `bug-fix`, chaining grill, spec, tickets, architect, implement, verify, code-review and pr.

## msf rewrites (v0.8, incident slice)
- `incident`: new, original to msf. Triage, mitigation proposed before the cause is known, read-only evidence from the Runtime sources `setup` records, ranked hypotheses that must explain the affected and unaffected scope, the fix through the bug-fix playbook, canary-watch on the release, and a blameless postmortem whose lessons become checks through `correct`. Mitigations count as deploys and messages stay drafts, as the msf core requires.

## msf rewrites (v0.9, principles slice)
- Seven pstack principles join the hub's index: `build-the-lever`, `exhaust-the-design-space`, `experience-first`, `foundational-thinking`, `guard-the-context-window`, `migrate-callers-then-delete-legacy-apis`, `redesign-from-first-principles` (promoted from staging). Each is rewritten in msf's voice and points at msf skills. Upstream `exhaust-the-design-space` and `guard-the-context-window` were partial, so their bodies are msf's own.
- `outcome-oriented-execution` folds into `migrate-callers-then-delete-legacy-apis`: both say converge on the end state, and breakage is allowed only on one integration branch, matching `implement` and `tickets`.
- `never-block-on-the-human` is not imported: the msf core's Autonomy rules already say it, with the ask-first list.

## msf rewrites (v0.10, validator slice)
- `scripts/check_skills.py` now checks every Markdown file under `skills/`, not only `SKILL.md`: relative links, backticked `../` paths, references to retired skills written as `name` or **name** (read from the Absorbed table in `SOURCES.md`; plain prose is not checked), anchors of links, and skill names after "run", "follow", "use", "apply", "see" and "through". Reworked skills must have all of In, Out and Next and name no host product or model; skills not yet reworked get one summary warning instead. The hub's principle index must list exactly the `skills/principle-*` folders.
- `scripts/test_check_skills.py` plants each mistake in a temporary tree and checks it fails.
- The new checks found Addy's skills linking to a `references/` folder that was never imported. The five checklists they use are now at `references/`, unchanged.

## msf rewrites (v0.11, understand slice)
- `research`: one owner for facts from outside the repo, in three modes. Answer a question (Matt's `research`), check an API against the docs for the project's version (Addy's `source-driven-development`: source order, untrusted fetched content, cite or mark unverified), and look before building (ECC's `search-first`: repo first, then the ecosystem, then adopt, extend, compose or build). Where docs and existing code disagree, it follows the project's convention and puts the documented alternative in the PR instead of stopping to ask.
- `how`: host-neutral (no named subagent type), explores in at most three rounds (from ECC's `iterative-retrieval`), and cites `path:line` for every claim.
- `why`: concrete steps through `git log -S`, blame, PRs, issues and ADRs, with inferences marked.

## msf rewrites (v0.12, design slice)
- `architect`: one skill with two modes. Design a change (pstack's `architect`: trace, sketch two shapes, pick, stay in the loop) and improve what exists (Matt's `improve-codebase-architecture`: hot spots, friction walk, ranked HTML report, grill the pick). Matt's `codebase-design` becomes its `vocabulary.md`, `deepening.md` and `design-it-twice.md`, which other skills read by path. Plain language such as "improve the architecture of this codebase" now reaches it, since `architect` is model-invocable; the old improve command was user-only. Picking a refactor stays a human gate; unattended runs stop at the report.
- `prototype` stays its own skill (grill, the map and two principles call it), with In/Out/Next added.

## msf rewrites (v0.13, review slice)
- `code-review`: output format unchanged. In/Out/Next added; standards sources now read "AGENTS.md and the instruction files and rule folders in `hosts/README.md`" instead of naming hosts, and that table is new in `hosts/README.md`.
- `code-simplification`: Addy's skill cut to its rules, signal table and one-step-at-a-time loop, pointing at `why`, `laziness-protocol`, `minimize-reader-load` and `build-the-lever`. The TypeScript, Python and React examples are dropped.

## msf rewrites (v0.14, ship slice)
- `shipping-and-launch` owns feature flags, staged rollout, thresholds and the rollback plan, and absorbs ECC's `canary-watch` (now the post-deploy watch in `shipping-and-launch`) as its read-only post-deploy watch (`canary.md`). It states who does what: the agent prepares and watches; a human deploys, flips flags and rolls back. Webhook alerts count as messages to people.
- `ci-cd-and-automation` drops its own copies of flags, staged rollouts and rollback and points to `shipping-and-launch`; the pipeline keeps the deploy, rollback and post-deploy jobs.
- `browser-testing` merges Addy's `browser-testing-with-devtools` (inspect while building) with ECC's `browser-qa` (QA a deployed build, `qa.md`), sharing one set of security boundaries. MCP setup points at the host instead of naming one.
- `e2e-testing` and `deprecation-and-migration` gain In/Out/Next and links to `tdd`, `ci-cd-and-automation` and `migrate-callers-then-delete-legacy-apis`.

## msf rewrites (v0.15, foundation slice)
- `constraint-driven-development`: In/Out/Next. Its lifecycle table now names msf's own stages (implement, verify, code-review, pr) instead of `/build`, `/test`, `/review`, `/ship`; agent folders and instruction files come from `hosts/README.md`.
- `context-engineering`: In/Out/Next. The per-tool rules-file list moved to `hosts/README.md` (now with Codex, Copilot and Windsurf rows); restartable sessions defer to `handoff`; `setup` owns writing the msf block, this skill owns what else goes in and how context is managed during the work.

## msf rewrites (v0.16, writing slice)
- `technical-writing` and `unslop` become model-invocable, so the hub's "prose for people" row and other skills can reach them; both gain In/Out/Next. One owner each: `technical-writing` owns sentence style, `unslop` owns the AI-tell catalog, so unslop's rules 28, 29, 31, 32 and 33 (which restated sentence style) are removed, leaving gaps so cited numbers stay stable.
- `writing-for-agents`: In/Out/Next, a title, and a description and instructions-file wording that name no host.

## msf rewrites (v0.17, learning-loop slice)
- `retro`, `correct`, `triage`, `tool-upgrade`, `benchmark-checklist`, `domain-modeling`: In/Out/Next on each; no skill under `skills/` names a host product any more.
- `retro` finds candidates and hands a repeated mistake class to `correct`, which makes it impossible; session-log locations live in `hosts/README.md`.
- `triage` treats comments, labels and closing as messages to people: shown first, posted on the maintainer's go-ahead, drafts only when unattended.
- `benchmark-checklist` pointed at "Perf issue" and "Hillclimb" playbooks that do not exist; it now points at `debug` and `performance-optimization`.

## msf rewrites (v0.18, last slice)
- `security-and-hardening`, `observability-and-instrumentation`, `performance-optimization` and the `msf` hub gain In/Out/Next.
- `api-and-interface-design` is scoped to interfaces whose callers you cannot change in the same commit; internal module shape belongs to `architect`.
- `git-workflow-and-versioning`: its trigger no longer fires on every code change; `git reset --hard` becomes restoring your own files after `git status`; pushing a release tag needs a go-ahead; a dead pointer to `code-review-and-quality` now points at `implement` and `tickets`.
- The validator now requires In/Out/Next on every skill except principles, and bans host product names in every skill, so a skill cannot slip back.

## msf additions (v0.19, new skills from pstack)
- `figure-it-out`: a third way in, for work neither playbook fits. pstack's `show-me-your-work` is folded in as its `decision-log.md` (TSV log, `scripts/log.sh`, audit against the session, a second reviewer, an Attention section); other long runs can use the log by path.
- `recall`: rebuilds working context from past sessions (located through `hosts/README.md`), live git and tracker state, and the shared record.
- `ketchup`: a read-only catch-up with every decision waiting on the user and a pick for each.
- `teach`: explanation for a person, built on `how` and `why`.
- Not taken: `interrogate` (covered by verify's Doubt and Two reviewers) and `reflect` (covered by retro and correct). `sharpen`, `reframe`, the updated eval playbook and `no-prose` come in the next slice.

## msf additions (v0.20, modes and eval)
- `eval`: pstack's Eval playbook as updated in aa9d1dfec (preregistration, control arm, negative control, ablation, k trials, deterministic checks before a cross-vendor judge, order-swapped pairwise judging, intention-to-treat), plus `no-prose` as its prune mode, which enforces through `correct` before any ablation.
- `grill` gains Sharpen a request (pstack `sharpen`); `research` gains Mode 4, reframe (pstack `reframe`, including its newer step that lists the problems a vague description could be).

## msf additions (v0.21, eval runner)
- `evals/run.sh` runs one eval arm headless through a clean agent profile (no API key), `evals/summarize.py` tallies pass rates, `evals/selftest.sh` proves each task's check passes the known-good solution and fails an untouched project (CI runs it). Two starter tasks: a boundary bug (001) and a small feature (002), each with a hidden check.

## Staged, and why
- `needs-adaptation/`: pstack `create-verification-skill`, `maintain-verification-skill`, `no-comments`, `reflect` (Cursor rules path, Task tool, model slugs, or `.cursor/skills` output path); pstack `typescript-best-practices`; ECC `plankton-code-quality` (external tool), `change-impact` (references skills we have not imported), `council`.
- `alternatives/`: Addy `test-driven-development`, `debugging-and-error-recovery`, `code-review-and-quality`, `interview-me`, `spec-driven-development`, `planning-and-task-breakdown`; ECC `tdd-workflow`; pstack `tdd`.

## Known gaps and follow-ups
- Addy `git-workflow-and-versioning` points at `code-review-and-quality` for change-splitting strategies; that skill is staged, so copy that section across or promote the skill.
- Flow skills read `.msf/` written by `setup`, and run `setup` themselves when it is missing.
- pstack's `poteto-mode` playbooks were not imported.
- Upstream commit SHAs were not recorded (skills were fetched from each repo's default branch). Record them before the next upstream sync.
- Nothing has been evaluated yet. See `evals/README.md`.
