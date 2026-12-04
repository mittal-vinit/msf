#!/usr/bin/env python3
"""Self-test for check_skills.py: each planted mistake must produce its error, and a clean tree none."""
import os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

def skill(root, name, body, desc="Does one thing. Use when testing."):
    os.makedirs(os.path.join(root, "skills", name), exist_ok=True)
    with open(os.path.join(root, "skills", name, "SKILL.md"), "w") as f:
        f.write(f"---\nname: {name}\ndescription: \"{desc}\"\n---\n\n{body}\n")

def run(files):
    with tempfile.TemporaryDirectory() as root:
        skill(root, "good", "- **In:** a.\n- **Out:** b.\n- **Next:** **verify**.\n")
        skill(root, "verify", "Checks.")
        with open(os.path.join(root, "SOURCES.md"), "w") as f:
            f.write("## Absorbed into msf skills\n\n| Former skill | Upstream | Now part of |\n|---|---|---|\n| `old-thing` | x | `verify` |\n")
        for name, body in files.items():
            skill(root, name, body)
        r = subprocess.run([sys.executable, os.path.join(HERE, "check_skills.py")], env={**os.environ, "MSF_ROOT": root}, capture_output=True, text=True)
        return r.returncode, r.stdout

cases = {
    "retired skill": ({"a": "Then run **old-thing**."}, "mentions retired skill 'old-thing'"),
    "missing skill": ({"a": "Then follow **nosuch**."}, "names skill 'nosuch', which does not exist"),
    "partial In/Out/Next": ({"a": "- **In:** x.\n- **Out:** y.\n"}, "not all three"),
    "product in reworked skill": ({"a": "- **In:** x.\n- **Out:** y.\n- **Next:** z.\n\nUse Opus here."}, "names host products or models"),
    "missing path": ({"a": "Read `../nowhere/SKILL.md`."}, "path '../nowhere/SKILL.md' does not exist"),
    "broken link": ({"a": "See [x](missing.md)."}, "broken relative link 'missing.md'"),
}
failed = 0
code, out = run({})
if code != 0:
    failed += 1; print("FAIL clean tree:\n" + out)
for label, (files, expected) in cases.items():
    code, out = run(files)
    if code == 0 or expected not in out:
        failed += 1; print(f"FAIL {label}: expected '{expected}'\n{out}")
code, out = run({"a": "Mentions Claude, but this skill is not reworked yet."})
if code != 0 or "not yet reworked" not in out:
    failed += 1; print("FAIL product in unreworked skill should warn, not fail:\n" + out)
print(f"{len(cases) + 2 - failed}/{len(cases) + 2} passed")
sys.exit(1 if failed else 0)
