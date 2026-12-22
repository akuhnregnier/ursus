# ursus

ursus is tooling and documentation for **spec graphs**: a directed, typed graph of small specification nodes, stored as one JSON file per node, from which a system can be built and checked, mostly by AI agents.

The format is the one defined by [oco-adam/specgraph](https://github.com/oco-adam/specgraph) (`specgraphVersion` `1.0.0`). It departs from it deliberately, above all in two points: a behavior's `verification` is a [list of checks](node-types.md#verification-entries), and [several decisions of one category](layers.md#several-decisions) may reach a node. ursus formalises it: its own JSON Schemas, a stand-alone integrity checker, and tooling to validate, vet and work with a graph. No MCP server is involved; agents use the command line and plain files.

!!! note "Where the facts in these pages come from"
    Every rule here is taken from the schemas and the checker/propagation code that ursus implements (`node.schema.json`, `graph.schema.json`, `check.rs`, `constraints.rs`) and from the golden test data recorded against upstream specgraph at commit `b93833d`. Where documentation of the format says more than the code enforces, the page says so.

## Start here

| If you want to... | Read |
|---|---|
| understand why a graph and not a document | [Ethos](ethos.md) |
| learn the vocabulary and the file layout | [Concepts](concepts.md) |
| know which fields each node type needs | [Node types](node-types.md) |
| know what each link means | [Edge types](edge-types.md) |
| know which constraints apply to a node | [Constraints and propagation](constraints.md) |
| decode a failing check | [Validation and error codes](validation.md) |
| see complete small graphs | [Examples](examples/index.md) |
| drive an agent from the graph | [Workflow with agents](workflow.md) |
