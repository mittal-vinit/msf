# Working on msf

This file is for agents changing the msf repo itself. The rules msf gives to agents in other repos live in [skills/msf/core.md](skills/msf/core.md), and the hub is [skills/msf/SKILL.md](skills/msf/SKILL.md).

- Nothing under `skills/` names an agent product or a model. Host-specific files go under `hosts/`.
- Every reworked msf skill states **In**, **Out** and **Next** near the top.
- One owner skill per job. Before adding a skill, check the hub's Moments table for one that already owns the job.
- Run `python3 scripts/check_skills.py` before every commit. CI runs it too.
- Record where copied text came from in `SOURCES.md`, and keep license notices in `THIRD_PARTY_NOTICES.md`.
