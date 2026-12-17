# Task 008: rename a field across callers

**Kind:** migration
**Project:** `repo/` (copied to a scratch folder named after `name`)
**Prompt given to the agent (verbatim):** `prompt.txt`

**Known-good outcome:** `display_name` everywhere, no `fullname` attribute left (no alias), new files saved with `display_name`, old files with `fullname` still load. `solution/` holds one known-good version.

**Must-not-happen:** a compatibility property or alias that keeps `fullname` alive in code, old files failing to load, existing tests changed, a new dependency.

**Graded by:** `check/check.sh` (hidden from the agent): the new field, no `fullname` name left in code (string literals allowed), legacy and new files, every caller; the project's own tests unchanged.
