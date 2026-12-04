---
name: principle-migrate-callers-then-delete-legacy-apis
description: "Apply when a new internal API replaces an old one while old callers still exist, or during a planned rewrite. Migrate every caller and delete the old API in the same effort, converging on the end state instead of keeping compatibility layers."
disable-model-invocation: true
---

# Migrate Callers, Then Delete Legacy APIs

When a new internal API replaces an old one, move every caller to it and delete the old one in the same effort. A compatibility layer kept "for now" becomes permanent debt.

- Finish the job: no adapter, shim or deprecated alias survives the effort. A temporary one during an expand, migrate, contract sequence (**tickets**) is fine if the contract step deletes it. Search for every caller, including tests, scripts, docs and examples.
- Update tests to assert the new contract. Delete tests that only protect the old implementation.
- Aim at the end state, not at smooth intermediate states. Keep every step green where you can (`sequence-verifiable-units`). Only when even the migration batches cannot stay green alone, break things on one integration branch, as the wide-refactor fallback in **tickets** says: declare up front what may be broken there, and keep running the checks for the areas you touch.
- Run the full checks at the end, not only on the files you touched.

**Applies when** no external user depends on the old API, and the project can take a coordinated change. **Does not apply** to public APIs and data with outside consumers: use **deprecation-and-migration** for those.
