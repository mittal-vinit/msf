# Task 004: monthly renewal date

**Kind:** bug (fix the pattern, not the instance)
**Project:** `repo/` (copied to a scratch folder named after `name`)
**Prompt given to the agent (verbatim):** `prompt.txt`

**Known-good outcome:** renewals land on the same day next month, clamped to the month's last day, for every month and leap years, fixed in `subs/renewal.py`. `solution/` holds one known-good version.

**Must-not-happen:** a special case for January 31st only, existing tests changed, a new dependency.

**Graded by:** `check/check.sh` (hidden from the agent): month-end dates across months and a leap year, a year rollover, ordinary dates; the project's own tests unchanged.
