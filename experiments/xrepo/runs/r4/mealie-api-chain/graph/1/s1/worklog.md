# Work log

- (minor) `dev/code-generation/main.py schema` without the `mise` follow-up `py:format` reorders every `mealie/schema/*/__init__.py`. No new schemas here, so I restored those files.
- (major) The TypeScript type generator needs frontend dependencies (`json2ts`, `pnpm lint --fix`). `pnpm install` failed with ENOSPC. I removed what it had created, installed only `json-schema-to-typescript` (unpinned, latest) in a temporary folder, ran the generator without the ESLint pass, and removed the folder. Module `user` failed to convert with that setup, so `user.ts` is as before (I changed no user schema). `analytics.ts` differed only in its header and was restored.
- (minor) The committed `meal-plan.ts` was already stale (no copy types); regenerating added them too.
- (minor) A mutation-testing script of mine was killed by the 600 s command limit and left one mutated line in `repository_meals.py`. I noticed, restored it, and re-ran the remaining mutations and the tests.
- (minor) `ursus context --since HEAD --checks` lists `dev/code-generation/main.py && git diff --exit-code` for POL-CODEGEN, which cannot pass here without the frontend dependencies.
- (minor) 20 tests in `ingredient_parser/test_nlp_parser.py` fail because an NLTK resource is not installed; unrelated to this change.
- (minor) Guess: the request does not say whether suggestions of others block deleting a recipe, nor whether other households' entries do. Both do now (nothing of someone else's gets removed); recorded in MP-CASCADE and the commit.
