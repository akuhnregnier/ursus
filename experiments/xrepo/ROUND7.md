# Round seven: the whole way, with as little tooling as possible

## Question

Round six recommended a form (`rich` here): plain markdown, rules from elsewhere listed at the top of a file with both ends checked, tests linked in each entry, a script in CI, reviewers with five passes. It was never run as a whole. The owner wants a balance between what agents cost and what a person has to read, prefers a few focused prompts to a program, and wants to go on reading markdown files instead of getting tools for it.

So this round tries to do without the script by leaving out what it checks.

## Ways

| | `rich` | `lean` |
|---|---|---|
| A rule that binds several areas | stands in one, `Applies to`, listed under `Also holds here` in the others | stands in `general.md`, with a line `Holds in: ...` (110 of 1956 entries, 33 KB) |
| Links between entries | yes | none |
| Tests | linked in every entry | not named; the reviewer looks for them |
| CI | `speccheck.py` | nothing |
| Instructions | `prompts/r6/how/rich.md` | `prompts/r6/how/lean.md`; also says what isn't worth writing down |
| Size | 622 KB | 445 KB |

Both have one sentence per line.

## The whole way (`run7.py`)

Request a, a new agent as **last reader before the owner** who corrects what is wrong and writes at most 12 lines for the owner (`prompts/r7/review.md`), then request b by a new agent and again a last reader. The owner reads the difference of `docs/product/` and these lines. Three requests (1, 3, 6: those with rules that stand in other areas), both ways, then repeats of request 1a, where round six had its misses, and a stronger model.

## Measures

1. Hidden tests before and after every last reader: agreements that the request doesn't mention, and what it asks for.
2. Words in the difference that the owner reads.
3. Cost and minutes per step.
4. The record at the end, judged as in round six (false, missing, twice).
5. **Prompt instead of script:** the same mechanical faults that `speccheck.py` finds, put into a pull request, for reviewers who have only the prompt. And the 20 faults of round six again with the prompt of this round, to see whether 18 of 20 was luck.

## Fixed in advance

- `lean` is enough if after the last reader it holds at most one agreement less than `rich` over all flows, its records are no worse (within one fault per flow), and the owner reads no more.
- The script is dispensable if reviewers with the prompt find at least 9 of 10 mechanical faults that could occur in `lean`; what can't occur there doesn't count against it.
- The last reader is worth its money if it corrects more than it breaks.

## Expected

`lean` holds as much as `rich`, costs less, and its differences are a third shorter. The last reader finds what builders miss in one flow of three. The prompt finds dead references as well as the script, but not every time.

## Amendment 1 (20:10, after the reviews of planted faults and one of the flows)

The owner added: what is purely mechanical should be a check in CI, outside the loop of the agents that build and review, for example validating the markdown and checking links.

So the dispensable part of the script goes to ordinary tools, not to the prompt, and the form is arranged so that ordinary tools can check it. Third way, `final`:

- `lean`, but `Holds in:` has links to the files of the areas, so that a link checker sees a renamed file. No index: the files are the index, so nothing can be missing in it.
- The README also says how a change is reviewed (the five passes without their mechanical part) and what the owner is told (`prompts/r6/how/final.md`). The prompt of the reviewer only points to it (`prompts/r7/review-final.md`): there is one text to maintain, and it is markdown.
- CI (`ci7/record.sh`): `lychee --offline --include-fragments` (links and headings), `markdownlint` (form, a heading twice in a file), and one line of git (code changed, record not, no `Spec: none (<reason>)`). No agent is told about it. An author hears from it only when it is red.

Flows: requests 1 and 2, request 1 again. Then, if the budget allows, request 1a with a stronger model. Measured in addition: how often this job is red.

Also added: `readme/*` reviews (planted faults, passes only in the README).

## Amendment 2 (20:38)

- Is a second agent worth it, or can the builder review itself? `run7.py self`: the builder's session goes on with the same review instead of a new agent, from the same commit (`final` 1 and 2, `lean` 3 and 6). `run7.py again`, `again_self`: another new agent reviews both results and corrects what was left (`final` 1 and 2, `lean` 3).
- Not run for lack of budget: `rich` on request 3, the repeat of `final` on request 1.
- `s6b_ok_servings` counts for nobody: the test resizes a recipe of one serving without ingredients, nothing changes, and by the standing rule "an action that finds nothing to do says so" 409 is a right answer. Both ways did that. The test expects 200 and stays as it is.

## Amendment 3 (21:04, after the report was written)

The combination that the report recommends hadn't run as a whole: `run7.py selfb` adds the second request with the builder's own review to `final` 1 and 2.
