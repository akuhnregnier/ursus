# Work log

- `ursus affected A B C` — tried to check several edited nodes at once, as `ursus context` allows; it takes one id ("unexpected argument"). Looped over the ids instead. Minor.
- Mock DB in tests — `resetDb` only clears localStorage, the in-memory records stay for the whole test file. A `db.pin.count()` assertion failed because of it; assert per discussion instead. Minor.
- `npx prettier --write src` also reformats `src/index.css`, which this work did not touch; reverted it. Minor.
