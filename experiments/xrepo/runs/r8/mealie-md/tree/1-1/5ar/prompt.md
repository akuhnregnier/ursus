One more step before the owner looks at it: review your change, `git diff 5575f71387 HEAD`, as `docs/product/README.md` says. Nobody else is free, so do it yourself, as if somebody else had written it.

Correct what is wrong, in the code, the tests or the record, and commit it as one commit. Don't rework what is right. Run the relevant tests and the repository's lint and type checks for what you changed. Nobody can answer questions.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Write the lines for the owner to `/work/handoff/owner.md`, nothing else in it.

Write `/work/handoff/review.json`: {"corrected":[{"what":"one sentence","rule":"heading of the entry or sentence of the request that it broke","kind":"code|test|record"}]}

THE REQUEST:

# Notices for the household

"Don't touch the cake in the fridge" ends up on paper. Households get a notice board. Backend only; all paths are below `/api/households/notices`.

**Post.** `POST` with `title`, `text` and optionally `until` (a date, the last day on which the notice is shown) puts up a notice. It answers 201 with the notice: `id`, `title`, `text`, `until`. Every member of the household can post.

**Read.** `GET` returns `items`: the notices of the household that are still shown, the newest first. Other households never see them.

**Change and take down.** `PUT /{id}` with the same fields changes a notice and answers with it, `DELETE /{id}` takes it down (200). An id that isn't on the household's board gives 404.

