# Claude skills

The `skills/` directory holds five [Claude skills](https://docs.claude.com/en/docs/claude-code/skills). Each drives the `ursus` CLI only (no MCP) and points to these docs instead of repeating them. Install `ursus` first (`cargo install --path crates/ursus-cli`).

| Skill | Use it to |
|---|---|
| `ursus-author` | Add, edit, remove or rename nodes and edges (`init`, `new`, `link`, `unlink`, `remove`, `rename`, `fmt`, `pin`), ending in `check --strict`. |
| `ursus-implement` | Implement a node: `context`, code, run verifications, keep the graph in sync. See [workflow](workflow.md#implement-a-behavior). |
| `ursus-audit` | Compare spec and code, report drift per node. See [audit](workflow.md#audit-code-against-the-graph). |
| `ursus-coherence` | Review a code change against the nodes it touches: stale or missing nodes, code beyond the spec. See [one commit](workflow.md#keep-spec-and-code-in-one-commit). |
| `ursus-review` | Vet a graph with `lint`, `stats` and the [minimalism checklist](minimalism.md#checklist-for-a-reviewer). |

Installation is described in the repository README. Commands used are in the [CLI reference](cli.md).
