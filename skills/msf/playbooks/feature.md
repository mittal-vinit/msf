# Feature

For new behaviour, or a change to existing behaviour, that is not a defect. You own the result: plan, check each step's evidence, and accept nothing on a claim alone.

## Steps

1. **Restate.** Write three lines. *Goal*: what the user wants, and the problem behind it. *Smallest version*: the least that does the core job. *Done when*: the command or observation that will show it works.

2. **Align.** If you cannot state the goal, the users or what success looks like from the request and the code, and the user is in the session, run **grill**. Unattended, take your recommended answers, mark them "assumed", and go on.
   *Out:* confirmed decisions, or a list of assumptions.

3. **Size it.**
   - One session, one or two slices: go to step 5.
   - Several slices, or the user asked for a spec: run **spec**, then **tickets**, and publish both to the tracker (this step is the playbook's ask).
   - Too big for one session with decisions still open: chart a map with **tickets** and stop when it is charted. This is the only step that ends without a PR.
   *Out:* a plan of slices, or a spec and tickets.

4. **Design.** If the change adds or reshapes a module, interface or data model, run **architect**. If it touches who can reach what, user input that something acts on, credentials or personal data, threat-model it with **security-and-hardening** (spec does this when it ran).

5. **Build.** Follow **implement**: one ticket or change in increments, or the whole spec on an integration branch through **delegate**. UI work also follows **frontend**.
   *Out:* commits on a task branch, each a working, tested increment.

6. **Verify.** Run **verify** and pick its depth from its own table. Checks and blast radius always run. Drive the feature on its real surface (UI, CLI, API) at least once.
   *Out:* the verify report, with every proven finding fixed or listed.

7. **Review.** Run **code-review** on the branch. Fix every Blocker and High finding in its own commit, then re-run verify's checks.

8. **Open the PR.** Push the branch and open the PR without asking. Write the body with **pr**, with the evidence from step 6, every assumption from step 2, and every worker assumption implement collected.
   **Human gate:** the human reviews the PR. Do not merge.

## Reply

What the feature does, how you built it, how you verified it, and every assumption you made. List anything you could not verify and why.
