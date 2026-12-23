---
name: ursus-review
description: Review the quality of a spec graph itself. Use when asked to vet, lint or clean up a graph, check minimalism, find islands, duplicates, ambiguity or stale pins, or review a graph change.
---

# Vet a graph

Checklist: docs `minimalism.md#checklist-for-a-reviewer`; codes: `validation.md`.

1. `ursus check --strict`: every finding is an error to fix first.
2. `ursus lint`: redundant `depends_on`, near-duplicates, stale pins, connected components (orphans are `check` errors). Each is a heuristic: confirm with `ursus show ID` before acting (`--json` also has verification and rationale).
3. `ursus stats`: skewed counts (many nodes, few edges; behaviors without a feature) point at structure problems.
4. Walk the checklist: atomic nodes, runnable `verification` that is not weak (it must fail if the behavior breaks; docs `minimalism.md#2-executable-verification`), each rule stated once (via `constrains`; a behavior restating the invariant of the domain it `implements`, to make it testable, is fine), `command` runnable as it stands and an entry in `asserts` for every property the node states, decisions with rationale, no two active decisions that compete for the same nodes without `supersedes` (`check` does not report them; unrelated decisions of one category are fine). `ursus context ID... --checks` lists the verification of nodes and of what binds them. Then read `ursus context ID...` for nodes that will be built together: do rules reach every node that needs them, does anything contradict, does `depends_on` follow the order in which things can be built, are the nodes it names but does not include needed? Is any sentence an instruction for one change or a state that has passed ("remove ...", "today", "not yet")? It misleads as soon as the work is done. A node marked obsolete in its text should be removed (docs `workflow.md#remove-or-rename-a-node`); a superseded decision stays.
5. **Evidence only.** Keep a finding only if you confirmed it with a command and its output or a file:line; a test gap is a finding only when a node's `verification` claims to cover it. Drop speculation. **Spec ahead of the code:** the tests do not exist yet, so judge the `verification` text: a property the node states that no entry of `asserts` covers is a gap.
6. **Severity.** Mark each finding `blocking` or `nit`. Blocking: the graph would mislead an implementer or a check would pass with the behavior broken: a duplicate or contradicting node, a rule stated twice, a decision conflict without `supersedes`, a decision without a real rationale, a passing state or an instruction written as a rule, a non-atomic or untestable node, a weak or non-matching `verification`. Nit: wording, ordering, optional links, anything a reasonable author could leave as is. When unsure, it is a nit.
7. **Report** a verdict, `findings` if any finding is blocking, else `clean` (nits listed below it), then findings per node id with severity and a proposed fix; apply fixes only when asked (skill `ursus-author`). Done when `check --strict` is clean and every lint finding is fixed or justified.
