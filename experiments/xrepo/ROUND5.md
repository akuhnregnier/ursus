# Round five: a harder case

## Why

In rounds three and four agents with nothing but the code already kept about 90 % of the earlier agreements, and with notes or a graph nearly all. Such a case can't tell whether the graph is worth anything. It was too easy for three reasons: most agreements could be read off the code, the record was short enough to be read whole, and everything in it was about the one area being worked on.

No published benchmark that we found fits. SlopCodeBench (arXiv 2603.24755) has long chains, but every step's specification says everything. VibeMemBench (2609.23570) is about memory of earlier sessions. SWE-CC (2610.06193) is about contribution rules, not about what the product does.

## What is different

- **The record covers the whole product** (mealie's backend): the meal plan from round four, ten more areas written down from the code by agents that knew nothing of what follows, and 37 agreements of the owner (`rules5.py`).
- **25 of the agreements touch the requests**, in 36 places. The code doesn't show them; where it does something, it often does it differently, because the agreements hold for what is added from now on. Eight hold for the whole product (two of them are written down in an area), some stand in the area of the request, others in another area (a rule about foods that binds shopping). 12 more touch no request: a real record isn't made for the next task.
- **The request says none of it**, as a request by an owner who relies on the record would.
- **One request per session**, six of them in six areas, all on the same starting state. Chains cost 5 to 9 dollars for five answers that depend on each other; this way every session counts by itself, and there can be more of them.

## Ways

| Way | What the agent has |
|---|---|
| none | the code |
| told | the code, and the agreements that touch the request in the prompt: what is possible at best, and a test of the hidden tests |
| notes | `docs/product/`: the record as files by area, with an index and a file for the rules of the whole product |
| graph | `specgraph/` with `ursus` and its skills |

Notes and graph come from the same nodes by script (`record5.py`), so that they say the same in the same words. The notes name for every rule where it applies, as the graph does with its links. They are better kept than most real ones.

## Measures

- **Agreements held**: hidden tests `s<n>_…` (36 places). The main measure.
- **The request itself**: `s<n>_ok_…`.
- Cost and minutes, the own test suite not at every session.
- By where the rule stands: whole product, own area, other area.

## Fixed in advance

1. **Hard enough?** Pilot with one session per request for none, told and notes (18 sessions), no graph. The case is used if told holds at least 90 % of the agreements, none at most 50 %, and notes at least 10 points less than told. If notes reach told, the case can't show an advantage of the graph, and it has to be made harder first. After the pilot a hidden test may be changed only where it asks for more than the agreement says; then tests, requests, record and rules are frozen (`FROZEN`), before the first graph session.
2. **Main run**: three sessions per request for notes and graph, two for none (48 sessions; the pilot's sessions of none and notes count if nothing they saw or were tested with has changed).
3. **Verdict**: the graph is effective if it holds more agreements than notes, tested by exchanging the two ways within each request (one-sided p < 0.05), and useful if the difference is at least 10 points. If notes hold as many, the graph's extra cost buys nothing that this case can show, and we say so.
4. Whatever comes out, every missed agreement of a graph session is looked up: did `ursus` deliver the rule, and did the agent see it?

## What this favours

The links from the owner's agreements to the areas are complete and right, for both forms. So this measures how well a well-kept record reaches the agent, not whether agents keep it well; rounds three and four looked at that. All requests are on one repository and on the server side.

## Amendment after the pilot (written before the next session ran)

Pilot with 378 nodes (117 KB of notes): none 6 of 36 agreements, told 35, notes **36**. The case is hard without a record, but by criterion 1 it can't show an advantage of the graph: the agents read the general file and every file that might matter.

So the record was made larger, and nothing else was changed: requests, agreements that count, and hidden tests are the same. For each of eleven areas agents wrote about 65 entries on the backend, about 65 on the web app and 14 agreements of the owner that touch none of the requests (`run5.py base more`). Now 1956 nodes, 487 KB of notes, about 43 KB for each area and 3 KB in general. Four of the new agreements were left out, two because they do touch the requests, two because they contradict others (`OUT` in `record5.py`). The size was chosen after seeing that the small one doesn't separate the ways; so whatever comes out holds for large records only, and the small one is reported next to it. There is no third size: if notes hold nearly everything here too, that is the result.

The notes sessions are repeated with it, once per request, and judged by criterion 1. none and told don't depend on the record and stay.
