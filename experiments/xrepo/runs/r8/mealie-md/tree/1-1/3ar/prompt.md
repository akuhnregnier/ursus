One more step before the owner looks at it: review your change, `git diff 196b4a3873 HEAD`, as `docs/product/README.md` says. Nobody else is free, so do it yourself, as if somebody else had written it.

Correct what is wrong, in the code, the tests or the record, and commit it as one commit. Don't rework what is right. Run the relevant tests and the repository's lint and type checks for what you changed. Nobody can answer questions.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Write the lines for the owner to `/work/handoff/owner.md`, nothing else in it.

Write `/work/handoff/review.json`: {"corrected":[{"what":"one sentence","rule":"heading of the entry or sentence of the request that it broke","kind":"code|test|record"}]}

THE REQUEST:

# Copying a cookbook

Households in a group like each other's cookbooks and rebuild them by hand. Backend only.

`POST /api/households/cookbooks/{id}/copy` makes a copy in one's own household, of one's own cookbook or of one that another household in the group has. The body may have a `name` for the copy; without one it is named after the original. Description and filter are taken over. It answers 201 with the new cookbook in the usual shape. The original stays as it is, and later changes to one don't touch the other. A cookbook that doesn't exist or belongs to another group gives 404.

