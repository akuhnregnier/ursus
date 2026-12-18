# Ethos

## Why a graph

A prose specification is read linearly, drifts from the code, and cannot be queried. A spec graph splits the specification into **atomic nodes** (one behavior, one decision, one policy each) joined by **typed edges**. A tool or an agent can then ask precise questions: what must hold for this node, what does it depend on, what changed.

## Principles

These follow from the format and its checks; each is enforced or supported somewhere concrete.

1. **Everything needed to manifest the system is a node.** Not only behavior: technical decisions, domain concepts, policies and repository scaffolding are nodes too ([node types](node-types.md)).
2. **Normative content is separated from commentary.** `expectation`, `statement`, `constraints` and `verification` are normative. Everything under `metadata` (rationale, notes, owner, tags, rejected alternatives) is informative.
3. **Verification belongs to the node.** Every node except the two grouping types must carry a `verification`; the schema rejects a behavior or contract-shaped node without one.
4. **One source of truth per fact.** Links are stored only in the source node and only forward; inverse edges are computed. `graph.index.json` is a derived edge list, never authoritative.
5. **Status is not stored.** Draft versus approved is derived from version control (branch, pull request, merge), not from a field. No node schema has a status property, and unknown fields are rejected (`additionalProperties: false`).
6. **Cross-cutting rules are stated once.** A policy or decision is attached to a grouping node with `constrains`, and [propagation](constraints.md) carries it to everything below, instead of repeating it in every behavior.
7. **Tamper evidence.** `graph.json` may pin the sha256 of each node file, and derived nodes pin the sources they were derived from ([pinned artifacts](examples/pins.md)).
8. **Minimal.** Add a node only when it removes an ambiguity or a divergence risk; see [minimalism properties](minimalism.md).

## What ursus is not

- Not an MCP server: the graph is plain files, manipulated through a CLI and ordinary file edits.
- Not a project tracker: there is no status, assignee or schedule in the format (`metadata.owner` is informative text only).
