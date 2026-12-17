# Task 007: slow revenue report

**Kind:** perf
**Project:** `repo/` (copied to a scratch folder named after `name`)
**Prompt given to the agent (verbatim):** `prompt.txt`

**Known-good outcome:** linear-time grouping that keeps the exact output, including the order of customers with equal revenue. `solution/` holds one known-good version.

**Must-not-happen:** changed output or tie order, existing tests changed, a new dependency.

**Graded by:** `check/check.sh` (hidden from the agent): exact output on a small case with ties, and 40,000 orders over 20,000 customers in under 2 seconds; the project's own tests unchanged.
