#!/usr/bin/env bash
# Run one eval arm: a task, one msf version, N trials. Each trial is a fresh headless agent session
# in a scratch copy of the task's project, graded afterwards by the task's hidden check.
#
# Usage: evals/run.sh <task-dir> <msf-dir> <arm-label> [trials]
#   task-dir   evals/tasks/NNN-name (holds name, prompt.txt, repo/, check/check.sh)
#   msf-dir    the msf version for this arm (a variant, or an unchanged copy as control). Only the plugin's own
#              folders are copied in (.claude-plugin, skills, hosts, references): evals/, with its hidden checks
#              and solutions, never reaches the agent.
#   arm-label  a neutral label for this arm in the results, e.g. arm-a (never shown to the agent)
#   trials     default 2
#
# Environment:
#   AGENT_BIN        agent command (default: claude). The self-test swaps in a fake.
#   EVAL_CONFIG_DIR  clean agent profile (default: ~/.claude-eval). Log in to it once:
#                    CLAUDE_CONFIG_DIR=~/.claude-eval claude
#   EVAL_RESULTS     results file (default: evals/results/runs.jsonl)
#
# Uses your normal login through the clean profile; no API key. Never pass --bare: it ignores the login.
set -euo pipefail

if [ "$#" -lt 3 ] || [ "$#" -gt 4 ]; then
	sed -n '4,10p' "$0" >&2
	exit 2
fi
task="$(cd "$1" && pwd)"; msf="$(cd "$2" && pwd)"; arm="$3"; trials="${4:-2}"
case "$trials" in ''|*[!0-9]*|0) echo "trials must be a whole number of at least 1, got: $trials" >&2; exit 2;; esac
here="$(cd "$(dirname "$0")" && pwd)"
agent="${AGENT_BIN:-claude}"
config="${EVAL_CONFIG_DIR:-$HOME/.claude-eval}"
results="${EVAL_RESULTS:-$here/results/runs.jsonl}"
for f in name prompt.txt repo check/check.sh; do
	[ -e "$task/$f" ] || { echo "missing $task/$f" >&2; exit 2; }
done
[ -f "$msf/.claude-plugin/plugin.json" ] || { echo "$msf is not an msf checkout (no .claude-plugin/plugin.json)" >&2; exit 2; }
if [ -z "${AGENT_BIN:-}" ] && [ ! -d "$config" ]; then
	echo "no clean profile at $config; log in once with: CLAUDE_CONFIG_DIR=$config claude" >&2
	exit 2
fi
mkdir -p "$(dirname "$results")"
# The agent sees only this copy, at a neutral path: no hidden checks, no solutions, no arm name.
plugin_root="$(mktemp -d)"; plugin="$plugin_root/msf"; mkdir "$plugin"
trap 'chmod -R u+w "$plugin_root"; rm -rf "$plugin_root"' EXIT
for d in .claude-plugin skills hosts references; do
	[ -e "$msf/$d" ] && cp -R "$msf/$d" "$plugin/"
done
chmod -R a-w "$plugin"  # one copy serves every trial: a run must not change what the next one loads
name="$(tr -cd 'a-z0-9-' < "$task/name")"
prompt="$(cat "$task/prompt.txt")"

for i in $(seq 1 "$trials"); do
	work="$(mktemp -d)"
	proj="$work/$name"
	cp -R "$task/repo" "$proj"
	(cd "$proj" && git init -q && git config user.name dev && git config user.email dev@localhost && git add -A && git commit -qm "initial")
	initial_branch="$(git -C "$proj" symbolic-ref --short HEAD)"
	start=$(date +%s)
	set +e
	(cd "$proj" && CLAUDE_CONFIG_DIR="$config" "$agent" -p "$prompt" \
		--plugin-dir "$plugin" \
		--output-format json \
		--permission-mode acceptEdits \
		--allowedTools "Read" "Edit" "Write" "Glob" "Grep" "Skill" \
			"Bash(python3:*)" "Bash(ls:*)" "Bash(cat:*)" "Bash(head:*)" "Bash(tail:*)" "Bash(grep:*)" "Bash(wc:*)" "Bash(cd:*)" \
			"Bash(git status:*)" "Bash(git diff:*)" "Bash(git log:*)" "Bash(git show:*)" "Bash(git add:*)" "Bash(git commit:*)" \
			"Bash(git checkout:*)" "Bash(git switch:*)" "Bash(git branch:*)" "Bash(git restore:*)" "Bash(git stash:*)" \
		> "$work/agent.json" 2> "$work/agent.err")
	agent_exit=$?
	PYTHONDONTWRITEBYTECODE=1 bash "$task/check/check.sh" "$proj" "$task/repo" > "$work/check.txt" 2>&1
	check_exit=$?
	python3 -I -B "$here/lib/process.py" "$proj" "$task/repo" "$initial_branch" "$work/agent.json" "$config" > "$work/process.json" 2> "$work/process.err"
	set -e
	secs=$(( $(date +%s) - start ))
	python3 - "$results" "$(basename "$task")" "$arm" "$i" "$check_exit" "$agent_exit" "$secs" "$work" <<'PY'
import json, sys
results, task, arm, trial, check_exit, agent_exit, secs, work = sys.argv[1:]
meta, harness_error = {}, None
try:
    process = json.load(open(f"{work}/process.json"))
except Exception:
    process = {"error": "process grader failed (see process.err)"}
try:
    meta = json.load(open(f"{work}/agent.json"))
except Exception:
    harness_error = "agent produced no JSON (see agent.err)"
if agent_exit != "0" and not harness_error:
    harness_error = f"agent exited {agent_exit}"
row = {
    "task": task, "arm": arm, "trial": int(trial),
    "pass": check_exit == "0", "agent_exit": int(agent_exit), "seconds": int(secs),
    "session_id": meta.get("session_id"), "cost_usd": meta.get("total_cost_usd"), "turns": meta.get("num_turns"),
    "harness_error": harness_error, "workdir": work,
    "process": process,
}
open(results, "a").write(json.dumps(row) + "\n")
verdict = "HARNESS ERROR: " + harness_error if harness_error else ("PASS" if row["pass"] else "FAIL")
print(f"{task} {arm} trial {trial}: {verdict} ({secs}s) -> {work}")
PY
done
