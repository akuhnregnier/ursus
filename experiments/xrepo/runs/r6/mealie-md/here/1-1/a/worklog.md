# Work log

- **Codegen without frontend (major).** Ran `python dev/code-generation/main.py`. It reorders `__all__` in several untouched `mealie/schema/*/__init__.py`, and the TypeScript step fails: `json2ts` is not installed (`pnpm dlx` times out, no network). Wanted: regenerated types. Did: kept only the household schema export, ran the other generators by name. `frontend/app/lib/api/types/` is NOT updated for the new schemas and was not hand-edited.
- **Codegen env (minor).** `routes`/`data-paths` fail with "PRODUCTION Field required" unless `PRODUCTION=false` is set; `mise` would normally provide it.
- **Request leaves out recorded rules (minor, guess).** "Finishing" is not said to be restricted, idempotent or refusable; `docs/product/` rules require all three. Followed the record.
- **"Whoever made the list" (minor, guess).** Lists store only the current owner (`user_id`), so the owner counts as the maker.
- **Docs CI check (minor).** The product README says CI checks links and tests; I found no such script in the repo. Checked the two edited files with a throwaway snippet.
- **Scratch files (minor).** Used `/tmp` for three temporary files (outside the working directory), deleted afterwards.
