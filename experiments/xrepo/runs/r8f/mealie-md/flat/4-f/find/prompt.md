You prepare work on the project in the current directory. Somebody else will carry out the product owner's request below and will read nothing of the record but what you name. The project's rules and decisions are written down in `docs/product/` (`README.md` there says how the files work).

Find the rules and decisions that this work has to keep and that the request itself doesn't mention: whatever would make the result wrong if one didn't know it. Change nothing, and don't plan the implementation.

Write `/work/handoff/rules.json`: {"rules":[{"title":"heading of the entry, exactly as it stands there","why":"what it means for this work, in one sentence"}]}, the ones that matter most first, at most 25.

THE REQUEST:

# Cleaning up foods

Imports leave behind hundreds of foods that nobody uses, and they clutter every search. Backend only.

`POST /api/foods/clean-up` deletes the foods of the group that aren't in use. It answers 200 with `removed`, the names of these foods in alphabetical order. It takes the same permission as deleting a single food.

