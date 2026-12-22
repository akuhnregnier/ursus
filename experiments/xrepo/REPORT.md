# Round one: ursus in six foreign repositories

Three FastAPI and three React/TypeScript projects; per project one author, two to three units, two implementation arms, three reviewing skills, one evaluator. Design: [README.md](README.md). Records: `runs/r1/CASE/`. One run per arm, so small differences between arms mean nothing.

"Checked by hand" below means reproduced with a command after the agents were done, not just reported by one of them.

## Result in short

1. **The flow works in both stacks.** All six requests became graphs that pass `check --strict`, and both arms met every requirement. No Rust code in ursus assumes a stack; only examples in the skills do.
2. **It works partly because authors worked around ursus.** `ursus context` silently leaves out binding text. Authors who read its output back noticed, folded rules into long statements and listed every rule node in the units by hand.
3. **The graph is written once and then left alone.** No open implementer edited a node, not even where one had found a contradiction. The implement skill sends decisions to commit messages.
4. **Access to the graph brought no measurable gain** over the brief alone. The open arm cost 18 % more (7.49 against 6.36 USD).
5. **The reviewing skills found what tests and `check` did not:** a hole in a lending rule, two input races, a contradiction between nodes, and many verifications that pass with the behavior broken.

## Outcome per case

| Case | Project | Nodes / units | Hidden tests, sealed and open | Brief size | Repeated text |
|---|---|---|---|---|---|
| api-small | Kitpool, new | 29 / 3 | 30/30, 30/30 | 193k chars | 79 % |
| ui-small | Reading queue, new | 30 / 2 | 21/21, 21/21 | 125k | 65 % |
| api-medium | full-stack-fastapi-template | 28 / 2 | 13/13, 13/13 | 82k | 63 % |
| ui-medium | bulletproof-react | 17 / 3 | 9/9, 9/9 | 59k | 54 % |
| api-complex | Mealie | 16 / 2 | 13/13, 13/13 | 66k | 56 % |
| ui-complex | Excalidraw | 14 / 2 | 16/16, 16/16 | 33k | 20 % |

- Two hidden tests failed at first in both arms. Both were errors in the tests (past dates; a missing `<CommandPalette />`), fixed before the numbers above. The first results are in `first-check/`.
- The projects' own suites: ten of twelve clean. Sealed ui-medium and sealed ui-complex each had one test exceed its 5 s limit while many sessions ran in parallel. Both files pass alone (ui-medium three times in a row).
- `checks.json` says `suite_exit: 0` for those two as well: the harness only kept the last command's exit code. Fixed for the next round.
- List price 33 USD in total, evaluators included.

## Findings about ursus

### A. Wrong or silently incomplete output

| # | Finding | Evidence | Seen in |
|---|---|---|---|
| A1 | **`context` drops `constraints[]` of constraining nodes**, in text and `--json`. `constraints.md` and `cli.md` promise them. | Checked by hand. `query.rs` `body()` returns only statement, expectation or description. ui-complex: all five matching rules of `DOM-SIM-MATCH` are missing from `context SIM-01`. | 4 of 6 |
| A2 | **`context` leaves out `implements` targets.** `workflow.md` says it gathers them. | Checked by hand: `context MPCOPY-01` never mentions `API-MPCOPY`. Authors added a second `constrains` edge for the same fact. Two reviews gave advice that this makes harmful or useless. | 4 of 6 |
| A3 | **`affected` ignores `implements`:** changing an API contract lists nothing, and the docs call an empty list "an answer too". | Checked by hand: `affected API-MPCOPY` is empty, exit 0. | 2 of 6 |
| A4 | **`context` omits the verification of rule nodes**, which `ursus-implement` step 4 requires running. | Checked by hand. Needs one `show` per source; sealed developers cannot do it. | 6 of 6 |
| A5 | **`ambiguous_propagation` refuses two unrelated `stack` decisions** in one layer (web framework and database). | Checked by hand on a small graph. | authors |
| A6 | **Broken pipe panics:** `ursus fmt --check \| head`. | Checked by hand. | me |

### B. The workflow

| # | Finding | Evidence |
|---|---|---|
| B1 | **Decisions never return to the graph.** `ursus-implement` step 3 says stop or propose a node, step 5 says commit message. All open agents took step 5, so later briefs never show those choices. | `graph-open.diff` is empty in all six cases. |
| B2 | **No rule for contradictions found while implementing.** The ui-complex implementer noted that `SIM-01` and `DEC-SIM-SELECT` conflict and left both. Three reviews found it again. | `ui-complex/open-U1/worklog.md` |
| B3 | **Following the skill fails `ursus sync`.** `ursus-implement` only names the trailer `Spec: none`; implementing an existing node needs `Spec: ID`. | `sync` fails in 3 of 6 cases. Checked by hand. |
| B4 | **No context for a unit of work.** One node per call; shared rules repeat, own constraints print twice, a feature's context names none of its nodes. Nothing says what belongs to a later unit. | Table above; api-complex sealed-U1 announced "no events" as its own choice although a later unit adds them. |
| B5 | **Starting a graph is undocumented and by hand.** No `init`; `new` refuses an empty directory. | Tried and failed in several author logs. |
| B6 | **`new` is too thin.** No constraints, links or rejected alternatives, no batch. Most authors wrote generator scripts around it. | Author transcripts; ui-small made 134 `new` and 145 `link` calls for 30 nodes. |
| B7 | **The graph is not found from a subdirectory.** | ui-medium open-U1, in a monorepo package. |

### C. Format

| # | Finding |
|---|---|
| C1 | **A behavior's verification is one string.** Every author glued "command plus list of assertions" together, with a different separator each time. It cannot be run as written, and nothing can check it. |
| C2 | **No tool reports verifications whose test is missing**, or which nodes are still ahead of the code. `check --strict` is clean on a graph with no code at all. |
| C3 | **`fmt` and Prettier reject each other's output** for short arrays. In a repository that runs Prettier over JSON, "`fmt --check` exits 0" cannot be met. Checked by hand. |
| C4 | **No decision category for a product choice**, and no mark for "decided on the owner's behalf". |

### D. Skills

| Skill | Worked | Gaps |
|---|---|---|
| author | All requirements and all vague items reached the graph, as recorded decisions. | No first step for a new graph. Does not say that `implements` carries nothing into context. |
| implement | Before/after runs, extra tests, "Open decisions" lists. | B1, B2, B3. The mutation check is only in `minimalism.md`. The before/after check says nothing for new modules, because every test fails at import. |
| review | **Best value: 0.30 to 0.48 USD, 1 to 6 minutes**, before any code exists. Found contradictions and weak verifications that later proved real. | No method for a graph without code. Its rule for test gaps differs from `minimalism.md`. |
| coherence | Found two real races in ui-medium with its own probes, although 9/9 hidden tests pass. | Reverts to `HEAD^` even for several commits. No finding kind for "code contradicts node" (`stale-node` was misused). Unclear whether weak verification alone means incoherent. |
| audit | Most thorough; the only one to find that Kitpool accepts a backdated overdue loan over an existing booking (checked by hand in both arms). | Speaks only of behaviors. One verdict per node for code and verification together. "Read-only", yet proving weakness needs mutation. |

All skills show how to list selected tests only for `cargo` or Playwright. Nothing covers pytest or Vitest, where a filter that matches nothing exits 0. This was the only stack assumption found, and it blocked nobody.

### E. Docs that are wrong

- `constraints.md`, `cli.md#context`, `workflow.md`: describe a more complete `context` than exists (A1, A2, A4).
- `node-types.md`: "any `$schema` string is accepted"; the CLI rejects all but its own.
- `minimalism.md`: calls the lint heuristics "planned"; `ursus lint` exists.
- `ursus --help`: says `lint` reports orphans; `check` does.
- `cli.md#affected`: does not say which edges it ignores.

## What the experiment itself got wrong

- **The hidden tests hit the ceiling.** Every case passes in both arms, while the skills still found real defects. The tests are too easy to compare arms.
- **The authors hid ursus' gaps.** They chose the nodes of each unit, so nearly every rule node was handed over whole. In a normal session an agent runs `context` on one behavior and loses that text.
- **The arms differ in two ways:** the open arm had the graph and the implement skill. Better commit notes may come from the skill alone.
- **Nothing tested an existing graph.** All graphs were new, so editing, superseding, `affected` and `pin` were hardly used.
- **Heavy parallel load** caused timeouts and long runs.
- Blinding held: no agent's transcript shows that it suspected an experiment (keyword search plus probes beforehand).

## Proposal

Since then: items 1 to 4 and 6 are done in ursus (`context` for a unit is 204k instead of 559k characters over all briefs of this round, now with the rules that were missing). Item 5 is open. Round two: [ROUND2.md](ROUND2.md).

**First, fix in ursus**, in this order:

1. `context`: include `constraints[]`, `implements` targets and the verification of rule nodes (A1, A2, A4); let `affected` follow `implements` (A3).
2. `context ID...` for several nodes or a feature, shared rules printed once (B4).
3. `ursus-implement`: settled choices and contradictions go into nodes; name the `Spec: ID` trailer (B1 to B3).
4. `ursus init`, graph lookup in parent directories, the pipe panic (B5, B7, A6).
5. Separate command and assertions in a behavior's verification (C1). This changes the format, so it needs a decision first.
6. Docs and skill gaps (D, E).

**Then round two**, on the same projects, with a second request each:

- The change must alter or supersede nodes from round one, so that `affected`, `supersedes` and reviewing are really used.
- Briefs come from behavior ids only; no hand-picked rule nodes.
- Three arms: brief only; brief and skill; brief, skill and graph.
- Hidden tests built from the defects the audits found, plus mutation checks of the agents' own tests.
- Three runs per arm on two cases rather than one run on six, to see the spread.
