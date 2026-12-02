# Capabilities

Playbooks ask for capabilities, not products. Map each capability to whatever your environment offers. If it is missing, use the fallback and say so in your reply.

| Capability | Meaning | Fallback when missing |
|---|---|---|
| `run` | Execute commands in the project and read their output | None. Without this, stop and tell the human |
| `task-list` | A checklist you can tick as steps finish | A checkbox list in `.msf/runs/<id>/plan.md` |
| `subagent` | A fresh-context worker you give a self-contained brief and get a report back from. For delegated tickets its judgment and care levels come from [delegation.md](delegation.md) and the project profile | Do the work yourself in a separate pass: save your findings to a file, then redo the next pass from the artifacts alone, ignoring your earlier reasoning. Say that independence is weaker |
| `isolation` | A separate branch, worktree, or directory per parallel worker | Work sequentially |
| `drive` | Exercise the real running thing the way a user does (UI, CLI, API call, job) and capture the output | The project's end-to-end command from the profile. If there is none, mark the result "unverified on the real surface" |
| `tracker` | Where specs, tickets, and issues live. Its operations are in `.msf/tracker.md` | Markdown files under `.msf/issues/` |
| `forge` | Where pull requests live and are reviewed | Write the PR text to `.msf/pr.md` and tell the human to open it |
| `ask` | Put a question to the human and wait | Stop, write the question as the last thing in your reply |
| `schedule` | Wake yourself on an event or timer | Run iterations in the current session. When you must stop, write the exact command or prompt that resumes |
| `record` | Keep files that outlive the session | Files under `.msf/` |

## Roles

Playbooks name roles, never models.

- **lead:** plans, reviews, verifies. Owns the outcome.
- **builder:** writes the change.
- **reviewer:** checks a change against rules and intent.
- **adversary:** tries to break a change and proves what it finds.
- **worker:** carries out one ticket from a brief. Its kind, judgment level, and care level come from [delegation.md](delegation.md).

Where the environment allows, use a different session for the reviewer and adversary than for the builder, and a different model if one is available. Record role hints in `.msf/project.md`. When there are no hints, use what you are running on.
