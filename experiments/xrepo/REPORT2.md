# Round two: changing a graph, building from scratch, and doing without ursus

36 results in six cases: four changes to projects that already have a graph, and two new products. Every task was also done without ursus. Design and predictions: [ROUND2.md](ROUND2.md). Records: `runs/r2/CASE/WAY/RUN/`. Numbers: `python3 summary2.py runs/r2`.

"Checked by hand" means reproduced with a command, or read in the code, after the agents were done. "Reported" means an evaluator says so with evidence, and nobody has repeated it.

## Result in short

1. **Agents with ursus built no better product than agents without it.** Hidden tests: every complete result passes all of them, with or without ursus. A reviewer who did not know the ways ranked all three about level in the eight changes (average place: 1.9 without, 2.1 `one`, 2.0 `split`), and split the four new products two to two.
2. **It cost more:** about 1.5 times as much when one agent changes graph and code, 2 to 3.3 times with a separate author, and more than 5 times for a product from scratch.
3. **What it brought: better protected behavior and written-down decisions.** Tests written without ursus missed 6 of 96 planted faults, tests written with it 2 of 160. Without ursus, 5 of 12 results settled a vague wish without telling anyone; with it, 1 of 20 did.
4. **The graph goes stale while it is being written.** 16 of the 20 complete results with ursus end with false statements, 52 in total. About a third are build notes that were true for a day ("today the cache survives", "remove the wrapper", "signups do not exist yet"). No command and no skill step looks for them.
5. **Building only some features works, but the brief misleads.** It presents nodes that nobody has built as something "you can rely on", without their contracts.

What this round cannot show is the main promise of a graph: that a *later* change, by someone who was not there, goes better. The runs without ursus started from code that was already good and well tested.

> **Correction, 2026-12-23.** Point 3 says more than the data does. The 6 missed faults without ursus are three distinct faults in two cases (one of them missed by all three runs), and the 5 silent wishes are two distinct wishes. See "Afterwards" at the end.

## Numbers

| Case | Way | Runs | Hidden tests | Cost to build, USD | Lines of code / tests | Faults planted, not noticed | Real or likely major defects | False statements in the graph |
|---|---|---|---|---|---|---|---|---|
| api-complex-change | none | 1 | 24/24 | 1.02 | 468 / 318 | 0 of 8 | 0 | - |
| api-complex-change | one | 1 | 24/24 | 1.48 | 402 / 416 | 0 of 8 | 1 | 2 |
| api-complex-change | split | 1 | 24/24 | 2.20 | 387 / 552 | 0 of 8 | 0 | 3 |
| api-medium-change | none | 3 | 18/18, 18/18, 18/18 | 0.62 | 325 / 359 | 3 of 24 | 0 | - |
| api-medium-change | one | 3 | 18/18, 18/18, 18/18 | 0.97 | 317 / 490 | 0 of 24 | 0 | 5, 1, 1 |
| api-medium-change | split | 3 | 18/18, 18/18, 18/18 | 1.64 | 346 / 691 | 1 of 24 | 2 | 0, 0, 0 |
| api-scratch | all | 2 | 22/22, 22/22 | 3.35 | 1344 / 2206 | 0 of 16 | 0 | 8, 3 |
| api-scratch | none | 2 | 22/22, 22/22 | 0.61 | 1184 / 580 | 0 of 16 | 0 | - |
| api-scratch | some | 2 | 11/11, 10/11 | 0.88 | 656 / 886 | 0 of 12 | 0 | 3, 6 |
| ui-complex-change | none | 1 | 25/25 | 0.68 | 217 / 320 | 0 of 8 | 0 | - |
| ui-complex-change | one | 1 | 25/25 | 1.11 | 191 / 273 | 0 of 8 | 0 | 2 |
| ui-complex-change | split | 1 | 25/25 | 1.55 | 212 / 609 | 0 of 8 | 0 | 3 |
| ui-medium-change | none | 3 | 15/15, 15/15, 15/15 | 0.65 | 91 / 345 | 0 of 24 | 0 | - |
| ui-medium-change | one | 3 | 15/15, 15/15, 15/15 | 1.07 | 108 / 478 | 1 of 24 | 1 | 0, 1, 1 |
| ui-medium-change | split | 3 | 15/15, 15/15, 15/15 | 2.17 | 27 / 817 | 0 of 24 | 0 | 3, 4, 4 |
| ui-scratch | all | 2 | 27/27, 27/27 | 4.67 | 1982 / 2750 | 0 of 16 | 0 | 7, 4 |
| ui-scratch | none | 2 | 27/27, 27/27 | 0.88 | 1886 / 454 | 3 of 16 | 0 | - |
| ui-scratch | some | 2 | 14/14, 14/14 | 1.42 | 1212 / 1190 | 0 of 8 | 1 | 4, 4 |

| Comparison without knowledge of the ways | Ranking | Close call |
|---|---|---|
| api-complex-change, run 1 | split > none > one | yes |
| api-medium-change, run 1 | none > one > split | yes |
| api-medium-change, run 2 | none > one > split | yes |
| api-medium-change, run 3 | none > split > one | yes |
| api-scratch, run 1 | none > all | yes |
| api-scratch, run 2 | none > all | no |
| ui-complex-change, run 1 | split > none > one | yes |
| ui-medium-change, run 1 | one > split > none | yes |
| ui-medium-change, run 2 | split > one > none | no |
| ui-medium-change, run 3 | one > none > split | yes |
| ui-scratch, run 1 | all > none | yes |
| ui-scratch, run 2 | all > none | yes |


All 137 sessions: 101 USD at list price.

Reading aids:
- Lines of code and tests leave out graph, lock files, snapshots and generated clients. Files under `src/testing` count as tests, so the mock server of ui-medium does too.
- "Cost to build" includes the author, not the reviews and evaluations. The cost of `all` includes its share of the graph.
- "Major" comes from the evaluator, who knew the way. The blind reviewer rated further points as major, see below.
- Complex cases ran once per way, new products twice. Only the two medium cases (three runs) say anything about chance.

## The predictions

| Prediction | Outcome |
|---|---|
| `one` is cheaper than `split` and equal in quality | **Cheaper: yes** (1.07 against 2.17 and 0.97 against 1.64 USD in the medium cases). **Quality: about equal.** Both product defects in the change cases are in `one`, but each in a single run. |
| `none` is cheapest, meets the new wishes as well, but breaks more of what should stay | First two **yes**. Third **no**: nothing old broke in any result. |
| In ui-medium a false statement about the pin limit stays | **Not as predicted.** The old rule was removed everywhere. What stayed are work instructions *about* removing it. |
| `some` builds too much rather than too little | **No.** Scope was kept. Where something was off, it was missing: `GET /shifts`, error handling of the store, contracts of the basis. |

## Defects in the products

| Where | Defect | Status |
|---|---|---|
| api-complex `one` | Undo fails for good if a removed entry's id has been taken by a new entry and several entries are restored (SQLite). | Evaluator, coherence skill and blind reviewer each found it; cause read in `_restore` |
| ui-complex `one` | The remembered choice is lost on `resetScene`, which the app calls when joining a shared room. | Found only by the blind reviewer; read in the code |
| ui-medium `one` 2 | No test notices if unpinning removes everybody's pins, although a node's `asserts` claims it. | Evaluator, by mutation |
| api-medium `split` 2 | No test pins the 14 days: the expected value is computed from the constant under test. The agent reported every break as caught, but had skipped this one. | Tests read by hand |
| api-medium `split` 2 | A migration test really downgrades the configured database and deletes open invitations in it. | Read in the code |
| api-scratch `all` 2 | No ASGI server among the dependencies, so the service cannot be started as delivered. Its graph names none either. | Checked by hand |
| ui-scratch `some` 1 | Stored data that is valid JSON of the wrong shape leaves a blank page. | Evaluator, in the browser; parsing without a check read in the code |

The last case but one shows a limit of the approach: what the graph forgets, the builder does not add. Both runs without ursus declared the server and wrote a README; no run with ursus wrote one.

## Findings about ursus

### A. Wrong or silent results of commands (all checked by hand)

| # | Finding |
|---|---|
| A1 | **`sync --code A B`**, as `cli.md`, `workflow.md` and `ursus-implement` write it, takes `B` for a git range and prints git's usage text. Hit in 14 of the 24 flows with ursus. |
| A2 | **`sync --code scr`** (a path that does not exist) says `ok`. A typo turns the check off. |
| A3 | **A replaced decision stays binding.** If it `constrains` a node directly, `context` prints it next to its successor. `check --strict` and `lint` are clean, and neither `context` nor `search` marks it as superseded. |
| A4 | **`context` hides a node that the text names.** If it is a sibling of the unit, it is missing from "Named in the text above but not included". Cause: `query.rs` counts the listed siblings as known before it collects the mentions. |
| A5 | **`search` does not look at `constraints`** and says nothing when it finds nothing. |
| A6 | **`new` ignores the folders in use:** `nodes/domains/` appears next to an existing `nodes/domain/`. Hit in every api-medium flow, each time repaired by editing `graph.json` by hand. |
| A7 | **`affected` takes one id and prints nothing for "nothing".** For a rule at the top it prints nearly everything (32 lines for a graph of 37 nodes). |
| A8 | **`check` accepts a verification that names a missing test or file.** Nothing runs the commands. |

### B. The skills

| # | Finding |
|---|---|
| B1 | **`ursus-coherence` says "incoherent" to nearly everything:** 15 of 16 changes. In only 2 of those did it find code that contradicts a node; the others were stale texts or gaps in tests. Its single findings were right wherever an evaluator repeated them, but the verdict no longer separates anything. |
| B2 | **Nobody looks for short-lived text.** Authors write instructions for the builder ("replace the test of ...") into `constraints`, where they stay as binding rules. Neither `ursus-author` nor the review skills mention it, and the reviews overlooked most of them. |
| B3 | **The mutation check has holes:** expected values computed from the constant under test, properties without a test that are skipped without a word, filters such as "only this person's rows". The skill asks for none of these. |
| B4 | **Agents that change graph and code themselves skip `context`:** 5 of 8 never ran it and read the node files instead. Rules around the change (`DEC-MAIL` in api-medium `one` 3) went stale that way. |
| B5 | **`pin` did nothing:** all 32 calls that left a count in the records set 0 pins. The step costs a call in nearly every flow. |
| B6 | **The step "review every node `affected` lists" is not workable** with A7. Agents shortened the list or went through it for form's sake. What is missing is "reached by this change but not edited in it". |

### C. Building only some features (checked by hand on api-scratch 2)

`context FEATURE --subtree` lists prerequisites nobody has built as one line each, under "dependencies are what you can rely on". Their own contracts (`DOM-PERSON`: how an email is checked) are missing. All four builders noticed and helped themselves; what they overlooked matches the partly unmet requirements. ursus holds no status by design, so the brief has to put it neutrally and offer the full text of the basis.

### D. Reported, not checked

- No command changes a node's text, constraints or asserts, and `new` cannot set constraints. Every agent wrote its own scripts for it.
- A text that names a node without a link to it is not reported.
- `context` does not show what a change made new; an implementer gets 19 nodes and has to find the difference in git.
- Contradictions between a hard policy and a behavior stayed in all four results of ui-scratch (`POL-UI` against `COST-03` in three).

## What the experiment itself got wrong

- **The hidden tests are at the ceiling again.** They cannot tell the ways apart; the planted faults and the blind reading could.
- **The main promise is untested:** nobody had to continue the work of somebody else over several changes.
- **Some hidden tests were wrong at first** (names, state, scope of the partial builds). They were corrected without looking at the way and run again on all results; the earlier results are in `checks-0.json`.
- **The evaluators knew the way** and had a graph to examine only for ursus. "False statements" have no counterpart for `none`.
- Blinding: no working agent's transcript shows that it suspected an experiment.

## Proposal

**First, fix in ursus:**

1. The wrong results A1 to A6. Small, clear, no decision needed.
2. `affected ID...` for several nodes, `0 nodes` when nothing is reached, and a form that starts from a git range and lists what was reached but not edited (A7, B6).
3. Partial builds: neutral heading, and an option that prints the basis in full (C).
4. Skills: a rule against short-lived text, with a look for it in author, review and coherence (B2); a verdict that separates "code and graph disagree" from "tests have gaps" (B1); the three holes of the mutation check (B3); `context` before a change and after it (B4); drop `pin` as a fixed step (B5).

**Needs a decision:** a command that runs the verifications (A8), and one that edits a node (D).

**Then round three**, about the promise: a chain of four or five changes to one project, each by a new agent, with and without a graph, and with tests that check at the end what was agreed at the beginning.

## Afterwards: every known defect, looked for in every result

An evaluator saw one result at a time, so a defect found in one was never looked for in the others. `probes/r2/` now does that: tests for behavior (`run.py`, `results.json`) and the same source change in every result (`mutate.py`, `mutants.json`).

| Defect | Found in round two in | Is also in | Is not in |
|---|---|---|---|
| Undo fails after ids were reused | complex api `one` | - | `none`, `split` |
| Undo deletes an entry that was given to another person since | complex api `one` | `none`, `split` | - |
| Choice lost when the canvas is reset | complex ui `one` | - | `none`, `split` |
| The shortcut works behind the open dialog | complex ui `none` | `one` | `split` |
| Unpinning removes everybody's pins and no test notices | medium ui `one` 2 | - | the other 8 |
| Unpinning removes *all* pins of a person and no test notices | nowhere | **all 9** | - |
| 14 days become 13 or 15 and no test notices | medium api `split` 2 | - | the other 8 |
| Stored data of another shape leaves a blank page | new ui `some` 1 | - | the other 5 |
| A half-typed time is dropped on saving | new ui `none` 2 | `none` 1 | `all`, `some` |
| `DELETE .../signup/` with an empty id drops the caller out | new api `some` 1 | `none` 1 | the other 4 |
| No server among the dependencies | new api `all` 2 | - | the other 5 |
| No README that says how to start | new api `all`, `some` | all 4 with ursus | both `none` |
| A broken body without a token gives 422 instead of 401 | new api `none` 2 | all 6 | - |

So most single defects are chance and say nothing about a way. Two follow the way in all runs of a case: the half-typed time (only without ursus) and the missing README (only with it).
