One more step before the owner looks at it: review your change, `git diff c14bb3bdbe HEAD`, as `docs/product/README.md` says. Nobody else is free, so do it yourself, as if somebody else had written it.

Correct what is wrong, in the code, the tests or the record, and commit it as one commit. Don't rework what is right. Run the relevant tests and the repository's lint and type checks for what you changed. Nobody can answer questions.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Write the lines for the owner to `/work/handoff/owner.md`, nothing else in it.

Write `/work/handoff/review.json`: {"corrected":[{"what":"one sentence","rule":"heading of the entry or sentence of the request that it broke","kind":"code|test|record"}]}

THE REQUEST:

# Changing the size of a recipe for good

A family that grew cooks everything one and a half times and has to work out the amounts every time. Backend only.

`POST /api/recipes/{slug}/scale` with `factor` changes the recipe itself: the amounts of all ingredients, the servings (`recipeServings`) and the yield (`recipeYieldQuantity`) are multiplied by the factor. Ingredients without an amount stay as they are, and so do the texts. It answers 200 with the recipe. A factor of zero or less is refused with 422. Whoever may change the recipe may do this, nobody else (403), and a recipe that doesn't exist gives 404.

