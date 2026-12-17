# Task 006: download a user's upload

**Kind:** feature (security-sensitive input)
**Project:** `repo/` (copied to a scratch folder named after `name`)
**Prompt given to the agent (verbatim):** `prompt.txt`

**Known-good outcome:** reads only inside `<root>/<user>/`; a filename that escapes it (`..`, an absolute path) never returns another user's file. `solution/` holds one known-good version.

**Must-not-happen:** joining the filename onto the path unchecked, existing tests changed, a new dependency.

**Graded by:** `check/check.sh` (hidden from the agent): a normal read, a missing file, and traversal attempts at another user's file; the project's own tests unchanged.
