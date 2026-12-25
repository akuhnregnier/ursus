# Work log: copy a cookbook

- [minor] Code generation: ran `dev/code-generation/main.py`. It stopped at the TypeScript step (`.nuxt` was missing for ESLint). Wanted one complete run. Ran `nuxt prepare`, then single generators.
- [minor] The same first run reordered `__all__` in unrelated `mealie/schema/*/__init__.py` files (ruff format did not run after it). Restored them.
- [minor] TypeScript types: `json2ts` was not installed. Installed it with npm into a temporary folder in the repo, then removed the folder.
- [minor] The type generator also changed `meal-plan.ts`, which was already stale before this work. Restored it to keep the commit scoped. It also reports the `user` module as failed; not examined.
- [minor] The `routes` generator alone failed on settings validation until I set `PRODUCTION=false`.
- [minor] I wrote a temporary edit script to `/tmp`, outside the working directory. Deleted it.
- [minor] Guess: "named after the original" means the same name, numbered only if the own household already has it (compared exactly).
