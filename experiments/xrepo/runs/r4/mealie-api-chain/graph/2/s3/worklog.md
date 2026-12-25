# Work log

- **major** - Ran `dev/code-generation/main.py schema types routes`. The types step runs `pnpm lint --fix`, which silently installed frontend dependencies into `.pnpm-store/` and `frontend/node_modules/` and used up every inode (`df -i` 100%, `df -h` still showed 2 GB free). The next `git checkout` failed with "No space left on device". Wanted: the generator to fail up front when frontend deps are missing. Did: removed both directories (created by that run).
- **minor** - The schema export generator, run without the `py:format` step behind `mise run dev:generate`, reorders `mealie/schema/*/__init__.py` files unrelated to the change. Did: restored those files.
- **minor** - The mutation script ran past the 590 s `timeout`, was killed, and left one mutation in `repository_meals.py` (summary without household filter). Found by checking the source afterwards, restored, ran the remaining mutations separately.
- **minor** - `dev/code-generation/main.py types` needs `json2ts` and `pnpm lint`, neither usable here. Installed json-schema-to-typescript into a temporary directory in the repo and stubbed `pnpm`, so the generated TypeScript was not linted by the repo's eslint; dropped the one unrelated header change this caused.
- **minor** - The POL-CODEGEN check (`main.py && git diff --exit-code`) was not run as written, for the reason above. Ran `schema`, `types` and `routes` separately.
- **minor** - Guess: the request says nothing changes on closed days but closed meals can be shopped for, while shopping marks meals bought (which MP-SHOP calls a change). Chose to leave closed meals unbought, so a repeated call adds them again.
- **minor** - 5 tests in `test_recipe_crud.py` fail with 404 on the base revision too; `test_nlp_parser.py` fails for missing NLTK data.
- **minor** - pytest output is buried in migration logs; needed `-o log_cli=false --show-capture=no`.
