# Round seven: the whole way, with as little tooling as possible

Design, criteria and changes on the way: [ROUND7.md](ROUND7.md). One usage window, one large project (mealie, 1956 entries, 450 KB of record), mostly one run per cell: only large differences count. Agents didn't know that they were part of a test.

## Result

**Markdown files, one page of instructions among them, and one CI job of ordinary tools are enough.** The script of round six (`speccheck.py`), the links between entries, the lists of rules from elsewhere, the names of tests in the entries and the index can go.

| Hypothesis | |
|---|---|
| The form works as a whole, from the request to what the owner reads | **confirmed**: every agreement held in all flows, before any review |
| Rules that bind several areas can stand in one `general.md`, without references | **confirmed**: 6 of 6 first requests held them; 110 rules, 33 KB |
| Prompts can replace the script | **confirmed** for what needs reading (28 of 28 mechanical faults, 5 reviews). Links and headings are cheaper in CI |
| Mechanical checks need a program of our own | **rejected**: a link checker, a markdown linter and one line of git |
| Entries have to name their tests | **rejected**: reviewers found missing, renamed and deleted tests without it |
| `lean` is cheaper and a third shorter to read | **rejected**: same cost, about as many words. Its gain is that there is less to keep up |
| The review has to come from somebody else | **not confirmed**: the builder's own review was cheaper and left less behind (three requests) |

## The whole way

| Flow | after a | after its review | after b | after its review | USD a, review, b, review | Minutes | Owner reads after a, b (words; with test links; new entries) | Owner's lines a, b | Corrected a, b |
|---|---|---|---|---|---|---|---|---|---|
| final 1-1 | 9/9 | 9/9 | 14/14 | 14/14 | 1.56, 0.74, 0.73, 0.72 = 3.75 | 22, 4, 7, 5 | (471, 471, 5), (241, 241, 1) | 191, 189 | 2, 2 |
| final 2-1 | 9/9 | 9/9 | 10/10 | 10/10 | 1.49, 0.73, 0.58, 0.60 = 3.40 | 20, 5, 5, 6 | (1036, 1036, 7), (333, 333, 2) | 154, 156 | 6, 0 |
| final@opus 1-1 | 9/9 | 9/9 | - | - | 3.68, 1.94, 0.00, 0.00 = 5.62 | 11, 6, 0, 0 | (429, 429, 8), (0, 0, 0) | 330, - | 3, 0 |
| lean 1-1 | 9/9 | 9/9 | 14/14 | 14/14 | 1.56, 0.58, 0.74, 0.56 = 3.44 | 12, 10, 19, 4 | (302, 302, 4), (103, 103, 0) | 199, 194 | 4, 0 |
| lean 3-1 | 10/10 | 10/10 | 11/11 | 11/11 | 1.05, 0.59, 0.61, 0.57 = 2.82 | 9, 5, 11, 9 | (349, 349, 3), (438, 438, 1) | 211, 72 | 6, 3 |
| lean 6-1 | 8/8 | 8/8 | 7/8 (s6b_ok_servings) | 7/8 (s6b_ok_servings) | 1.59, 0.77, 0.58, 0.41 = 3.35 | 14, 7, 12, 3 | (297, 297, 2), (438, 438, 2) | 190, 132 | 2, 3 |
| rich 1-1 | 9/9 | 9/9 | 14/14 | 14/14 | 1.44, 0.66, 0.72, 0.59 = 3.41 | 12, 6, 14, 4 | (481, 504, 6), (134, 164, 0) | 200, 196 | 4, 2 |
| rich 6-1 | 8/8 | 8/8 | 7/8 (s6b_ok_servings) | 7/8 (s6b_ok_servings) | 1.35, 0.72, 0.46, 0.32 = 2.85 | 13, 6, 5, 4 | (264, 287, 1), (293, 311, 2) | 186, 114 | 2, 2 |

`rich`: round six's recommendation with its script. `lean`: no links between entries, no tests named, no CI. `final`: `lean` with the review in the README and the CI job. `s6b_ok_servings` is a fault of the test (see the design). `final@opus`: the stronger model, first request only.

- **Hidden tests:** 100 % after the first session in every flow, on what was asked and on the agreements that the request doesn't mention, `What was bought is on hand` included, which three of the four builders without lists of rules from elsewhere missed in round six. That is six of six first requests in `lean` and `final`. Sentence per line, "read general.md and your area's file in full" and the shorter files changed at the same time, so what did it isn't known.
- **Cost:** about 1.45 USD to build a first request, 0.65 a second one; a review by a new agent 0.32 to 0.77. The stronger model: 3.68 and 1.94, with nothing better in the tests and fewer corrections in the review.
- **What the owner reads:** 300 to 480 words of changed record for an ordinary request, 1036 for a large one, plus 70 to 210 words of notes: two or three minutes, seven for the large one.

## Reading the markdown is enough for the owner

The judge of the final records (as in round six) found in five of six flows that an agent had narrowed or reworded one of the owner's standing rules without being asked, for example "servings that the *product* computes are whole" became "that the *server* computes". No test notices that, and the reviews didn't undo it. But **all five were among the at most 12 lines for the owner**, with the heading and mostly as a question, and all five are plain to see in the difference. So this is the point where the person is needed, and these lines, not a tool, are what makes it quick.

Other faults left in the records after two requests, per flow: 1 to 2 sentences not quite true, 0 to 1 missing, 0 to 3 twice. No difference between the ways.

## The mechanical part is a CI job

[ci7/record.sh](ci7/record.sh), three steps, 1 second, nothing of our own:

| Step | Finds |
|---|---|
| `lychee --offline --include-fragments` | links to files and headings that don't exist |
| `markdownlint` | broken markdown, a heading twice in a file, a skipped level |
| one line of git | code changed, record not, and no `Spec: none (<reason>)` in the commit message |

No agent was told about it. It would have been green on all commits of all flows, so it costs nobody anything, and it was red on the pull request with dead references. The form is arranged for it: `Holds in:` names areas as links, and there is no index that could be incomplete.

It doesn't see a rule or heading that was deleted by accident, a test that is gone, a rule that stands twice or contradicts another. Those need reading, and the review found them every time:

| Pull request | Planted faults found | Also found the natural one | USD |
|---|---|---|---|
| api/x/1 | 2/3, missed 'stale' |  | 0.31 |
| api/y/1 | 3/4, missed 'hollow' |  | 0.42 |
| large/n/1 | 5/5 |  | 0.48 |
| large/n/2 | 5/5 | yes | 0.45 |
| large/x/1 | 3/3 | yes | 0.45 |
| large/y/1 | 3/3 | yes | 0.45 |
| lean/m/1 | 6/6 | yes | 0.51 |
| lean/m/2 | 6/6 | yes | 0.39 |
| lean/x/1 | 3/3 |  | 0.53 |
| lean/y/1 | 3/3 | yes | 0.48 |
| readme/m/1 | 6/6 | yes | 0.33 |
| readme/x/1 | 3/3 | yes | 0.49 |
| readme/y/1 | 3/3 | yes | 0.42 |
| ui/x/1 | 3/3 |  | 0.41 |
| ui/y/1 | 3/4, missed 'hollow' |  | 0.41 |

(`large`, `api`, `ui`: round six's faults, there 18 of 20. `lean`: the same large pull request with the lean record. `readme`: the five passes stand only in the README of the record and the prompt points there. `m`, `n`: mechanical faults. The natural fault, "on hand", exists only in the large pull request.) Together 57 of 60; two of the three misses are hollow tests on the small projects.

## Who should review?

| Request | New agent corrects | USD | After it, another new agent still corrects | Builder corrects itself | USD | After it, another new agent still corrects |
|---|---|---|---|---|---|---|
| 1 | 1 code, 1 record | 0.74 | **2 code** | 3 code, 3 tests | 0.43 | 1 record |
| 2 | 1 code, 4 tests, 1 record | 0.73 | **2 code**, 1 test, 3 record | 2 code, 4 record, 1 test | 0.40 | 2 record, 1 test |
| 3 | 2 code, 3 record, 1 test | 0.59 | **2 code**, 2 record | 3 code, 2 record, 1 test | 0.45 | **1 code**, 1 record |
| 6 | 1 code, 1 test | 0.77 | | 2 code, 2 record, 2 tests | 0.78 | |

The builder still knows the code and only has to be told to look again: 0.52 instead of 0.71 USD on average, more found, less left. Among what only it found: an item moved to another list during the request could be deleted, and a repeated request could be refused. It is blind to its own reading of a rule: on request 1 it took "whoever made the list" for "whoever owns it now", which the new agent noticed.

The whole way with the builder's own reviews (form `final`, `run7.py selfb`), beside the same requests with a new agent each time:

| Request | Hidden tests a, b | USD build, review, build, review | With new agents as reviewers | Owner reads after a, b: record + lines |
|---|---|---|---|---|
| 1 | 9/9, 14/14 | 1.56, 0.43, 0.77, 0.29 = **3.05** | 3.75 | 386 + 212, 225 + 138 words |
| 2 | 9/9, 10/10 | 1.49, 0.40, 0.55, 0.13 = **2.57** | 3.40 | 967 + 236, 363 + 166 words |

CI green throughout. After the second request each review still corrected something (one fault in the code, two sentences, three missing tests).

Reviews don't converge. The second new agent twice turned round what the first had decided (what a repeated request returns, whether a copy checks its filter). A third look costs money and adds opinions. **One review, by the builder; a second by a new agent only where a mistake is expensive.**

## Recommendation

1. `docs/product/`: `general.md` for what binds more than one area, one file per area, one sentence per line, `README.md` as in [how/final.md](prompts/r6/how/final.md) (420 words, the only instruction there is).
2. The build prompt ends with [review-self.md](prompts/r7/review-self.md); it only points to the README.
3. CI runs [record.sh](ci7/record.sh).
4. The owner reads the markdown difference on the usual page of the pull request, and the builder's lines above it.

## Not shown

One project of this size, one language; two requests in a row, not twenty: whether `general.md` stays short enough to be read in full, and whether small untruths pile up, only longer use shows. Round six's audit of one file (1.32 USD) is the remedy for the latter. The comparison of reviewers rests on three requests. No person took part: reading times are words divided by 200 a minute.
