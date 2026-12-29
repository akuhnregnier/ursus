# Round six: how little does a markdown record need?

## Question

The owner wants ursus to become something like lat.md (markdown files next to the code, checked), but without agents depending on a command line program and without comments in the code that link to entries. Checks belong in CI. Changes needn't be kept as documents of their own (as OpenSpec does); its ideas are welcome where they help agents to read and keep the files.

The hypothesis behind it: a capable model is better off with the raw files and a few lines about them than with programs it is told to use, the more so the stronger it is. Rounds three to five fit that (plain notes held 98 of 99 and 36 of 36 agreements), but lat.md itself was never run, nobody changed or withdrew rules, and nothing was tried on a stronger model.

## Ways

A ladder: each way takes one thing away from the one before. The entries are the same (1956, from round five, `record6.py`).

| Way | Files | Agent has | Ties to tests | CI |
|---|---|---|---|---|
| `lat` | `lat.md/`, wiki links | lat 0.13.14 as `lat init` sets it up: program, section in AGENTS.md, skill, hook before the prompt (adds search results), hook at the end (`lat check`) | comments `# @lat:` in the tests | `lat check` |
| `comments` | the same | a paragraph in the index; no program, no skill, no hooks | comments | `lat check` |
| `links` | `docs/product/`, ordinary markdown links | the same paragraph | a line `Tests:` in the entry, links to files | `speccheck.py`: links, headings, tests named exist, every new entry names one, code changes with entries, and remarks about what a changed entry touches |
| `plain` | the same without `Tests:` | the same paragraph | none | none |

CI runs in the harness after the commit; its log goes back into the same session once, as it does when a developer hands it on.

## Tasks

Six flows per way on mealie. Request a is one of round five's (what it leaves out stands only in the record: 36 agreements). Request b comes from the owner after that, to a new agent on what the first one left: it changes, narrows or withdraws rules that stand in one to three places, some of them older than the first request. 48 sessions on Sonnet, as in all rounds.

## Measures

- Agreements held after a; what b asks for and everything of a that b doesn't take back (hidden tests).
- The record after b: false, missing and double statements, owner's agreements changed without being asked, judged by a new agent against the code (`prompts/r6/record.md`). It knows the requests, not the ways.
- CI: how often red, for what, what it cost, what it changed.
- What agents used of what they had: calls of `lat`, comments and links followed.
- Cost and minutes.

## Fixed in advance

1. A thing is **fat** if the way without it holds at most one agreement less and its records are no worse (false, missing and changed agreements together, within one per flow on average). Six flows per way find large differences only; that is what matters here, because each of these things costs something at every session.
2. Checks aren't judged by the sessions alone: every fault of a list is planted into finished results and run through both checkers; and all commits of the round show how often they complain without reason.
3. After the ladder, further ways only change what the ladder shows to matter. Planned: no links between entries at all; rules apart from details (from OpenSpec: short rules first); the best trimmed way against `lat` on a stronger model.

## Expected

`links` and `plain` hold as many agreements as `lat`, at lower cost. `lat`'s search adds text that isn't used. Without CI some references break and rules are left standing in second places. The remarks of `speccheck.py` lead to a repair in fewer than half of the cases.

## Amendment 1 (after the first four of 24 flows, before any session of the new ways)

Three of the first four sessions missed the rule "What was bought is on hand". It stands in the file on foods and says `Applies to: Shopping lists`. They read the file of their own area whole and searched the others with grep, which shows the line `Applies to` but not the rule above it. The pointer stands at the end of the link where nobody of the target area reads.

So one way is added for the second stage: `here` = `links`, and every file lists under `Also holds here` the rules of other files that apply to it (title and link; the titles state the rule). `speccheck.py` checks that both ends agree. Next to the ways that were planned: `bare` (no links between entries) and `rules` (rules apart from details); `ruleshere` is both together, if both help.

A mistake in `speccheck.py` was corrected (a test counted as found when its name was only the beginning of another one). It was found with the planted faults; sessions of the ladder that had started kept the old version, which could only make the check milder.
