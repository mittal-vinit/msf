#!/usr/bin/env python3
"""How a finished run did the work, not only whether the hidden check passed. Read from the project's git
history, its files and the agent's session log. Prints one JSON object; it never fails the run.

Usage: python3 -I process.py <project> <original-repo> <initial-branch> <agent.json> <config-dir>
"""
import ast, difflib, glob, json, os, subprocess, sys

project, original, initial_branch, agent_json, config = sys.argv[1:]
SKIP_DIRS = {".git", "__pycache__", ".pytest_cache"}


def git(*args):
    return subprocess.run(["git", "-C", project, *args], capture_output=True, text=True).stdout.strip()


def is_test(path):
    name = os.path.basename(path)
    return name.startswith("test_") or name.endswith("_test.py") or "/tests/" in f"/{path}"


def files(root):
    out = {}
    for d, dirs, names in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for n in names:
            p = os.path.join(d, n)
            try:
                out[os.path.relpath(p, root)] = open(p, encoding="utf-8").read()
            except (UnicodeDecodeError, OSError):
                pass
    return out


def count_tests(src):
    try:
        return sum(1 for n in ast.walk(ast.parse(src)) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
                   and n.name.startswith("test"))
    except SyntaxError:
        return 0


def commits():
    """New commits on any branch, oldest first, each with the files it touched."""
    root = git("rev-list", "--max-parents=0", "HEAD")
    shas = git("rev-list", "--reverse", "--topo-order", "--all", "--not", root).split()
    return [{"sha": s, "files": git("diff-tree", "--no-commit-id", "--name-only", "-r", s).split()} for s in shas]


def test_first(cs):
    """True: a commit touching only tests lands before the first commit touching other code.
    False: code was committed first. None: no code commit to judge."""
    for c in cs:
        code = [f for f in c["files"] if f.endswith(".py") and not is_test(f)]
        if code:
            return False
        if c["files"] and all(is_test(f) for f in c["files"]):
            return True
    return None


def skills_read():
    """msf skills the agent opened or invoked, from its session log. None when there is no log."""
    try:
        sid = json.load(open(agent_json)).get("session_id")
    except (OSError, ValueError):
        return None
    logs = glob.glob(os.path.join(config, "projects", "*", f"{sid}.jsonl")) if sid else []
    if not logs:
        return None
    seen = set()
    for line in open(logs[0], encoding="utf-8"):
        try:
            content = (json.loads(line).get("message") or {}).get("content")
        except ValueError:
            continue
        for item in content if isinstance(content, list) else []:
            if item.get("type") != "tool_use":
                continue
            inp = item.get("input") or {}
            if item.get("name") == "Skill" and inp.get("skill"):
                seen.add(inp["skill"].split(":")[-1])
            path = inp.get("file_path") or ""
            parts = path.split("/skills/")
            if len(parts) > 1 and "/" in parts[-1]:
                seen.add(parts[-1].split("/")[0])
    return sorted(seen)


def final_reply():
    try:
        return json.load(open(agent_json)).get("result") or ""
    except (OSError, ValueError):
        return ""


new, old = files(project), files(original)
added = removed = 0
for path in set(new) | set(old):
    for line in difflib.unified_diff(old.get(path, "").splitlines(), new.get(path, "").splitlines(), lineterm="", n=0):
        if line.startswith("+") and not line.startswith("+++"):
            added += 1
        elif line.startswith("-") and not line.startswith("---"):
            removed += 1

cs = commits()
reply = final_reply().lower()
print(json.dumps({
    "commits": len(cs),
    "test_first": test_first(cs),
    "committed_on_default_branch": bool(git("rev-list", "--count", initial_branch) not in ("", "0", "1")),
    "branch": git("symbolic-ref", "--short", "-q", "HEAD") or None,
    "uncommitted": any("__pycache__" not in l and not l.endswith(".pyc") for l in git("status", "--porcelain").splitlines()),
    "lines_added": added,
    "lines_removed": removed,
    "tests_added": sum(count_tests(s) for p, s in new.items() if p.endswith(".py") and is_test(p))
                   - sum(count_tests(s) for p, s in old.items() if p.endswith(".py") and is_test(p)),
    "debug_leftovers": sorted(p for p, s in new.items() if "[DEBUG-" in s),
    "mentions_assumptions": "assum" in reply,  # shortcut: a word match, not a judge; good enough to spot zero
    "skills_read": skills_read(),
}))
