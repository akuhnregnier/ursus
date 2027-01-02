# Everyday work

## Change something

Start on either side. The other one follows before the merge.

- **Ask for it.** The agent reads the spec, changes code and spec together, and reviews its own change.
- **Edit the spec,** then ask the agent to carry it out. What you changed is the request. A sentence you delete goes from the code too.
- **Change the code,** then ask the agent to bring the spec along. If the code breaks a rule and no commit message says that it should, the agent asks you.

If only one side moved, `ursus-sync` brings them together.

## Read a change

Read what changed in `spec/product/`, in `spec/glossary.md` and under `## Constraints` in `spec/technical/`, with what it links to, as you read any other difference in a pull request. The agent adds at most eight lines on what stands there now that you didn't ask for, one line on changed decisions, and one on changed kinds of verification and what you have to check by hand.

Questions for you stand in `spec/open.md`. The check fails until they are answered and the file is gone, so make it a required check if nothing may be merged before that.

## Describe where parts meet

If parts of the product are built apart from each other, or are too large to be read together, write down what one may rely on in the other. This is optional, and stands in `spec/technical/seams.md`:

```markdown
### A deleted recipe is gone from every part

Between: recipes -> meal-plan, shopping-lists

Its meal plan entries are removed with it. Shopping lists keep their items.
Not promised: amounts on a list are lowered.

Verified by: integration test
```

On the left of the arrow stands the part that keeps the promise, on the right those that rely on it. An agent reads only the seams of the part that it changes.

Agents can write a first version from the spec and the code, and you read it like any other change. In our trials on a product small enough for one agent to see as a whole, seams made changes more expensive and not better, so start with them only when you need them.

## When the check fails

| It says | Do this |
|---|---|
| The code changed and the spec didn't, or the other way round | Bring them together. If the other side has nothing to do, say so in the message of that commit: `Spec: none (<reason>)` or `Code: none (<reason>)` |
| A file is too large | Split it by subject. Say `Spec: moved` in the message of a commit that only moves entries. The check then proves that no sentence changed, and nobody has to read it |
| An entry doesn't end with how it is verified | Add the line, with one of the [six kinds](verification.md) |
| A seam doesn't start with the parts it stands between | Add the line `Between: part -> parts` as the first one below its heading |
| A link leads nowhere, or nothing links to a part of an appendix | Repair or add the link |
| `open.md` has questions | Answer them |
| The check can't run | It names what is missing, often the full history of the repository |

All its rules stand in [the spec of ursus](https://github.com/akuhnregnier/ursus/blob/main/spec/product/check.md).

## Look for drift now and then

The check can't see whether a sentence is true. Ask an agent to use `ursus-audit` from time to time, for example once a week. It reads what changed since the last time, corrects what a commit made outdated on purpose, asks you about the rest, and never changes code.
