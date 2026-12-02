---
id: design-a-run
use-when: no other playbook fits, or the work is large, unusual, or will be reviewed after the human steps away
not-for: anything a named playbook covers
needs: [run, task-list, record]
gates: [checkpoint before a long or unattended run]
methods: [design]
rules: [prove-it-works, sequence-verifiable-units]
proof: the exit predicate passing, with a decision log
---
# Design a run
**You own:** a rigorous one-off workflow, designed before any work starts.

## Steps
1. Frame. Write the definition of done as a predicate that can fail. Quantify the scope (rough units and effort). Set the rigor level: high for hard-to-reverse work, lower for reversible, low-stakes steps. Rigor means gates and artifacts, not trying harder.
2. Design the phases. Split into atomic units that each land on their own. Put the riskiest unknown first. Build the verification harness before the work and capture its baseline from the state before any change, so the check reads "old value versus new value".
3. Decide what runs in parallel. Parallelize only across independent pieces, each with its own isolation.
4. Write the workflow to `.msf/runs/<id>/playbook.md` in the playbook format ([README](README.md)). Summarize it for the human. **Gate:** for a multi-hour or unattended run, get one checkpoint before starting.
5. Run it like any playbook: tick steps on evidence, log each decision in one line (what, why, evidence, result).
6. Verify against the predicate, not against your own sense of progress.
7. If this shape has come up twice, propose promoting it with `improve-factory`.

## Done when
The predicate passes, the log is complete, and the designed playbook is saved.

## Reply
The playbook you designed, the rigor level and why, the log location, what the predicate shows, and what is still open.
