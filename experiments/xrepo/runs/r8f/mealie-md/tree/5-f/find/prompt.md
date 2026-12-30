You prepare work on the project in the current directory. Somebody else will carry out the product owner's request below and will read nothing of the record but what you name. The project's rules and decisions are written down in `docs/product/` (`README.md` there says how the files work).

Find the rules and decisions that this work has to keep and that the request itself doesn't mention: whatever would make the result wrong if one didn't know it. Change nothing, and don't plan the implementation.

Write `/work/handoff/rules.json`: {"rules":[{"title":"heading of the entry, exactly as it stands there","why":"what it means for this work, in one sentence"}]}, the ones that matter most first, at most 25.

THE REQUEST:

# Notices for the household

"Don't touch the cake in the fridge" ends up on paper. Households get a notice board. Backend only; all paths are below `/api/households/notices`.

**Post.** `POST` with `title`, `text` and optionally `until` (a date, the last day on which the notice is shown) puts up a notice. It answers 201 with the notice: `id`, `title`, `text`, `until`. Every member of the household can post.

**Read.** `GET` returns `items`: the notices of the household that are still shown, the newest first. Other households never see them.

**Change and take down.** `PUT /{id}` with the same fields changes a notice and answers with it, `DELETE /{id}` takes it down (200). An id that isn't on the household's board gives 404.

