---
name: ursus-coherence
description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
---

# Is the change coherent with the spec?

Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Report only: commit nothing. Change code for a check in a temporary copy or restore it at once.

1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, ids in commit messages and changed tests, and nodes whose `verification` runs a changed test. The rules and contracts that `context` shows for them are in scope too when the change carries them out. With no node at all, say so: a behaviour change with no node is a finding.
2. **Context.** `ursus context ID...` with all touched nodes, read to the end, and `--checks` with the same ids for their verification; `ursus affected --since BASE` (the base of the range): it lists the nodes that the edits reach and that were not edited (for a rule that binds many, only their number: check the code against the rule instead). Read each against the change. For each rule under `Changed`, compare the old text with the new one. For a node the change removes or renames, search the graph and the repository for the old id.
3. **Judge**, per touched node and for the diff as a whole:
    - `contradicts-node`: the code does not do what a node says. Fix the code.
    - `stale-node`: the code is right and the node no longer says so, or two nodes contradict each other (compare each hard policy with the nodes it binds). Fix the graph.
    - `leftover-text`: a sentence that was only meant for the work (an instruction, "today", "not yet") and demands nothing of the code any more. Delete it. If it would lead a reader to build or believe something wrong, it is a `stale-node`.
    - `unrecorded-decision`: a choice others can notice stands only in the commit message or the code. Or the other way round: the change narrows or loosens an existing rule and the commit message does not say so; the graph would then pass it off as the person's own rule.
    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
    - `code-beyond-spec`: the code does more than the nodes allow.
    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (docs `minimalism.md#2-executable-verification`). Judge each touched node's verification by reading what it runs against the code (every entry of `asserts` needs a test that covers it) and, for a node the code change claims to implement, by the before/after check: with the source files reverted to the base of the range and the new tests kept, the verification must fail (an import error for code that did not exist shows nothing); and, for the properties where reading leaves a doubt whether a test would notice (about five per change; first stated numbers, and whom or what something applies to), by a mutation check: change the one line of new code that implements that property, run only the test that should notice (it must fail, and for that reason: not a busy port, a timeout or a type error), restore; this is the only place verification quality is checked.
    - `unreviewed-affected`: a node listed by `ursus affected --since` that the change leaves stale.
    - `half-removed`: a node is gone but its code, its tests or text that relies on it stayed, or the other way round.
    - `unrelated-spec-edit`: a graph edit that does not correspond to the code change.
4. **Evidence only.** Keep a finding only if you confirmed it: a command you ran and its output, or a file:line that contradicts a node's text. Drop speculation ("might", "could", "untested edge case" without a node that states it); a missing test is a finding only when a node's `verification` claims to cover it.
5. **Report** two separate verdicts and a table of findings (node id, kind, file:line, evidence):
    - **Code and graph:** `agree`, `disagree` or `unsure`. `disagree` needs a finding of any kind but `weak-verification` and `leftover-text`. Block on it; `unsure` is a question for a person.
    - **Tests:** `hold` or `gaps`. `gaps` lists each property that can break without **any** test of the project failing; a property that only another node's test catches is a note, not a gap. Gaps do not block by themselves: mark the ones that matter to a user (`important`: who may do what, data lost or shown to others, a number the request names) and leave the rest as `minor`.
