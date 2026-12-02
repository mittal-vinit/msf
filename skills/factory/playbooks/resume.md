---
id: resume
use-when: continuing earlier work, or stopping work safely
not-for: starting new work
needs: [run, record]
gates: []
methods: [handoff]
rules: []
proof: a resume note, or a reconstructed state checked against real facts
---
# Resume or pause
**You own:** a clean stop and a clean start.

## Steps

### Pause
1. Stop at a safe boundary: finish the current atomic step or back out of it. Start nothing new. Stop any workers.
2. Take no irreversible action to pause. No merge, no publish.
3. Make the work durable: commit uncommitted edits as one clearly labeled work-in-progress commit on the current branch. If the tree is broken, say so in the commit body.
4. Write the resume note outside the conversation, in `.msf/runs/<id>/resume.md`: the intent, what you were doing, progress and what is verified, the current state (branch, running processes), the next steps, key files, and gotchas.

### Resume
1. Find the trail: the resume note, the branch, recent commits, the task list, the decision log.
2. Rebuild the state from facts (version-control history, a test run), not from memory. Treat the prior trail as authoritative. Do not redo verified work.
3. Compare what was done with what was planned, and name the resume point.
4. Route the remaining work to the matching playbook.

## Done when
After a pause, a cold-start reader could continue from the note alone. After a resume, the resume point is named and checked against real state.

## Reply
Pause: where things stand and where the note is. Resume: the state you found, the resume point, and the playbook you are continuing with.
