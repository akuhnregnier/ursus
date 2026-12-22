# Work log

- **Empty repository (guess, minor).** Looked for conventions; there is only an empty
  initial commit. Wanted existing lint, test and layout rules. Chose Vite, Vitest,
  Testing Library, ESLint, Prettier and Playwright myself.
- **TypeScript version (tool, minor).** The newest TypeScript is 7.x, but
  typescript-eslint only accepts `<6.1.0`. Pinned `typescript@~6.0`.
- **Playwright drag test (tool, minor).** `dragTo` left the order unchanged twice: first it
  grabbed the card at its centre, which is a button, then the drop target had scrolled out
  of the window. No error said so; found by probing. Set a grab point and a taller window.
