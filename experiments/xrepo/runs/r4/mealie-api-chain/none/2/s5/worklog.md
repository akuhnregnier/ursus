# Work log

- **Code generation without mise** (minor): `uv run --frozen python dev/code-generation/main.py` failed on `PRODUCTION Field required`. I wanted the script to run outside mise, or to name the variable's source. I set `PRODUCTION=false`, as in the `mise.toml` env block.
- **Schema export churn** (minor): the generator reordered `__all__` in 8 unrelated `mealie/schema/*/__init__.py` files. I restored those files.
- **TypeScript types** (minor): the generator needs frontend dependencies and `json2ts`, both absent. It logs "Module Error" per module and still exits normally. I ran `pnpm install` in `frontend/` and installed `json-schema-to-typescript@16.0.0` (the mise.toml version) in `/tmp`, then ran `gen_ts_types.py` again.
- **Flaky tests under xdist** (minor): with `-n 3`, 2 to 5 tests in `test_recipe_crud.py` fail with 404, a different set per run. This also happens with my changes stashed (`git stash -u`). The file passes serially (94 passed). I left the tests as they are.
- **No pytest summary line** (minor): `addopts` already has `-q`, so my extra `-q` hid the pass counts. I ran the tests again without it.
- **semgrep absent** (minor): `mise run py:semgrep` could not run because `semgrep` is not installed. I skipped it.
