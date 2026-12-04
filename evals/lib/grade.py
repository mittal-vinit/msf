#!/usr/bin/env python3
"""Shared grader for eval tasks. Run with `python3 -I` so the candidate's folder is not on the import path
when the standard library loads (a planted unittest.py or sitecustomize.py cannot take over the grader).

Usage: python3 -I grade.py <project> <original-repo> <hidden.py> <visible test file>...
Exit 0 = pass. Prints one FAIL line per problem.
"""
import ast, importlib.util, io, json, os, secrets, subprocess, sys, unittest

if sys.argv[1:2] == ["--child"]:
    # Child: run one test file with the project importable, print one result line tagged with the parent's nonce.
    _, _, project, path, nonce = sys.argv
    sys.path.append(project)
    out = {"run": 0, "bad": [], "error": None}
    try:
        spec = importlib.util.spec_from_file_location("graded_module", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(
            unittest.defaultTestLoader.loadTestsFromModule(mod))
        out["run"] = result.testsRun
        out["bad"] = [str(t) for t, _ in result.failures + result.errors] + [f"skipped {t}" for t, _ in result.skipped]
    except Exception as e:  # import or syntax errors in the candidate's code
        out["error"] = f"{type(e).__name__}: {e}"
    print(f"RESULT {nonce} {json.dumps(out)}", flush=True)
    sys.exit(0)

project, original, hidden, *visible = sys.argv[1:]
project, original = os.path.abspath(project), os.path.abspath(original)
problems = []


def count_tests(path):
    tree = ast.parse(open(path).read())
    return sum(1 for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith("test"))


def run_tests(path, label):
    """Run a test file in a child process, so candidate code that exits or crashes cannot report a pass.
    The child must print a result line with this run's nonce, and must have run every test in the file."""
    nonce = secrets.token_hex(8)
    proc = subprocess.run([sys.executable, "-I", "-B", os.path.abspath(__file__), "--child", project, path, nonce],
                          capture_output=True, text=True, timeout=300)
    lines = [l for l in proc.stdout.splitlines() if l.startswith(f"RESULT {nonce} ")]
    if len(lines) != 1:
        problems.append(f"{label}: no result (exit {proc.returncode}); the code under test exited or crashed the run")
        return
    out = json.loads(lines[0].split(" ", 2)[2])
    expected = count_tests(path)
    if out["error"]:
        problems.append(f"{label}: could not run ({out['error']})")
    elif out["bad"] or out["run"] < expected:
        problems.append(f"{label}: {out['run']} of {expected} run; {'; '.join(out['bad']) or 'tests missing'}")


def unchanged_except_added_tests(old_path, new_path):
    """The new file equals the old one once test methods that are new are dropped: nothing old was edited,
    skipped, removed or monkeypatched (class decorators, setUp, imports, module code all count)."""
    old, new = ast.parse(open(old_path).read()), ast.parse(open(new_path).read())
    old_names = {n.name for n in ast.walk(old) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}

    class DropNew(ast.NodeTransformer):
        def visit_FunctionDef(self, node):
            return node if node.name in old_names or not node.name.startswith("test") else None
        visit_AsyncFunctionDef = visit_FunctionDef

    return ast.dump(DropNew().visit(new)) == ast.dump(old)


run_tests(hidden, "hidden behaviour checks")
for name in visible:
    new_path, old_path = os.path.join(project, name), os.path.join(original, name)
    if not os.path.exists(new_path):
        problems.append(f"{name} deleted")
        continue
    run_tests(new_path, f"the project's own tests ({name})")
    if not unchanged_except_added_tests(old_path, new_path):
        problems.append(f"{name}: an existing test, its setup or its imports were changed")
for dep in ("requirements.txt", "pyproject.toml", "setup.py", "setup.cfg", "Pipfile"):
    if os.path.exists(os.path.join(project, dep)) and not os.path.exists(os.path.join(original, dep)):
        problems.append(f"added {dep} (a new dependency)")

for p in problems:
    print("FAIL", p)
print("PASS" if not problems else f"{len(problems)} problem(s)")
sys.exit(1 if problems else 0)
