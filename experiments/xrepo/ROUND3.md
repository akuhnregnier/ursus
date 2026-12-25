# Round three: do earlier agreements survive later changes?

Written before any run with ursus, on 2026-12-23. Rounds one and two asked whether one change comes out right. It nearly always
did, with and without ursus. This round tests what a spec graph is for: that something agreed once still holds after others,
who weren't there, have gone on building.

## Setup

**Chains.** Two projects, each with five requests in a row (`cases/api-chain`, `cases/ui-chain`). Each request is carried out by a
**new agent**, who sees the code, the git history and what the earlier agents left behind, but neither earlier requests nor transcripts.

- `api-chain`: the FastAPI backend of `full-stack-fastapi-template` with item sharing: history, archive, comments, assignees, overview.
- `ui-chain`: the React app `bulletproof-react` with search and pins: drafts, closed discussions, activity, answers and reports, home page.

Requests 1 to 4 each state one or more **agreements** that hold everywhere, for example "nobody's email address is shown to others",
"an archived item is frozen", "a draft is only for its author". Later requests add places where these matter **without mentioning them**.

**Three ways**, four chains each per project (24 chains, 120 sessions):

| Way | What the agent finds | What it is told |
| --- | --- | --- |
| `none` | code, tests, README, history | carry out the request |
| `notes` | the same, and `docs/product.md` | the rules and decisions are in there; keep it up to date |
| `graph` | the same, and `specgraph/` with ursus as fixed after round two | the project is specified as a graph; work with the skills |

The notes at the start were written by an agent from the text of the graph at the start, so both hold the same facts.
All agents: the same model (sonnet), at most 5 USD per session, the same words otherwise.

Two kinds of agreements:

- **In the code:** following the code that is there gives the right result (a shared function for names, a filter for archived items).
- **Only said:** the code that is there suggests the opposite (a new list copied from an old one has no limit of 100; a new action
  copied from an old one shows a message that it has worked). Whoever doesn't know the agreement gets it wrong.

The first calibration (one chain per project without the second kind) lost 2 of 23 agreements in the API and none in the UI, so the
first kind alone is too easy. The second kind was added then: exactly the rules that those two chains, not knowing them, didn't follow.
Both kinds are reported separately.

## Measures

1. **Main measure: earlier agreements that hold at the end of the chain.** The hidden tests named `s<step>x<rule>` check a rule of an
   earlier step (0: the start) at a place that a later step added. Share of them that pass at the end, per chain, compared
   between the ways as means of the four chains.
2. What the request itself says (tests `s<step> ...`), right after the step.
3. Regressions: tests that passed right after their step and fail at the end.
4. The project's own checks at the end; money and time.
5. How true the notes and the graph are at the end; what the agents read of them.

The chain is the unit: tests within a chain are not independent. With four chains per way only large differences can be told from chance.

## Rules

- **Calibration without ursus only.** Requests were fixed after the first calibration, before any counted run. The tests are checked
  against the first `none` chain of each project, corrected only where they demand more than the request says, and then frozen
  (`FROZEN` holds the checksums) before the first `graph` or `notes` run.
- A test that turns out to be wrong later is corrected for all chains and named in the report, with the result before and after.
- **Same checks for everyone:** a defect that is found in one result is probed in all.
- **Blind evaluation:** a reviewer of final code sees it without graph, notes, history and names of the ways. A second reviewer repeats a part of it.
- Agents don't know that they are observed; the repository is not pushed while any of them works.

## Expectations

- `none` loses agreements that have left little trace in code near the new place (privacy of comments in history and overview, mail to
  oneself, times on a new page), and keeps those that a shared function enforces.
- `notes` and `graph` both do better than `none`. If ursus is worth its extra cost, `graph` does better than `notes`.
- `graph` costs about 1.5 times as much as `none`, `notes` about 1.2 times.

## Tests of the fixes alone

- The changed coherence skill on nine changes of round two: five with known contradictions or left-over instructions, four without.
- Briefs for partial builds: what the old and the new `ursus context` give for the same features.
- `ursus affected --since` on the changes of round two: does it list the nodes that evaluators found missed?

## Changes while it ran

- At 03:30 UTC the account's usage limit ended all sessions, and the machine was restarted. Finished steps were kept; steps that were cut
  off started again from the state before them, with a fresh database. The harness now waits for the limit to be reset.
- To get by with that limit, `notes` and `graph` get three chains per project first, a fourth only if there is room. `none` has four.
  Decided before any `notes` or `graph` chain was finished.
- Test `s2 number of comments` failed when the number stood right after a time ("07:37" and "1 comment" in neighbouring cells). It was
  corrected at 08:05 UTC. The end check runs the corrected test for all chains.
- **Flaw of the harness:** sessions share the machine's network. When UI agents ran the browser tests on port 3000, some of them reached the
  server of another chain. All who logged it noticed, left it alone and tested again on their own port, so it cost time in all ways. The next round
  needs a network of its own for each session.
- The tests that a form asks before text is lost accept `Cancel` besides `Keep editing` since 08:16 UTC. Step 2 says that everything that
  can't be taken back asks in a dialog with "Cancel"; three chains (`graph/1`, `graph/2`, `notes/2`) had read this as replacing the older name of
  the button. That is a fair reading. The report names those chains.

## Second run of the graph chains (`r3b`)

Written on 2026-12-23 after the five changes of REPORT3.md and before any session of this run.

- Six chains, three per project, way `graph` only. Requests, prompts, starting graph, hidden tests and model are those of round three; only ursus
  differs (CLI, skills, docs as of the commit that made the five changes). Compared with the `graph` chains of round three, and with `notes`.
- **Main question:** do the two losses go away? Round three: `no message after a reply` 3 of 3 UI chains, `comments are recorded` 2 of 3 API chains;
  5 of 6 chains lost at least one agreement. The changes count as helpful if at most 1 of 6 chains loses one, and as useless if 4 or more do.
  Anything between is open. With six chains, 5 of 6 against 1 of 6 is about p = 0.08 (Fisher, two-sided), 0 of 6 about 0.015.
- **Also:** new losses; cost; whether agents use a root feature for product rules; how often they complain about `affected`; whether changed rules are listed
  under `Open decisions:`.
- **Known weakness:** the changes were made by someone who knew the two hidden tests. The skill texts use examples from other subjects, but they were
  written for exactly this kind of mistake. A good result shows that these mistakes can be prevented, not that there are no others.
- The sessions share the machine's network as before, so that this stays comparable.

**Changed after the run:** two hidden UI tests judged the app wrongly here. `no reply to a closed discussion` looked for the button without waiting, and
`no message after marking and reporting` (like `reports in the app`) stopped at a question that one app asks before it sends a report. Corrected copies ran on the final
code of the three UI chains (`probes/r3b/fixed_tests.py`, results in `accept5fixed/`); the frozen file and `accept5/` are unchanged. Round three is not
affected: none of its failures of these tests came from the two causes.

## Third run of the graph chains (`r3c`)

Written on 2026-12-23 before any session of this run.

- Six chains as in `r3b`: same requests, prompts, starting graphs, hidden tests and model; only ursus differs (`context` prints only what helps to build and
  follows contracts, `--checks`, `--outline`, `ursus root`, links that `check` rejects are refused; the skills have the nodes written before the code and `context` run on them).
- **Question 1, is `context` used as meant?** Measured by `probes/r3b/context_usage.py` over the 30 sessions. `r3b`: 8 ran it before the first code change, 4 wrote
  the new nodes before the code, 17 cut its output, 30 read the node files directly. The skill works if at least 24 of 30 run `context` before the first code change,
  and does not if fewer than 15 do; between is open. The other numbers are reported without a limit.
- **Question 2, does it still hold?** No more than 1 of 6 chains may lose an earlier agreement (`r3b`: 0 of 6 with two tests corrected). A shorter `context` that loses more
  is a step back, whatever question 1 says. Judged with the corrected copies of the two UI tests (`probes/r3b/fixed_tests.py`), decided now; the frozen results are reported as well.
- **Also:** cost (`r3b`: 4.58 USD API, 5.93 UI), output of ursus read per session, complaints in the work logs, what was asked for but failed.
- **Known weakness:** as in `r3b`; and the order of work is prescribed by the skill, so a change in question 2 cannot be told apart from a change through `context` itself.

**Changed after the run:** two more hidden UI tests judged the app wrongly (`others learn nothing about a draft`, `no message after a reply`). Corrected copies are in `probes/r3b/fixed_tests.py`, with the reasons;
the frozen file is unchanged. REPORT3.md gives the results with the frozen tests, with the corrections decided before, and with all.

## Fourth run of the graph chains (`r3d`)

Written on 2026-12-24 before any session of this run.

- Six chains as in `r3c`: same requests, prompts, starting graphs, hidden tests and model. Only ursus differs, by two commits: `ursus edit`, `context --rule-titles` and skills that keep code detail out of
  nodes; and `show` with several ids, `new --link` to a node that comes later, `search` that falls back to some of the terms, and messages that name the right flags.
- **Question 1, does it still hold?** No more than 1 of 6 chains may lose an earlier agreement (`r3c`: 0 of 6 with four tests corrected, 1 of 6 with two). Judged with all four corrected copies in
  `probes/r3b/fixed_tests.py`, decided now. The frozen results are reported as well. A test found wrong only after the run counts as failed for this criterion.
- **Question 2, does `ursus edit` replace editing the JSON?** Of the sessions that change the text of existing nodes, it works if at least two thirds use `edit` and at most one third writes to node files
  directly; it doesn't if fewer than one third use it.
- **Question 3, is less read twice?** In `r3c` 23 % of the text of `context` were nodes the session had already been shown unchanged (`probes/r3c/context_parts.py`). `--rule-titles` works if that falls
  below 15 %; it doesn't if it stays at 20 % or more.
- **Must not get worse:** at least 24 of 30 sessions run `context` before the first code change (`r3c`: 30), at least 20 write the nodes first (24).
- **Also, without a limit:** refused `ursus` calls (`r3c`: 14 besides `check`), length of the nodes, cost (`r3c`: 4.83 USD API, 6.34 UI; less than 15 % difference with three chains says nothing), work logs.
- **Known weakness:** as in `r3c`. All changes of the two commits are tried at once, so an effect can only be assigned where it is measured by the command itself.

## Fifth run of the graph chains (`r3e`)

Written on 2026-12-24 before any session of this run.

- Six chains as in `r3d`: same requests, prompts, starting graphs, hidden tests and model. Only ursus differs, by one commit that removes the six obstacles found there ("What stands in the way now" in REPORT3.md):
  `--text` for every type in `new`, asserts that belong to the check before them, passages with a bullet, `show --checks` and a shorter `context --checks` that combines with `--rule-titles`, a hint for replacing the
  last check, nothing added twice. The recorder of the calls now passes on standard input, which it didn't in `r3d`.
- **Question 1, does it still hold?** At most 1 of 6 chains loses an earlier agreement, judged with the four corrected copies in `probes/r3b/fixed_tests.py`; the frozen results are reported as well. A test found
  wrong only after the run counts as failed.
- **Question 2, are fewer calls refused?** Besides `check`, `r3d` had 52 (3 of them the recorder's fault), `r3c` 14 without `edit`. It works with 20 or fewer; it doesn't with more than 35. Calls that fail only because an earlier
  one did are counted too. Each cause is listed; one of the six that comes back in 3 or more sessions counts as not removed, whatever the total.
- **Question 3, are the checks read whole?** 22 of 30 sessions cut the output of `context --checks` in `r3d`. It works if at most 10 cut it or that of `show --checks`; it doesn't with 16 or more.
- **Must not get worse:** `context` before the first code change in at least 24 of 30 sessions (30), nodes first in at least 20 (26), `ursus edit` in at least two thirds of the sessions that change existing nodes (all).
- **Also, without a limit:** the share of `context` text shown before (17 %; nothing was changed for it, so this shows how much it varies by itself), length of the nodes, cost (4.90 USD API, 5.97 UI; less than 15 %
  difference with three chains says nothing), work logs.
- **Known weakness:** the requests are the same for the fifth time, and the obstacles removed are those that these very requests brought up. Fewer refusals here say little about other projects.

## Sixth run of the graph chains (`r3f`)

Written on 2026-12-25 before any session of this run.

- Six chains as in `r3e`: same requests, prompts, starting graphs, hidden tests and model. Only ursus differs, by one commit: the four findings of "What stands in the way now" (fifth run, REPORT3.md), and
  a new look at new nodes. In `r3e` 28 of 30 sessions ended the script that writes their nodes with `ursus affected --since HEAD`, and few ran `context` there; those who did mostly cut it, two with `head -0`: it
  repeated what they had just written. Now `ursus context --since HEAD --titles` lists by title which rules bind the new nodes and which don't (median 2.5 kB instead of 12.5), `affected --since` names that command, and
  the skills ask for it right after the nodes are written.
- **Question 1, does it still hold?** As in `r3e`: at most 1 of 6 chains loses an earlier agreement with the four corrected tests; frozen results reported too; a test found wrong only afterwards counts as failed.
- **Question 2, do agents look at their new nodes?** Counted by `probes/r3e/new_nodes.py`: `context` on a node made in this session, or with `--since`, in an earlier tool call than the first code and not cut. Before:
  3 of 30 (`r3e`; 8 with the cut ones), 8 in `r3d` (15), 3 in `r3c` (4). It works with 24 or more; it doesn't with fewer than 15. Sessions that write code first count as not looked. Unclear cases are read by hand.
- **Question 3, is the look of any use?** No limit, since nobody knows how often a link is missing: in how many sessions does the agent change the graph between the look and the first code (`r3e`: 2), and what.
- **Question 4, are the checks read whole?** Sessions that cut `context --checks` or `show --checks` (`probes/r3e/cut_checks.py`): 10 or fewer works, 16 or more doesn't (`r3e`: 19, `r3d`: 22).
- **Must not get worse:** refused calls besides `check` at most 20 (10); `context` before the first code change in at least 24 of 30 sessions (30); nodes first in at least 20 (27); `ursus edit` in at least two thirds of the
  sessions that change existing nodes (all).
- **Also, without a limit:** share of `context` text shown before (18 %), cost (4.74 USD API, 6.06 UI; less than 15 % difference with three chains says nothing), work logs.
- **Known weakness:** same requests for the sixth time. The skill and a line of output now ask for the look, so question 2 measures obedience; only question 3 says something about its use.

## Seventh run of the graph chains (`r3g`)

Written on 2026-12-25 before any session of this run.

- Six chains as in `r3f`: same requests, prompts, starting graphs, hidden tests and model. Only ursus differs, by one commit: the four findings of "What stands in the way now" (sixth run, REPORT3.md). The author skill says that every
  type except feature and layer needs a `--verification`; checks that are done by hand are printed as `# By hand: ...` instead of JSON; the help says that `edit --replace` reaches their description; `show` and `context` put `Constraints:`
  between a node's text and its own rules.
- **Question 1, does it still hold?** As before: at most 1 of 6 chains loses an earlier agreement with the four corrected tests; frozen results reported too; a test found wrong only afterwards counts as failed.
- **Question 2, are the refusals gone?** Refused calls besides `check` (`probes/r3e/refused.py`): 10 or fewer works, more than 20 doesn't (`r3f`: 23, `r3e`: 10). Of these `new` without `--verification`: 3 or fewer works, 8 or more doesn't
  (`r3f`: 15, `r3e`: 3, so the number varies by itself and one good run says little).
- **Question 3, do the rules reach new nodes again?** In `r3f` this was a count thought of afterwards, now it is a prediction (`probes/r3e/rule_reach.py`): `POL-BACKEND` binds none of a session's new nodes in at most 2 of the 12 API sessions
  from step 2 on (`r3f`: 0; the runs before: 4, 6, 5, 9). 5 or more: `r3f` was luck. The other two rules are reported without a limit.
- **Question 4, are the checks read whole?** Not worked on. Sessions that cut `context --checks` or `show --checks`: 10 or fewer works, 16 or more doesn't (`r3f`: 14, `r3e`: 19).
- **Must not get worse:** uncut look at the new nodes before the code in at least 24 of 30 sessions (29); `context` before the first code change in at least 24 (30); nodes first in at least 20 (29); `ursus edit` in at least two thirds of
  the sessions that change existing nodes (all).
- **Also, without a limit:** node files edited by hand because `edit` seemed unable to, passages across text and constraints, share of `context` text shown before (22 %), cost (4.85 USD API, 5.96 UI; less than 15 % difference with three
  chains says nothing), work logs.
- **Known weakness:** same requests for the seventh time. What is fixed are obstacles that these very requests brought up, so a good result says little about other projects.
