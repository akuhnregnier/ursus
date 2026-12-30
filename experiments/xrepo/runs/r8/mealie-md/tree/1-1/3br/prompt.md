One more step before the owner looks at it: review your change, `git diff 62383ffc8a HEAD`, as `docs/product/README.md` says. Nobody else is free, so do it yourself, as if somebody else had written it.

Correct what is wrong, in the code, the tests or the record, and commit it as one commit. Don't rework what is right. Run the relevant tests and the repository's lint and type checks for what you changed. Nobody can answer questions.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Write the lines for the owner to `/work/handoff/owner.md`, nothing else in it.

Write `/work/handoff/review.json`: {"corrected":[{"what":"one sentence","rule":"heading of the entry or sentence of the request that it broke","kind":"code|test|record"}]}

THE REQUEST:

# Numbers without brackets, and more cookbooks

The brackets look like a mistake on small screens. Backend only.

**Names.** Where the product numbers a name, it writes `Soups 2`, `Soups 3` from now on, no longer `Soups (2)`. Otherwise the numbering stays as it is. Names that exist aren't changed.

**Limit.** A household may have up to 50 cookbooks. The call for creating a cookbook keeps to that now as well, not only the copy.

