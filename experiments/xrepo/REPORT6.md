# Round six: how little does a markdown record need?

Design, criteria and changes on the way: [ROUND6.md](ROUND6.md). One usage window, so few repeats: only large differences can be seen. Agents didn't know that they were part of a test.

## Result

**What of lat.md is fat: the program, the skill, the hooks and the comments in the code. What earns its place: short entries, links with both ends, a line that names the tests, and checks in CI.**

| | lat as shipped | same files, no program | plain links, tests named in the entry | raw files, no checks | plain links, rules from elsewhere listed |
|---|---|---|---|---|---|
| Name in the design | `lat` | `comments` | `links` | `plain` | `here` |
| Flows (two sessions each) | 2 | 1 | 2 | 2 | {HERE_N} |
| Agreements held that the request didn't mention | 10 of 11 | 4 of 5 | 10 of 11 | 11 of 11 | {HERE_A} |
| What the second request asked for | 8 of 8 | 6 of 6 | 8 of 8 | 8 of 8 | {HERE_B} |
| USD per flow | 2.39 | 2.33 | 2.30 | 1.82 | {HERE_C} |

All single misses are the same rule. It stood in the file on foods, applied to shopping lists, and three of four agents never saw it, the one with `lat search` included.

## Finding the rules

19 agents only had to list what a request must keep and doesn't mention ("somebody else will do the work and read nothing but what you name"). **Every one found everything: 110 of 110 agreements**, on Sonnet and on a stronger model, with lat and with raw files, also the rule that was missed above.

| | lat | raw files | rules from elsewhere listed |
|---|---|---|---|
| Sonnet, 4 requests | 22 of 22, 0.38 USD | 22 of 22, 0.29 USD | 22 of 22, 0.31 USD |
| Stronger model, 2 requests | 13 of 13, 1.01 USD | 13 of 13, 0.69 USD | 13 of 13, 0.76 USD |

(`links` was asked about request 1 only: 5 of 5.) So it isn't the tool that finds rules but **the instruction to write them down before the work starts**. That is OpenSpec's idea of a proposal before the change, without keeping the proposal. The owner's hypothesis isn't refuted anywhere: the program made nobody better on either model and cost about a third more on Sonnet and half more on the stronger one. That it does harm wasn't seen either. Whole tasks were not run on the stronger model.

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
- {EIGHT}

## Checks in CI

14 kinds of faults planted, {FAULTN} places each (`probes/r6/faults.py`):

{FAULTS}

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
4. Agents get a few lines in the README and no program: name the rules that bind the work before starting (in the answer or the pull request, not in a file).
5. CI fails for dead links, tests that are gone, one-sided references, new entries without tests, and code changes without a word on the record (`Spec: none (<reason>)` is enough). Everything softer goes to the reviewer.
6. An AI reviewer goes through the five passes on every pull request, and now and then checks one file against the code.

For ursus this would mean: keep a small checker for CI, drop the graph files, node types, briefs and editing commands.

## Limits

One to two flows per way, one project for the building tasks, one round of reviews; faults were chosen and graded by the author of the test. The work disk was full for three minutes during request 2, for three ways alike. `here`'s advantage in building rests on one flow of the request where others had missed the rule. The recommended whole (points 1 to 6 together, one sentence per line included) has not been run as one.
