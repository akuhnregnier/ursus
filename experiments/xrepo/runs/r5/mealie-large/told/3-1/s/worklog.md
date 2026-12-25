# Work log

- **Codegen, TypeScript types** (minor): ran `dev/code-generation/main.py`. It failed: `json2ts` is missing and `pnpm lint` fails without frontend dependencies. Wanted a regenerated `frontend/app/lib/api/types/cookbook.ts`. Did not edit it by hand. Run `mise run dev:generate` on a full workstation to add `CookBookCopy`.
- **Codegen, settings** (minor): the `routes` generator failed with `PRODUCTION Field required`. Ran it again with `PRODUCTION=false`.
- **Codegen, schema exports** (minor): the generator reordered `__all__` and imports in many unrelated `mealie/schema/*/__init__.py` files. Reverted all of them except `schema/cookbook`.
- **Guess, long original name** (minor): an older cookbook can have a name of more than 100 characters, and a number can push a name past 100. The product must not cut a name or refuse a taken one, so the default name stays whole. The 100 limit applies to the `name` in the request.
- **Guess, copy of a numbered name** (minor): a copy of `Soups (2)` in the same household gets `Soups (2) (2)`. The product does not parse numbers that a person can have typed.
- **pytest output** (minor): with `-q`, log lines buried the result and the summary line did not show. Wanted a short pass/fail line. Ran again without `-q`, wrote the output to a file and filtered the log lines.
