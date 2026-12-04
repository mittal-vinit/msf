#!/usr/bin/env python3
"""Pass rate per task and arm from evals/results/runs.jsonl (or the file given)."""
import collections, json, os, sys

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "runs.jsonl")
rows = [json.loads(line) for line in open(path) if line.strip()]
errors = [r for r in rows if r.get("harness_error")]
rows = [r for r in rows if not r.get("harness_error")]
cells = collections.defaultdict(list)
for r in rows:
    cells[(r["task"], r["arm"])].append(r)
print(f"{'task':28} {'arm':12} {'pass':>7} {'median s':>9} {'cost $':>8}")
for (task, arm), rs in sorted(cells.items()):
    secs = sorted(r["seconds"] for r in rs)
    cost = sum(r.get("cost_usd") or 0 for r in rs)
    print(f"{task:28} {arm:12} {sum(r['pass'] for r in rs):>3}/{len(rs):<3} {secs[len(secs)//2]:>9} {cost:>8.2f}")
for r in errors:
    print(f"not counted: {r['task']} {r['arm']} trial {r['trial']}: {r['harness_error']} ({r['workdir']})")
print("\nA gap of one run in a handful is noise, not a result: run more trials before calling it.")
