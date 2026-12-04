#!/usr/bin/env python3
"""Self-test for check_skills.py: each planted mistake must produce its error, and a clean tree none."""
import os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

def skill(root, name, body, desc="Does one thing. Use when testing."):
    os.makedirs(os.path.join(root, "skills", name), exist_ok=True)
    with open(os.path.join(root, "skills", name, "SKILL.md"), "w") as f:
        f.write(f"---\nname: {name}\ndescription: \"{desc}\"\n---\n\n{body}\n")

def run(files, extra=None):
    """files: skill name -> SKILL.md body. extra: relative path -> raw file content."""
    with tempfile.TemporaryDirectory() as root:
        skill(root, "good", "- **In:** a.\n- **Out:** b.\n- **Next:** **verify**.\n")
        skill(root, "verify", "- **In:** a.\n- **Out:** b.\n- **Next:** c.\n")
        with open(os.path.join(root, "SOURCES.md"), "w") as f:
            f.write("## Absorbed into msf skills\n\n| Former skill | Upstream | Now part of |\n|---|---|---|\n| `old-thing` | x | `verify` |\n")
        for name, body in files.items():
            skill(root, name, body)
        for rel, content in (extra or {}).items():
            os.makedirs(os.path.dirname(os.path.join(root, rel)), exist_ok=True)
            with open(os.path.join(root, rel), "w") as f:
                f.write(content)
        r = subprocess.run([sys.executable, os.path.join(HERE, "check_skills.py")], env={**os.environ, "MSF_ROOT": root}, capture_output=True, text=True)
        return r.returncode, r.stdout

HUB = "---\nname: msf\ndescription: \"Hub.\"\n---\n\n## Principles\n\n- `kept`. x.\n"
PRINCIPLE = "---\nname: principle-{0}\ndescription: \"P.\"\n---\n\nBody.\n"

cases = {
    "retired skill": ({"a": "Then run **old-thing**."}, "mentions retired skill 'old-thing'"),
    "missing skill": ({"a": "Then follow **nosuch**."}, "names skill 'nosuch', which does not exist"),
    "partial In/Out/Next": ({"a": "- **In:** x.\n- **Out:** y.\n"}, "not all three"),
    "product in a skill": ({"a": "- **In:** x.\n- **Out:** y.\n- **Next:** z.\n\nUse Opus here."}, "names host products or models"),
    "no In/Out/Next": ({"a": "Just prose."}, "no In/Out/Next"),
    "missing path": ({"a": "Read `../nowhere/SKILL.md`."}, "path '../nowhere/SKILL.md' does not exist"),
    "broken link": ({"a": "See [x](missing.md)."}, "broken relative link 'missing.md'"),
    "link with title": ({"a": 'See [x](gone.md "t").'}, "broken relative link 'gone.md'"),
    "missing anchor": ({"a": "See [x](#nowhere).\n\n## Here\n"}, "points at a heading that does not exist"),
    "In/Out/Next too far down": ({"a": "Intro.\n" * 30 + "- **In:** x.\n- **Out:** y.\n- **Next:** z.\n"}, "must sit near the top"),
    "name != folder": ({}, "!= folder", {"skills/b/SKILL.md": "---\nname: c\ndescription: \"x\"\n---\n"}),
    "missing frontmatter": ({}, "missing frontmatter", {"skills/b/SKILL.md": "No frontmatter.\n"}),
    "long description": ({}, "chars (>1024)", {"skills/b/SKILL.md": "---\nname: b\ndescription: \"" + "x" * 1100 + "\"\n---\n"}),
    "secret": ({"a": "token ghp_" + "a" * 30}, "secret-like string"),
    "retired name in support file": ({}, "mentions retired skill 'old-thing'", {"skills/good/notes.md": "Use **old-thing**.\n"}),
    "product in a support file": ({}, "names host products or models", {"skills/good/notes.md": "Ask Sonnet.\n"}),
    "Skill tool call to missing skill": ({"a": 'Call the Skill tool with "nosuch".'}, "calls skill 'nosuch'"),
    "principle missing dir": ({}, "principle 'kept' has no", {"skills/msf/SKILL.md": HUB}),
    "principle not in index": ({}, "not listed in the hub's principle index", {"skills/msf/SKILL.md": HUB, "skills/principle-kept/SKILL.md": PRINCIPLE.format("kept"), "skills/principle-extra/SKILL.md": PRINCIPLE.format("extra")}),
}
failed = 0
code, out = run({})
if code != 0:
    failed += 1; print("FAIL clean tree:\n" + out)
for label, (files, expected, *extra) in cases.items():
    code, out = run(files, extra[0] if extra else None)
    if code == 0 or expected not in out:
        failed += 1; print(f"FAIL {label}: expected '{expected}'\n{out}")
code, out = run({}, {"skills/principle-x/SKILL.md": PRINCIPLE.format("x")})
if "principle-x/SKILL.md: no In/Out/Next" in out:
    failed += 1; print("FAIL a principle needs no In/Out/Next:\n" + out)
with tempfile.TemporaryDirectory() as empty:
    r = subprocess.run([sys.executable, os.path.join(HERE, "check_skills.py")], env={**os.environ, "MSF_ROOT": empty}, capture_output=True, text=True)
    if r.returncode == 0:
        failed += 1; print("FAIL empty root should fail")
print(f"{len(cases) + 3 - failed}/{len(cases) + 3} passed")
sys.exit(1 if failed else 0)
