One more step before the owner looks at it: review your change, `git diff 12f1a77fc6 HEAD`, as `docs/product/README.md` says. Nobody else is free, so do it yourself, as if somebody else had written it.

Correct what is wrong, in the code, the tests or the record, and commit it as one commit. Don't rework what is right. Run the relevant tests and the repository's lint and type checks for what you changed. Nobody can answer questions.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Write the lines for the owner to `/work/handoff/owner.md`, nothing else in it.

Write `/work/handoff/review.json`: {"corrected":[{"what":"one sentence","rule":"heading of the entry or sentence of the request that it broke","kind":"code|test|record"}]}

THE REQUEST:

# Notices that last longer

Notices vanish before everybody has seen them. Backend only.

**How long.** What runs out by itself runs out after 30 days if nobody says otherwise, and at most after 365. That holds for the notices and for whatever else ends by itself from now on; share links of recipes keep their own time.

**Adding to a notice.** Every member of the household may change any notice, for example to add something. Taking down somebody else's stays as it is.

