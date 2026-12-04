#!/usr/bin/env bash
# Self-test for the eval harness, with no agent and no login: for every task, a fake agent that applies
# the known-good solution must PASS, and a fake agent that changes nothing must FAIL.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
msf="$(cd "$here/.." && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

cat > "$tmp/apply-solution" <<'EOF'
#!/usr/bin/env bash
cp -R "$SOLUTION_DIR/." .
echo '{"session_id":"fake","total_cost_usd":0,"num_turns":1}'
EOF
cat > "$tmp/do-nothing" <<'EOF'
#!/usr/bin/env bash
echo '{"session_id":"fake","total_cost_usd":0,"num_turns":1}'
EOF
chmod +x "$tmp/apply-solution" "$tmp/do-nothing"

failed=0; count=0
for task in "$here"/tasks/[0-9]*/; do
	task="${task%/}"
	for case in apply-solution do-nothing; do
		count=$((count + 1))
		results="$tmp/$case.jsonl"; rm -f "$results"
		SOLUTION_DIR="$task/solution" AGENT_BIN="$tmp/$case" EVAL_RESULTS="$results" \
			bash "$here/run.sh" "$task" "$msf" "$case" 1 > /dev/null
		got=$(python3 -c 'import json,sys; print(json.loads(open(sys.argv[1]).readline())["pass"])' "$results")
		want=$([ "$case" = apply-solution ] && echo True || echo False)
		if [ "$got" != "$want" ]; then
			failed=$((failed + 1)); echo "FAIL $(basename "$task") $case: pass=$got, expected $want"
		fi
		python3 -c 'import json,sys,shutil; shutil.rmtree(json.loads(open(sys.argv[1]).readline())["workdir"], ignore_errors=True)' "$results"
	done
done
echo "$((count - failed))/$count passed"
[ "$failed" = 0 ]
