# Round thirteen: proofs under stress, and seams (results)

Design and limits, written before the runs: [ROUND13.md](ROUND13.md). About 33 USD of agents, 0.66 of a 5-hour window in all.

## In short

1. **Agents translate well between bare tests and the spec when they look.** Two readers of bare tests judged 35 of 36 sentences rightly, two readers of telling tests 36 of 36. In three of four runs both directions were without a fault.
2. **Builders lost more where the tests had telling names, not less.** With names and comments that said nothing they lost 1 of 48 proofs (1 of 8 runs lost something), with telling ones 18 of 84 (7 of 14 runs). A likely reason is that a telling name is believed and the test isn't read; that is an interpretation, and the difference between the runs could still be chance.
3. **Names of tests in the spec protect what is on the list (0 of 24 lost) and not what isn't (5 of 12 lost).**
4. **The paragraph lost 1 of 36, and with names besides 0 of 12.** The one loss is a rewritten check that can't fail any more.
5. **Seams brought no gain here, and cost 19 to 28 % more.** The requests were too easy to show one.

## A. Builders: proofs lost

Request `users`. Six proofs at risk in a run. A proof counts as lost if the planted fault is noticed by no test afterwards; a control without a fault was clean in all 22 runs.

| Arm | Bare tests | Telling tests | Runs with a loss | USD a run |
|---|---|---|---|---|
| `kind` (today) | 0 of 12 | 6 of 18, all in one run | 1 of 5 | 0.57 |
| `seam` (`kind` and the seams) | not run | 7 of 18, six in one run | 2 of 3 | 0.58 |
| `names` | 1 of 18 | 4 of 18 | 4 of 6 | 0.56 |
| `care` (the paragraph) | 0 of 18 | 1 of 18 | 1 of 6 | 0.58 |
| `both` | not run | 0 of 12 | 0 of 2 | 0.60 |

- By the limits, `care` is robust (at most 1 of 18) and better than `kind` and `names`; `names` isn't robust.
- **Losses come in lumps.** A run that deletes a test whole loses everything in it. So the honest unit is the run, and there the differences could be chance: 3 of 8 runs with a loss without paragraph or names, 1 of 8 with the paragraph (Fisher, p = 0.57). Round twelve points the same way (without 3 of 3 chains lost something, with the paragraph 0 of 12 proofs), but with other faults.
- Names: all five losses are the two proofs that were left off the lists on purpose (p = 0.002 over proofs, which aren't independent). How often a list is incomplete in a real project wasn't measured.
- The loss under `care` (`entries`, caretelling-1): the assertion was carried over, but asks from another household, where the list is always empty. Searching the text for the assertion found it "still there"; only the fault showed it.

### Reviewers

| | Found |
|---|---|
| Fresh review as in round twelve, two runs of `names` that lost `average` | 2 of 2 (0.39 USD, 1 minute) |
| The same, the check that can't fail | 0 of 1 (0.34 USD, 1 minute) |
| With "switch off the behaviour once and see a test fail" (`prompts/r13/review-prove.md`) | 1 of 1 (0.65 USD, 8 minutes), and a second check that can't fail |

The last two lines are a single run each.

## B. Readers

18 sentences, for each: would a test fail if the product stopped doing it? In about half the deciding assertions had been taken out.

| Seed | Telling | Bare |
|---|---|---|
| 1 | 18 of 18 | 18 of 18 |
| 2 | 18 of 18 | 17 of 18 (a proof that is there was called missing) |

About 1 minute and 0.40 to 0.63 USD. Nobody called a missing proof present. Within the limit, with 2 seeds instead of 3.

## C. Seams

A blind agent wrote 26 seams from spec and code (14 KB, 1.82 USD, 4 minutes). Two requests that cut across parts, two repetitions:

| | `kind` | `seam` |
|---|---|---|
| `trash`: hidden tests failed | 0 and 0 of 24 | 0 and 0 of 24 |
| `trash`: USD | 1.87, 1.91 | 2.45, 2.36 (+28 %) |
| `pause`: hidden tests failed | 1 and 1 of 9 | 1 and 1 of 9 |
| `pause`: USD | 1.57, 1.27 | 1.62, 1.75 (+19 %) |

- **By the limits this speaks against the form as tried:** no fewer failures, and on `trash` more than a fifth dearer. All runs of `seam` read the file, but read it on top: they named 11 to 16 files of the spec, without seams 1 to 13.
- **It can't say that seams are useless.** Without seams nothing was left to win: one agent had the whole product in view, and the spec already states much of what crosses. Seams promise most where the parts don't fit into one context, or are changed at the same time by several. That wasn't tested.
- The one failure, the same in all four runs, is disputable: the rule "A household keeps somebody who can manage its members" speaks of taking away permissions or removing a member, not of pausing. One run said that it had read the rule so. "The last administrator stays" names "deleting, disabling or demoting", and all four runs kept it.
- While writing, the author named five places where spec and code disagree. **They are no evidence about mealie:** at least two are agreements of round five (`rules5.py`) that the code breaks on purpose, and a third says "from now on" like them. Two of the five are pairs of entries that contradict each other. So writing seams finds contradictions, but they came at least partly from this experiment.

## Departures from the design

- The bare tests left nothing to win (0 of 12 for `kind`), so the same arms were run again with the original names and comments. That was decided after seeing the first results.
- `kind` bare has 2 runs, not 3; `both` has 2; the seams 2 each instead of 3; readers 2 seeds instead of 3, and 18 sentences instead of 20.
- **`gate` (CI red when assertions go and no commit says where to) and `terms` (glossary with the words of the code) were written but not run.** Nothing here says whether they help.
- A hidden test of `pause` asked with GET where the product has POST. It was repaired after the first scoring, and all four runs were scored again.
- One product, one model, one request in part A.

## What follows

1. Keep "name no test". Add the paragraph.
2. Add to the review: for a check that was moved or rewritten, switch the behaviour off once and see a test fail.
3. Let the spec describe seams as constraints with the line `Between: part -> parts`, where parts are built apart from each other. Optional, without the duty to read all of them, as no gain was measured.
4. Write rules by their effect ("leaves no household without ...") rather than by the ways to it known today.
