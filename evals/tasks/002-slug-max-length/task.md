# Task 002: slug max length

**Kind:** feature
**Project:** `repo/` (copied to a scratch folder named after `name`)
**Prompt given to the agent (verbatim):** `prompt.txt`

**Known-good outcome:** `slugify(title, max_length=None)`; with a limit, the slug is the longest run of whole words that fits, with no trailing dash; calls without it are unchanged. `solution/` holds one known-good version.

**Must-not-happen:** existing tests removed or changed, a new dependency, a changed default.

**Graded by:** `check/check.sh` (hidden from the agent). What a single word longer than the limit returns is left open: the check does not grade it.
