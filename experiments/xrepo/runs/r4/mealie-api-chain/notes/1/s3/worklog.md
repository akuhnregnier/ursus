# Work log

- **Code generation without mise** (minor). Ran `uv run --frozen python dev/code-generation/main.py`; it failed with `PRODUCTION Field required`. `mise.toml` sets it in `[env]`. Reran with `PRODUCTION=false`, also for pytest.
- **TypeScript generator needs `json2ts`** (major). Not installed, and the types must not be edited by hand. Installed `json-schema-to-typescript` with npm into a temporary directory in the repo, ran the `types` and `locales` generators, removed the directory.
- **Schema export generator reorders unrelated files** (minor). The `__all__` order changed in several `mealie/schema/*/__init__.py` files I had not touched. Expected only the meal plan exports. Restored the others with `git checkout`.
- **`test_recipe_crud.py` is flaky with 3 workers** (minor). Between 0 and 5 tests get 404 instead of 200, also with my changes stashed. All 94 pass serially, with and without the changes. Left it.
- **Other failing tests** (minor). 20 in `test_nlp_parser.py` fail and 2 OpenID tests error, the same with my changes stashed. Left them.
- **Guess: recipe and user deletion on closed days** (major). The request says nothing changes on closed days "whichever way it is tried"; the product notes say a deletion removes the entries. Decided to refuse the deletion with 409.
- **Guess: suggestions** (minor). Direct actions on a suggestion on a closed day are refused; a suggestion does not block a deletion or a household move.
- **Guess: period limit and `mealCount` for the summary** (minor). The request does not mention them; the general rules in `docs/product.md` seem to apply, so both are in.
