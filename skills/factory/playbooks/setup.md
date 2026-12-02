---
id: setup
use-when: first use in a repo, or the tracker, labels, glossary layout, commands, or worker levels change
not-for: day-to-day work; the factory runs this by itself when a step needs the profile and it is missing
needs: [run, ask, record]
gates: [confirm the drafted profile]
methods: [setup, align]
rules: []
proof: a committed .msf/project.md whose commands were checked against the repo
---
# Setup
**You own:** one accurate project profile. It is the single place the factory reads settings from.

## Steps
1. **Explore, read-only.** Look at the repo before asking anything: version-control remotes, the repo's agent instruction file (if any), existing glossary and decision-record files, existing issue conventions, the real build, type, lint, test, and run commands from the repo's own files and CI configuration, signs of several packages in one repo, and any existing `.msf/`.
2. **Present what you found** in a few lines, and list only what is still unsettled.
3. **Ask the unsettled questions in one batch.** Lead each with your recommended answer so the human can accept it in a word. Skip any question the exploration already settled:
   - Tracker: a hosted tracker used through its command-line tool, local files, or something else (ask for a one-paragraph description of the workflow).
   - Triage labels: keep the five default roles (needs-triage, needs-info, ready-for-agent, ready-for-human, wontfix), or map them to the tracker's own names.
   - Domain docs: one glossary and one decision-record folder at the root, or one per context in a multi-package repo.
   - How to bring up the whole stack for a branch, and whether several branches can run side by side.
   - Release: how changes reach users, what to watch, and the rollback trigger.
   - Risk areas: where a mistake costs the most.
   - Worker levels: map judgment and care levels to real workers (see the host adapter in `adapters/`), or leave them as "inherit".
4. **Draft `.msf/project.md`** from [project-profile.md](../project-profile.md). Write "unknown" for anything you could not find. Show the draft. **Gate:** let the human edit and confirm it.
5. **Write the tracker operations.** Create `.msf/tracker.md`: copy the matching sheet from `adapters/trackers/` when there is one, or write the operations (create, read, list, comment, label, close, mark blocking, publish a spec or ticket, fetch a ticket) from the human's description. For local files, use the layout in `adapters/trackers/local.md`.
6. **Wire it in.** Add `.msf/runs/` to the ignore file. Add one short block to the repo's agent instruction file saying development work follows the factory and where the profile is. Edit the file that exists. If none exists, ask which to create. If the tracker uses labels and a label is missing, create it with the tracker's own operations.
7. **Optional, only if the human wants it:** run the quality-bar interview in the `setup` method (`quality-bar` guide) to write a short written quality bar.
8. **Verify.** Run each build, type, lint, and test command you recorded, or at least confirm it exists. Fix or mark as unknown any that fail.

## Done when
`.msf/project.md` and `.msf/tracker.md` exist, the human confirmed them, and every recorded command was checked or marked unknown.

## Reply
What was configured, what is unknown, which steps read each part of the profile, and how to change it later (edit the files, or run this playbook again to switch trackers or start over).
