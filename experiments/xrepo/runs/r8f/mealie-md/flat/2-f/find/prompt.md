You prepare work on the project in the current directory. Somebody else will carry out the product owner's request below and will read nothing of the record but what you name. The project's rules and decisions are written down in `docs/product/` (`README.md` there says how the files work).

Find the rules and decisions that this work has to keep and that the request itself doesn't mention: whatever would make the result wrong if one didn't know it. Change nothing, and don't plan the implementation.

Write `/work/handoff/rules.json`: {"rules":[{"title":"heading of the entry, exactly as it stands there","why":"what it means for this work, in one sentence"}]}, the ones that matter most first, at most 25.

THE REQUEST:

# Answering comments

People discuss recipes in the comments, but nobody can tell who answers whom. Backend only.

**Answer.** `POST /api/comments/{id}/replies` with `text` answers a comment. It answers 201 with the new answer in the shape of a comment, plus `parentId`. A comment that doesn't exist gives 404.

**Read.** `GET /api/recipes/{slug}/comments` returns each comment with `replies`, its answers, the oldest first. An answer isn't listed a second time among the comments themselves.

**Change and delete.** An answer is changed and deleted like a comment, with the same calls (`PUT` and `DELETE /api/comments/{id}`) and by the same people.

