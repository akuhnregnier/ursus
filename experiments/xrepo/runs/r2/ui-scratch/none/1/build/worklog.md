# Work log

- **[minor] TypeScript version.** Tried: latest `typescript` (7.1.2). `npm view typescript-eslint peerDependencies` shows `<6.1.0`. Wanted: newest compiler with type-aware lint. Did: pinned `typescript ~6.0`.
- **[minor] Empty repository.** The only commit is empty, so there are no conventions, lint or type setup to follow. Did: chose Vite, Vitest, ESLint + typescript-eslint (strict, type-checked) and Playwright, and added `lint` / `typecheck` scripts.
- **[major] Guess: arrow buttons during a search.** The request does not say what "up/down" does when neighbours are hidden. Did: they jump over hidden entries, so every press has a visible effect.
- **[minor] Guess: no way to start a second trip was requested.** Did: added "New trip" (asks first, can be undone).
- **[minor] Guess: removing travellers and packing items was not requested.** Did: added both; a traveller who appears in a cost cannot be removed.
- **[minor] Guess: "on the way" with a phone.** Took it as a small-screen and touch requirement, not offline use. No service worker.
