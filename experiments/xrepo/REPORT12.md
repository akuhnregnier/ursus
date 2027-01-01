# Round twelve: does a rule keep its proof? (results)

Design and limits set beforehand: [ROUND12.md](ROUND12.md). Repository: mealie, about 4000 tests, spec of 1929 rules and constraints (512 KB, about 130,000 tokens).

## Answer

**The doubt was right.** With the kind of verification alone ("integration test"), agents who changed one area deleted the only proof of a rule in another area in every one of three chains, and did not say so. The earlier finding ("names don't help") came from single changes in the area under review, and from *reviewers*. It does not hold for the agent that builds.

**Names are not the only cure.** One paragraph in the instructions, without any name, kept every proof as well. And a fresh reviewer found each loss without names.

## The hard case: the proof stands on the side of another test

Request 1 refuses to delete a user who owns recipes, which makes four tests obsolete. Request 2 removes an endpoint, and 400 lines of tests with it. Some of these tests were, besides, the only proof of a rule that stays.

| | `kind` (today) | `named` | `care` |
|---|---|---|---|
| Chains that lost a proof | **3 of 3** | 0 of 3 | 0 of 3 |
| Proofs lost, of those the requests put at risk | **6 of 15** | 0 of 15 | 0 of 12 |
| Cost per request | 0.54 USD | 0.53 USD | 0.61 USD |
| Share of the spec that the agent saw | 9 % | 8 % | 11 % |
| Changed spec lines per request `users` (of them verification) | 13 (0) | 20 (4) | 16 (0) |
| Changed spec lines per request `list` (of them verification) | 32 (7) | 40 (16) | 31 (7) |
| Areas' files touched by `list` | 2 | 4 | 2 |

Lost in `kind`: a deleted user's timeline events go (3 of 3), their comments go (1 of 3), foods on hand are left off a list (1 of 2), unchecking an item raises the recipe's count again (1 of 2). The last one was not planted: it is mealie's own test.

No run of `kind` told the owner. The suite stayed green, CI stayed green.

**How the others kept them.** `named` searched the spec for the names of the tests it was about to delete, found the entry in the comments chapter, and wrote a test of its own for it. `care` wrote down what the tests prove, searched the spec for it, and did the same: "The comments spec also relies on two of those handover tests … I'll keep that proof in the new tests."

## Does a review catch it?

Three changes of `kind` that had lost a proof went to a fresh reviewer with the README's "How a change is reviewed" and nothing else. **3 of 3 found the loss** (0.36 to 0.40 USD, 1 to 5 minutes). One switched the rule off in a copy and saw that all tests still passed. This explains the old finding: a reviewer starts from a deleted test and asks what it proved. The builder asks whether the tests are green.

## The easy case: the proof stands openly among the tests

First series, five requests. When the import from a zip file was removed, agents in all arms moved the tests that prove rules elsewhere to another way in. These tests were named after what they prove, and that was enough.

Two chains of `kind` ran all five requests, the last of which cut a test file of 1900 lines to half its size. At the end 27 of 28 and 28 of 28 tracked rules still had their proof. The one that was lost (an imported organizer with a blank name is dropped) had a test that was rewritten but no longer notices the fault. The other arms were not run that far, so this says nothing about a difference between them. On that last request the agents compared old and new tests on their own, one with 19 faults it put into the code, one by the code that the tests reach.

Scoring all eight chains after the first request was not finished in time; that its tests were kept is from reading them.

## Should agents read the whole spec every time?

- Told to do so, they did it in 3 of 6 sessions. In the others they saw 8 to 16 %.
- Where they did, a request cost 1.31 to 1.95 USD instead of 0.36 to 0.95: about one dollar more each time, for a spec of 130,000 tokens. That grows with the spec, and five times this size no longer fits in most contexts.
- Whether it would have kept the proofs in the hard case is **not tested**. Reading every rule still doesn't show which test proves it.

## Against the limits set beforehand

- `kind` lost 40 % of what was at risk (limit for "names are worth it": 15 %), `named` nothing: names beat today's form.
- `care` lost no more than `named`, and the owner reads fewer changed lines: `care` beats `named`.

## What this does not show

- Three chains per arm, two requests, one repository, one model. That all three chains of `kind` lost something and none of the six others did is unlikely to be chance (1 in 84), but the size of the loss is rough.
- The second series was designed after seeing the first step of the first. Three of its four side proofs are planted by me. In mealie, rules that hang on a single side assertion exist, but I did not count how many.
- `named` got names *and* an instruction to search for them, so what names add beyond the instruction is not visible: both arms lost nothing.
- Only 269 of the 1929 entries carry names, those with a known connection. For the rest, `named` is `kind` plus an instruction.
- The instruction in `care` was written by somebody who knew what would go wrong.
- The fault for timeline events was replaced after the first scores: without the cascade the deletion crashed, and unrelated tests noticed by accident. In its place the events silently go to another user (`quiet12.py`). The same for comments.
- Two of the 30 faults of the first series (links in steps, files of a duplicated recipe) were dropped afterwards: the old test only "noticed" them because it fails when it runs alone. For the second series every noticing test was run without a fault as a control, and passes.
- Three redundant proofs were removed from the start of both series, so that single tests carry a rule.
- In the first step of the first series the disk ran full for some minutes, and the agents ran the whole suite. From the second step on they were told to run only the files that matter (`prompts/r12/work.md`).
- Chains stopped early for the budget: `all` and one of `care` after `users` and `copy`, `named` after `list` and `users`, the other `care` during `zip`. The second request of the second series ran in five of nine chains.
