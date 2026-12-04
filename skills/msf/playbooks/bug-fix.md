# Bug fix

For a defect, regression, crash, wrong output or failing test. You own the result: plan, check each step's evidence, and accept nothing on a claim alone.

Every shipped line traces to runtime evidence. A change that "might help" is a hypothesis and does not ship.

## Steps

1. **Restate.** Write three lines. *Goal*: the symptom the user sees, in their words. *Smallest change*: the least that removes it. *Done when*: the command or observation that will show the symptom is gone.

2. **Find the cause.** Follow **debug** through its Phase 4. Reproduce the bug yourself on the surface where the user saw it. When that surface is production, reproduce outside it (see **incident**). Ask the user to reproduce only after you have driven that surface as far as it goes, and say why you could not reach it. For a regression, use **why** and `git log`/`git bisect` to find when it started.
   *Out:* one red command you have run, a minimised repro, the cause confirmed by runtime evidence and the layer it sits in (code, config, data, environment, dependency), and the correct seam for a regression test (debug Phase 5 explains what makes a seam correct), or "no correct seam".

3. **Plan the fix.** Fix the cause where the system first went wrong (`fix-root-causes`). When that is outside the code, follow debug Phase 5 for causes outside the code: change config or infrastructure kept in the repo, hand shared-environment and third-party actions to the human, and make the code guard, timeout, error or alert that would have caught it the change that steps 4 to 9 ship. When nothing in the repo should change, skip to the Reply with the actions. If the fix adds or reshapes a module, interface or data model, run **architect** first. If two fixes that share one assumption have already failed, apply `attack-the-premise` before a third.
   *Out:* the fix in one or two sentences, and the files it touches.

4. **Test first.** This is debug Phase 5, using **tdd** for one cycle: turn the minimised repro into a failing test at the seam from step 2. Watch it fail for the user's reason. If no correct seam exists, write that down as a finding and go on with the red command from step 2 as the check.
   Commit the failing test on its own.
   *Out:* a committed failing test, or a recorded "no seam" finding.

5. **Fix.** Make the smallest change the evidence justifies. Watch the test pass. Re-run the original, un-minimised red command from step 2 and watch it pass too. Remove every tagged debug log and throwaway harness (**debug** Phase 6).
   *Out:* green test, green original repro, no debug leftovers.

6. **Verify.** Run **verify** and pick its depth from verify's own table. Checks and blast radius always run.
   *Out:* the verify report, with every proven finding fixed or listed.

7. **Commit the fix.** It lands after the failing-test commit from step 4, so history proves the fix (`sequence-verifiable-units`). The commit message names the hypothesis that turned out true.

8. **Review.** Run **code-review** on the branch. Fix every Blocker and High finding in its own commit, then re-run verify's checks.

9. **Open the PR.** Push the branch and open the PR without asking. Write the body with **pr**. Paste the failing-then-passing output as the evidence.
   **Human gate:** the human reviews the PR. Do not merge.

## Reply

What was broken, the root cause, the fix, and how you verified it. Paste the failing-then-passing output verbatim. List anything you could not verify and why.
