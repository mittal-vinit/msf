# Maintain a formal check

Part of **formal-verify**; its rules apply here. When the code changes and the verification does not, the check can keep passing while it describes code that no longer exists. That pass is the dangerous case, because it looks like a proof.

## Outcomes

Give each check one outcome, and say which:

- **in sync**: no change since the sync commit alters what the check describes, and it passes.
- **updated**: the code changed, the verification now describes the new code, and it passes.
- **bug**: the verification describes the current code, and the code breaks the property. A finding about the code, not drift.
- **blocked**: the check could not be brought in line or could not run. Say exactly why.

A check can be both updated and bug.

## Edit scope

Edit only the verification: models, harnesses, property files and the verify skill. Never edit product code unless the user asks. Never weaken a property or model to make it pass.

## Steps

1. **Find the checks.** A verify skill has no fixed name: find it by what it does, a project skill that runs a model checker, prover or verifier against named code. If there is none, stop and point the user at create mode. For each check, collect the property, the covered code, the bounds and the sync commit. If no sync commit is recorded, use the last commit that changed the verification files, and say so.
2. **Run it as it is**, once, before changing anything, and record the result. A pass says the old description still holds, not that the code is correct. Do not judge a failure until step 5.
3. **Read every change to covered code** from the sync commit to now: the diffs and each commit message. Covered code that was renamed, split or moved is still covered; new code that reaches the guarded state is too. Sort each change:
   - **No effect**: formatting, comments, paths the verification does not cover. Judge from the model, not the commit message.
   - **The verification no longer describes the code**: one step became two, a branch appeared or went, a check moved, a new path reaches the guarded state, a value's range changed. The model or harness must change.
   - **The promise changed on purpose**, with evidence (doc comment, tests, changelog, commit message). The property must change; cite the evidence.
   - **The promise may be broken**: the code changed and nothing says the promise did. Treat a following failure as a bug candidate.
4. **Update from the code, not from the result.** Write the update so each changed part again points to code a reviewer can open, before you rerun. Never shape it by what makes the check pass.
5. **Rerun and judge each result.**
   - **Pass:** break the new code the way the property guards against and confirm the check catches it, then drop the break.
   - **Fail:** replay the counterexample against the real code, step by step. If a step cannot happen in the code, the verification is wrong: fix it and say what was wrong. If every step can happen, it is a bug: name the commit that introduced it. A cheap test against the real code that shows the bug can go in the report as evidence; do not commit it.
6. **Update the verify skill:** the covered code, commands, bounds, assumptions and the sync commit, set to the commit you checked. Never move the sync commit for a blocked check. Then follow the skill once as the next agent would.

## Report

For each check: the outcome and the commits you read; what changed in the verification and why (the code changed shape, or the promise changed on purpose, with the evidence); the rerun result and the break that showed it can still fail; each bug as steps in the code's words, the harm and the introducing commit; and what is still not covered. Say outright which failures were drift and which were bugs. For a check that passed before the update and fails after, say the old pass was on a stale description.

Verification updates land in a change of their own, separate from any product fix.
