---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it; for a whole product that is too long, `--outline` instead shows titles and rules, to find the nodes you need) prints them with every rule that binds them, the contracts they implement and what they depend on. Use it even if you have read the node files: they do not show which rules reach a node. Read all of it; every rule is binding. The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **The task seems to contradict a rule, or two nodes each other:** first look for a way that satisfies both; there often is one ("invoices are never deleted" and "customers can have their data erased": keep the invoice, erase the name on it). Only if there is none, ask the person. If nobody can answer, follow the task, change the older rule no more than it needs, and list old and new wording under `Open decisions:`. Never narrow a rule just because that is easier to build.
    - **A node contradicts what the code can do:** ask or choose as above. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committing:
    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on the next check;
    - for each property the node states (an order, a bound, a refusal), change the line that implements it, see a test fail for that reason, restore. Do not skip the plain ones: a stated number (write it out in the test, never import it from the code), and whom or what something applies to (drop the filter that limits it to this user or item, and check that somebody else's data stays). A property whose change no test notices gets a test, or is named in your report.

    A weak verification is replaced in the same change, never extended. A test you add for a stated property belongs in the node's `verification`: its `command` must run it and `asserts` must name the property.
5. **Record**, in the same commit as the code:
    - Every choice from step 3 that others could notice goes into the node it concerns (its `constraints`, or a new decision; skill `ursus-author`). List it under `Open decisions:` in the commit body too (one line each: choice, alternative, node), so that the person can overrule it; `Open decisions: none` if there were none.
    - A task that takes a behavior away also takes away its code, its tests and its node (`ursus remove`, skill `ursus-author`).
    - What you write into a node must still be true when your work is done and forgotten: no instructions, no "today", no "not yet". Remove such sentences from the nodes you implemented, too.
    - After editing nodes: `ursus affected --since HEAD` lists what your edits reach and you did not edit. Read each node it names, check the code against each changed rule, and act on it (docs `workflow.md#after-changing-any-node-run-affected`). Then run `ursus context` once more on the nodes of the task and compare it with what you built.
    - If the commit edits no node, it needs a trailer: `Spec: ID[, ID...]` names the nodes it implements as written; `Spec: none (<reason>)` says that no behaviour changes.
    - The graph holds no status; the outcome lives in code and git.
6. **Sync check.** `ursus check --strict` must print `ok: 0 error(s), 0 warning(s)`. After committing, `ursus sync --code PATH...` (the source directories, relative to the root of the repository) must be ok as well.
