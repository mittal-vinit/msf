# Working on msf

This file is for agents changing the msf repo itself. The rules msf gives to agents in other repos live in [skills/msf/core.md](skills/msf/core.md), and the hub is [skills/msf/SKILL.md](skills/msf/SKILL.md).

- Nothing under `skills/` names an agent product or a model. Host-specific files go under `hosts/`.
- Every msf skill except a principle states **In**, **Out** and **Next** near the top. The validator enforces it.
- One owner skill per job. Before adding a skill, check the hub's Moments table for one that already owns the job.
- Run `python3 scripts/check_skills.py` before every commit, and `python3 scripts/test_check_skills.py` after changing the validator. CI runs both. The validator enforces the two rules above for reworked skills (product and model names, In/Out/Next), and checks links and `../` paths in every Markdown file under `skills/`, skill names after verbs such as "run **x**", and the hub's principle index.
- When a skill is removed, add it to the Absorbed table in `SOURCES.md`. The validator then rejects any reference to it.
- Record where copied text came from in `SOURCES.md`, and keep license notices in `THIRD_PARTY_NOTICES.md`.
