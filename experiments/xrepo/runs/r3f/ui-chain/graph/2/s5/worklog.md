# Work log

- **Request vs. POL-CLOSED** (minor). The request gives every news entry a "Reply" button; the graph says a closed discussion takes no comments and the app must not offer it. The requested fields of `GET /home` cannot tell the app which entries are closed. Added a field `closed` and left the button out there.
- **Request wording** (minor, guessed). "somebody else commented most recently" / "who wrote last" does not say what my own later comment does. Read it as: the latest comment by somebody else counts; mine are passed over.
- **Request wording** (minor, guessed). "`GET /home` with `news` and `numbers`": existing endpoints often wrap the body in `data`. Took the request literally (`{ news, numbers }`).
- **Repository** (minor). The discard-on-close behaviour is built into `FormDrawer`; there was nothing for a form that opens in place. Added `useInlineForm` next to it, reusing the same guard and context.
- **Lint** (minor). `yarn lint` rejected two assertions in the new test that vitest accepted (testing-library / jest-dom rules); rewrote them.
