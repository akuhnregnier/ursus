# Work log

1. **Code generation needs `PRODUCTION`** (minor). Ran `uv run --frozen python dev/code-generation/main.py` without `mise`. It stopped with a settings validation error for `PRODUCTION`. `mise.toml` sets it, so I ran with `PRODUCTION=false`. Wanted: a default in the generator.
2. **`json2ts` is not installed** (major). The type generator listed every module as failed, so `meal-plan.ts` did not change. I installed `json-schema-to-typescript` with npm into a temporary folder in the repo, ran the `types` generator, and removed the folder. Wanted: the tool on the workstation.
3. **Schema export order is not stable** (minor). The generator reordered `__init__.py` files in 8 schema packages that I did not touch. I restored them and kept only `meal_plan`.
4. **Tests that fail without my change** (minor). `ingredient_parser/test_nlp_parser.py` fails here (I did not look into the cause). A run of the admin, group, user and recipe integration tests gives 5 failures and 5 errors, the same 10 ids with my work stashed.
5. **Unclear: does `replace` on apply remove suggestions?** (minor). The request says "everything", a copy in `replace` mode keeps suggestions. I followed the request and wrote the difference into `docs/product.md`.
6. **Unclear: `mealCount`** (minor). The product notes require it for requests that handle several meals. The request does not name it. I added it to save, apply and swap.
7. **No PostgreSQL** (minor). The new migration ran on SQLite only.
