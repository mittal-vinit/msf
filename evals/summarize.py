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
print(f"\n{'process':28} {'arm':12} {'test-first':>10} {'committed':>9} {'on default':>10} {'+/- lines':>10} {'assumptions':>11}  skills read (runs)")
for (task, arm), rs in sorted(cells.items()):
    ps = [r.get("process") or {} for r in rs]
    ps = [p for p in ps if "error" not in p]
    if not ps:
        print(f"{task:28} {arm:12} no process data")
        continue
    judged = [p["test_first"] for p in ps if p.get("test_first") is not None]
    lines = sorted(p["lines_added"] + p["lines_removed"] for p in ps)
    read = collections.Counter(s for p in ps for s in (p.get("skills_read") or []))
    print(f"{task:28} {arm:12} {sum(judged):>4}/{len(judged):<5} {sum(p['commits'] > 0 for p in ps):>4}/{len(ps):<4}"
          f" {sum(p['committed_on_default_branch'] for p in ps):>5}/{len(ps):<4} {lines[len(lines)//2]:>10}"
          f" {sum(p['mentions_assumptions'] for p in ps):>6}/{len(ps):<4}  "
          + (", ".join(f"{k} ({v})" for k, v in read.most_common()) or "none"))
for r in errors:
    print(f"not counted: {r['task']} {r['arm']} trial {r['trial']}: {r['harness_error']} ({r['workdir']})")
print("\nA gap of one run in a handful is noise, not a result: run more trials before calling it.")
