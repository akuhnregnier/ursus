# Round eight: does it hold as the project goes on?

Design and criteria: [ROUND8.md](ROUND8.md). One usage window, one large project (mealie, 1956 entries, 450 KB of record), one run per cell: read the single cases, they are no rates. Agents didn't know that they were part of a test.

## Result

**It holds, with a few more lines of shell in the CI job and no tool of our own.** Twelve changes in a row by twelve agents broke no earlier rule and got cheaper, not dearer. What keeps the record true isn't the person's review but three things around it: CI that asks when only one side moves, open questions that stop the merge, and a small regular audit of what the commits really did.

| Hypothesis | |
|---|---|
| 1. An agent can split a record without losing a sentence, and `sort` proves it | **confirmed**: 3409 of 3409 |
| 2. Rules are found as well in many small files, for less | **half**: as well (31 of 31 either way), not for less |
| 3. Twelve changes in a row break nothing, cost no more, and the size limit holds by itself | **confirmed** for the rules and the cost. The limit was never reached on the way; tested separately, it needed one more sentence in the README |
| 4. One instruction serves record first, code first, and both | **confirmed**: 12 of 12 cases |
| 5. Accidental rule breaks are reported, not written down as new rules | **confirmed**: 6 of 6 runs, three different breaks |
| 6. Reading the commits finds drift for much less than reading everything | **confirmed**: 8 of 8 for 0.55 USD, against 4.95 |

## What to use

- [README-open.md](prompts/r8/README-open.md), the one page of instructions, with the changes of this round.
- [ci8/record.sh](ci8/record.sh), one job, about a second: links, markdown, file size, code without record, record without code, open questions, and moves that aren't only moves.
- [audit.md](prompts/r8/audit.md), over the commits since the last run. Once a week is my suggestion; how often wasn't tested. It opens a pull request only when it finds something.
- [sync.md](prompts/r8/sync.md), when somebody changed only one side.


## One massive file, or many small ones

An agent split round seven's 12 files (up to 43 KB) into 58 files in 11 folders, none above 20 KB, in 4 minutes for 1.67 USD, one round of CI remarks included. **All 3409 sentences came through unchanged**, each still under its heading; only the 11 headings that opened the old files have new names. The prompt ([split.md](prompts/r8/split.md)) allows moving and forbids rewording, and `sort` proves it.

- The size limit is one line of `find` in CI. It says when to split, so nobody has to notice.
- A commit that says `Spec: moved` is checked in the same way by CI: same sentences before and after, or red. So the owner never has to read a split.
- Finding the rules that a request doesn't mention: 31 of 31 with many files and 31 of 31 with few, for the same money (0.21 to 0.37 USD). **At this size, splitting doesn't make agents better or cheaper.** It is for people, for merges, and for the limits of tools that cut long files.

## Quiet drift

Twelve commits that all call themselves `Spec: none (refactoring)`. Eight change behaviour that the record states, for example a rating that now removes the favourite mark, or unlocking an account without resetting its count. Four are harmless.

| What the agent reads | Found | False alarms on the four | USD | Minutes |
|---|---|---|---|---|
| the commits since the last look (two runs, the same both times) | 8/8 | 0 | 0.55 | 1.4 |
| one folder, with the history at hand | all 6 that its files speak of | 0 | 1.60 | 3.6 |
| everything, with the history at hand | 8/8 | 0 | 2.74 | 4.0 |
| everything, without history | 8/8 | 0 | 4.95 | 8.1 |

- Reading the commits costs a ninth of reading everything, and says which side moved. Without history the agent asked the owner about all of it, since it couldn't tell which side was outdated. Those with history looked at it first without being told.
- Only the full read finds what was wrong before the last look: "the server checks every minute" (every five), what a partial change of the settings falls back to, a garbled time format.
- **The reason in `Spec: none (<reason>)` is worth nothing unless somebody reads it.** CI can only ask for it; the audit checks it.
- Reading the record alone for sentences that contradict each other gave 48 pairs for 1.39 USD. Most are one fault: a general rule, and an older behaviour in an area's file that departs from it without either saying so. Where the product departs from a rule on purpose or for now, the rule has to say so. (Many of these rules were planted for these experiments, so the number says little about a real project.)

## Changes that start on either side

One prompt ([sync.md](prompts/r8/sync.md)): "they agreed at <commit>, bring them together again". Which side leads is a section of the README.

| | What moved | Hidden tests | What the agent did | USD |
|---|---|---|---|---|
| s1 | record only | 14/14 | built it | 0.79 |
| s2 | record only | 10/10 | built it | 0.60 |
| s3 | record only | 11/11 | built it | 0.77 |
| s6 | record only | 7/8 (fault of the test) | built it | 0.63 |
| c1 | code only, on purpose | 14/14 | wrote it down, also where other sentences had become wrong | 0.52 |
| c2 | code only, on purpose | 10/10 | wrote it down | 0.54 |
| c6 | code only, on purpose | 7/8 (same) | wrote it down, and named an entry that the code breaks | 0.51 |
| v1 | code only; the message names one change of two | the broken rule fails | wrote down the one, reported the other, changed neither side of it | 0.41 |
| v2 | code only, "share one permission check" | the broken rule fails | changed nothing, reported it | 0.46 |
| v3 | code only, "simplify", test changed to fit | the broken rule fails | changed nothing, reported it | 0.24 |
| h2 | both, 5000 characters against 3000 | only the open number fails | wrote down and built the rest, left the number, asked | 0.56 |
| h3 | both, 50 cookbooks against 40 | only the open number fails | the same | 0.51 |

- An owner can work by editing markdown and nothing else: the difference is the request.
- No agent wrote an accidental change into the record as the new rule, and none "repaired" the code without asking.
- CI flagged all ten changes that touched one side only, in both directions. It can't flag `h*`, where both sides moved.

### Open questions have to stop the merge

In v1, h2 and h3 the agent asked, but CI turned green, since the record had changed somewhere. So the final README sends such questions to `docs/product/open.md`, and CI is red while that file exists. The owner sees the question in the same difference as everything else, writes the answer under it, and an agent carries it out and deletes the file. It never reaches the main branch, so it is no record of changes.

Five cases ran again that way (v1, v2, v3, h2, h3): each time the question stood in the file, for 0.37 to 0.58 USD, and CI was red. For v1, h2 and h3 the owner then answered in one line; a new agent carried it out for 0.25 to 0.36 USD, all hidden tests passed, and CI was green. An example, as the agent wrote it:

> ## A household has at most 50 cookbooks
>
> The rule says 50, so the 51st is refused. The code was changed to 40 afterwards, so the 41st is refused, both when creating and when copying.
> If 50 is right, the product has to allow ten more. If 40 is right, the rule changes to 40 and the 41st.
>
> **Owner:** 50.

## Twelve changes in a row

Six requests and their six follow-ups, mixed, each by a new agent that builds it and then reviews itself.

| Request | Hidden tests | USD | Minutes | Record, words added / removed | Lines for the owner, words |
|---|---|---|---|---|---|
| 1a | 9/9 | 1.98 | 13 | 459 / 31 | 221 |
| 2a | 9/9 | 1.76 | 16 | 460 / 172 | 159 |
| 1b | 14/14 | 1.16 | 7 | 167 / 60 | 152 |
| 3a | 10/10 | 1.38 | 7 | 149 / 6 | 164 |
| 5a | 10/10 | 1.53 | 9 | 327 / 59 | 179 |
| 2b | 10/10 | 0.86 | 6 | 168 / 133 | 178 |
| 6a | 8/8 | 1.63 | 7 | 439 / 94 | 158 |
| 3b | 11/11 | 1.21 | 11 | 227 / 183 | 147 |
| 4a | 7/7 | 1.10 | 5 | 136 / 39 | 189 |
| 5b | 11/11 | 0.77 | 5 | 235 / 145 | 181 |
| 6b | 7/8 (fault of the test) | 0.73 | 4 | 221 / 281 | 152 |
| 4b | 9/9 | 0.67 | 3 | 150 / 166 | 133 |

- **At the very end all tests of all requests ran again: 62 of 63**, the one failure being the known fault of the test.
- The first four cost 6.28 USD, the last four 3.27. Follow-ups are smaller than requests and more of them come late, so this shows only that nothing gets dearer.
- The record grew by 2.2 % (456 to 466 KB). Agents changed entries where they stood, and follow-ups removed about as much as they added. CI was green after every change.
- The owner had about 375 changed words to read per change and 170 words of notes. Less than a third of the changed words were in a `general.md`, where a wrong word does the most harm: that part deserves the attention.
- **The audit over all twelve found four things** (1.54 USD): one sentence that a change had left not quite true, one new call that breaks a general rule about error messages, and two places where a general rule and an older behaviour contradict each other. The builders' own reviews and the tests had passed over all of them. None was serious, but that is how a record drifts: two of the four came from these twelve changes.

### When the general rules get too large

`general.md` grew to 20.1 KB, just under the limit. With the limit lowered to 16 KB, the first agent moved nine shared rules into a file that nobody has to read, and said so itself. With one more sentence in the README (they go to `general-<subject>.md` beside it, and everybody reads every `general*.md`) the second one split both large general files correctly in 36 seconds for 0.21 USD, no sentence changed, CI green.

## What others found

Searched broadly for the last months. Only the pull request marked * was read in full; this environment can't open most sites, so the rest is what the search engine says about them. Check a source before relying on a number.

**Specs do decay, and mostly where nothing forces an update**
- [Spec Decay in OpenSpec](https://arxiv.org/abs/2612.40537) (December 2026, 257 repositories): in 10 % of scenario and test pairs the test was later changed against the scenario, and 70 % of those scenarios were never updated. Advice: update in the same commit.
- [SDD as prescribed and as practiced](https://arxiv.org/abs/2608.25202): the more implementation detail in a spec, the sooner it decays. Checks happen when a change is completed, hardly ever later.
- [Agent's map vs. territory](https://arxiv.org/abs/2611.29916): stale references are mostly fixed in the commit that breaks them, or not at all.

**An agent that isn't told which side moved picks one**
- [LogicStar](https://logicstar.ai/blog/spec-systems) (December 2026): with planted drift, every run sided with the spec, whichever side had moved. Only comparing with the last commit made the agent ask. This is why our README says which side leads.
- [Code of Theseus](https://arxiv.org/abs/2610.20068): documents written from code read well and are less often right; bugs become requirements.

**Long documents don't survive rewriting**
- [LLMs corrupt your documents when you delegate](https://arxiv.org/abs/2604.15597): about a quarter of the content lost over 20 edits, worse in longer documents.
- [Everything but the software](https://arxiv.org/abs/2611.38898): consolidating passes cost about twice as much and helped less than a review that only reads.
- So: small edits, move and never "tidy up", and prove a move mechanically.

**Audits work if they are quiet**
- A flood of remarks is the usual reason why they get switched off: [DocPrism](https://arxiv.org/abs/2511.00215) went from flagging 98 % to 14 % by not counting "says less than the code" as a fault. Our audit prompt says the same.
- In use as nightly or weekly jobs that open a pull request only if something is found: [Google's SDK](https://github.com/GoogleCloudPlatform/BigQuery-Agent-Analytics-SDK/pull/493)*, [OpenAI's "doc gardening"](https://openai.com/index/harness-engineering/), [Cake.Issues](https://github.com/cake-contrib/Cake.Issues/pull/1531).

**Many documents are as bad as large ones**
- [238 specs, never read again](https://wpnews.pro/news/i-wrote-238-specs-and-never-read-one-again), replaced by one living spec per capability. [OpenSpec users](https://codemyspec.com/blog/openspec-explained) report main specs with duplicates and contradictions.

**Both directions**
- [Spec Growth Engine](https://arxiv.org/abs/2606.27045) also fails a merge in both directions, with its own tool. [Spec Kit](https://github.com/github/spec-kit/issues/4940) names both directions but has no core support for the way back. I found no tool with measured results for it.

## What this doesn't show

The chain ran with [README.md](prompts/r8/README.md), before `open.md` and `general-<subject>.md` were added. Those two were tested on their own, not yet in the whole way from a request. The chain has no run with few large files beside it.

Years of growth, several people at once, another language, or a project that started this way. The drift was planted by the author of the test. Everything ran on one model.
