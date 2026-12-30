# Work log

- (minor) Code generation: tried the full generator. The `types` step needs `json2ts` and `pnpm lint` from the frontend dependencies, which are not installed. Wanted to regenerate `frontend/app/lib/api/types/cookbook.ts`. I did not edit it by hand: it still lacks `CookBookCopyCreate`. Someone has to run `mise run dev:generate`.
- (minor) Code generation: `routes` needs `PRODUCTION=false`, else it stops with a settings error.
- (minor) Code generation: without the `mise` post step, `schema` also reorders `__all__` in unrelated `__init__.py` files. I restored those files.
