#!/usr/bin/env python3
"""Validate the msf factory. Errors fail the run; warnings are informational.

Enforces one flow: only `factory` and its direct-command shims are registered skills;
every method has one stage in map.md and is used by a playbook or a shim; methods never
call other methods; playbooks are provider-neutral, self-describing, and listed in the router.
"""
import os, re, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FACTORY = os.path.join(ROOT, "skills", "factory")
STAGES = ["Setup", "Discover", "Align", "Spec", "Plan", "Build", "Prove", "Verify", "Ship", "Learn"]
errors, warnings = [], []
rel = lambda p: os.path.relpath(p, ROOT)
def read(p): return open(p, encoding="utf-8", errors="ignore").read()
def fm(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?", text, re.S)
    if not m: return None
    return {k: v.strip().strip("\"'") for k, v in re.findall(r"^([A-Za-z-]+):\s*(.*)$", m.group(1), re.M)}
def strip_code(t): return re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", t, flags=re.S))
def listval(v): return [x.strip() for x in re.sub(r"[\[\]]", "", v or "").split(",") if x.strip()]
def table(text, title):
    i = text.find("## " + title)
    if i < 0: return []
    rows = []
    for line in text[i:].split("\n")[1:]:
        if line.startswith("## "): break
        if line.startswith("|") and not re.match(r"^\|\s*-", line):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows[1:] if rows else []

# ---- neutrality + lineage lint patterns
BANNED = re.compile(r"\b(claude|anthropic|openai|chatgpt|gemini|gpt|grok|opus|sonnet|haiku|cursor|copilot|codex|windsurf|github|gitlab|bitbucket|jira|linear|confluence|graphite|kubectl)\b|\.cursor|\bTask tool\b|subagent_type|\bgh (pr|issue)\b", re.I)
LINEAGE = re.compile(r"setup-matt-pocock-skills|mattpocock|Matt Pocock|pstack|poteto|savvy|docs/agents|\.scratch/|CONTEXT\.md|grill-with-docs|grill-me|Skill tool")
REMOVED = """to-spec to-tickets diagnosing-bugs code-review codebase-design architect improve-codebase-architecture grilling domain-modeling in-your-own-words wayfinder writing-for-agents retro correct pr git-workflow-and-versioning shipping-and-launch ci-cd-and-automation canary-watch technical-writing unslop security-and-hardening api-and-interface-design performance-optimization benchmark-checklist observability-and-instrumentation browser-testing-with-devtools e2e-testing browser-qa verification-loop santa-method doubt-driven-development blast-radius deprecation-and-migration incremental-implementation search-first source-driven-development constraint-driven-development context-engineering implement-spec implement iterative-retrieval""".split()
REMOVED_RE = re.compile(r"`/?(%s)`|\*\*(%s)\*\*|\"(%s)\"" % tuple(["|".join(map(re.escape, REMOVED))] * 3))

map_path = os.path.join(FACTORY, "map.md")
router_path = os.path.join(FACTORY, "SKILL.md")
if not os.path.isdir(FACTORY): print("skills/factory missing"); sys.exit(1)
mapt = read(map_path) if os.path.exists(map_path) else ""
router = read(router_path)

# ---- A. registered skills
cmds = {r[0].strip("`/"): r[1] for r in table(mapt, "Direct commands")}
registered = {os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(ROOT, "skills", "*", "SKILL.md"))}
expected = {"factory"} | set(cmds)
for x in sorted(registered - expected): errors.append(f"skills/{x}: registered skill not declared as a direct command in map.md")
for x in sorted(expected - registered): errors.append(f"skills/{x}: declared in map.md but missing")
for name in sorted(registered & expected):
    p = os.path.join(ROOT, "skills", name, "SKILL.md"); t = read(p); meta = fm(t) or {}
    if meta.get("name") != name: errors.append(f"{rel(p)}: name '{meta.get('name')}' != folder '{name}'")
    d = meta.get("description", "")
    if not d: errors.append(f"{rel(p)}: empty description")
    elif len(d) > 1024: errors.append(f"{rel(p)}: description {len(d)} chars (>1024)")
    if name != "factory":
        if meta.get("disable-model-invocation") != "true": errors.append(f"{rel(p)}: shim must set disable-model-invocation: true")
        if t.count("\n") > 14: errors.append(f"{rel(p)}: shim longer than 14 lines")
        links = re.findall(r"\]\(([^)\s]+)\)", t)
        if not links or not all(os.path.exists(os.path.normpath(os.path.join(os.path.dirname(p), l))) for l in links):
            errors.append(f"{rel(p)}: shim must link to an existing method or playbook")

# ---- B. methods
meth_dirs = sorted(d for d in os.listdir(os.path.join(FACTORY, "methods")) if os.path.isdir(os.path.join(FACTORY, "methods", d)))
map_rows = table(mapt, "Stages and methods")
map_methods = {}
for r in map_rows:
    name = r[1].strip("`")
    if name in map_methods: errors.append(f"map.md: method '{name}' listed more than once")
    map_methods[name] = r[0]
used = {}
pb_files = sorted(f for f in glob.glob(os.path.join(FACTORY, "playbooks", "*.md")) if not f.endswith("README.md"))
for f in pb_files:
    meta = fm(read(f)) or {}
    for x in listval(meta.get("methods")): used.setdefault(x, []).append(os.path.basename(f)[:-3])
shim_targets = {re.sub(r".*`(.*)`.*", r"\1", v) for v in cmds.values()}
for m in meth_dirs:
    mp = os.path.join(FACTORY, "methods", m, "METHOD.md")
    if not os.path.exists(mp): errors.append(f"methods/{m}: missing METHOD.md"); continue
    meta = fm(read(mp)) or {}
    if meta.get("name") != m: errors.append(f"{rel(mp)}: name '{meta.get('name')}' != folder '{m}'")
    if meta.get("stage") not in STAGES: errors.append(f"{rel(mp)}: stage '{meta.get('stage')}' not in {STAGES}")
    if not meta.get("summary"): errors.append(f"{rel(mp)}: missing summary")
    if m not in map_methods: errors.append(f"{rel(mp)}: not listed in map.md")
    elif map_methods[m] != meta.get("stage"): errors.append(f"{rel(mp)}: stage '{meta.get('stage')}' != map.md stage '{map_methods[m]}'")
    if m not in used and m not in shim_targets: errors.append(f"{rel(mp)}: orphan method (no playbook lists it, no direct command targets it)")
for m in map_methods:
    if m not in meth_dirs: errors.append(f"map.md: lists method '{m}' that does not exist")
for f in glob.glob(os.path.join(FACTORY, "methods", "**", "*.md"), recursive=True):
    t = read(f)
    for link in re.findall(r"\]\((?!https?:|#|mailto:)([^)\s]+)\)", strip_code(t)):
        tgt = link.split("#")[0]
        if tgt and not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), tgt))): errors.append(f"{rel(f)}: broken relative link '{link}'")

# ---- C. playbooks
rule_ids = re.findall(r"^## ([a-z0-9-]+)\s*$", read(os.path.join(FACTORY, "rules.md")), re.M) if os.path.exists(os.path.join(FACTORY, "rules.md")) else []
used_rules = set()
for f in pb_files:
    pid = os.path.basename(f)[:-3]; t = read(f); meta = fm(t)
    if meta is None: errors.append(f"{rel(f)}: missing front matter"); continue
    if meta.get("id") != pid: errors.append(f"{rel(f)}: id '{meta.get('id')}' != file name '{pid}'")
    for k in ("use-when", "not-for", "needs", "gates", "methods", "rules", "proof"):
        if k not in meta: errors.append(f"{rel(f)}: missing front matter key '{k}'")
    for sec in ("## Steps", "## Done when", "## Reply"):
        if sec not in t: errors.append(f"{rel(f)}: missing section '{sec}'")
    for x in listval(meta.get("methods")):
        if x not in meth_dirs: errors.append(f"{rel(f)}: lists method '{x}' which does not exist")
    for x in listval(meta.get("rules")):
        used_rules.add(x)
        if x not in rule_ids: errors.append(f"{rel(f)}: lists rule '{x}' which is not in rules.md")
    if f"playbooks/{pid}.md" not in router: errors.append(f"{rel(f)}: not listed in skills/factory/SKILL.md")
    if t.count("\n") > 120: warnings.append(f"{rel(f)}: {t.count(chr(10))} lines (aim for about 50)")
for r in rule_ids:
    if r not in used_rules: warnings.append(f"rules.md: rule '{r}' is not cited by any playbook")
playbook_ids = {os.path.basename(f)[:-3] for f in pb_files}
mp_rows = {r[0].strip("`") for r in table(mapt, "Playbooks")}
for x in sorted(playbook_ids ^ mp_rows): errors.append(f"map.md: playbook table out of sync for '{x}'")

# ---- D. lints
authored = [router_path, os.path.join(FACTORY, "capabilities.md"), os.path.join(FACTORY, "project-profile.md"), os.path.join(FACTORY, "delegation.md"), map_path, os.path.join(FACTORY, "rules.md")] + glob.glob(os.path.join(FACTORY, "playbooks", "*.md"))
for m in meth_dirs:
    mp = os.path.join(FACTORY, "methods", m, "METHOD.md")
    if os.path.exists(mp) and "## Modes" in read(mp): authored.append(mp)
for f in authored:
    if not os.path.exists(f): continue
    for i, line in enumerate(read(f).splitlines(), 1):
        mm = BANNED.search(line)
        if mm: errors.append(f"{rel(f)}:{i}: provider/tool name '{mm.group(0)}' in a provider-neutral file")
for f in glob.glob(os.path.join(ROOT, "skills", "**", "*.md"), recursive=True):
    for i, line in enumerate(read(f).splitlines(), 1):
        mm = LINEAGE.search(line)
        if mm: errors.append(f"{rel(f)}:{i}: leftover reference '{mm.group(0)}'")
        rm = REMOVED_RE.search(line)
        if rm: errors.append(f"{rel(f)}:{i}: reference to removed skill '{[g for g in rm.groups() if g][0]}'")
for f in glob.glob(os.path.join(FACTORY, "*.md")) + glob.glob(os.path.join(FACTORY, "playbooks", "*.md")):
    for link in re.findall(r"\]\((?!https?:|#|mailto:)([^)\s]+)\)", strip_code(read(f))):
        tgt = link.split("#")[0]
        if tgt and not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), tgt))): errors.append(f"{rel(f)}: broken relative link '{link}'")

# ---- E. secrets
secret = re.compile(r"(AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
for d in ("skills", "adapters", "docs", "evals"):
    for f in glob.glob(os.path.join(ROOT, d, "**", "*"), recursive=True):
        if os.path.isfile(f) and f.endswith((".md", ".sh", ".mjs", ".json", ".txt", ".tsv")):
            mm = secret.search(read(f))
            if mm: errors.append(f"{rel(f)}: secret-like string '{mm.group(0)[:12]}...'")

print(f"registered skills: {len(registered)} | methods: {len(meth_dirs)} | playbooks: {len(pb_files)} | rules: {len(rule_ids)}")
for w in warnings: print("warn :", w)
for e in errors: print("ERROR:", e)
print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
sys.exit(1 if errors else 0)
