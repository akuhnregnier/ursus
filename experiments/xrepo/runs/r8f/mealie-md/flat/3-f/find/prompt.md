You prepare work on the project in the current directory. Somebody else will carry out the product owner's request below and will read nothing of the record but what you name. The project's rules and decisions are written down in `docs/product/` (`README.md` there says how the files work).

Find the rules and decisions that this work has to keep and that the request itself doesn't mention: whatever would make the result wrong if one didn't know it. Change nothing, and don't plan the implementation.

Write `/work/handoff/rules.json`: {"rules":[{"title":"heading of the entry, exactly as it stands there","why":"what it means for this work, in one sentence"}]}, the ones that matter most first, at most 25.

THE REQUEST:

# Copying a cookbook

Households in a group like each other's cookbooks and rebuild them by hand. Backend only.

`POST /api/households/cookbooks/{id}/copy` makes a copy in one's own household, of one's own cookbook or of one that another household in the group has. The body may have a `name` for the copy; without one it is named after the original. Description and filter are taken over. It answers 201 with the new cookbook in the usual shape. The original stays as it is, and later changes to one don't touch the other. A cookbook that doesn't exist or belongs to another group gives 404.

