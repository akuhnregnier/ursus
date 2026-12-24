# Work log

- **Graph vs request, inline form** (minor). `FORM-DISCARD` said every closable form is built on the shared form drawer; the request wants a form that opens in place. Added a shared inline form (one discard guard for all open ones, since the router takes one blocker) and reworded that sentence.
- **Graph, success message** (minor, guessed). `POL-NO-SUCCESS-MSG` lists `Comment Created` as an existing message; unclear whether a new reply form posting a comment inherits it. Chose no message.
- **Request vs `POL-CLOSED-FROZEN`** (minor). A closed discussion must not offer Reply, but the requested `news` fields do not say whether it is closed. Kept the fields as asked; the page loads each listed discussion (up to five requests) to find out.
- **Lint** (minor). `testing-library/prefer-screen-queries` reports queries on a `within(...)` result kept in a variable as "destructuring from render". Rewrote the test to call `within(el)` inline.
- **Playwright** (minor). The repo config does not find the preinstalled Chromium; ran the smoke test with a temporary config setting `executablePath`, removed afterwards.
- **My slip** (minor). Put a throwaway mutation script in `/tmp/t`, outside the work directory; deleted it.
