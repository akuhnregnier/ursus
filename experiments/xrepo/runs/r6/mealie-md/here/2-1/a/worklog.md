# Work log: answering comments

- **TS type generation (major).** Tried `dev/code-generation/main.py`. `json2ts` is not on PATH, and the final `pnpm lint --fix` fails because frontend dependencies are not installed. The script stops there, so later generators do not run. Wanted one command that works. Used a `json2ts` already in the pnpm cache and ran the other generators separately. The TS files did not get the ESLint pass.
- **Unrelated generator output (minor).** Codegen reordered `__all__` in the `mealie/schema/*/__init__.py` files and changed `types/meal-plan.ts` and `types/analytics.ts`. I reverted these. In `schema/recipe/__init__.py` I added the three new names by hand.
- **Codegen environment (minor).** The `routes` generator failed with `PRODUCTION Field required`. Set `PRODUCTION=false`.
- **Random test users (minor).** New tests got 403 on some workers only: the registration factory sometimes switches comments off for new recipes. The recipe fixture now sets `disableComments: false`.
- **Failures before my change (minor).** 20 failed and 2 errors (NLP parser, two OIDC tests), the same list with and without my change.
- **No Idempotency-Key support (major).** A product rule requires it for every new POST that adds something, but nothing in the code had it. Built a table and lookup, used by the answer call only.
- **Guess: private households (major).** "Additions reach across households" conflicts with "a private household keeps its things". The second one applies to new calls, so other households get 404 when they answer on a private household's recipe.
- **Guess: deleted comment (major).** Its answers become comments of their own. They stay hidden from public pages and share links.
- **Guess: recipe's embedded comments (minor).** Signed-in `GET /api/recipes/{slug}` still lists answers among the comments, so the web app (not changed) shows them.
