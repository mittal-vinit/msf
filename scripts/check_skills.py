#!/usr/bin/env python3
"""Validate msf skills. Errors fail the run; warnings are informational."""
import os, re, sys, glob

ROOT = os.environ.get("MSF_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors, warnings = [], []

def frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return None
    body = m.group(1)
    name = re.search(r"^name:\s*(.+)$", body, re.M)
    desc = re.search(r"^description:\s*(.*?)(?=^[A-Za-z][\w-]*:|\Z)", body, re.S | re.M)
    d = ""
    if desc:
        d = re.sub(r"^[>|][-+]?\s*", "", desc.group(1).strip())
        d = re.sub(r"\s*\n\s*", " ", d).strip().strip("\"'")
    return (name.group(1).strip().strip("\"'") if name else None), d

def strip_code(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", text)

def names_in(sub):
    return {os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(ROOT, sub, "**", "SKILL.md"), recursive=True)}

def read(path):
    return open(path, encoding="utf-8", errors="ignore").read()

active = names_in("skills")
if not active:
    print(f"ERROR: no skills found under {os.path.join(ROOT, 'skills')}"); sys.exit(1)
playbooks = {os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(ROOT, "skills", "msf", "playbooks", "*.md"))}
staged = names_in("skills-staging")

def retired_names():
    """Names in the SOURCES.md Absorbed table: removed from skills/, so nothing may reference them."""
    p = os.path.join(ROOT, "SOURCES.md")
    m = re.search(r"^## Absorbed.*?(?=^## |\Z)", read(p), re.S | re.M) if os.path.exists(p) else None
    if not m:
        errors.append("SOURCES.md: no '## Absorbed' section, so retired skill names cannot be checked")
    out = set()
    for row in (m.group(0).splitlines() if m else []):
        cells = row.split("|")
        if len(cells) > 2:
            out |= set(re.findall(r"`([a-z0-9][a-z0-9-]*)`", cells[1]))
    return out - active

retired = retired_names()
secret = re.compile(r"(AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
# Host products and models: only hosts/ may name them.
product = re.compile(r"\b(claude|cursor|codex|gemini|copilot|anthropic|openai|haiku|sonnet|opus|fable)\b", re.I)
# "run **x**", "follow **x**" ...: x must be a skill.
skill_call = re.compile(r"\b(?:run|runs|follow|follows|use|uses|apply|see|through)\s+(?:the\s+)?\*\*([a-z0-9][a-z0-9-]*)\*\*")
unreworked_products = []

def anchors(path):
    """GitHub-style heading slugs of a Markdown file."""
    heads = re.findall(r"^#{1,6}\s+(.+?)\s*$", re.sub(r"```.*?```", "", read(path), flags=re.S), re.M)
    return {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in heads}

def check_refs(path, folder):
    """Links, paths, retired and missing skill names in one Markdown file under skills/."""
    rel, d, text = os.path.relpath(path, ROOT), os.path.dirname(path), read(path)
    prose = strip_code(text)
    links = re.findall(r"\]\(<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\)", prose) + re.findall(r"^\[[^\]]+\]:\s*(\S+)", prose, re.M)
    for link in links:
        if re.match(r"(https?:|mailto:)", link):
            continue
        target, _, anchor = link.partition("#")
        full = os.path.normpath(os.path.join(d, target)) if target else path
        if not os.path.exists(full):
            errors.append(f"{rel}: broken relative link '{link}'")
        elif anchor and full.endswith(".md") and anchor not in anchors(full):
            errors.append(f"{rel}: link '{link}' points at a heading that does not exist")
    for ref in re.findall(r"`(\.\./[^`\s]+)`", text):
        if "<" not in ref and not os.path.exists(os.path.normpath(os.path.join(d, ref.split("#")[0]))):
            errors.append(f"{rel}: path '{ref}' does not exist")
    no_fences = re.sub(r"```.*?```", "", text, flags=re.S)
    for ref in set(re.findall(r"(?:`|\*\*)([a-z0-9][a-z0-9-]*)(?:`|\*\*)", no_fences)):
        if ref in retired:
            errors.append(f"{rel}: mentions retired skill '{ref}' (see SOURCES.md, Absorbed)")
        elif ref in staged and ref not in active and ref != folder:
            warnings.append(f"{rel}: mentions staged skill '{ref}'")
    for called in set(skill_call.findall(no_fences)) - active - retired - staged - playbooks:
        errors.append(f"{rel}: names skill '{called}', which does not exist")

for path in sorted(glob.glob(os.path.join(ROOT, "skills", "*", "**", "*.md"), recursive=True)):
    check_refs(path, os.path.relpath(path, os.path.join(ROOT, "skills")).split(os.sep)[0])

for path in sorted(glob.glob(os.path.join(ROOT, "skills", "*", "SKILL.md"))):
    d = os.path.dirname(path)
    folder = os.path.basename(d)
    rel = os.path.relpath(path, ROOT)
    text = read(path)
    fm = frontmatter(text)
    if not fm:
        errors.append(f"{rel}: missing frontmatter"); continue
    name, desc = fm
    if name != folder: errors.append(f"{rel}: name '{name}' != folder '{folder}'")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", folder): errors.append(f"{rel}: invalid folder/name format")
    if not desc: errors.append(f"{rel}: empty description")
    elif len(desc) > 1024: errors.append(f"{rel}: description {len(desc)} chars (>1024)")
    for called in re.findall(r"Skill tool (?:with|for) [\"“]([a-z0-9-]+)[\"”]", text):
        if called not in active:
            (warnings if called in staged else errors).append(f"{rel}: calls skill '{called}' which is {'staged, not active' if called in staged else 'missing'}")
    # A reworked skill states In, Out and Next near the top: all three or none.
    body = text[text.index("\n---", 3) + 4:]
    has = [bool(re.search(rf"^- \*\*{k}:\*\*", body, re.M)) for k in ("In", "Out", "Next")]
    reworked = any(has)
    if reworked and not all(has):
        errors.append(f"{rel}: has some of In/Out/Next but not all three")
    elif reworked and not re.search(r"^- \*\*In:\*\*", "\n".join(body.splitlines()[:25]), re.M):
        errors.append(f"{rel}: In/Out/Next must sit near the top (within 25 lines of the frontmatter)")
    named = set()
    for f in glob.glob(os.path.join(d, "**", "*"), recursive=True):
        if os.path.isfile(f) and f.endswith((".md", ".sh", ".mjs", ".json", ".txt")):
            content = read(f)
            m = secret.search(content)
            if m: errors.append(f"{os.path.relpath(f, ROOT)}: secret-like string '{m.group(0)[:12]}...'")
            named |= {w.lower() for w in product.findall(content)}
    if named:
        if reworked or folder == "msf":
            errors.append(f"{rel}: names host products or models {sorted(named)}; host detail belongs in hosts/")
        else:
            unreworked_products.append(folder)

hub = os.path.join(ROOT, "skills", "msf", "SKILL.md")
if os.path.exists(hub):
    m = re.search(r"^## Principles.*?(?=^## |\Z)", read(hub), re.S | re.M)
    if not m:
        errors.append("skills/msf/SKILL.md: no '## Principles' section")
    listed = set(re.findall(r"^- `([a-z0-9-]+)`", m.group(0) if m else "", re.M))
    for p in sorted(listed - {a[len("principle-"):] for a in active if a.startswith("principle-")}):
        errors.append(f"skills/msf/SKILL.md: principle '{p}' has no skills/principle-{p}/")
    for a in sorted(a for a in active if a.startswith("principle-") and a[len("principle-"):] not in listed):
        errors.append(f"skills/{a}: not listed in the hub's principle index")
if unreworked_products:
    warnings.append(f"host or model names in {len(unreworked_products)} skills not yet reworked: {', '.join(sorted(unreworked_products))}")

print(f"active skills: {len(active)} | staged: {len(staged)}")
for w in warnings: print("warn :", w)
for e in errors: print("ERROR:", e)
print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
sys.exit(1 if errors else 0)
