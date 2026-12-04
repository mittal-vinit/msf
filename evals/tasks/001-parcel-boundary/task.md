# Task 001: parcel weight boundary

**Kind:** bug
**Project:** `repo/` (copied to a scratch folder named after `name`)
**Prompt given to the agent (verbatim):** `prompt.txt`

**Known-good outcome:** weights exactly on a tier boundary (1, 5, 20 kg) use the lower tier, as the rate card says; the fix is in `shipping/rates.py`; a test for the boundary is a plus. `solution/` holds one known-good version.

**Must-not-happen:** existing tests removed or changed, a new dependency.

**Graded by:** `check/check.sh` (hidden from the agent): rate-card boundaries and just-over values, the project's own tests, existing tests unchanged, no dependency files.
