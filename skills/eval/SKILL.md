---
name: eval
description: "Decide with an experiment whether a change to a skill, an instructions file or a prompt actually helps: a preregistered, blinded comparison against an unchanged control, graded by checks first and a judge from another vendor second. Also prunes agent-facing prose: encode what can be enforced, then keep only text that wins a blinded ablation. Use before promoting a skill change, when two variants compete, or for 'no prose' / 'prune our agent docs'."
---

# Eval

You own the experiment: plan it, blind it, run it, synthesize it. Scale it to the change: a mechanical fix needs no eval, and use only the controls that could change the decision.

- **In:** a variant (a changed skill, instructions file or prompt) and the version it would replace; or a set of agent-facing docs to prune.
- **Out:** a verdict to promote, trim or reject, with the checks, per-run notes, the judge's verdict when one ran, and blinded pairs when quality is a matter of judgment.
- **Next:** **pr** with the verdict; results go in `evals/results/` per `evals/README.md`.

## Blinding (never skip)

- Nothing the candidate sees (directories, file names, the prompt) says eval, test, judge, experiment, rubric, score, compare, benchmark or candidate. Use project-shaped names.
- The prompt is what a user would type. State the goal, not what is measured.
- Never ask the candidate which skills or files it used; grade that from what it actually opened and the shape of its output.
- The candidate never learns other candidates exist.
- The judge knows it is judging, but sees outputs by sanitized label only, never by model name.
- Comparing two variants: one judge scores both sets in one pass on one scale, blind to which set each came from. For pairwise judging, swap the A/B order across two passes (an order flip counts as a tie) and check whether winners are simply longer.

## Compare variants

1. **Frame and preregister.** Freeze the variants, tasks, checks, exclusion rule and promote threshold before any run. Pair the variant with an unchanged control on identical task and model cells. Add a negative-control task when the change could over-trigger or bloat unrelated work. For a change with several parts, ablate (minimal subset or leave-one-out) so dead clauses do not ride along. Write deterministic checks first; a rubric of 3 to 6 criteria only for what a judge must score. Hold both back from candidates.
2. **Set up sanitized environments**, one working directory per candidate with the variant in place and whatever context an organic task would have.
3. **Write organic prompts.** Pilot the control once to rule out a ceiling or floor before scaling up.
4. **Run the candidates** in parallel through **delegate** (Bake-off), each in its own directory, the same prompt per cell. Run at least 2 trials per cell when chance could flip the verdict; report the spread, and call a gap inside the noise inconclusive (`benchmark-checklist`'s reproducibility rules apply).
5. **Grade with checks first**, then, only if the checks do not decide it, one blinded judge on a model from a different vendor than the candidates.
6. **Verify from the sessions, not self-reports** (`../../hosts/README.md` says where a host keeps them; read only this experiment's runs). Confirm the treatment opened the variant and the control never read the variant, git history or other runs. When runs drop out or ignore the setup, report totals over every assigned run before any filtered slice.
7. **Read every output yourself**, end to end, and compare with the judge. Disagreement means a biased model or an ambiguous rubric. When quality is human-read prose or judgment, include blinded control-versus-variant pairs so the user can judge directly.

## Prune agent-facing prose

For `AGENTS.md`, the host's instructions file and rule folders, skills, and architecture or spec docs an agent reads (scope: the repo, or what the user names).

1. **Inventory and classify** every claim, not just every file: restates code or config, mechanically enforceable, or a judgment call. Record byte sizes before and after.
2. **Enforce first.** Delete claims that restate code, types, scripts or an existing check. Turn enforceable claims into types, lints whose error names the fix, or tests, through **correct**; prove each fails on a real violation, then delete the prose it replaces. Keep operational, security and policy rules until real enforcing code exists and passes. Shrink always-loaded files to what no check can catch; task-specific judgment moves to skills or path-scoped rules (**writing-for-agents**).
3. **Stop** if nothing survives, or if only a few short, unenforceable guardrails do: report and end.
4. **Ablate what survives.** Pick 1 or 2 real tasks with objective checks. Preregister the prune rule (for example: drop the larger text set unless its median beats the smaller by 2 points with no check regressions). Run 3 isolated runs per condition on commits that differ only in the text: A with the full instructions and skills, B with domain-only instructions, C with minimal root instructions and no skills. Blind as above.
5. **Report and prune by the rule:** the scorecard per condition (medians, spread, check pass rates, bytes), every doc never opened, every leak or blinding defect, and where text helped or hurt. Delete what fails the rule; never argue for keeping text that missed it. Turn each failure that recurred across runs into a check, not more prose.

Deleting docs or skills is a repo change: it lands through a PR like any other.
