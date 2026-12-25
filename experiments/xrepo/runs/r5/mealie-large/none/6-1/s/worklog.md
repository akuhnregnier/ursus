# Work log

- **Schema export codegen** (minor): ran `dev/code-generation/main.py schema`. It reordered `__all__` in nine unrelated `__init__.py` files. I wanted a diff for the new class only. I restored the files and added the `RecipeScale` lines by hand.
- **Codegen environment** (minor): the `types` and `routes` steps failed with `PRODUCTION Field required`. The mise task sets this variable, but mise is not available. I set `PRODUCTION=false`, and `routes` then worked.
- **TypeScript types** (minor): the `types` step needs `json2ts` and frontend packages that are not installed. `pnpm install --frozen-lockfile` said "Already up to date" (pnpm 11 here, the project wants 12), but `json2ts` stayed absent. I did not edit `frontend/app/lib/api/types/` by hand. `RecipeScale` is missing from `recipe.ts` until someone runs `mise run dev:generate`.
- **Ingredient `referenceId`** (minor): `PATCH /api/recipes/{slug}` with ingredients that have no `referenceId` stores null. Each read then returns a new random ID, and my response comparison failed. I wanted stable IDs. The test now sends explicit IDs. I did not change this behavior.
