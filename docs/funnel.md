# The funnel

Each stage has an exit gate. A PR that reaches the end has passed all of them. The methods and playbooks are listed in `skills/factory/map.md`.

The funnel is executed by playbooks: `feature` (large tier) runs `plan`, then `build-ticket` per ticket (by the lead for small tickets, or by workers through `delegate`), then `cross-verify`, then `ship`, with the three human gates inside them. Smaller tasks take shorter paths (`bug-fix`, `refactor`, `perf`, and so on). The router is `skills/factory/SKILL.md`.

| Stage | Methods | Exit gate (reject if...) |
|---|---|---|
| Setup | `setup` (playbook), `setup` guides | No profile, or a recorded command was never checked |
| Discover | `how`, `why`, `research` | Claims not traced to a source, or a new dependency where existing code would do |
| Align | `align` | Open branches remain, or no human confirmation |
| Spec | `spec`, `secure`, `contracts`, `prototype` | No testable stories, no agreed seams, no named trust boundaries |
| Plan | `tickets`, `triage`, `migrate`, `tool-upgrade` (playbook) | A ticket is a horizontal layer, too big for one session, or has no declared blockers. The human approves |
| Build | `design`, `tdd`, `diagnose`, `simplify` | Diff wider than the ticket, a check was weakened, or behavior changed in a simplify commit |
| Prove | `prove`, `measure` | A scenario was not run on the real surface, or a number has no baseline, limiter, or run count |
| Verify | `attack`, `review` | An unresolved proven finding, or a Blocker or High review finding on any axis (correctness, security, scale, tests, spec, standards, lean, reach) |
| Ship | `ship` | No evidence in the PR, no rollback path, oversized change. The human approves the merge |
| Learn | `improve`, `handoff` | A repeated mistake only documented and not enforced |

Not yet filled: multi-model adversarial review and write-time lint (staged in `skills-staging/needs-adaptation/`). The `attack` method covers the verify gate meanwhile.
