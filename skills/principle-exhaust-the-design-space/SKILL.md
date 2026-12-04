---
name: principle-exhaust-the-design-space
description: "Apply to a novel UI interaction, product behaviour or architectural decision with no precedent in the codebase. Build two or three competing prototypes and compare them side by side before committing to one."
disable-model-invocation: true
---

# Exhaust the Design Space

When nothing in the codebase shows how a new interaction or structure should work, the first idea is a sample of one. Make two or three real alternatives before choosing.

- Make each alternative cheap and concrete: a throwaway page, a stub, a sketch of the types (**prototype**). Compare them side by side against the same criteria.
- Make them differ in kind, not in detail. Three shades of one idea explore nothing.
- When the choice is expensive to reverse, run them as a bake-off (**delegate**) with a written rubric.
- It applies most where the outcome depends on feel rather than logic: interactions, flows, APIs others will call.
- Record what you chose and why, and what you rejected, in the PR or an ADR.
