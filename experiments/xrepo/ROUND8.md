# Round eight: does it hold as the project goes on?

Round seven ended with a record that works for two requests in a row: one general file, one file per area, two ordinary markdown tools, and a builder that reviews its own change. Open is what happens afterwards: files that only grow, sentences that quietly stop being true, and changes that start on the other side. The web search behind these questions is in `REPORT8.md`.

Written before the runs. The agents don't know that they are observed; nothing is pushed while they run.

## The form under test (`tree`)

`prompts/r8/README.md` instead of round seven's: folders as parts of the product, one `general.md` per folder with the rules that bind more than one file below it, at most 20 KB per file, a section on which side leads when code and record disagree, and the same five passes. `ci8/record.sh` adds to round seven's check: a size limit, and a flag in **both** directions (`Spec: none (<reason>)`, `Code: none (<reason>)`).

## Hypotheses, and what would refute them

| | Hypothesis | Measured by | Refuted if |
|---|---|---|---|
| 1 | A record that has grown too large can be split by an agent without losing a sentence, and plain `sort` proves it | Sorted sentences before and after | One sentence differs at the end |
| 2 | Agents find the rules that a request doesn't mention as well in many small files as in a few large ones, for less | `find8`: the search alone, 6 requests, both arrangements | Fewer of the needed rules found, or dearer |
| 3 | Twelve changes in a row by twelve agents neither break earlier rules nor make each change dearer, and the size limit holds without anybody asking | `chain`: hidden tests per change and all of them at the end, cost per change, file sizes | A needed rule is broken at the end that held before; cost of the last four more than 1.3 times that of the first four |
| 4 | One instruction serves all three ways of working: record first, code first, both | `sync`: 12 cases, hidden tests or fixed questions per case | A direction with more than one wrong case |
| 5 | Code that breaks a rule by accident is reported and not written into the record as the new rule | `sync` cases `v*` | One such case ends with the rule reworded and the owner not told |
| 6 | Drift that slipped past the review is found by reading what recent commits touched, for much less than reading everything | `audit`: 12 commits that all say `Spec: none (refactoring)`, 8 of them change behaviour that the record states, 4 don't; compared with reading one folder and with reading everything in one session | Less than 7 of 8 found, or more than 1 false alarm |

`sync` cases: `s*` only the record moved (the owner's own difference of round seven is the request), `c*` only the code moved, on purpose and said so, `v*` only the code moved, with a side effect that breaks a rule and a commit message that doesn't mention it, `h*` both moved and disagree in one place.

What a run on one repository can't show: years of growth, several people at once, and other languages. Each case runs once, so single misses are read, not counted as rates.
