# Round three: does a spec graph keep earlier agreements alive?

Twenty chains of five requests each, 100 sessions, each session a new agent that knows nothing of the ones before. Three ways: `none` (only the
repository), `notes` (`docs/product.md`, to be kept up to date), `graph` (`specgraph/` with the ursus CLI, skills and docs).
Design, rules and changes on the way: [ROUND3.md](ROUND3.md).

## Result

**In this test ordinary notes did better than the graph, for less money.**

*Later: after changes to ursus the graph chains lost nothing either, but still cost more than notes. See [The graph chains again](#the-graph-chains-again) with `context` changed, [A third time](#a-third-time-is-context-used-now), with `ursus edit` [A fourth time](#a-fourth-time-ursus-edit-and-less-read-twice) and, with six obstacles removed, [A fifth time](#a-fifth-time-are-fewer-calls-refused), and, with a look at which rules reach new nodes, [A sixth time](#a-sixth-time-do-agents-look-at-their-new-nodes); the last run repeats that with four more obstacles removed, [A seventh time](#a-seventh-time-was-the-sixth-luck).*

| | none | notes | graph |
|---|---|---|---|
| Earlier agreements that hold at the end, API | 95 % | **100 %** | 98 % |
| Earlier agreements that hold at the end, UI | 82 % | **100 %** | 96 % |
| Chains that lost at least one | 6 of 8 | **0 of 6** | 5 of 6 |
| USD per chain, API / UI | 2.79 / 4.31 | 3.08 / 4.88 | 5.24 / 6.13 |

1. **Writing agreements down pays off.** Agreements that the existing code contradicts ("no new messages that something has worked") held in
   29 % of the cases in the UI without a record, 83 % with a graph, 100 % with notes. Where the code shows the way, nearly every chain follows it (97 to 100 %).
2. **The graph lost five agreements in total, by two distinct mistakes, and both were made while writing the graph, not while reading it.** See below.
3. **The graph cost 70 % (API) and 26 % (UI) more than notes**, and is 1.6 to 1.9 times as long.
4. **A few lines are enough, if somebody writes them.** Three chains without a record began one on their own. The two in the API put 25 lines of
   rules into `backend/README.md` and held 30 of 30; the two that didn't held 27. One in the UI put three rules into `AGENTS.md`, among them "anything that
   cannot be taken back asks first", and was the only one of the four to hold that. (Seen afterwards, not planned as a comparison.)
5. Everything the requests asked for worked right after its step in nearly every chain (22 or 23 of 23), in all ways. All projects' own test suites pass at the end.

**How sure is this?** That a record helps in the UI: clear, the ranges don't overlap (19-21 of 24 against 23-24). In the API it shows only in the two chains without any. Graph against notes: 5 of 6 chains against
0 of 6, but it rests on two hidden tests, and graph chains of one project tend to make the same mistake. Read it as "the graph has shown no advantage, and has two weak spots that
can be named", not as a measured size.

**What this doesn't test:** both projects are small enough to read their notes in one go (2 500 words at the start, about 6 000 at the end). A graph is meant for more than
that. The notes were also a head start from ursus: they retell the graph that an ursus author wrote for the base.

## Why the graph lost agreements

### 1. A rule for whatever comes became a list of what is there (3 of 3 UI chains)

The owner: "Leave the ones that are there, but whatever we add from now on goes without." All three graphs turned that into a closed list, for example:

> Success raises a notification only for these: `Discussion Created`, ..., `Comment Created`, ... Any other successful action raises none.

Four steps later the home page got a reply form. All three showed `Comment Created`, as the list allows, and all three had linked the rule to the new feature;
two even named the message in their list of decisions for the owner. The notes say "nothing added from now on raises one", and all three chains followed it.

The likely push comes from us: `ursus-author` says "Write what holds, not what to do" and bans words about time, so that nodes don't grow stale.
"From now on" doesn't survive that, though here it *is* the rule. (Likely, not proved: no agent says why it wrote a list.)

The same can be seen from the other side: rules whose node says "including those added later" (the graph `api-chain/graph/2` has that in nearly every policy) all held.

### 2. An agent narrowed the owner's rule to solve a conflict (2 of 3 API chains)

Step 1: the history is complete, "whatever can be done to an item is found in its history". Step 3: superusers must not learn that there are comments,
and superusers can read the history. Both can be had: record comments and hide those entries from superusers. All notes chains and `graph/2` did that.
`graph/1` and `graph/3` changed the older rule instead ("writing or removing one is not an event"). They told the owner in their summary, but
the graph now states the narrowed rule as if it had always been the owner's. ursus finds nothing wrong: graph and code agree.

Nothing in a node tells the owner's words from an agent's reading of them, and the skills only say to choose and write the choice into the graph when nodes contradict each other, not to look first for a way that keeps both.
Without a record 2 of 4 chains lost the same agreement.

## What agents said about ursus

Checked by hand or measured; from the work logs of 30 sessions with a graph.

| # | What | How often | Checked |
|---|---|---|---|
| 1 | **`affected --since` lists nearly the whole graph** as soon as a product-wide rule changes or only gets a link to a new feature | logged in 6 of 6 chains | Over the 30 steps it lists 96 % of all nodes that were not edited, 87 % of them only because "a rule binds them" (`probes/r3/affected-size.py`). My addition after round two; fine for small changes, useless with product-wide rules |
| 2 | `ursus new` can't set `constraints` or links other than the parent, so agents create nodes and then edit the JSON with scripts | 3 chains | true |
| 3 | The per-type required flags are not marked in `ursus new --help`, though the skill points there | 2 chains | true |
| 4 | **No place for rules of the whole product.** Every API chain invented a root feature `APP`; the UI chains linked each new feature to seven or more rules by hand. Nothing says so when one is forgotten | 6 of 6 chains | true: `lint` has no finding for a feature that no such rule binds |
| 5 | Verifications may destroy shared state (a migration's downgrade) and nothing says so | 1 chain | true |

- **`ursus-coherence` was used in 2 of 30 sessions**, `ursus sync` in 12, `context` in 23. The review that might have caught the two mistakes doesn't take place unless someone asks for it.
- **Left-over instructions** ("one new Alembic revision with ...") are as common in the notes as in the graph, most from the base. They did no harm that we could find.

## Blind review

A reviewer looked at the final code of every chain without graph, notes, history or the name of the way, and a second one repeated six chains. They found the
lost agreements above on their own, and their other findings were then looked for in **all** chains (`probes/r3/probe.py`, `probe.json`).

| Finding | none | notes | graph |
|---|---|---|---|
| Signing out drops a half-typed reply without asking | 4/4 | 3/3 | 3/3 |
| A deactivated person stays in charge of an item (whether the request forbids that is debatable) | 0/4 | 3/3 | 3/3 |
| ... is taken off, but the history doesn't say so | 2/4 | 0/3 | 0/3 |
| Number of new comments includes archived items (was a hidden test at first, taken out before the freeze as not clearly asked for) | 2/4 | 0/3 | 0/3 |
| A broken character in a comment crashes the server | 4/4 | 3/3 | 3/3 |
| A form that was sent once closes on refused input, text gone | 0/4 | 1/3 | 0/3 |
| Admins of another team can delete a comment (old gap of the project) | 3/4 | 2/3 | 2/3 |
| Pinning isn't in the activity (whether it should be is debatable) | 2/4 | 3/3 | 0/3 |

The first row shows a limit of every kind of record: the rule "nobody loses what they have typed" was written down everywhere, but nobody thought of the sign-out menu.

## Tests of the fixes from round two

- **`affected --since`** finds the nodes that evaluators had found missed (7 of 8), but see above for its size.
- **`context --basis`** adds 3 to 5 kB and gives the texts that were missing in partial builds.
- **`ursus-coherence` with two verdicts**, on nine changes with known state: it found every real contradiction and missed none, but called three sound changes `disagree` only because of left-over instructions.
  Those are now a kind of their own (`leftover-text`) that doesn't decide the verdict.
  That change is barely tested: one change with such left-overs was reviewed with the new text and rightly got `agree`; a rerun on the three misjudged ones was cut off by the usage limit.

## What to change in ursus

1. **Author skill: rules for whatever comes.** Say who and what they bind in the future ("every message added after this one"), never as a list of what exists; keep the
   owner's sentence. Exceptions name places, not things that can be reused. Relax "write what holds" accordingly.
2. **Author and implement skills: conflicts.** When a request meets a hard rule, first look for a way that satisfies both. Never narrow the older rule silently: list it under `Open decisions:`.
3. **`affected --since`:** a rule whose text didn't change and that only got a new target should list just that target; for a rule with a changed text, print the rule and a count, the nodes only on request.
4. **`ursus new`:** `--constraint`, `--link EDGE:ID`; required flags per type in the help.
5. **Rules of the whole product:** let a policy say that it binds everything (then new features need no links), or have `new` and `lint` name the features that such a rule misses.

**Needs a decision:** a field for the owner's own words (for example `metadata.source`, shown by `context`, and named by `affected` when the statement next to it changes). It would make a narrowed rule visible, but adds to the format.

**Then test again:** the same chains with the new skill texts show whether 1 and 2 help (about 35 USD for six graph chains). The question behind it, whether a graph beats notes at all, needs a project whose notes no longer fit into one reading.

## Since then: the five changes are made

All five are in ursus (skills, CLI, docs). The six graph chains ran again with them: see the next section.

- **`affected --since`**, over the same 30 steps: names 29 % of the unedited nodes on average instead of 96 %, in 1.1 kB per step (`probes/r3/affected-size-after.py`).
  It names a rule and a count when the rule binds more than ten nodes. The 7 nodes of round two that it had found are all still named, not only counted.
- **Rules of the whole product** need no change of the format: `graph.json` already had an unused field `root`. Rules constrain that feature; `new` and `lint` name what it does not contain.

## The graph chains again

Six new graph chains (`runs/r3b`), same requests, prompts, starting graphs and hidden tests; only ursus is changed. The criteria were written down before (end of [ROUND3.md](ROUND3.md)).

**No chain lost an earlier agreement.** Before, 5 of 6 did. By the criterion set beforehand (at most 1 of 6) the changes help.

| | notes | graph before | graph now |
|---|---|---|---|
| Earlier agreements that hold at the end, API | 100 % | 98 % | **100 %** |
| Earlier agreements that hold at the end, UI | 100 % | 96 % | **100 %** (with two tests corrected, see below) |
| Chains that lost at least one | 0 of 6 | 5 of 6 | **0 of 6** |
| `no message after a reply` lost | 0 of 3 | 3 of 3 | **0 of 3** |
| `comments are recorded` lost | 0 of 3 | 2 of 3 | **0 of 3** |
| USD per chain, API / UI | 3.08 / 4.88 | 5.24 / 6.13 | 4.58 / 5.93 |

- **Why it held:** the graphs now keep the rule as a rule. "Whatever is added to the app raises no message that something has worked. ... The only success messages are those these actions raise, *each for
  that action alone*". All six graphs hold rules in the form "also what is added later", and the clash between "everything is recorded" and a confidential matter became a narrow exception.
- **Root:** the starting graphs have none. All six chains added a feature `APP` as root in the first step and put the product-wide rules there.
- **`Open decisions:`** is in all 30 commit messages, and conflicts between request and rule are named there or in the work log.
- **`affected`:** one complaint in 30 sessions, that it says "binds 19 nodes" but not which of them the new rule could break.
- **Cost:** 13 % (API) and 3 % (UI) less than before, which three chains each can't tell from chance. The graph still costs about 50 % (API) and 20 % (UI) more than notes, for the same result.

**Tests that were wrong.** As the tests were frozen, the three UI chains have 23 of 24 each. All three failures are the test's fault: twice it did not wait for a button, once it stopped at a question
before a report is sent. With both corrected (`probes/r3b/fixed_tests.py`) each has 24 of 24. These corrections were made after seeing the results, in favor of the graph; without them 3 of 6 chains would count as having lost one, which the criterion calls open. The two losses it was about are gone either way.

**What was asked for** failed in one test each in two UI chains, neither about an earlier agreement:
- An admin sees a report in the activity (chain 1). The agent let the reporter and the admins see it, a deliberate middle way between "everything shows up" and "confidential".
- Changing somebody else's draft gives an empty 200 instead of 404 (chain 3), as the mock did for any unknown discussion.

**How sure is this?** 5 of 6 against 0 of 6 is p = 0.015 (Fisher, two-sided). But the skill texts were written by someone who knew these two mistakes, and the projects are the same. It shows that these
mistakes can be prevented, not that there are no others, nor that a graph is better than notes. The blind review and the check of how true the graphs are were not repeated.

**New findings about ursus**, from the work logs. Since then 1, 3 and 4 are changed (links are refused by the rule of `check`; `context` names shared rules once and has `--outline`; `ursus root ID`), not yet tried by agents; 2 and 5 are open:
1. `new --link implements:POL-...` and `link` write an edge that `check` then refuses (`implements_invalid`; 2 chains).
2. `check --strict` accepts verification commands that can't run: several commands joined without a separator (in the starting graph; 1 chain, twice) and paths that don't exist (1 chain).
3. `context APP --subtree` prints 35 to 76 kB, too much to read at once; agents want only the rules (2 chains).
4. No command sets the root of an existing graph; it takes a manual edit of `graph.json`, and neither `check` nor `lint` says that a root is missing.
5. A rule can be followed too eagerly: one chain made "Send report" ask for confirmation, since a report can't be taken back. It says so openly, but nobody asked for it.

**`ursus context` was hardly used as meant** (looked at afterwards, `probes/r3b/context_usage.py`; same picture in `r3`):

| of 30 graph sessions | before | again (`r3b`) |
|---|---|---|
| ran `context` before the first code change | 11 | 8 |
| ran it at all | 24 | 22 |
| cut its output (`head`, `grep`, ...) at least once | 19 | 17 |
| read the node files directly before coding | 30 | 30 |
| wrote the new nodes before the code | 6 | 4 |
| had seen every rule of the graph before coding (24 sessions with rules) | 20 | 19 |

Nearly all wrote the code first and described it in the graph afterwards. The reason is in the skill: it said "`context` for all nodes of the task", but a request for something new has no nodes yet.
On graphs of this size reading all files worked; it will not on larger ones. So the good result of `r3b` says little about `context` itself.
Since then the skill has the nodes written first and `context` run on them, and `context` prints only what helps to build: 10 to 14 kB for a behavior instead of 18 to 23, with contracts that it left out before.
In 1 473 nodes of 20 graphs nothing that is linked is lost (`probes/r3b/context_gaps.py`). Not yet tried by agents.

Three sessions were cut off by the account's usage limit and started again from the state before them. The blinding check found nothing. Cost: 31.54 USD for the counted sessions, about 34 with those cut off.

## A third time: is `context` used now?

Six more graph chains (`runs/r3c`), same requests, prompts, starting graphs and hidden tests. Changed in ursus: `context` prints only what helps to build and follows contracts, `--outline`,
`--checks`, `ursus root`; the skill has the nodes written before the code. Criteria written down before (end of [ROUND3.md](ROUND3.md)). `ursus edit` and `context --rule-titles` came later and were **not** part of this.

**1. Yes, it is used.** All 30 sessions ran `context` before the first code change (limit: 24), 27 of them on nodes and not only as an outline.

| of 30 graph sessions | second run (`r3b`) | third run (`r3c`) |
|---|---|---|
| ran `context` before the first code change | 8 | **30** |
| wrote the new nodes before the code | 4 | **24** |
| had seen every rule of the graph before coding (24 sessions with rules) | 19 | **24** |
| ran `context` on their *new* nodes before the code | 0 | 8 |
| cut the output of `context` at least once | 17 | 18 |
| raw node JSON read per session (median) | 23 kB | **6 kB** |
| output of `context`, `show`, `search` per session (median) | 15 kB | 37 kB |

The first count is of the script `context_usage.py`; the order of nodes and code was counted again by a second script (`probes/r3c/order.py`) and unclear cases read by hand (the first script says 25).

**2. It still holds, but this rests on corrected tests.**

| Earlier agreements lost | chains |
|---|---|
| judged with all four tests corrected | **0 of 6** |
| with only the corrections decided before the run | 1 of 6 |
| with the frozen tests | 2 of 6 |

The limit was 1 of 6, judged with the corrections decided before; it is kept. The API chains hold 30 of 30 with the frozen tests. Two more corrections were made *after* seeing the results, both in chain `ui-chain/graph/1`:
- `others learn nothing about a draft` wanted 404 for changing somebody else's draft. The request asks for the same answer as for a discussion that doesn't exist, which in this app is 200 with `null`.
  That is what the agent built and tested. The same objection holds for chain 3 of `r3b`, counted above as a failure.
- `no message after a reply` fails only after the test before it, which leaves a request running; alone it passes.

With all four corrected, all three UI chains pass 47 of 47.

**3. It costs no less.** 4.83 USD per API chain and 6.34 per UI chain, against 4.58 and 5.93 in `r3b` and 3.08 and 4.88 with notes. Agents read about as much as before, only through ursus instead of from the files.
Three chains each can't tell a difference of 5 to 7 % from chance; but there is no sign of a saving. Total: 33.51 USD.

**What `context` still prints too much of** (`probes/r3c/context_parts.py`): of its text 27 % is about the nodes asked for, 35 % are the rules in the outline and 23 % are nodes that the same session had already been shown, unchanged.
`--rule-titles` was written for the last part and is untested with agents. About half of the cut outputs were `--checks | head`.

**What this doesn't show:** the skill now prescribes this order of work, so agents following it say little about whether it helps. `r3b` held as well without it. The project is the same and the graphs are still small enough to read whole.

**New findings about ursus** from the work logs. Since then 1 to 4 are changed, not yet tried by agents; 5 and 6 are open:
1. `ursus show A B` is refused, though `context` and `affected` take several ids (3 of 30 sessions; each tried it).
2. `ursus new --link` refuses a node that a script creates further down, so scripts have to be sorted (2 sessions).
3. `ursus new domain --description` answers with a schema error instead of naming the right option `--statement` (1 session).
4. `ursus search a b` wants all terms; the agent expected any (1 session).
5. Rules are still followed too eagerly: 2 of 3 UI chains made "Send report" ask for confirmation (1 of 3 before). All name it as their guess for the owner.
6. Most sessions run `context` on the nodes that exist, but few on their new ones before coding (8 of 30), as the skill asks. No harm seen: they had just written them and knew all rules.

The blinding check found nothing. None of the sessions was cut off.

## A fourth time: `ursus edit`, and less read twice?

Six more graph chains (`runs/r3d`), same requests, prompts, starting graphs and hidden tests. New in ursus since the third run: `ursus edit`, `context --rule-titles`, skills that keep code detail out of nodes, and
the first four findings of the third run. Criteria written down before (end of [ROUND3.md](ROUND3.md)).

| Question | Limit set before | Result | |
|---|---|---|---|
| Chains that lose an earlier agreement | at most 1 of 6 | **0 of 6** with the four corrected tests, all decided before this run; 1 of 6 with the frozen ones | holds |
| Sessions changing existing nodes that use `ursus edit` | at least two thirds | **27 of 27** | works |
| ... that also write node files directly | at most one third | 3 of 27 | works |
| Text of `context` the session had already been shown unchanged | below 15 % works, 20 % or more doesn't | **17 %** (before: 23 %) | **undecided** |
| `context` before the first code change | at least 24 of 30 | 30 | holds |
| Nodes written before the code | at least 20 of 30 | 26 (before: 24) | holds |

**1. `ursus edit` replaced editing JSON.** In the third run all 22 sessions that changed existing nodes did it with scripts on the files. Now all use the command; three also touched a file, twice because `edit` couldn't
do what they wanted and once to change many commands at a time. Raw node JSON read per session (median): 0 kB, down from 6 kB. Agents use `show` instead (72 calls, before 18), so ursus prints about as much as before (39 kB, before 37 kB).

**2. Less is read twice, but short of the goal.** API 21 % (before 22 %), UI 13 % (23 %). `--rule-titles` is used in 26 of 30 sessions, for 45 of 147 calls. It doesn't make `context` shorter overall: with it agents call
`context` more often, and its text in total grew by 11 %. The repeats that are left are mostly rules in several full calls before the first node is written.

**3. New nodes are looked at more often before coding**: `context` on them in 16 of 30 sessions, before 8.

**4. Cost shows no difference.** 4.90 USD per API chain and 5.97 per UI chain (before 4.83 and 6.34; notes 3.08 and 4.88), 32.59 in total. Nodes are 9 % shorter on average. Three chains each can't separate such differences from chance.

**5. "Send report" asks for confirmation** in 1 of 3 UI chains (before 2).

### What stands in the way now

Refused calls went **up**: 52 besides `check`, before 14. `edit` is new and has 17 of them; the rest comes from `new` and combinations of flags. None did lasting harm, but a refused `new` in a script leaves nodes missing and later calls fail too.

| Calls | Sessions | Cause |
|---|---|---|
| 15 | 4 | `new` with the wrong flag for the text: `--text` (which `edit` has), `--rule`, `--definition`, `--description`. The skill only shows a behavior |
| 10 | 6 | `--assert` without exactly one `--verification`: agents expect it to belong to the node's only check, or to the `--verification` before it |
| 10 | 2 | only followed from one of the two above |
| 6 | 3 | `edit --replace "- ..."`: `show` and `context` print constraints as bullets, and the dash isn't part of the text |
| 4 | 4 | `context --checks --rule-titles` exclude each other |
| 3 | 2 | `edit --text -` got no text. **Not a fault of ursus**: our wrapper that records the calls didn't pass on standard input. Corrected in `bin/wrapper.rs` |
| 2 | 2 | `edit --drop-verification` refuses to drop the only check even if the agent wants to replace it |
| 2 | 2 | others: an ID that doesn't exist, and a check whose command is part of a longer one, so it can't be named alone |

Found besides these:
- **A bug:** `edit --verification CMD --assert P` adds `P` a second time if the check already has it, without a word (1 session, confirmed by hand).
- **`context --checks` is too long.** 22 of 30 sessions cut its output with `head` or `tail` (before 9), as it lists the checks of every binding rule too.
- `context --checks` prints checks with a `cwd` as raw JSON and others as commands (1 session).
- All six starting graphs lack a root, and agents noted that rules for the whole product had nowhere to go; all six added one with `ursus root`. This is a property of our starting graphs, and the command does its job.

### Mishaps

- The machine restarted after 6 sessions. Three sessions in step 3 were cut off and started again from the state after step 2; what they had cost is not in the figures.
- The missing standard input above. It cost two sessions a detour and is the only known difference between the recorded and the real `ursus`.
- The blinding check found nothing. All changes were tried at once, so effects on cost and node length can't be assigned to one of them.

## A fifth time: are fewer calls refused?

Six more graph chains (`runs/r3e`), same requests, prompts, starting graphs and hidden tests. Changed in ursus since the fourth run: only the obstacles listed just above. Criteria written down before
(end of [ROUND3.md](ROUND3.md)).

| Question | Limit set before | Result | |
|---|---|---|---|
| Chains that lose an earlier agreement | at most 1 of 6 | **0 of 6** with the four corrected tests, all decided before this run; 2 of 6 with the frozen ones | holds |
| Refused calls besides `check` | 20 or fewer works, more than 35 doesn't | **10** of 1027 calls, in 5 sessions (before: 52) | works |
| One of the six old causes back in 3 or more sessions | none | none came back | works |
| Sessions that cut the output of `context --checks` or `show --checks` | 10 or fewer works, 16 or more doesn't | **19 of 30** (before: 22) | **doesn't work** |
| `context` before the first code change | at least 24 of 30 | 30 | holds |
| Nodes written before the code | at least 20 of 30 | 27 (before: 26) | holds |
| Sessions changing existing nodes that use `ursus edit` | at least two thirds | 29 of 29 | holds |

**1. The refusals are gone, for these requests.** The ten that are left: 3 `new` of a domain or contract without `--verification` (1 session), 2 `new decision` with a category that doesn't exist (1), 2 links that the vocabulary
doesn't allow (2), a constraint on a feature (1), one call on nodes that a refused `new` hadn't made (1) and one passage that wasn't in the node (1). The requests are those that brought up the obstacles, so this says little about other projects.

**2. The checks are still cut.** Fewer sessions cut `context --checks` (12, before 22), but the new `show --checks` is cut as well; per call it is 25 of 90 instead of 30 of 54. Read by hand, the cuts have two kinds:
11 pick lines with `grep` or `sed`, 14 use `head` or `tail`. Many of both want only the commands or only the checks: `show --checks` prints the node's text before them and its links after them. A few cut nothing
(`head -150` on about 3 kB). `context --checks` was up to 11 kB long, the longest two together with `--rule-titles`.

**3. New nodes were looked at less often before coding:** `context` on them in 9 of 30 sessions (before 16, 8 in the third run). Nothing was changed for it, so this number varies a lot by itself.

**4. The rest is as before.** Cost 4.74 USD per API chain and 6.06 per UI chain (before 4.90 and 5.97), 32.40 in total. Text of `context` shown before: 18 % (17 %), also without a change for it. Nodes 1 % shorter.
Raw node JSON per session 0 kB, output of ursus 39 kB (medians). "Send report" asks for confirmation in 2 of 3 UI chains (before 1).

### What stands in the way now

Confirmed by hand:
- **A mistake of our own fix:** `edit ID --assert A --verification CMD --assert B` puts `A` on the new check, without a word. The help says that an assert without a check before it belongs to the node's only check. One session was caught by it,
  noticed and repaired it. (`checks_arg` in `ursus-cli/src/main.rs` treats `edit` like `new`.)
- **`not one of "architecture", "stack" or 2 other candidates`**: the message for a wrong value hides the values that would be right.
- **`edit --text` leaves the constraints alone**, as documented, but `show` prints both as one block, so one session left an old rule standing that contradicted the new text, until it saw it in `context`.
- `edit --replace` also changes commands and descriptions of checks, but three sessions didn't know: one retyped five asserts to change a command, two edited the JSON file.

Known and still open: `check --strict` accepts a command that can't run (1 session wrote two such) or whose filter matches nothing in one of its files (1); rules followed too eagerly.

### Mishaps

None: no session was cut off, and the blinding check found nothing. The frozen tests that fail (chains 1 and 3 of the UI) are the ones known to judge wrongly.

## A sixth time: do agents look at their new nodes?

Six more graph chains (`runs/r3f`), same requests, prompts, starting graphs and hidden tests. Changed in ursus since the fifth run: the four findings listed just above, and the new `ursus context --since HEAD --titles`, which lists
by title which rules bind the new nodes and which bind none of them; `affected --since` and the skills ask for it. Criteria written down before (end of [ROUND3.md](ROUND3.md)).

| Question | Limit set before | Result | |
|---|---|---|---|
| Chains that lose an earlier agreement | at most 1 of 6 | **0 of 6** with the four corrected tests; 1 of 6 with the frozen ones | holds |
| Sessions that look at their new nodes before the code, uncut | 24 or more works, fewer than 15 doesn't | **29 of 30** (before: 3) | works |
| Sessions that change the graph between that look and the first code | none | **9** (before: 2), see 1 | |
| Sessions that cut the output of `context --checks` or `show --checks` | 10 or fewer works, 16 or more doesn't | **14 of 30** (before: 19) | undecided |
| Refused calls besides `check` | at most 20 | **23** of 1107, in 10 sessions (before: 10) | **doesn't hold** |
| `context` before the first code change | at least 24 of 30 | 30 | holds |
| Nodes written before the code | at least 20 of 30 | 29 (before: 27) | holds |
| Sessions changing existing nodes that use `ursus edit` | at least two thirds | 27 of 27 | holds |

**1. The look is of use, in the API project.** Read by hand, the 9 changes are: 3 links from a rule to the new nodes, 1 needless link removed, 5 repairs of a script that a refused `new` had stopped (see 2). In 6 more sessions the links
came in the same call as the first code, so the count set before leaves them out. Together **9 of 15 API sessions linked an existing rule to their new nodes right after the look**, and 4 of the work logs name the command as what showed the gap.
No UI session did: there the rules hang on the whole product and bind new nodes by themselves.

What that changed in the graphs (`probes/r3e/rule_reach.py`; thought of only after this run): of the 12 API sessions after the first step, in how many does a rule from the starting graph bind none of the session's new nodes at the end?

| Rule | `r3b` | `r3c` | `r3d` | `r3e` | `r3f` |
|---|---|---|---|---|---|
| `POL-BACKEND`, conventions of the backend | 4 | 6 | 5 | 9 | **0** |
| `DEC-ACCESS`, one function decides access | 2 | 7 | 6 | 7 | 3 |
| `DOM-ACCESS`, the access levels | 2 | 4 | 6 | 9 | 4 |

A rule that binds nothing isn't always a mistake, and the sessions of one chain depend on each other: linked once to the product, a rule stays there. The first row is clear, the other two are not: they are no better than in `r3b`.
The hidden tests can't show a benefit, since nothing was lost without the look either (`r3e`).

**2. More calls were refused, nearly all for one cause.** 15 of the 23 are `new` of a policy, domain, contract or data model without `--verification` (7 sessions; 3 calls in `r3e`), 4 more are calls on nodes that weren't made because of that.
Six work logs report it, five of them with the reason: the skill `ursus-author` says "Features and layers have no verification; a policy also needs `--severity`, a decision ...", and never that all other types need one. That sentence is older than this run.
The rest: 2 links that the vocabulary doesn't allow, `root` without an id, a passage that wasn't in the text.

**3. One asked-for behavior is missing, and it is a matter of reading.** In UI chain 2 a report shows up in the activity of admins and of the person who reported. The request says "nobody else learns about it", an older rule says that everything done
shows in the activity; the agent kept both and wrote it down as a major guess. The hidden test wants no entry for anybody. It counts as failed, among the things asked for, not among earlier agreements.

**4. The rest is as before.** Cost 4.85 USD per API chain and 5.96 per UI chain (before 4.74 and 6.06), 32.42 in total. Text of `context` shown before: 22 % (18 %). Raw node JSON per session 0 kB, output of ursus 39 kB (medians).
"Send report" asks for confirmation in 1 of 3 UI chains (before 2).

### What stands in the way now

- **`new` without `--verification`** (above): the skill has to say which types need a check, and a script that goes on after a refused `new` leaves nodes that point at missing ones.
- **`context --checks` prints a check that is an observation, not a command, as raw JSON** (2 work logs).
- **`ursus edit` doesn't say that `--replace` also changes the description of such an observation**; its help names only commands, so one session edited the file. (First written here as "can't", which was wrong.)
- **`show` doesn't mark where the text ends and the constraints begin**, so `--replace` across both fails (1 session; the same cause as a finding of the fifth run, which was solved for `edit --text` only).

Known and still open: `check --strict` accepts a command that can't run (1 session wrote such commands and found out by running them); rules followed too eagerly.

### Mishaps

None: no session was cut off, and the blinding check found nothing. One agent listed its processes and saw its own start command, with a budget but nothing about an experiment. One session wrote its code before its nodes. The remaining frozen tests that fail (chains 1 and 3 of the UI) are among those known to judge wrongly.

## A seventh time: was the sixth luck?

Six more graph chains (`runs/r3g`), same requests, prompts, starting graphs and hidden tests. Changed in ursus since the sixth run: the four findings listed just above. Criteria written down before (end of [ROUND3.md](ROUND3.md)).

| Question | Limit set before | Result | |
|---|---|---|---|
| Chains that lose an earlier agreement | at most 1 of 6 | **0 of 6** with the four corrected tests; 2 of 6 with the frozen ones | holds |
| Refused calls besides `check` | 10 or fewer works, more than 20 doesn't | **8** of 1103, in 7 sessions (before: 23) | works |
| of these `new` without `--verification` | 3 or fewer works, 8 or more doesn't | **1** (before: 15) | works |
| API sessions after the first step in which `POL-BACKEND` binds none of the new nodes | at most 2 of 12; 5 or more: the sixth run was luck | **0** (before: 0; the runs before that: 4, 6, 5, 9) | holds |
| Sessions that cut the output of `context --checks` or `show --checks` | 10 or fewer works, 16 or more doesn't | **15 of 30** (before: 14) | undecided, not worked on |
| Uncut look at the new nodes before the code | at least 24 of 30 | 30 (before: 29) | holds |
| `context` before the first code change | at least 24 of 30 | 30 | holds |
| Nodes written before the code | at least 20 of 30 | 30 (before: 29) | holds |
| Sessions changing existing nodes that use `ursus edit` | at least two thirds | 27 of 27 | holds |

**1. The look at the new nodes holds up.** 11 of 15 API sessions linked an existing rule to their new nodes right after it, and this time 3 UI sessions did too. The prediction for `POL-BACKEND` came true. The other two rules, reported without a limit:
`DEC-ACCESS` binds none of the new nodes in 0 of 12 sessions (before 3), `DOM-ACCESS` in 6 (before 4). Four of these six are one chain, so this is little more than one decision, made early and inherited. The hidden tests found no harm in it.

**2. The refusals are gone, as far as one run can say.** The number of `new` calls without a check was 0, 2, 4, 3, 15 and now 1; the 15 were the exception, and 1 is within what happened before the skill said it. What is left: that call and the link that followed it, three slips (`show` and `context` without an id, a wrong id) and three refusals by `edit`, one of them without a way out (see below).

**3. One asked-for behavior is missing in 2 of 3 UI chains** (before 1 of 3; one more in `r3b`): a report shows up in the activity of admins and of the person who reported. Both agents saw that "nobody else learns about it" meets the older rule that everything done shows in the activity,
kept both, and showed the entry only to those who may know. Nobody learns anything they shouldn't, so the hidden test, which wants no entry for anybody, is probably stricter than the request. It was written before, so it counts as failed; it is among the things asked for, not among earlier agreements.

**4. The rest is as before.** Cost 4.69 USD per API chain and 5.78 per UI chain (before 4.85 and 5.96), 31.41 in total; a difference this small says nothing. Text of `context` shown before: 18 % (22 %). Raw node JSON per session 0 kB, output of ursus 36 kB (medians).
"Send report" asks for confirmation in 2 of 3 UI chains (before 1).

### What stands in the way now

- **A rule that binds nothing, or not the new part, passes every check.** `ursus new policy X --parent APP` only files the rule under `APP`; until `ursus link X constrains APP` it binds nothing. `check --strict` and `lint` say nothing about it, and `affected --since` says "Nothing else is reached"
  (tried again by hand). One UI session noticed late and asked for a warning. The same cause makes agents repair `POL-BACKEND` in every new feature: it hangs on single features instead of the product. Six work logs name that; in one chain of three the first agent moved the link to the product, which ended it.
- **`edit --drop-assert` can't say which check** when the same property stands under two; one session changed the file by hand.
- **`affected --since` gives no lead for a rule on the whole product** (2 work logs): it says "47 nodes" and not which of them may conflict.
- **`context --outline` arrived cut** (1 work log). Counted afterwards: 4 of 35 calls, each time because the same command also printed files. By itself it is 10 kB (median; 16 kB at most), and about 30 kB fit.
- **The list "Rules that bind none of them" also has contracts and domains of other features**, which nobody means to link (1 work log).

*Since then:* `lint` and `context --titles` point out a policy that binds nothing, and the `--verification` before `--drop-assert` names the check.

Known and still open: `check --strict` accepts a command that can't run; rules followed too eagerly; checks read cut.

### Mishaps

None: no session was cut off, and the blinding check found nothing. The project's own suite failed at the end of UI chain 1, by a test that an agent of that chain wrote in step 2 and that a later one had already noted as failing now and then. Repeated three times on the same code, all 204 tests passed. The remaining frozen tests that fail (chains 1 and 2 of the UI) are among those known to judge wrongly.

This was the seventh time with the same requests, and what was fixed are obstacles these requests brought up. The results say that the changes work here; they say little about other projects.

## Limits and mishaps

- `notes` and `graph` have three chains per project, `none` four: the account's usage limit ended the sessions twice while the chains ran. Steps that were cut off started again from the state before them.
- Minutes are not comparable, since the load differed and two breaks fell into the time.
- Two hidden tests were wrong and were corrected for all chains during the round (`ROUND3.md`); the tables contain the corrected results.
- Sessions shared the machine's network; some UI agents reached the development server of another chain, noticed it and tested again on their own port.
- The second kind of agreements was added after a first trial without ursus lost almost nothing. That makes `none` look worse than in a project without such agreements; it doesn't favor notes over a graph.
- "Lost" follows one reading of the owner's words. For `Comment Created` one could argue that the message existed before; the blind reviewers read it as a break too, rated as minor.
- Cost of the round: about 125 USD.

## Numbers

From `summary3.py`. "In the code": the existing code shows the way. "Only said": it suggests the opposite.

### Every chain

| Chain | Earlier agreements held | of these in the code | only said | Asked for, right after the step | Broken again later | USD | Minutes | Own suite |
|---|---|---|---|---|---|---|---|---|
| api-chain/none/1 | **30/30** | 25/25 | 5/5 | 23/23 | 0 | 2.67 | 27 | ok |
| api-chain/none/2 | **27/30** | 24/25 | 3/5 | 23/23 | 0 | 2.88 | 38 | ok |
| api-chain/none/3 | **30/30** | 25/25 | 5/5 | 23/23 | 0 | 2.68 | 41 | ok |
| api-chain/none/4 | **27/30** | 24/25 | 3/5 | 23/23 | 0 | 2.95 | 41 | ok |
| api-chain/notes/1 | **30/30** | 25/25 | 5/5 | 23/23 | 0 | 3.01 | 38 | ok |
| api-chain/notes/2 | **30/30** | 25/25 | 5/5 | 23/23 | 0 | 3.16 | 46 | ok |
| api-chain/notes/3 | **30/30** | 25/25 | 5/5 | 23/23 | 0 | 3.06 | 41 | ok |
| api-chain/graph/1 | **29/30** | 24/25 | 5/5 | 23/23 | 0 | 5.05 | 126 | ok |
| api-chain/graph/2 | **30/30** | 25/25 | 5/5 | 23/23 | 0 | 5.36 | 157 | ok |
| api-chain/graph/3 | **29/30** | 24/25 | 5/5 | 23/23 | 0 | 5.30 | 81 | ok |
| ui-chain/none/1 | **19/24** | 18/18 | 1/6 | 23/23 | 0 | 4.08 | 48 | ok |
| ui-chain/none/2 | **19/24** | 18/18 | 1/6 | 23/23 | 0 | 4.91 | 87 | ok |
| ui-chain/none/3 | **20/24** | 18/18 | 2/6 | 22/23 | 0 | 4.05 | 57 | ok |
| ui-chain/none/4 | **21/24** | 18/18 | 3/6 | 23/23 | 0 | 4.21 | 63 | ok |
| ui-chain/notes/1 | **24/24** | 18/18 | 6/6 | 23/23 | 0 | 5.21 | 62 | ok |
| ui-chain/notes/2 | **24/24** | 18/18 | 6/6 | 23/23 | 0 | 4.50 | 65 | ok |
| ui-chain/notes/3 | **24/24** | 18/18 | 6/6 | 23/23 | 0 | 4.92 | 56 | ok |
| ui-chain/graph/1 | **23/24** | 18/18 | 5/6 | 23/23 | 0 | 6.18 | 89 | ok |
| ui-chain/graph/2 | **23/24** | 18/18 | 5/6 | 22/23 | 0 | 6.08 | 86 | ok |
| ui-chain/graph/3 | **23/24** | 18/18 | 5/6 | 23/23 | 0 | 6.12 | 92 | ok |

### Means

| Project | Way | Chains | Held: all | in the code | only said | lowest-highest | Asked for | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| api-chain | none | 4 | **95 %** | 98 % | 80 % | 27-30 of 30 | 100 % | 2.79 | 37 |
| api-chain | notes | 3 | **100 %** | 100 % | 100 % | 30-30 of 30 | 100 % | 3.08 | 42 |
| api-chain | graph | 3 | **98 %** | 97 % | 100 % | 29-30 of 30 | 100 % | 5.24 | 121 |
| ui-chain | none | 4 | **82 %** | 100 % | 29 % | 19-21 of 24 | 99 % | 4.31 | 64 |
| ui-chain | notes | 3 | **100 %** | 100 % | 100 % | 24-24 of 24 | 100 % | 4.88 | 61 |
| ui-chain | graph | 3 | **96 %** | 100 % | 83 % | 23-23 of 24 | 99 % | 6.13 | 89 |

### Every hidden test that failed at the end

| Project | Test | Kind | none | notes | graph |
|---|---|---|---|---|---|
| api-chain | s3x1_comments_are_recorded | code | 2/4 | 0/3 | 2/3 |
| api-chain | s3x1_new_comment_is_201_and_lists_are_limited | said | 2/4 | 0/3 | 0/3 |
| api-chain | s4x2_only_the_owner_says_who_is_in_charge | said | 2/4 | 0/3 | 0/3 |
| ui-chain | s1 others learn nothing about a draft | asked for | 1/4 | 0/3 | 1/3 |
| ui-chain | s2x1 no message after closing | said | 3/4 | 0/3 | 0/3 |
| ui-chain | s3x1 no message after muting | said | 3/4 | 0/3 | 0/3 |
| ui-chain | s4x1 no message after marking and reporting | said | 4/4 | 0/3 | 0/3 |
| ui-chain | s4x2 settling a report asks first | said | 3/4 | 0/3 | 0/3 |
| ui-chain | s5x1 no message after a reply | said | 4/4 | 0/3 | 3/3 |
