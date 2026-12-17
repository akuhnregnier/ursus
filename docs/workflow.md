# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).
3. **Implement** only what the node says. Anything not in the graph is a decision for a person, not for the agent.
4. **Verify** by running the node's `verification`, and the verification of each effective constraint's source.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only in the source node; never write inverses.
4. If a decision replaces another, add the new decision with `supersedes` instead of editing history, so layer propagation stays unambiguous.
5. Run the check; fix every finding at its code ([error codes](validation.md#integrity-codes)).
6. If nodes pinned by others changed, update the dependents' pins deliberately (a stale pin is the signal that the derived work must be revisited).

## Keep spec and code in one commit

A change to behaviour lands as one commit that edits the code and the graph nodes it affects. Spec first, code first or both together is the author's choice; the commit is what must carry both, so history never holds code the graph does not describe (or the reverse).

- `ursus sync --code PATH...` enforces the mechanical half: every commit that touches a `--code` path must also touch the graph directory, or carry a trailer. See the [CLI reference](cli.md#sync).
- A change that alters no behaviour (refactor, CI, dependency bump, test mechanics) says so with the trailer `Spec: none (<reason>)`. When existing nodes already cover the change unedited, `Spec: ID[, ID...]` names them; every id must exist.
- `sync` only sees that the graph was touched, not that it was touched coherently. Whether the code does what the nodes say, and whether a behaviour change lacks a node, is judged by a reviewer: the `ursus-coherence` skill gives an agent the diff and `ursus context` for the touched nodes.
- Run `sync` in CI over the pushed range and, optionally, as a `commit-msg` hook with `--staged`. Which paths count as code is the project's choice, so each project passes its own `--code` list.

## Change a node others depend on

A constraint, decision or dependency near the top of the graph can reach most nodes. The graph records no per-node "checked against version N", so nothing marks them stale; do it deliberately:

1. `ursus affected ID` lists what the change reaches: nodes it constrains (directly, inherited, through layers), nodes receiving it as a layer decision, and transitive `depends_on` dependents.
2. Run the changed node's own `verification` once over the whole code base. A rule that can only be checked by reading each descendant's code is too vague to be a constraint.
3. Review only what that run flags, plus the listed nodes whose own `verification` touches the same area. Loosening or rewording a rule needs no re-check; tightening or adding one does.

## Audit code against the graph

For each behavior, run its verification and compare the effective constraints with what the code does. A failing verification is a code bug or a stale node; deciding which is a human call. Nodes without a runnable verification are findings by themselves.

## Review a graph

Walk the [minimalism checklist](minimalism.md#checklist-for-a-reviewer): atomic nodes, runnable verification, rules stated once, justified decisions, no orphans, `check --strict` clean.

## Roles

| Who | Does |
|---|---|
| Person | Decides behaviors, decisions, policies; approves graph changes via the normal review (git). |
| Agent | Reads context, implements and verifies, proposes graph edits, runs checks. |
| Tooling | Validates shape and integrity, computes inverses and effective constraints, lists what a change reaches (`affected`), checks that code and graph changes travel together (`sync`). |

Status is never written into the graph: a node is "approved" when its change is merged.
