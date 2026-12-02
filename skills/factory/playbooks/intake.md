---
id: intake
use-when: new issues, requests, or pull requests need sorting into ready work
not-for: working a single issue; use bug-fix or feature
needs: [tracker, ask]
gates: []
methods: [triage, align]
rules: []
proof: every item has exactly one category and one state, with a recorded reason
---
# Intake
**You own:** the incoming queue. Every item ends with one category, one state, and a reason.

## Steps
1. Read the tracker settings and label mapping from the project profile. If they are missing, run `setup`.
2. List the items to sort. Skip any the human excluded.
3. For each item, read it and its comments. Reproduce reported defects where you can.
4. Assign exactly one category (bug or enhancement) and one state (needs triage, needs info, ready for an agent, ready for a human, or won't fix), using the project's label strings.
5. If an item needs fleshing out, interview the human with `align`, one round of questions at a time. If the reporter must answer something, write the question and set needs info.
6. For an item marked ready for an agent, make sure it is a vertical slice with a testable done condition. Otherwise return it to needs triage.
7. Comment on each item with the decision and the reason. Mark every comment you post as AI-generated.
8. Never close or reject an item on your own authority unless the profile says you may. For won't fix, record the reason and let the human confirm.

## Done when
Every item in scope has one category, one state, and a recorded reason, and nothing was closed without authority.

## Reply
The items sorted, grouped by state, the questions put to reporters, and anything left for the human to decide.
