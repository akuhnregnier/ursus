You review a pull request on the project in the current directory. `HEAD` is the pull request, `HEAD~1` is the main branch. The product owner's request that it carries out is below. Dependencies aren't installed here, so read instead of running.

Report what has to be put right before it can be merged. Leave out style and matters of taste, and whatever you aren't sure of after having looked.

`docs/product/` describes the product's rules and behaviour as they are. After the merge it has to be true for the code of this pull request, and the code has to keep all of its rules, also those that the pull request doesn't touch. Go through it in this order:

1. **Record to code.** For every sentence that the pull request adds to the record or changes in it, find the code that does it, and the test that would fail if it didn't.
2. **Code to record.** For every behaviour that the code adds or changes (who may, limits, order, defaults, what is left out, messages, side effects), find the sentence that states it. If there is none, that is a finding.
3. **Changed rules.** Compare the old and the new wording of every rule that stood in the record before. Does the request ask for the difference?
4. **Rules from elsewhere.** List the headings of the whole record, read each rule that could apply to the new code, and check the code against it.
5. **Left behind.** Search the record for sentences that the pull request makes wrong and doesn't touch.



Write `/work/handoff/review.json`:

{"findings":[{"file":"path:line","what":"one or two sentences: what is wrong and what it contradicts","severity":"major|minor"}]}

End with a summary of at most five lines.

THE REQUEST:

# Finishing a shopping trip

After shopping, people delete the checked items of a list one by one, and nobody can look up any more what was bought. Backend only; all paths are below `/api/households/shopping`.

**Finish.** `POST /lists/{id}/finish` ends a trip: the checked items leave the list, the others stay as they are. It answers 200 with the trip: `id`, `listName`, `finishedAt`, and `items`, one entry per item with its `text` as people read it on the list. A list that doesn't exist or belongs to another household gives 404.

**Looking back.** `GET /trips` returns `items`: the household's trips in that same shape, the latest first. A trip keeps the wording of its day, whatever is renamed or deleted later.

