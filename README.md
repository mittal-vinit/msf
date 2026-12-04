# msf

A **development factory**: a set of agent skills that turns an idea into a merged PR through gated stages (discover, grill, spec, tickets, implement, test, performance, cross-verify, PR, review, ship), where each stage has an explicit exit gate and a skill that enforces it.

msf is assembled from MIT-licensed skills by Matt Pocock, Addy Osmani, Lauren Tan (pstack) and Affaan Mustafa (ECC), plus our own glue. Provenance for every skill is in [SOURCES.md](SOURCES.md); licenses are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Layout

| Path | What it is |
|---|---|
| `skills/msf/` | **The hub.** `core.md` (always-on rules), `SKILL.md` (moments, principles, playbooks) and `playbooks/`. Start here. |
| `skills/` | **Active** skills (flat, one folder per skill, each with `SKILL.md`). This is what the plugin loads. |
| `hosts/` | Thin adapters that load msf into one agent. Nothing under `skills/` names an agent product. |
| `skills-staging/needs-adaptation/` | Skills we want but that are tied to one host or an external tool (Cursor paths, model slugs, Plankton). Not loaded. |
| `skills-staging/alternatives/` | Upstream skills that overlap an active one (for example Addy's TDD vs Matt's `tdd`). Kept for A/B runs in `evals/`. Not loaded. |
| `docs/funnel.md` | The stages, which skill fills each, and the exit gate for each. |
| `docs/porting-notes.md` | What we changed from upstream, and why. |
| `AGENTS.md` | Rules for agents changing msf itself. |
| `evals/` | The loop for improving skills: a fixed task set, baselines, results. |
| `scripts/check_skills.py` | Validator, run in CI (`.github/workflows/validate.yml`), with its self-test `scripts/test_check_skills.py`. |
| `references/` | Shared checklists that several skills link to. |

## Use it

As a Claude Code plugin:

```
/plugin marketplace add mittal-vinit/msf
/plugin install msf@msf
```

In a target repo, msf runs `setup` on first use: it detects the stack, commands, tracker, domain docs and runtime sources and writes `.msf/project.md`. Most flow skills assume that config.

The plugin loads `skills/msf/core.md` into every session. Describe the task and the hub picks the playbook. For a bug: `debug` -> `tdd` -> `verify` -> `pr`, with a human review of the PR at the end. For any other agent, see [hosts/README.md](hosts/README.md).

Tasks without a playbook yet follow the hub's Moments table and the stage map in [docs/funnel.md](docs/funnel.md).

## Status

v0.17. msf is moving from a collection of copied skills to one line with one owner skill per job, a slice at a time. Done: the hub, `core.md`, the Claude Code adapter, the bug-fix path (`debug`, `tdd`, `verify`, `pr`), `delegate` (lead and tiered workers, fan-out, bake-off) `setup`, the define stages (`grill`, `spec`, `tickets`), the build stage (`implement`, `handoff`, the feature playbook), `incident` (on-call investigation and fix), the full principle set, a validator that enforces the msf rules, the understand stage (`how`, `why`, `research`), the design stage (`architect`, `prototype`), the review stage (`code-review`, `code-simplification`), the foundation (`constraint-driven-development`, `context-engineering`), the writing skills (`technical-writing`, `unslop`, `writing-for-agents`), the learning loop (`retro`, `correct`, `triage`, `tool-upgrade`, `benchmark-checklist`, `domain-modeling`), and the ship stage (`shipping-and-launch`, `ci-cd-and-automation`, `browser-testing`, `e2e-testing`, `deprecation-and-migration`). Next: the remaining stages. Skills not yet reworked keep their upstream names. Nothing has been evaluated end to end yet (see `evals/`).

## Contributing / changing a skill

1. Change one skill at a time.
2. Run `python3 scripts/check_skills.py`.
3. Re-run the eval task set and record the result in `evals/results/`.
4. Update `SOURCES.md` if you copied something new or modified an upstream skill.
