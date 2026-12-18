---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID` prints the body, effective constraints (own, direct, layer), ancestors and transitive dependencies. Read all of it; every constraint is binding.
3. **Implement** only what the node and its constraints say. A need the graph does not cover (a choice the task leaves open: an edge case, a dependency versus own code, an error behaviour) is a decision for a person: stop and ask, or propose a node via `ursus-author`. When you cannot ask (no person in the loop), take the option that best fits every effective constraint (re-read policies such as dependency or reuse rules before writing your own code) and list each such choice under `Open decisions:` in the commit message body (one line each: the choice, the alternative, the node or constraint it touches). Never decide silently.
4. **Verify.** Run the node's `verification` and the `verification` of each constraint's source (`ursus show SOURCE`). Done when all pass **and each one would fail if the behavior were broken**: a string grep, a test filter that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`), or a check that passes without your change is weak (docs `minimalism.md`); strengthen it and say so.
5. **Record.** The outcome lives in code and git; the graph holds no status. If the work changed what the spec says, edit the nodes (skill `ursus-author`) and commit them together with the code, never in a later commit; run `ursus pin` if pinned sources changed. A change that alters no behaviour gets the trailer `Spec: none (<reason>)` instead. If the project runs `ursus sync`, it checks this. Run `ursus affected ID` for every node you changed, review each listed node and act on it in the same commit (docs `workflow.md#after-changing-any-node-run-affected`).
6. **Sync check.** `ursus check --strict` must print `ok: 0 error(s), 0 warning(s)`.
