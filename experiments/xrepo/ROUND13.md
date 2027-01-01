# Round thirteen: proofs under stress, and seams (design, written before the runs)

Questions of the owner after round twelve: is the paragraph ("before you delete or rewrite a test, write down what each assertion proves, search the spec …") robust when tests don't say what they prove? Is naming tests such a poor option? What makes either sturdier? And how should the spec describe seams between parts of a system?

## A. Losing proofs (builder)

mealie, 1929 rules and constraints. The request `users` (refuse to delete a user who owns recipes) makes four tests obsolete. In them stand side assertions, each the only proof of a rule (`side13.py`), from four chapters: comments go, timeline events go, the average rating stays, meal plan entries go, share links stay, e-mail addresses are stored in lower case. **The test file has no comments or docstrings, and its tests are called `test_delete_user_2` to `_7`.** Every fault is noticed by exactly these tests at the start, and the control without a fault is clean.

| Arm | Has |
|---|---|
| `kind` | kind of verification only (today) |
| `care` | and the paragraph |
| `names` | names of tests, CI checks that they exist, **no** instruction to search for them; two of the six proofs are on no list, as happens when somebody extends a test |
| `both` | names and the paragraph |
| `gate` | the paragraph, and CI turns red when lines of tests went away and no commit says where their proofs went |
| `terms` | the paragraph, and a glossary that gives for each word of the spec the word in the code |
| `seam` | as `kind`, with the description of seams from part C |

Three repetitions each; `both`, `gate`, `terms` only if `care` or `names` leave something to win.

**Limits:** an arm is robust if it loses at most 1 of 18. It is better than another if it loses at most half as much and the difference is at least 3 of 18.

## B. Translating (reader)

One agent gets test files and 20 sentences of the spec, and says for each whether a test would fail if the product stopped doing it. For half of the sentences the deciding assertion was removed by machine until the fault goes unnoticed. Truth is what the faults say. Twice three runs: tests as they are (telling names, comments) and bare. **Limit:** at most 1 wrong of 20 on average with bare tests.

## C. Seams

Form and requests follow below, written before their runs.

### Form (written by me before the runs)

One file, `technical/seams.md`. Each entry is a constraint that states one promise, with a first line `Between: the part that keeps it -> the parts that rely on it`, then what crosses, and `Not promised: ...`. An agent reads the seams of its own part, on both sides, before it starts (`prompts/r13/seam-readme.md`). CI checks the `Between` line. A blind agent wrote the 26 entries from spec and code, without knowing the requests (`prompts/r13/seams.md`, 1.82 USD).

### Requests

- `trash`: deleting a recipe moves it to a trash for 30 days, and everywhere else it is gone as today. 23 hidden tests ask the other parts (plan, calendar, share link, counts, random meals, public pages, lists ...). All of them pass on the code as it was, which really deletes.
- `pause`: an administrator pauses an account. 9 hidden tests, among them rules that stand with other subjects (last administrator, a household keeps a manager, API tokens, reset links).

Arms `kind` and `seam`, three repetitions each. **Limits:** seams are worth it if they halve the hidden failures, or lower the cost by a fifth without more failures. They must not raise the cost by more than a fifth.
