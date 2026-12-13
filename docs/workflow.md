# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI. Command names below are those of the [CLI reference](cli.md); sgui's `just spec ID` (print a node and what links to it) is the closest existing equivalent of a lookup.

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).
3. **Implement** only what the node says. Anything not in the graph is a decision for a person, not for the agent.
4. **Verify** by running the node's `verification`, and the verification of each effective constraint's source.
5. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only in the source node; never write inverses.
4. If a decision replaces another, add the new decision with `supersedes` instead of editing history, so layer propagation stays unambiguous.
5. Run the check; fix every finding at its code ([error codes](validation.md#integrity-codes)).
6. If nodes pinned by others changed, update the dependents' pins deliberately (a stale pin is the signal that the derived work must be revisited).

## Audit code against the graph

For each behavior, run its verification and compare the effective constraints with what the code does. A failing verification is a code bug or a stale node; deciding which is a human call. Nodes without a runnable verification are findings by themselves.

## Review a graph

Walk the [minimalism checklist](minimalism.md#checklist-for-a-reviewer): atomic nodes, runnable verification, rules stated once, justified decisions, no orphans, `check --strict` clean.

## Roles

| Who | Does |
|---|---|
| Person | Decides behaviors, decisions, policies; approves graph changes via the normal review (git). |
| Agent | Reads context, implements and verifies, proposes graph edits, runs checks. |
| Tooling | Validates shape and integrity, computes inverses and effective constraints. |

Status is never written into the graph: a node is "approved" when its change is merged.
