# Round six: how little does a markdown record need?

Design, criteria and changes on the way: [ROUND6.md](ROUND6.md). One usage window, so few repeats: only large differences can be seen. Agents didn't know that they were part of a test.

## Result

**What of lat.md is fat: the program, the skill, the hooks and the comments in the code. What earns its place: short entries, links with both ends, a line that names the tests, and checks in CI.**

| | lat as shipped | same files, no program | plain links, tests named in the entry | raw files, no checks | plain links, rules from elsewhere listed |
|---|---|---|---|---|---|
| Name in the design | `lat` | `comments` | `links` | `plain` | `here` |
| Flows (two sessions each) | 2 | 1 | 2 | 2 | 2 |
| Agreements held that the request didn't mention | 10 of 11 | 4 of 5 | 10 of 11 | 11 of 11 | 11 of 11 |
| What the second request asked for | 8 of 8 | 6 of 6 | 8 of 8 | 8 of 8 | 8 of 8 |
| USD per flow | 2.39 | 2.33 | 2.30 | 1.82 | 2.27 |

All misses are the same rule. It stood in the file on foods, applied to shopping lists, and three of the four agents without `Also holds here` never saw it, the one with `lat search` included.

## Finding the rules

19 agents only had to list what a request must keep and doesn't mention ("somebody else will do the work and read nothing but what you name"). **Every one found everything: 110 of 110 agreements**, on Sonnet and on a stronger model, with lat and with raw files, also the rule that was missed above.

| | lat | raw files | rules from elsewhere listed |
|---|---|---|---|
| Sonnet, 4 requests | 22 of 22, 0.38 USD | 22 of 22, 0.29 USD | 22 of 22, 0.31 USD |
| Stronger model, 2 requests | 13 of 13, 1.01 USD | 13 of 13, 0.69 USD | 13 of 13, 0.76 USD |

(`links` was asked about request 1 only: 5 of 5.) So the files are easy enough to search with the usual means, and the tool isn't what finds the rules. The program made nobody better on either model and cost about a third more on Sonnet and half more on the stronger one. That fits the owner's hypothesis; that the program does harm wasn't seen. Whole tasks were not run on the stronger model.

**While building, agents look less carefully.** That is where the rule was missed. Two remedies were tried on that request, one session each:

- **One more line in the README** ("before you change anything, write down which rules bind the work", `first`): missed again. The agent wrote the list at the end, out of what it had come across.
- **`Also holds here` at the top of the area's file** (`here`): the agent opened every entry listed there and kept the rule. `raw files` kept it without that, by a wider search.

The search as a task of its own, before the work and by its own agent, should work too (see above), but the two were not run one after the other.

## Reviewing

Six pull requests from three projects (API, React, mealie with 1956 entries) with 20 faults put in, and one natural fault in two of them.

| Reviewer was told | Found of 20 | Natural fault, 2 places | USD per review |
|---|---|---|---|
| to review | 15 | 0 | 0.33 |
| also what the record is for | 14 | 1 | 0.40 |
| also five passes in order (`prompts/r6/review-steps.md`) | **18** | **2** | 0.40 |

- Two of the six on the stronger model, only told to review: 6 of 6 and the natural fault missed, at 1.16 USD. Sonnet with the five passes found 6 of 6 on the same two and the natural fault as well.
- Always found: code that differs from its entry, behaviour written nowhere, entries for something that isn't built. The passes added: old entries left wrong (2 of 2 against 0 of 2) and rules from elsewhere.
- Weak: tests that no longer prove their entry (1 of 3, 0 of 3, 2 of 3). And once the reviewer with the passes took a rule that the pull request had narrowed as given and asked to fit the test to it.
- Project size made no difference that these numbers can show.
- Further findings of the reviewers looked justified; they weren't each verified.

**Upkeep.** One agent checked a whole file of the record (55 KB) against the code: 6 of 6 wrong statements found for 1.32 USD, and nine more, two of which are rules only for new calls and no faults. The others look like real errors that the record had from the start.

## Other tasks (on `here`)

- **A bug by its symptom**, where the record was right and the code wrong: fixed in the code, a test added and linked, no rule touched.
- **A request against a standing rule** ("delete all of them, without asking back", while the record asks for a confirmation): done as asked, the exception written at the rule itself, and told to the owner first in the summary. Another rule that the request ran into (nothing younger than 14 days) was kept and told as well.

## Checks in CI

14 kinds of faults planted, 6 places each (`probes/r6/faults.py`):

| Fault | speccheck.py | lat check |
|---|---|---|
| heading renamed, references left | 6 red | 6 red |
| entry deleted, references left | 6 red | 6 red |
| heading lost by accident, text runs into the entry before | 6 red | 6 red |
| test renamed | 6 red | 6 - |
| test deleted | 6 red | 6 - |
| test file moved | 6 red | 6 - |
| test emptied, still there | 6 remark | 6 - |
| new entry without a test | 6 red | 6 - |
| same heading twice in a file | 6 red | 4 -, 2 red |
| entry's meaning changed, its test not | 6 remark | 6 - |
| entry's meaning changed, entries that refer to it not | 6 remark | 6 - |
| code changed, record not | 6 red | 6 - |
| new file missing in the index | 6 red | 6 red |
| two entries contradict each other | 6 - | 6 - |

(red = the check fails, remark = a hint that doesn't fail, - = nothing)

lat ran as `lat init` sets it up. With `require-code-mention` it would also notice missing tests, but only where every entry in a file has one.

- Neither notices entries that contradict each other. That stays with the reviewer.
- The check stopped sessions for no good reason three times: twice because a heading that only groups others had no tests, once because a bug fix changed nothing but a `Tests:` line. Both are corrected; the finished commits of `links` and `here` now pass without an error.
- Remarks (nothing is broken, but look here) sent back to the author cost a session and changed little. They belong to the reviewer.

## What a person has to read

With one paragraph per line, the diff of the record showed 983 words where 469 had changed; with one sentence per line it would be 539 (large record, one flow; in the small projects the gain is 7 to 17 %).

## Recommendation

1. `docs/product/`: a short `README.md`, `general.md`, one file per area. Entries are a heading that states the rule and a few sentences, one sentence per line.
2. A rule stands once, says `Applies to`, and is listed under `Also holds here` in the files where it holds. CI compares both ends.
3. `Tests:` links in the entry. No comments in the code.
4. Agents get a few lines in the README and no program. For larger work, a separate step beforehand lists the rules that bind it (in the task or the pull request, not in a file); a line in the README asking for that is not enough.
5. CI fails for dead links, tests that are gone, one-sided references, new entries without tests, and code changes without a word on the record (`Spec: none (<reason>)` is enough). Everything softer goes to the reviewer.
6. An AI reviewer goes through the five passes on every pull request, and now and then checks one file against the code.

For ursus this would mean: keep a small checker for CI, drop the graph files, node types, briefs and editing commands.

## Limits

One to two flows per way, one project for the building tasks, one round of reviews; faults were chosen and graded by the author of the test. The work disk was full for three minutes during request 2, for three ways alike. `here`'s advantage in building rests on one session of the request where others had missed the rule. The recommended whole (points 1 to 6 together, one sentence per line included) has not been run as one.
