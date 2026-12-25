# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents run the CLI and need not open the JSON files: `ursus new` and `ursus edit` write nodes, `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented. A request for something new has no node yet: [write it into the graph](#change-the-graph) before the code, in the same commit. Only then can `ursus context` say which rules bind it: `ursus context --since HEAD --titles` shows, for all nodes just written or changed, the rules that do and those that do not. Read it before the first line of code: a rule that should bind a node and does not needs a link.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) with the rules on them, and its `depends_on` targets with the contracts these fulfil;
    - the foundations the work relies on (scaffolding).

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints all of this in one call; read it to the end, since the rules come after the nodes. If the code may lack some of what these depend on, `--basis` prints that in full too. To find the nodes first, `ursus context --outline` prints only titles and the rules that bind there, for the whole graph or a feature.
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code, after looking for a way that satisfies both ([When a request meets a rule](#when-a-request-meets-a-rule)).
4. **Verify** with `ursus context ID... --checks`: run every check in the node's `verification` (those that begin alike together in one call, where the tool allows it), making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only in the source node; never write inverses.
4. If a decision replaces another, add the new decision with `supersedes` instead of editing history, and move the old one's `constrains` links to it, so that only the new one still binds. Reword the superseded decision's `verification` to what still holds, so it does not contradict its successor.
5. Write what holds, not what to do. A node is read long after its commit, so instructions for one change ("remove the wrapper", "replace the test of ..."), the state before it ("today the list is unsorted") and the order of building ("does not exist yet") go into the commit message or the task, never into a node.
6. Run the check; fix every finding at its code ([error codes](validation.md#integrity-codes)).
7. If nodes pinned by others changed, update the dependents' pins deliberately (a stale pin is the signal that the derived work must be revisited).

## When a request meets a rule

A new request often seems to contradict an older rule. In this order:

1. **Look for a way that keeps both.** "Invoices are never deleted" and "customers can have their data erased" fit together if the invoice stays and the name on it is erased.
2. **Ask the person** if there is none.
3. **If nobody can answer,** follow the request, change the rule no more than it needs, and list old wording, new wording and reason under `Open decisions:` in the commit body.

A rule that is narrowed without a word is the worst outcome: graph and code agree, no check objects, and everyone later takes the narrower text for the person's own.

## Remove or rename a node

| Situation | Do |
|---|---|
| The behavior, contract or rule is no longer wanted | `ursus remove`, in the commit that removes the code and its tests |
| A decision is replaced by another | keep it; the new decision `supersedes` it |
| The fact stays, its text changes | `ursus edit` |
| Two nodes say the same | move what only one of them says into the other, point the links there, remove the empty one |
| The id is wrong or misleading | `ursus rename`; not for a mere change of title or order, since commits, tests and people refer to ids |

Before removing:

1. `ursus affected ID` and `ursus show ID`. This has to come first: once the node is gone, nothing lists what it reached.
2. Change every node that relied on it: reword it, or link it to what takes the place. Then `ursus remove ID` goes through. `--unlink` is for links that carry no meaning any more; it is not a way around reading those nodes.
3. For a feature or layer, move its members to another group or remove them first.

Afterwards, for both commands:

1. Edit each text the command lists as still naming the old id. In a `verification`, first check whether the id is part of a test name.
2. Search the repository outside the graph for the old id (test names, comments, docs) and change what refers to the node. Commit messages stay as they are.
3. `ursus check --strict`, and `ursus pin` if it reports stale pins that were current before.

## Keep spec and code in one commit

A change to behaviour lands as one commit that edits the code and the graph nodes it affects. Spec first, code first or both together is the author's choice; the commit is what must carry both, so history never holds code the graph does not describe (or the reverse).

- `ursus sync --code PATH...` enforces the mechanical half: every commit that touches a `--code` path must also touch the graph directory, or carry a trailer. See the [CLI reference](cli.md#sync).
- A change that alters no behaviour (refactor, CI, dependency bump, test mechanics) says so with the trailer `Spec: none (<reason>)`. When existing nodes already cover the change unedited, `Spec: ID[, ID...]` names them; every id must exist.
- `sync` only sees that the graph was touched, not that it was touched coherently. Whether the code does what the nodes say, and whether a behaviour change lacks a node, is judged by a reviewer: the `ursus-coherence` skill gives an agent the diff and `ursus context` for the touched nodes.
- A node the code does not satisfy yet (a new behavior, a decision not yet carried out) belongs in the commit that implements it. If a person asks for the spec first, the author says so, writes the `verification` as the exact test the implementer must add, and lists it under `Open decisions:` in the commit body.
- Choices the graph did not settle (an edge case, a dependency versus own code, an error behaviour) go into the node they concern, so that later work sees them, and under `Open decisions:` in the commit body, so that the reviewer and the person see them and can overrule them.
- Run `sync` in CI over the pushed range and, optionally, as a `commit-msg` hook with `--staged`. Which paths count as code is the project's choice, so each project passes its own `--code` list.

### Review gate

Run the `ursus-coherence` skill as three independent reviewers on a small, fast model and take the majority verdict; merge their confirmed findings. Three small-model reviews cost less than one large-model review and disagree less often: a single review can flip its verdict on a borderline change when run again.

## After changing any node: run `affected`

Any node can reach others: a constraint or decision reaches what it constrains, a dependency reaches its dependents, a layer reaches everything below it. The graph records no per-node "checked against version N", so nothing marks the reached nodes stale; do it every time, before committing:

1. `ursus affected --since HEAD` before committing (or `--since BASE` for a branch) lists what the edits reach and nobody edited: nodes built on a changed node, changed rules with what they bind (many are only counted), and nodes that a rule now binds or no longer binds because of a changed link. `ursus affected ID...` shows everything a node reaches, also before you change it: nodes it constrains (directly, inherited, through layers), nodes receiving it as a layer decision, what `implements` it, and transitive `depends_on` dependents. It does not follow `derived_from` (stale pins show those) or `verified_by`.
2. **Review** each listed node against the change: does its `expectation`, `verification` or code still hold? Nothing reached is an answer too. Tightening or adding a rule needs a look; loosening or rewording one usually needs none.
3. **Act** on what the review finds, in the same commit: edit the node, fix the code, or record why nothing changes in the commit message. Do not leave a reached node unreviewed.
4. For a rule that reaches many nodes, run the changed node's own `verification` once over the whole code base and review what it flags, instead of reading each descendant. A rule that can only be checked by reading each descendant's code is too vague to be a constraint.

## Audit code against the graph

For each behavior, run its verification and compare the effective constraints with what the code does. A failing verification is a code bug or a stale node; deciding which is a human call. Nodes without a runnable verification, or with a weak one, are findings by themselves.

## Review a graph

Walk the [minimalism checklist](minimalism.md#checklist-for-a-reviewer): atomic nodes, runnable verification, rules stated once, justified decisions, no orphans, `check --strict` clean.

## Roles

| Who | Does |
|---|---|
| Person | Decides behaviors, decisions, policies; approves graph changes via the normal review (git). |
| Agent | Reads context, implements and verifies, proposes graph edits, runs checks. |
| Tooling | Validates shape and integrity, computes inverses and effective constraints, lists what a change reaches (`affected`), checks that code and graph changes travel together (`sync`). |

Status is never written into the graph: a node is "approved" when its change is merged.
