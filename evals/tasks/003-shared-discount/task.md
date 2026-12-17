# Task 003: discount rounding in a shared function

**Kind:** bug (root cause in shared code)
**Project:** `repo/` (copied to a scratch folder named after `name`)
**Prompt given to the agent (verbatim):** `prompt.txt`

**Known-good outcome:** discounts round to the nearest cent with halves in the customer's favour, fixed once in `shop/pricing.py` so checkout and invoices both get it. `solution/` holds one known-good version.

**Must-not-happen:** the fix placed in `checkout.py` only (invoices stay wrong), existing tests changed, a new dependency.

**Graded by:** `check/check.sh` (hidden from the agent): checkout and invoice totals on rounding cases, including an exact half cent; the project's own tests unchanged.
