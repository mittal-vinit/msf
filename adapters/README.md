# Adapters

The factory files under `skills/factory/` are provider-neutral. An adapter maps them onto one agent host: which tool provides each capability, and which workers fill each judgment level, care level, and kind. Adapters may name products. Nothing in `skills/factory/` may.

To use one, copy its "Worker levels" block into the target repo's `.msf/project.md`.

| Adapter | For |
|---|---|
| [claude-code.md](claude-code.md) | Claude Code, with the savvy-flow-plus worker agents |

`trackers/` holds tracker operation sheets (create, read, list, comment, label, close, blocking). The `setup` playbook copies the right one into `.msf/tracker.md`.

To add an adapter: write the capability mapping, the Worker levels block, and the host's limits (what it cannot do and the fallback the playbooks will use).
