# Work log

1. **`mise` not available, codegen needs `PRODUCTION`** (minor). Ran `dev/code-generation/main.py` directly. It failed with `PRODUCTION Field required`. `PRODUCTION=false` fixed it.
2. **Codegen reorders unrelated `__init__.py` exports** (minor). Seven schema `__init__.py` files had no schema change but got a new export order. I restored them.
3. **TypeScript types were not generated, with no clear failure** (major). The full codegen run left `frontend/app/lib/api/types/` unchanged. A second run of only `generate_typescript_types` showed the cause: `json2ts` was not installed, and the generator only logs "Failed Modules". Wanted: a non-zero exit. I installed `json-schema-to-typescript@16.0.0` (the version in `mise.toml`) into a temporary `.tmpgen/` folder in the repo, generated the types, and removed the folder. pnpm also warns that it is older than the project's pinned version.
4. **pytest summary line not in captured output** (minor). With `-q` and redirected output I saw no "N passed" line. I read the counts from `--junitxml`.
5. **Order-dependent test failure** (minor). `admin_tests/test_admin_user_actions.py::test_init_superuser` failed once in a combined `-n 3` run (admin full name was a random string). The same set passed on rerun, and passed without my change. Likely cause: `user_tests/test_user_crud.py` edits the shared admin user (not verified).
