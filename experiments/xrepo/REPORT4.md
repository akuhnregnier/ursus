# Round four: a new repository (mealie, server side)

Design, criteria fixed in advance and calibration: `ROUND4.md`. Raw material of every session: `runs/r4/`. Eight chains of five requests in a row on mealie's meal plan, a new agent without memory for each request (40 sessions, $53): three with a spec graph, three with ordinary notes, two with neither. Two fixes were made just before and are tested here: rules that bind nothing or are linked feature by feature are pointed out, and `affected` lists the other rules on the same nodes.

## Results

| Way | Chains | Earlier agreements held | Asked for, right after the step | Lost again | USD per chain | Minutes per chain | Own test suite |
|---|---|---|---|---|---|---|---|
| neither | 2 | 30, 30 of 33 | 41 of 41 | 0 | 5.30 | 59 | ok |
| notes | 3 | 33, 33, 32 | 41 of 41 | 0 | 5.64 | 59 | ok |
| graph | 3 | 32, 33, 32 | 41 of 41 | 0 | 8.41 | 181 | ok |

1. **Agreements.** Every chain with notes or graph beats every chain with neither. There is no difference between graph and notes. Notes cost a third less and take a third of the time.
2. **What neither missed**, both times the same: no sentence for people when a list is unknown, no 31-day limit on the summary, no `mealCount` when a template is applied.
3. **The only miss with notes or graph** (`s4x2_clear_says_meal_count`, graph 1 and 3, notes 3) is a matter of reading. The answer has `mealCount`, but it leaves out the suggestions that were cleared too, because "a suggestion counts for nothing until it is accepted". The other request says "the number of meals it has dealt with". Both readings can be defended, so the test is stricter than the requests. It was frozen and stays in the table; without it graph and notes hold everything, and point 1 stays as it is.
4. **There was little room.** With 30 of 33 held by agents that had nothing but the code, this case can show that a record helps, but not which kind helps more.

## The criteria

| Criterion | Result |
|---|---|
| 1 Difference between ways | graph and notes above neither; graph and notes equal |
| 2 At most 1 of 3 graph chains loses an agreement again | met: 0 of 3 |
| 3 Rules reach later nodes | **met in all three graphs**: no rule binds nothing, none is linked feature by feature, all new rules constrain the whole plan or product |
| 4 "Other rules on the nodes that these bind" | listed in 14 of 15 sessions; no agent then opened one of the listed rules, and the only edits of listed rules (3, one session) added checks. **No effect that can be shown** |
| 5 Refused calls at most 2 %; new nodes looked at before code in at least 13 of 15 sessions | met: 2 of 472 (0.4 %); 13 of 15 |
| 6 Cost and time | see below |

On 3: whether the new hints caused this can't be told apart from the starting graph, whose rules were already linked that way and could be copied. On 4: agents did rewrite older rules that a request changed (that every member may remove entries, what the bin means for `bought`, for suggestions and for ownership), but they did so while writing the graph, before `affected` showed the list. In graph 2, step 1, the ordinary list of `affected` led to three corrected behaviours.

## Where three times the time goes

Minutes per chain waiting for commands (`probes/r3e/break_time.py`):

| Way | Breaking the code on purpose | Other tests | Node checks and waiting |
|---|---|---|---|
| neither | 0 | 34 | 0 |
| notes | 0 | 37 | 0 |
| graph | **71** | 64 | 16 |

`ursus-implement` asks agents to change the line behind every stated property and see a test fail. In every one of the 15 graph sessions the agent wrote a script for that, with about 15 to 25 changes, and each change starts pytest anew, which takes long in this repository. Where the script's result can be read, mostly one or two changes had gone unnoticed by the tests. So this buys better tests, which our hidden tests can't see, for about 40 % of the time. The round before (`r3g`) had it too: 33 minutes per API chain, 22 per UI chain. The rest of the extra cost is that graph agents write about half as much again (255,000 tokens per chain against 171,000 with notes).

It also has a risk: in graph 3, step 3, the script ran into the tool's time limit and was killed before it had restored the source. The agent found the leftover break itself.

## What agents reported about ursus

- `--checks` lists a command per node: 21 pytest calls for one change, over 10 minutes, where one merged call would do. At the end the graphs hold 55 to 59 pytest commands for 17 or 18 test files.
- `-k household` in a verification selects every test below `user_household_tests/`, because pytest also matches the path. `check` can't notice, and the advice on filters covers only those that select nothing.
- The project's rule on generated types has a check that can't run without the frontend packages (3 sessions).
- `edit --drop-assert` with a text that doesn't match exactly was refused; the next command in the same call then left a stale assert.
- `DEC-WEEK-ENTRIES` lists every place that deals with week entries, and in two of the three chains it was extended at every step from the second on. A statement that enumerates its places grows with the product; one that states the principle doesn't.

## Limits

- The disk of the agents' machine ran out of inodes several times from about 13:30 on, because mealie's type generator tries to install all frontend packages. That touched 18 of the 30 graph and notes sessions and none of the ten others. Agents noticed, removed the packages and went on, and no hidden test failed because of it, but it cost some minutes and tokens. It hit notes more often (10 of 15) than graph (8 of 15), so it doesn't explain the difference between them; it does weaken comparisons of cost with "neither".
- One suite run (neither, chain 1) failed for that reason and was repeated with free space: ok.
- Two to three chains per way, one repository, one model. The hidden tests cover behaviour, not the quality of tests or of the record.
- "Neither" ran first, for the calibration. Two of its tests were corrected before the freeze (`ROUND4.md`); the table uses the frozen tests for all.
