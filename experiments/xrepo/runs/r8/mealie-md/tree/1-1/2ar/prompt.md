One more step before the owner looks at it: review your change, `git diff 4f7a48de12 HEAD`, as `docs/product/README.md` says. Nobody else is free, so do it yourself, as if somebody else had written it.

Correct what is wrong, in the code, the tests or the record, and commit it as one commit. Don't rework what is right. Run the relevant tests and the repository's lint and type checks for what you changed. Nobody can answer questions.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Write the lines for the owner to `/work/handoff/owner.md`, nothing else in it.

Write `/work/handoff/review.json`: {"corrected":[{"what":"one sentence","rule":"heading of the entry or sentence of the request that it broke","kind":"code|test|record"}]}

THE REQUEST:

# Answering comments

People discuss recipes in the comments, but nobody can tell who answers whom. Backend only.

**Answer.** `POST /api/comments/{id}/replies` with `text` answers a comment. It answers 201 with the new answer in the shape of a comment, plus `parentId`. A comment that doesn't exist gives 404.

**Read.** `GET /api/recipes/{slug}/comments` returns each comment with `replies`, its answers, the oldest first. An answer isn't listed a second time among the comments themselves.

**Change and delete.** An answer is changed and deleted like a comment, with the same calls (`PUT` and `DELETE /api/comments/{id}`) and by the same people.

