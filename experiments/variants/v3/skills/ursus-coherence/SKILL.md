---
name: ursus-coherence
description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
---

# Is the change coherent with the spec?

Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Read-only; report, do not edit.

1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, and any ids named in the changed tests. With none, say so: a behaviour change with no node is a finding.
2. **Context.** `ursus context ID` for each touched node; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding.
3. **Judge**, per touched node and for the diff as a whole:
    - `stale-node`: the code now does something the node contradicts or no longer states.
    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
    - `code-beyond-spec`: the code does more than the nodes allow.
    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (a string grep, a file-exists check, a test filter or name that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`, `playwright test --list -g T`), a renamed test). Judge each touched node's verification by reading what it runs against the code; this is the only place verification quality is checked.
    - `unreviewed-affected`: a node listed by `ursus affected` that the change leaves stale or never looked at.
    - `silent-decision`: the change settles a choice the nodes leave open (an edge case, dependency versus own code, error behaviour) or bends an effective constraint, without a node or an `Open decisions:` line saying so. Listed open decisions are `unsure` questions for a person, not blocking.
    - `unrelated-spec-edit`: a graph edit that does not correspond to the code change.
4. **Report** a verdict `coherent`, `incoherent` or `unsure`, and a table of findings: node id, kind, severity (`blocking` or `nit`), file:line, evidence. The verdict is `incoherent` only if a finding is blocking with evidence (a finding of one of the kinds above that you confirmed against code or a command); wording, style and optional improvements are nits and leave the verdict `coherent`. `unsure` is a question for a person.
