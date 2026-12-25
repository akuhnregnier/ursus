# Work log

- **Code generation filled the disk's inodes (major).** Tried `uv run --frozen python dev/code-generation/main.py`. Its `pnpm lint` step started installing frontend dependencies by itself, created `.pnpm-store` and `frontend/node_modules`, and left 0 free inodes, so git could not create `index.lock`. Wanted: a clear "dependencies missing" failure. Did: deleted those two directories (both created by that run, both gitignored).
- **TypeScript types could not be generated (major).** `json2ts` and the frontend dependencies are not installed. `frontend/app/lib/api/types/` is NOT updated (not hand-edited, as the rules require); run `mise run dev:generate` on a full setup.
- **Code generator reorders unrelated `__init__.py` files (minor).** The schema export step rewrote `__all__` in eight untouched packages. Reverted those; kept `meal_plan/__init__.py`.
- **Code generator needs `PRODUCTION=false` (minor).** `main.py routes` run directly failed on a missing `PRODUCTION` setting, which `mise.toml` normally provides. Reran with it set.
- **Guess: unchanged closed list in a reorder is accepted (minor).** The request does not say. Only a change to a closed list is refused. The same reading applies to a copy that would neither add nor remove anything on a closed day.
- **Guess: deleting recipes and deleting or moving users are refused too (major).** The request says "whichever way it is tried", but these product rules remove or move meals as a side effect. The owner should confirm.
- **Guess: the summary follows the 31-day limit and returns `mealCount` (minor).** Both come from rules in `docs/product.md`; the request mentions neither.
