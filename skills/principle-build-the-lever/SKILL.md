---
name: principle-build-the-lever
description: "Apply to any non-trivial edit, migration, analysis or check. Build the small tool that does it or proves it (a codemod, script, generator or rerunnable check) instead of working by hand; the tool is what a reviewer reruns."
disable-model-invocation: true
---

# Build the Lever

When work is not trivial, build the tool that does it or proves it instead of doing it by hand. The bar is triviality, not repetition: skip the tool only for a couple of obvious edits.

- Do the first unit by hand. Then build the tool and prove it by rerunning it on that unit. Make it safe to rerun.
- A deterministic tool beats a fan-out of workers. When you do fan out (**delegate**), write the recipe, the check and the limits once, in a file every worker reads and none edits.
- Applying this leaves a file in the diff: a script, codemod, generator or check. No such file means you did not apply it. Commit it when the work outlives the session.
- Build the smallest tool that does the job, never a framework.
