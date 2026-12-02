# Playbooks

A playbook is a short, ordered list of steps for one kind of task. It exists so work happens in a known order with known proof, instead of improvising or following one long document.

## Rules for every playbook

1. **Provider-neutral.** Name capabilities and roles from [../capabilities.md](../capabilities.md). Never name a model, an agent host, a forge, a tracker, or a tool. `scripts/check_skills.py` fails the build if one appears.
2. **Self-contained.** Each step states the instruction itself. The `methods:` and `rules:` lists only point to deeper guidance; the playbook must still work without them.
3. **Ends in proof.** Every playbook has a "Done when" that a command or observation can check, and a reply contract.
4. **Short.** About 50 lines. If it needs more, split it into an inner playbook.
5. **Gates are explicit.** A human is asked only at the gates the playbook names, and before irreversible actions.

## Format

```markdown
---
id: <same as the file name>
use-when: <one line>
not-for: <one line>
needs: [<capabilities>, <optional ones end with ?>]
gates: [<human gates>]
methods: [<methods in methods/ for depth>]
rules: [<ids from rules.md>]
proof: <what evidence ends it>
---
# <Title>
**You own:** <what you are accountable for>

## Steps
1. ...

## Done when
<checkable statement>

## Reply
<what to report>
```

## Adding a playbook

1. Write it from the template above. Take the steps from a task you have already done well.
2. Run it on at least three real tasks (see `evals/`). Note where it was wrong or slow.
3. Cut every sentence that did not change a decision. Re-run.
4. Add it to the routing table in [../SKILL.md](../SKILL.md). The validator checks every playbook is listed there.

If a one-off workflow from `design-a-run` comes up twice, promote it this way.
