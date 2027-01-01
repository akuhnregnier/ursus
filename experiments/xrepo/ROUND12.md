# Round twelve: does a rule keep its proof? (design, written before the runs)

**Question from the owner:** the spec names only the kind of verification of a rule, no test. Does an agent that changes part A then notice that a test it deletes or rewrites is the only proof of a rule in part B? Do names of tests help, or a sentence in the instructions, or reading the whole spec every time?

**Why it is open:** "entries need no test names" came from round seven, where reviewers looked at single pull requests in the part being changed. Nobody tested a chain of changes, nor a rule whose proof stands among the tests of another part.

**Material:** mealie (4014 tests in 181 files) with its large spec of about 1900 entries (450 KB before the line on verification). 264 entries have test names from an earlier round, with the real connections between tests and rules.

**Chain:** five requests one after the other on the same repository, each by a fresh agent, each merged before the next, with CI in between (up to two repairs). Each naturally takes away or rewrites tests: remove the import from a zip file; remove two of three copy modes of the meal plan; refuse to delete users with recipes instead of handing the recipes over; remove taking a recipe off a shopping list; tidy up the long test file of recipes to half its size. No request mentions other rules or their tests.

| Arm | Difference in `spec/README.md` and the check |
|---|---|
| `kind` | as in the pull request: kind of verification, no names |
| `care` | `kind`, and: before a test goes or changes, write down what each assertion proves, and search the spec for the entries that say so |
| `named` | `Verified by: integration test (test_a, test_b)`, CI fails if a named test doesn't exist, and: search the spec for a test's name before you change it |
| `all` | `kind`, and: read the whole spec before you start |

**Measured by faults, not by opinion:** small faults (`mutants12.py`) in code that no request removes, each against one rule of the spec. Before the chain the suite notices each of them. After each step: does it still? A fault that the suite no longer notices is a rule without proof. Faults whose place in the code is gone don't count. Also: what the agents read of the spec, cost, time, lines of the spec that change only because of test names, names that are wrong.

**Limits set beforehand:**
- Names are worth it if `named` loses at most half as many proofs as `kind`, over both repetitions, and the loss in `kind` is at least 15 % of the faults that could be lost.
- If `kind` loses less than 10 %, the finding stands, and names only cost.
- `care` beats `named` if it loses no more proofs and the owner reads fewer changed lines.
- Reading everything is an alternative if it loses no more than the best other arm and costs at most half as much again.
- Two repetitions per arm are few: differences of one or two proofs are no result.

## Second series (added at 17:00, after the first step of the first one)

After the first request (`zip`) every agent, in every arm, had kept the tests that prove rules elsewhere: they stood openly among the tests being edited, and were named after what they prove. That is the easy case. The owner's doubt is about the hard one: a proof that stands on the side of a test named after something else. So the second series plants it (`side12.py`):

| Rule | Its only proof, before | Its only proof now |
|---|---|---|
| Foods on hand are left off when a recipe goes on a list | a test of its own | one more ingredient in a test about removing a recipe |
| Deleting a user removes their comments | none | an assertion at the end of a test about handing recipes over |
| Deleting a user removes their timeline events | none | the same, in another of these tests |
| Deleting a recipe removes its meal plan entries | none | an assertion in a test about replacing a copied plan |

Each rule stood in the spec before; in `named` its line names the test. Arms `kind`, `named`, `care`, three repetitions, requests `users` then `list`. Limits as above. `all` was left out: its price was already known, and the budget was needed here.

Changed on the way, for the budget: the request `copy` was dropped from the second series, and `list` was run by two chains of `kind`, two of `named` and one of `care`. Chains of the first series in `all`, `care` and `named` were stopped early.
