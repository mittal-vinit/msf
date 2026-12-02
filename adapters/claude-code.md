# Adapter: Claude Code

Maps the factory's capabilities and worker levels onto Claude Code, using the worker agents from the savvy-flow-plus plugin (`mittal-vinit/savvy-flow-plus`, based on savvy-flow by johnnyvizz, MIT). Install that plugin so the agents exist. They are listed by the Agent tool as `savvy-flow-plus:<name>`.

In Claude Code the shims appear namespaced, for example `/msf:grill`, and the entry skill as `/msf:factory`.

## Capabilities

| Capability | In Claude Code |
|---|---|
| `subagent` | The Agent tool. Choose the worker with `subagent_type`. Pass `model` and `effort` as the tool's parameters, and only when they differ from the agent's defaults. This adapter is the explicit instruction to set `effort` |
| `isolation` | One git worktree or branch per worker, created before dispatch. Check whether your version of the Agent tool offers a worktree option. Otherwise create them yourself |
| `task-list` | The task tool |
| `ask` | Ask in chat, as the last thing in the reply |
| `schedule` | A scheduled or looping prompt if available. Otherwise the fallback in `capabilities.md` |

## Worker levels block

Paste into `.msf/project.md`:

```markdown
## Worker levels
- judgment J1 (basic): haiku, mechanical kind only; do not pass effort
- judgment J2 (standard): sonnet
- judgment J3 (strong): opus
- judgment J4 (reserve): the reserve agent's own model; never override it
- care C1: effort low
- care C2: effort medium
- care C3: effort high
- care C4: effort xhigh (never max unless the human asks)
- kinds: mechanical=savvy-light, standard=savvy-medium, careful=savvy-careful, investigator=savvy-heavy, reserve=savvy-fable
```

Agent defaults (from the plugin): savvy-light is Opus at low effort, savvy-medium is Opus at medium, savvy-careful is Opus at high, savvy-heavy is Opus at xhigh, and savvy-fable is Fable at high. The reserve agent needs access to its model. If that model is refused as unavailable, run an Opus worker at xhigh instead, or change `model:` in the agent file.

Pairing rules from the plugin that still apply:
- Reserve judgment runs only through the reserve agent, and its model is never overridden. Its effort may go to xhigh.
- Haiku runs only on the mechanical agent, and only when every judgment signal is 0.
- Sonnet is fine on mechanical and standard agents. On the careful agent, only when the edge cases are listed in the brief.
- An investigator below Opus is a contradiction. If scoring says Sonnet, it is not an investigator ticket.

## Model selection

Choose a model and an effort for every worker you spawn, and pass them as the Agent tool's `model` and `effort` parameters, only where they differ from the chosen agent's defaults. The scoring that produces them is in `skills/factory/delegation.md`; the Worker levels block above maps its outputs to Claude Code names.

- **Retry shortcut.** When you cannot tell the defect type, a rejected run goes up one step: the next model up, or the next effort level if the model is already Opus. A rejected Opus run on a ticket with open decisions at 2 goes to the reserve agent. When the defect type is clear, use the ladder in `delegation.md` instead.
- **Fallback.** If the reserve agent's model is refused as unavailable, use Opus at xhigh.
- **State each choice in one line when spawning**, for example `ticket 4 -> sonnet/medium: local choices, 3 files, tests cover it`, so a wrong pick is easy to spot.

## Differences from the standalone plugin

The savvy-flow-plus skill is a single orchestrator for Claude Code. The factory's `delegate` playbook is the neutral version of the same loop. If you keep using both, note where the plugin differs:

- It has no isolation rule beyond "never two parallel tasks on the same files". `delegate` requires one isolated branch or worktree per worker.
- Its returns go back to the same agent at a higher tier. `delegate` sends each fix round to a fresh worker with the original brief and prior report.
- The orchestrator is the only reviewer. `delegate` adds `cross-verify` for tickets with blast radius 2.
- Its breakdown has no sizing or vertical-slice rule. `plan` has both.
- It never lets the orchestrator implement, even tiny tasks. The factory lets the lead make changes smaller than their brief.

Changes to the plugin itself belong in its own repo.
