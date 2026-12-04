# Decision log

Part of **figure-it-out**. Any long or unattended run can keep one by reading this file by path (`../figure-it-out/decision-log.md`) instead of inventing a format.

## Format

One TSV file, one row per decision. Cells stay on one line, and evidence is a pointer, not prose. Columns:

- **ts:** ISO 8601 time, UTC.
- **phase:** the phase or workstream.
- **decision:** what was chosen or done, one line.
- **why:** the reason, in plain words.
- **evidence:** a commit, PR number, `file:line`, or an artifact path. Never a paragraph.
- **result:** the outcome: `tests green`, `reverted`, `pixel-diff 0`, `INCONCLUSIVE`, `open`.

```
ts	phase	decision	why	evidence	result
2026-05-24T09:02:00Z	frame	counted the work first, about 100 components	wanted the size before a long run	commit 3a9f1c2	5 things to settle first
2026-05-24T09:40:00Z	harness	took screenshots of the old version	compare old against new	scripts/snapshot.sh, baseline/	120 reference screenshots
2026-05-24T12:30:00Z	widget	threw out a worker's result: its screenshots were blank	checked the files, not its summary	worktree reset	reverted, brief tightened
```

## Logging a row

Write each row the way you would tell a teammate (**unslop** applies). Append with [scripts/log.sh](scripts/log.sh) `<logfile> <phase> <decision> <why> <evidence> <result>`: it stamps the time, writes the header on first use, flattens tabs and newlines, and quotes any cell that starts with `=`, `+`, `-` or `@` so a spreadsheet never runs it as a formula. Evidence often comes from PR titles and file names, which are untrusted text; use the script rather than a bare `printf`.

Log decision points, not every action: a fork chosen, a unit done with its check result, a pivot or revert and its trigger, a blocker, a gate fixed. One row per iteration in a loop.

A run is one agent conversation. When a run adds to a log that already has rows, its first row has phase `start`, naming the time range of earlier rows it did not write, and its own identity as evidence. Before adding rows in a later turn, read the last rows to see whether another run wrote since. Use `start` for nothing else.

## Where it lives

By default it is a working file, not committed: `decisions.tsv` in the work directory, or `.audit/<task-slug>.tsv` when several efforts run at once; add it to `.gitignore` when you create it. Commit it when a reviewer needs the trail to trust the result, after reading it through first.

Never log secrets, tokens, credentials or private user data, in any cell. Point at where a value lives, never paste it.

Append only. A wrong call gets a new row that supersedes it; never edit or delete a row.

## Audit before handing back

1. **Against the session.** Walk this run's rows against what actually happened, from the session's own record (`../../hosts/README.md` says where a host keeps session logs; otherwise, from the conversation). Every row maps to a real decision; every pointer resolves and shows what the row claims; a fork or abandoned approach that shaped the work but is missing gets a row. Correct with new rows, never by editing.
2. **Second reviewer.** Start a fresh-context reviewer (see **delegate**), on a different model family when your host offers one, to read the log and the evidence its rows point at (the session itself only when it stays inside your host, or with the user's go-ahead), and flag what the user should look at: decisions with weak evidence, checks claimed without proof, choices that look risky in hindsight, gaps a skim would miss. It is a scan, not a redo.

End the reply with an **Attention** section: `reviewed by <reviewer>` on its own line, then each flag pointing at rows. "No flags" is a valid value.

Read a log with `column -s$'\t' -t decisions.tsv`; GitHub renders a committed TSV as a table.
