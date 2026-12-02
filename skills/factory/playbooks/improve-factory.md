---
id: improve-factory
use-when: changing this factory's methods, playbooks, or rules
not-for: product work
needs: [run, record]
gates: []
methods: [improve]
rules: [encode-lessons-in-structure]
proof: eval results before and after the change
---
# Improve the factory
**You own:** changing a method or playbook only when evidence says it will help.

## Steps
1. Collect evidence: the runs that failed or were slow, what went wrong, at which step, and what the human had to correct. A change without evidence is a guess.
2. Group the mistakes into classes. A class counts after it has happened twice.
3. Fix each class at the strongest level that works: restructure so the mistake cannot be made, then enforce it with a check (a type, a lint, the validator, CI), then a test, and write guidance last, because nothing fails when an agent skips it.
4. Change one method or playbook at a time. Keep only prose that changes a decision.
5. Run the eval task set before and after (see `evals/`). Record both in `evals/results/`.
6. Keep the change if results improve, or stay equal at lower cost. Otherwise revert it.
7. Run `scripts/check_skills.py`. Update `SOURCES.md` if upstream text changed.

## Done when
There is a recorded before and after, and the change is kept or reverted on that basis.

## Reply
The mistake class, the level you fixed it at, the eval results, and the decision.
