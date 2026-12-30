One more step before the owner looks at it: review your change, `git diff c5baa38d0e HEAD`, as `docs/product/README.md` says. Nobody else is free, so do it yourself, as if somebody else had written it.

Correct what is wrong, in the code, the tests or the record, and commit it as one commit. Don't rework what is right. Run the relevant tests and the repository's lint and type checks for what you changed. Nobody can answer questions.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Write the lines for the owner to `/work/handoff/owner.md`, nothing else in it.

Write `/work/handoff/review.json`: {"corrected":[{"what":"one sentence","rule":"heading of the entry or sentence of the request that it broke","kind":"code|test|record"}]}

THE REQUEST:

# Whole servings

Half servings confuse people, and the changed meal plan surprised everybody. Backend only.

**Servings.** Servings that the product computes are whole numbers now, at least 1. Where nobody stated servings, that stays so.

**Meal plan.** Changing the size of a recipe for good leaves the meal plan alone: the recipe scale of planned meals stays what it was. The rule that they are adjusted goes.

