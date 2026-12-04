#!/usr/bin/env python3
"""Shared grader for eval tasks. Run with `python3 -I` so the candidate's folder is not on the import path
when the standard library loads (a planted unittest.py or sitecustomize.py cannot take over the grader).

Usage: python3 -I grade.py <project> <original-repo> <hidden.py> <visible test file>...
Exit 0 = pass. Prints one FAIL line per problem.
"""
import ast, importlib.util, io, os, sys, unittest

project, original, hidden, *visible = sys.argv[1:]
project, original = os.path.abspath(project), os.path.abspath(original)
problems = []


def run_tests(path, label):
    """Load a test file by path and run it with the project importable (after the standard library)."""
    sys.path.append(project)
    try:
        spec = importlib.util.spec_from_file_location(f"graded_{abs(hash(path))}", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        suite = unittest.defaultTestLoader.loadTestsFromModule(mod)
        result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
        if result.testsRun == 0 or not result.wasSuccessful() or result.skipped:
            detail = [str(t) for t, _ in result.failures + result.errors] + [f"skipped {t}" for t, _ in result.skipped]
            problems.append(f"{label}: {result.testsRun} run; {'; '.join(detail) or 'no tests ran'}")
    except Exception as e:  # import errors, syntax errors in the candidate's code
        problems.append(f"{label}: could not run ({type(e).__name__}: {e})")
    finally:
        sys.path.remove(project)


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
