# msf host map: Claude Code

Applies only when you run msf's **delegate** skill. Other orchestration flows keep their own workers.

- Start a worker with the Agent tool. `subagent_type` by role: `msf:worker-light`, `msf:worker-medium`, `msf:worker-careful`, `msf:worker-heavy`, `msf:worker-reserve`. Wide read-only searches: `Explore`.
- Model class → `model`: small = `haiku`, standard = `sonnet`, strong = `opus`, top = `fable`. Pass `model` and `effort` only when they differ from the role's default.
- Effort → `effort`: low, medium, high as named; very high = `xhigh`. Do not pass `effort` with `haiku`. A skill that points here counts as an explicit instruction to set `effort`.
- Each worker that writes gets `isolation: "worktree"`. Use `run_in_background: true` for parallel tasks.
- If `fable` is refused as unavailable, use `opus` at `xhigh` and say so.
- If an `msf:worker-*` type is rejected, the msf agents are not installed: start `general-purpose` workers with the same brief, whose first line still carries worker.md, and say so.
