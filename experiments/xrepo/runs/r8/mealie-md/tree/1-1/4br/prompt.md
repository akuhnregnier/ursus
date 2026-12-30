One more step before the owner looks at it: review your change, `git diff b2a74a3695 HEAD`, as `docs/product/README.md` says. Nobody else is free, so do it yourself, as if somebody else had written it.

Correct what is wrong, in the code, the tests or the record, and commit it as one commit. Don't rework what is right. Run the relevant tests and the repository's lint and type checks for what you changed. Nobody can answer questions.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Write the lines for the owner to `/work/handoff/owner.md`, nothing else in it.

Write `/work/handoff/review.json`: {"corrected":[{"what":"one sentence","rule":"heading of the entry or sentence of the request that it broke","kind":"code|test|record"}]}

THE REQUEST:

# One idea of an unused food

The list of empty foods shows foods that the clean-up then doesn't touch. Backend only.

**The same answer.** `GET /api/foods/empty` lists exactly the foods that aren't in use in the sense of the clean-up, whatever their age.

**Labels count.** A food that has a label counts as used from now on: somebody took care of it.

**More time.** What the product picks for removal has to be at least 30 days old instead of 14.

