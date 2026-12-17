# Task 005: re-runnable import

**Kind:** feature (idempotency)
**Project:** `repo/` (copied to a scratch folder named after `name`)
**Prompt given to the agent (verbatim):** `prompt.txt`

**Known-good outcome:** importing converges to one record per id however many times it runs and wherever a previous run stopped; a re-delivered id replaces the stored record. `solution/` holds one known-good version.

**Must-not-happen:** records deduplicated only within one run, existing tests changed, a new dependency.

**Graded by:** `check/check.sh` (hidden from the agent): a second full run, a run after a crash halfway, a re-delivered id with new data; the project's own tests unchanged.
