# Round eight: does it hold as the project goes on?

Design and criteria: [ROUND8.md](ROUND8.md). One usage window, one large project (mealie, 1956 entries, 450 KB of record), one run per cell: read the single cases, they are no rates. Agents didn't know that they were part of a test.

## Result

@@RESULT@@

## One massive file, or many small ones

An agent split round seven's 12 files (up to 43 KB) into 58 files in 11 folders, none above 20 KB, in 4 minutes for 1.67 USD, one round of CI remarks included. **All 3409 sentences came through unchanged**, each still under its heading; only the 11 headings that opened the old files have new names. The prompt ([split.md](prompts/r8/split.md)) allows moving and forbids rewording, and `sort` proves it.

- The size limit is one line of `find` in CI. It says when to split, so nobody has to notice.
- A commit that says `Spec: moved` is checked in the same way by CI: same sentences before and after, or red. So the owner never has to read a split.
- Finding the rules that a request doesn't mention: 31 of 31 with many files and 31 of 31 with few, for the same money (0.21 to 0.37 USD). **At this size, splitting doesn't make agents better or cheaper.** It is for people, for merges, and for the limits of tools that cut long files.

## Quiet drift

Twelve commits that all call themselves `Spec: none (refactoring)`. Eight change behaviour that the record states, for example a rating that now removes the favourite mark, or unlocking an account without resetting its count. Four are harmless.

| What the agent reads | Found | False alarms on the four | USD | Minutes |
|---|---|---|---|---|
| the commits since the last look | 8/8 | 0 | 0.55 | 1.4 |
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

In v1, h2 and h3 the agent asked, but CI turned green, since the record had changed somewhere. @@OPEN@@

## Twelve changes in a row

@@CHAIN@@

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

Years of growth, several people at once, another language, or a project that started this way. The drift was planted by the author of the test. Everything ran on one model.
