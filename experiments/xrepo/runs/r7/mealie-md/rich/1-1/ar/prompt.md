A colleague carried out the product owner's request below on the project in the current directory: `git diff 2ab195f891 HEAD`. You are the last to look at it before the owner. The owner reads only the changes in `docs/product/` (`README.md` there says how the files work) and what you write, no code.

The files in `docs/product/` describe the product's rules and behaviour as they are. After the merge they have to be true for the code, and the code has to keep all of them, also those that the change doesn't touch. Go through it in this order:

1. **Record to code.** For every sentence that the change adds to the record or changes in it, find the code that does it, and the test that would fail if it didn't.
2. **Code to record.** For every behaviour that the code adds or changes (who may, limits, order, defaults, what is left out, messages, side effects), find the sentence that states it, unless it is a detail that nobody would miss.
3. **Changed rules.** Compare the old and the new wording of every rule that stood in the record before, and read what was deleted. Does the request ask for the difference? If not, the rule stands and the code has to follow it.
4. **Rules from elsewhere.** List the headings of the whole record, read each rule that could apply to the new code, and check the code against it.
5. **Left behind.** Search the record for sentences that the change makes wrong and doesn't touch, for rules that stand twice or contradict each other, and for references to headings, files or tests that don't exist.

Correct what is wrong, in the code, the tests or the record, and commit it as one commit. Don't rework what is right. Keep the record's changes as short as the owner's time demands: what follows from another rule or that nobody would miss doesn't belong there. Run the relevant tests and the repository's lint and type checks for what you changed. Nobody can answer questions.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Write `/work/handoff/owner.md`, at most 12 lines: the decisions that stand in the record now and that the request didn't ask for, the most consequential first, each with the heading where it stands; and whatever the owner has to decide. Nothing else.

Write `/work/handoff/review.json`: {"corrected":[{"what":"one sentence","rule":"heading of the entry or sentence of the request that it broke","kind":"code|test|record"}]}

THE REQUEST:

# Finishing a shopping trip

After shopping, people delete the checked items of a list one by one, and nobody can look up any more what was bought. Backend only; all paths are below `/api/households/shopping`.

**Finish.** `POST /lists/{id}/finish` ends a trip: the checked items leave the list, the others stay as they are. It answers 200 with the trip: `id`, `listName`, `finishedAt`, and `items`, one entry per item with its `text` as people read it on the list. A list that doesn't exist or belongs to another household gives 404.

**Looking back.** `GET /trips` returns `items`: the household's trips in that same shape, the latest first. A trip keeps the wording of its day, whatever is renamed or deleted later.

