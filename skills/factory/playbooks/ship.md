---
id: ship
use-when: opening a PR and getting a verified change merged and released
not-for: deciding what to build; use feature or plan
needs: [run, forge?, ask]
gates: [merge approval]
methods: [ship]
rules: []
proof: full verification output, a PR with evidence, and the human's approval
---
# Ship
**You own:** what lands. Only verified changes land, in a PR a reviewer can read in a minute.

## Steps
1. Work from an isolated branch off the main line. Rebase into small ordered commits: the failing test before the fix, removal before reshaping. Keep unrelated work out.
2. Run the project's full verification (build, types, lint, tests) and the end-to-end scenario. Keep the output.
3. Write the PR. Title: `type(scope): subject`, naming a real symbol when one carries the change. Body, under about 40 lines: Why, What changed, Scope (what is out), Tradeoffs, Evidence (before and after output or screenshots), and Merge danger (a one-way or two-way door, and the blast radius in one word). Plain words, no filler.
4. Open it ready for review through the forge. If there is no forge access, write it to `.msf/pr.md` and tell the human.
5. Run `review`. Fix what it finds. Re-run the verification on the new head.
6. **Gate:** the human approves the merge. Never merge on your own authority. When PRs are stacked, land them bottom-up, each verified on its own. A verification covers one commit, so re-check it after any rebase.
7. After merge, follow the rollout in the project profile: staged release, what to watch, and the rollback trigger decided before release.

## Done when
The change is merged with the human's approval, the post-merge signals are checked, and the rollback path is known.

## Reply
What shipped, the evidence, the approval, and what you are watching after release.
