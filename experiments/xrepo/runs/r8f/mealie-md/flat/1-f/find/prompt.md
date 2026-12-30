You prepare work on the project in the current directory. Somebody else will carry out the product owner's request below and will read nothing of the record but what you name. The project's rules and decisions are written down in `docs/product/` (`README.md` there says how the files work).

Find the rules and decisions that this work has to keep and that the request itself doesn't mention: whatever would make the result wrong if one didn't know it. Change nothing, and don't plan the implementation.

Write `/work/handoff/rules.json`: {"rules":[{"title":"heading of the entry, exactly as it stands there","why":"what it means for this work, in one sentence"}]}, the ones that matter most first, at most 25.

THE REQUEST:

# Finishing a shopping trip

After shopping, people delete the checked items of a list one by one, and nobody can look up any more what was bought. Backend only; all paths are below `/api/households/shopping`.

**Finish.** `POST /lists/{id}/finish` ends a trip: the checked items leave the list, the others stay as they are. It answers 200 with the trip: `id`, `listName`, `finishedAt`, and `items`, one entry per item with its `text` as people read it on the list. A list that doesn't exist or belongs to another household gives 404.

**Looking back.** `GET /trips` returns `items`: the household's trips in that same shape, the latest first. A trip keeps the wording of its day, whatever is renamed or deleted later.

