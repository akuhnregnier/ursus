One more step before the owner looks at it: review your change, `git diff {BASE} HEAD`, as `docs/product/README.md` says. Nobody else is free, so do it yourself, as if somebody else had written it.

Correct what is wrong, in the code, the tests or the record, and commit it as one commit. Don't rework what is right. Run the relevant tests and the repository's lint and type checks for what you changed. Nobody can answer questions.

{ENV}

Write the lines for the owner to `/work/handoff/owner.md`, nothing else in it.

Write `/work/handoff/review.json`: {"corrected":[{"what":"one sentence","rule":"heading of the entry or sentence of the request that it broke","kind":"code|test|record"}]}

THE REQUEST:

{REQUEST}
