# Round two: design

Status: proposal, nothing has run. Round one: [REPORT.md](REPORT.md). It changed ursus (commit "Complete briefs for a unit of work"), so this round tests the new version.

## Questions

1. **Change:** when a graph and its code exist and the wishes change, do both end up right? Are all reached nodes found, old decisions replaced, no false statement left?
2. **From scratch:** does a graph of a whole product carry the whole product? And can someone build *some* of its features from it, without missing the basis they need and without building the rest?
3. **Is ursus worth it?** Round one had no run without ursus. This round has one for every task.
4. **Did the fixes work?** Decisions in nodes, `sync` clean, no rule missing from a brief.

## Track A: change an existing graph and its code

Start: the open arm's result of round one, rebuilt from the pinned original plus `bases/CASE.patch`. Code and graph agree there, apart from weaknesses that the reviews found and nobody fixed.

| Case | Request (short) | Why it is hard for the graph |
|---|---|---|
| **api-medium** sharing items | Sharing becomes an **invitation**: access starts only when the person accepts, they can decline, and it lapses after 14 days. Existing shares stay valid. | Changes the access rule nearly every node relies on; the first mail now says something else; needs a reversible migration. |
| **ui-medium** discussions | **Pins become personal:** everyone pins for themselves, no limit, no admin rule. Pins of today become the pins of the admins of that team. | Reverses recorded rules. The limit and the admin rule stand in at least five nodes: some must go or be replaced, others only reworded. ursus has no command to remove a node. |
| **api-complex** meal plan copy | `skip` and `replace` work **per meal type** instead of per day, and a copy can be **undone** for 24 hours. | The day rule stands in a decision (`DEC-MPCOPY-SLOTS`), in behaviors and in the API contract (`skippedDays` loses its meaning); the one-event decision has to be extended to undo. |
| **ui-complex** select similar | Choose **what counts as similar** (kind, stroke, background, font) in a small dialog that remembers the choice; the shortcut repeats the last choice. | The graph contains a known contradiction (`SIM-01` against `DEC-SIM-SELECT`) right next to the change. |

Three ways to do each task:

| Way | Who does what |
|---|---|
| **one** | One agent changes graph and code in one commit. This is what the workflow asks for, and round one never tried it. |
| **split** | One agent changes the graph, others implement from it, with the graph and skills at hand. |
| **none** | One agent, same request and code. The graph and everything about ursus are removed from the repository. |

One run per case and way, plus two more runs of **ui-medium** and **api-medium** in all three ways, to see how much results vary by chance: 24 flows.

## Track B: a product from scratch

Two products, each about twice the size of round one's. An author writes the graph for the *whole* product. Then:

| Way | Task |
|---|---|
| **all** | Build everything, unit by unit. |
| **some** | "Build only features X and Y for now." The features need a basis that belongs to others. Nobody tells the agent which. |
| **none** | One agent builds everything from the request, without ursus. |

**api-scratch, "Shiftbook"** (FastAPI): volunteer shifts of a neighbourhood kitchen.
People and roles; shifts with a number of places; signing up; a waiting list that moves up by itself; swapping shifts between two people; hours per person and month; a calendar feed; a digest of open shifts. *Some* = signing up and waiting list.

**ui-scratch, "Tripboard"** (React/TypeScript, browser only): plan a trip together at one screen.
Days and entries; reordering by mouse and keyboard; costs in several currencies with a split between travellers; packing list with templates; search; export and import as a file; print view; undo. *Some* = days with reordering, and costs.

Two runs each: 12 flows. Both products are described as an owner would, without any architecture. Each request holds two deliberately vague points and one wish that conflicts with another.

## What is handed over

- Units consist of behaviors, features and foundations only. The harness rejects a unit that lists policies, decisions, domains or contracts: these must arrive through links. This is the real test of `context`; in round one the authors chose the rule nodes by hand.
- The brief is one `ursus context ID...` call per unit.
- For **some**, the brief is `ursus context X Y --subtree`.

## What is measured

| Question | Measure | How |
|---|---|---|
| Product right? | Hidden tests: the new wishes, what must *not* change, and the defects that audits found in round one | Same tests for all ways |
| Tests any good? | Share of prepared faults that the agent's own tests notice; about eight per case, described by effect ("the lapse date is off by one day") | Evaluator plants each one in every result |
| Graph right afterwards? | Statements that are now false; nodes that had to change against nodes that did; duplicates; contradictions left | List of affected nodes written before the runs, then checked by hand |
| Decisions kept? | Choices in the commit message or work log that are in no node | Script, then evaluator |
| Brief complete? | Rules that bind a unit but are missing from its brief; things agents had to look up or guess | Script and work logs |
| *Some*: scope kept? | Unrequested features built; basis missing or built differently from the graph | Hidden tests, evaluator |
| Code quality | Ranking of the results of one task, with graph, commit texts and names of the ways removed | Separate reviewer who does not know about ursus |
| Effort | Cost, minutes, tool calls, size of briefs | Recorded |

After each flow with ursus, the coherence skill reviews the change (track A) or the audit skill the product (track B). Its verdict is compared with the measures above.

## Keeping the agents unaware

As in round one (own namespace, neutral names, ordinary prompts, `blindcheck`), and in addition:

- The records of round one are public, so the agents get no GitHub credentials, and `blindcheck` also reports any request to GitHub that mentions ursus or this repository.
- Base repositories get a plain history without the notes of round one.
- In **none**, neither prompt nor repository mentions specs or graphs.

## Changes to the harness

1. Build bases from `bases/`; four generated files of api-medium come from its setup.
2. The ways `one`, `split`, `none`, `all`, `some`, and repeated runs.
3. Unit check, planted faults, reviewer without knowledge of ursus.
4. Project suites run alone after all agents, so that load causes no timeouts. Every command's exit code counts (done).
5. A pilot with one small flow of each way before the round, to find faults in the setup cheaply.

## Effort

About 36 flows with 110 to 130 agent sessions. Going by round one's prices (0.30 to 1.00 USD per session, 33 USD in total) roughly **90 USD** at list price.

Cheaper: leaving out the repeated runs brings it to about 50 USD, but then differences between the ways cannot be told from chance.

## Known gaps in ursus that this round will meet

Left as they are, since each needs a decision and the round will show how much it matters:

- Two decisions of category `stack` in one layer (web framework, database) are an error (`ambiguous_propagation`). Track B will run into it.
- No command to remove or rename a node; `new` cannot set constraints or create several nodes at once.
- A behavior's verification is one string that mixes command and assertions.

## Prediction, to be checked against

- **one** beats **split** in cost and is equal in quality.
- **none** is cheapest and passes about as many tests of the new wishes, but breaks more of what should not change.
- In ui-medium at least one false statement about the pin limit stays in the graph.
- **some** builds too much rather than too little.
