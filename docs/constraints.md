# Constraints and propagation

A node's **effective constraints** are everything a conforming implementation of that node must satisfy. They come from three sources, in this order of listing:

1. the node's own `constraints[]` strings;
2. constraining nodes reached by the **direct rule** (through `contains` ancestors);
3. constraining nodes reached by the **layer rule** (through layers the node depends on).

The rules below are those pinned by the golden data (23 query graphs) recorded from upstream specgraph.

## Own constraints

`constraints` is an array of strings on a behavior or contract-shaped node. It applies to that node **only**. It is never inherited by contained nodes. Result: `origin` direct, not inherited, distance 0.

## Direct rule: down through `contains`

> A constrainer X is effective on node N if and only if X `constrains` M for some M in {N} together with all `contains`-ancestors of N.

- Propagation is **downward only**: a constraint on a behavior never affects its feature.
- It is transitive over any number of `contains` levels.
- It is a **union** over several parents: a node contained by two features inherits constraints from both.
- `constrains` itself **never flows over `depends_on`**: a dependency does not pick up its dependents' constraints, nor the reverse.
- The constraint is borne by the constraining node (its `statement` and its `constraints[]`; `ursus context` prints both), with the path `constrainer -> attach point -> ... -> N` along which it travelled. If several routes exist the shortest is reported.
- The constraint is marked **inherited** when the attach point is not N itself.

```text
POL-PRIV-01 --constrains--> NOTES --contains--> NOTES-02
```

## Layer rule: through dependencies on layers

Layers carry shared guidance. From a node N the tooling does a breadth-first search (hop distance) over:

- the node's `depends_on` targets, and
- the node's `contains` **parents that are grouping nodes** (`feature` or `layer`).

Every reached node of type `layer` (other than N) is a **layer dependency** at distance d, the hop count of the nearest route.

For each such layer L, take L and everything in the `contains` closure of L. Every constrainer that applies to any of those nodes under the direct rule becomes effective on N, with:

- `via_layers` including L (all layers it came through, nearest first),
- `precedence_distance` = the smallest d among them,
- origin `layer`; or `direct+layer` if it is also effective by the direct rule (distance 0).

Decisions inside a layer's closure are reported as **propagated decisions** (they are not "constraining nodes" by themselves unless something `constrains` them).

### Superseded guidance is dropped

Of everything that reaches a node, by the direct rule or through layers, a `supersedes` target (transitively) of another node that also reaches it is removed. Where the successor does **not** reach, the replaced rule stays, and `ursus context` marks it `(superseded by ID)` and prints the successor along with it. That is usually a missing link: give the successor the `constrains` links of the rule it replaces, and take them off the old one.

### Competing decisions

All remaining decisions apply, also several of one `category`. If two of them contradict each other, one has to `supersede` the other; see [Several decisions](layers.md#several-decisions).

## Result ordering and provenance

Each effective constraint reports:

| Field | Meaning |
|---|---|
| source | the constraining node, or the node itself for an own string |
| path | node path from the source to N |
| inherited | true if it does not apply at N itself |
| origin | `own`, `direct`, `inherited`, `layer`, or `direct+layer` (`ursus_core::query::constraints_of`) |
| via_layers | layers it came through, nearest first |
| distance | `precedence_distance`: 0 for direct, otherwise hops to the nearest layer |

Own strings come first, then constraining nodes ordered by (distance, node order in the graph).

## Rules for the whole product

A rule that holds everywhere constrains the feature that stands for the product, and every feature is somewhere below it:

```text
POL-A11Y --constrains--> APP --contains--> CHECKOUT, CATALOG, ... --contains--> their behaviors
```

One link is enough, and a feature added later is bound as soon as `APP` contains it. Linking the rule to each feature instead works only until somebody forgets one. `ursus context --titles` points out a rule that is linked to at least half of the features like that; `ursus root` lists the rules on single features when a graph gets its root.

`ursus init` makes the first feature the graph's `root`. In a graph without one, `ursus root APP` sets it. With a root, `ursus new` and [`ursus lint`](cli.md#lint) (`outside_root`) name the features and behaviors that it does not contain.

## Reading it in practice

- To state a rule once for a whole subtree, create a node (policy, decision, design token) and `constrains` the grouping node that covers the subtree.
- To state a rule for every feature that uses a layer, put the constrainer in the layer (or in a node the layer contains) and make features `depends_on` the layer.
- A narrower rule that must replace a broader one: `supersedes`.
- Constraint order is not precedence: the model reports all applicable constraints; resolving real conflicts is a matter of graph design (see [minimalism](minimalism.md)).

Worked examples: [a policy constrains a feature](examples/policy.md), [layers and supersedes](examples/layers.md).
