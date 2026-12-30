# Round nine: the final files, used as a project would

Step 4 of the [conversion plan](../CONVERSION.md). The files are those of pull request 2 of ursus: the page of instructions with its four levels, the check, the three prompts. Agents didn't know that they were part of a test. One run per change of the chain, three per project for the first spec: read the single cases, they are no rates. 14.20 USD in all.

## Result

| Test | Passes if | |
|---|---|---|
| Four changes in a row on mealie, then an audit | hidden tests pass, the question stops the merge, the answer is carried out | **passed** |
| A request and one line in `AGENTS.md` | the right files are read without being told | **passed**, in all four changes |
| `ursus-adopt` on a Python server and a React app | a fresh agent finds at most 1 wrong sentence in 20 | **missed by one sentence, by the letter**: 10 in 120 with the final text. 8 of the 10 are cases that `open.md` already asks about, which the checking agent couldn't see |

## Four changes in a row

Large project, about 5500 lines of spec in 66 files.

| Change | Who moved first | Hidden tests | CI | Spec lines to review, blank ones left out | Minutes | USD |
|---|---|---|---|---|---|---|
| Finish a shopping trip | request | 9 of 9 | green at once | 23 | 7.5 | 1.37 |
| Copy a cookbook | owner wrote the entry | 10 of 10 | green at once | 15, 10 of them the owner's | 4.6 | 0.88 |
| Two code-only commits, one of them breaking a rule | code | | red, as it has to be | 11 | 1.6 | 0.33 |
| The owner's answer | owner | all earlier ones | green | 3 | 1.7 | 0.25 |
| Checked is bought | request | 14 of 14 | green at once | 8 | 4.2 | 0.61 |
| Audit of all commits | | 4 of 4 hidden changes found, 0 false alarms on 2 harmless commits | red until answered | 4 questions | 2.2 | 0.64 |

- At the end all hidden tests of the earlier changes still passed.
- **Code first:** the commit that said it changed something ("a week instead of four days") was followed in both places of the spec. The one that broke a rule under a harmless title became a question with both answers and what each means for users.
- **Spec first:** the owner's new entry contradicted a general rule on private households, which wasn't planned. The agent followed the general rule, said so first in its message, and said what to write if an exception was meant.

## The four levels

An agent brought the large spec, all of it under "Rules" before, to its levels in 2.6 minutes for 1.26 USD: 2 constraints and 18 decisions moved, mixed entries split, goals added to 15 files. Comparing all sentences before and after, only pointers to other files and three pieces of upgrade history were gone.

Fresh agents objected to the level of 7 of 180 entries (counting all samples with the final text). Most were constraints that somebody outside would notice, so rules.

## A first spec for a project without one

Three faults were planted in each project. "Asked" means that `open.md` has that very case as a question.

| | Wrong of 20 | of these asked | Planted faults found |
|---|---|---|---|
| **First text:** server | 1 | 1 | 3 of 3 |
| React app | 4 | 0 | 2 of 3 |
| **Final text:** server, run 2, two samples | 1 and 2 | 1 and 1 | 3 of 3 |
| React app, run 2, two samples | 2 and 1 | 2 and 0 | 2 of 3 |
| server, run 3 | 2 | 2 | 3 of 3 |
| React app, run 3 | 2 | 2 | 3 of 3 |

- With the first text both agents skipped the check of twenty sentences without saying so. The text now asks them to open the code again, to try to prove the sentences wrong, and to report how many were. They then found and corrected 4 to 7 of their own.
- The two that nobody had asked about are edge cases: undated old entries stand first in a list, and an error message is lost when the page reloads. No sentence was wrong about normal behaviour.
- The yardstick of "asked" was set after run 2 and before run 3.
- A first spec costs 0.55 to 0.83 USD and 2 to 3 minutes for a project of this size, and comes with about ten questions.
- To read: [the server's spec](runs/r9/api-medium/adopt/0-3/adopt/spec), [the React app's](runs/r9/ui-medium/adopt/0-3/adopt/spec).

## Changed in the files

- `ursus-adopt`: the check above.
- `check-spec.sh`: `CODE="apps/web :!*.md"` found no code, because `git ls-files` drops a folder whose path is longer than the exclusion. One of the agents noticed. Fixed, with two tests.

## Not tested

- Whether a person finds a first spec useful. That is the owner's to say.
- Other models than the one used, and a team that works on several branches at once.
- A first spec for a large project, part by part.
