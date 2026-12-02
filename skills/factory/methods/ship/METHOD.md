---
name: ship
stage: Ship
summary: "Get a verified change reviewed, merged, and released."
---
# Ship

Get a verified change reviewed, merged, and released.

> **Scope:** do only this method. Do not start another method or a playbook. When done, offer the next step and stop.

## Modes

| When | Read |
|---|---|
| Writing the PR title and body | [pr-body](pr-body/GUIDE.md) |
| Cutting small ordered commits, and sizing or splitting changes | [commits](commits/GUIDE.md) |
| Pre-launch checklist, staged rollout, and rollback | [release](release/GUIDE.md) |
| Setting up or changing automated quality gates | [pipelines](pipelines/GUIDE.md) |
| Watching a release after it goes out | [post-release-watch](post-release-watch/GUIDE.md) |
| Writing docs, RFCs, PR text, or commit messages | [writing](writing/GUIDE.md) |
| Removing AI tells from any prose | [unslop](unslop/GUIDE.md) |

## Rules

- Only verified changes ship.
- Merging needs the human's approval.

## Done when

The change is merged with approval and the post-release signals are checked.

## Reply

What shipped, the evidence, the approval, and what is being watched.
