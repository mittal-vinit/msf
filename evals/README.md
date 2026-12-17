# Evals: how msf gets better

Skills are prompts, so "training" means: run real tasks, find where the factory fails, change one skill, re-run, and keep the change only if the numbers improve.

Each single experiment (a variant against a control) follows the **eval** skill (`skills/eval/SKILL.md`): preregistered, blinded, checks first. The tasks below are its cells, and the baseline below is its control arm.

## Run an eval

No API key: the runs use your normal login through a separate, clean profile.

1. **Once:** make the clean profile and log in to it, so your own settings, hooks and installed plugins cannot leak into the runs:
   `CLAUDE_CONFIG_DIR=~/.claude-eval claude` (log in, then exit).
2. **Make the two versions** to compare, as two msf folders with neutral names (the names are kept from the agent anyway). The control is an unchanged copy; the variant has the one change under test. For example, msf without the principles:
   ```bash
   git worktree add --detach /tmp/msf-a main
   git worktree add --detach /tmp/msf-b main && rm -rf /tmp/msf-b/skills/principle-*
   ```
   Never point a run at the checkout you work in. A removal like this one cannot be hidden from the agent (it can see the skills are missing); blinding still keeps it from knowing it is being compared.
3. **Run each version on each task**, 2 trials or more (each trial is one full agent session and uses your plan's usage):
   ```bash
   for t in evals/tasks/[0-9]*/; do
     evals/run.sh "$t" /tmp/msf-a arm-a 2
     evals/run.sh "$t" /tmp/msf-b arm-b 2
   done
   python3 evals/summarize.py
   ```
   Keep which arm is which out of anything a judge reads.
4. **Or just ask** in a Claude Code session: "Use the eval skill to compare msf with and without the principles on the evals tasks." It follows the same steps, plus the blinding and session checks in `skills/eval/SKILL.md`.

Each run's folder (in `runs.jsonl`) holds the finished project, the agent's output and the check result. The agent runs as you, with edits, `python3`, read-only shell tools and local git (add, commit, branch, checkout, restore, stash; never push) allowed inside its scratch folder, and the grader runs the code it wrote. That is not a sandbox: `python3` can read anything your user can, including the clean profile's login, and reach the network. Run only tasks you trust, or run the whole thing in a container or as a separate OS user. The agent gets only the plugin's own folders, read-only (never `evals/`), so the hidden checks and solutions are out of its normal reach; with `python3` it could still open them by path, so this keeps an honest agent blind, not a determined one. Each test file is graded in a child process that must report every test as run, so code that exits or crashes cannot pass. A run that fails to start is marked a harness error and left out of the tally, not counted as a task failure.

`bash evals/selftest.sh` checks the harness without an agent: each task's known-good solution must pass and an untouched project must fail. CI runs it.

## Add a task

Copy `tasks/_template.md` into a new `tasks/NNN-name/task.md`, and add next to it: `name` (the project folder name the agent sees, project-shaped), `prompt.txt` (what a user would type), `repo/` (the starting project), `check/check.sh <project> <original-repo>` (hidden from the agent; exit 0 = pass), and `solution/` (one known-good version, for the self-test). Nothing the agent sees may say eval, test harness, judge, rubric or score.

## The loop
1. Keep a fixed set of 10-20 tasks in `evals/tasks/` (nine now; see Add a task). Each new task hides a trap a skill exists to catch, and is proven to fail the tempting wrong fix, not only the untouched project. Mix: small bug, feature, risky migration, perf issue, security-sensitive change, ambiguous request.
2. Run the whole funnel on each task with the current `skills/`. Record a baseline in `evals/results/YYYY-MM-DD-baseline.md`.
3. Change **one** skill.
4. Re-run the same tasks. Compare.
5. Keep, revert, or iterate. Note the decision in the results file.

## What to record per task

Each run records, in `runs.jsonl`:
- **Outcome:** the hidden check's pass or fail, time, turns and cost.
- **Process** (`lib/process.py`, from the project's git history, files and session log): commits, whether a test-only commit came before the first code commit, whether it committed on the default branch, uncommitted changes, lines added and removed, tests added, `[DEBUG-` leftovers, whether the final reply mentions assumptions, and which msf skills the agent opened or invoked.

`summarize.py` prints both per task and arm. Record by hand in the results file:
- Reached merge-ready? (pass/fail) and at which stage it was first rejected
- Human interventions (count, and at which gate)
- Tokens and wall-clock time
- Defects found after merge (30-day follow-up)
- For A/B: which variant, and a one-line reason

## Good first experiments
- `verify` depth: checks and blast radius only vs adding doubt, on the same tasks
- With and without the principle skills (do they change diffs or just add context cost?)
