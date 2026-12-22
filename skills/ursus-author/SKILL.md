---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per user-visible capability, shared rules as policies and decisions that constrain the feature or layer they cover, scaffolding as a foundation.
1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). Name an assertion for every property the node states.
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one.
5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`; rationale goes in `metadata`). Then `ursus fmt` and `ursus pin` (pins are not refreshed by `fmt`).
6. **Spec ahead of code.** A node the code does not satisfy yet (a new behavior, a decision not carried out) has a verification that fails or names a missing test; by the one-commit rule it belongs in the commit that implements it. When asked for a spec-only change, say so to the person, write the verification as the exact test the implementer must add, and list each such node under `Open decisions:` in the commit body. A superseded decision's `verification` must not contradict its successor: reword it to what still holds, or say in the commit body that it now fails by design.
7. **Same commit as the code.** A node edit that describes a code change goes into that change's commit (docs `workflow.md#keep-spec-and-code-in-one-commit`). After editing ANY node, run `ursus affected ID`, review each listed node and act on it in the same commit (`workflow.md#after-changing-any-node-run-affected`).
8. **Remove or rename** (docs `workflow.md#remove-or-rename-a-node`). A behavior, contract or rule that is no longer wanted: `ursus remove ID`, in the commit that removes its code and tests. Never leave it with a note that it is obsolete. A replaced decision stays and is superseded (step 4). Run `ursus affected ID` before removing, since nothing lists it afterwards.
    - `remove` refuses while other nodes link to the node: reword or relink each of them first. `--unlink` only for links that no longer mean anything.
    - `ursus rename OLD NEW` only when the id misleads.
    - Both print `text still names ID: NODE FIELD`: edit each of these texts. Then search the rest of the repository for the old id.
9. **Read it as the implementer will.** `ursus context ID...` for the nodes that will be built together: is every rule they need there, does anything contradict, are the nodes under "Named in the text above but not included" linked if they are needed?
10. **Done when** `ursus check --strict` prints `ok: 0 error(s), 0 warning(s)` and `ursus fmt --check` exits 0. A formatter of the repository that also rewrites JSON must leave the graph directory alone (docs `cli.md#fmt`). Fix each finding at its code (validation (docs `validation.md`)). Never add status fields.
