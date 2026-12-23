# Work log: Drafts

(Entries were written together at the end of the work, not at the moment each happened.)

- **MSW switches itself off on `beforeunload`** (major). Tried: cancelling a reload with a changed form, in Chromium. Happened: the worker unregistered the page, the next request went to the real API URL and failed with "Network Error", so the kept text could not be sent. Wanted: mocking to survive "stay on page". Did: added `src/testing/mocks/keep-mocking.ts` (node FORM-MOCK-STAYS). Only jsdom tests would not have shown this.
- **user-event does not submit like a browser** (minor). Tried: Enter in the Title field with both submit buttons outside the `<form>` (`form=` attribute). Happened: jsdom/user-event submitted without a submitter, so a draft was published in the test. Did: only an explicit `Submit` publishes; confirmed Enter in Chromium.
- **Mock database outlives a test** (minor). `resetDb` only clears localStorage, so count and "first row" assertions saw earlier tests' data. Did: compare against a count taken before, or take the newest row.
- **`prettier --write src` rewrote `src/index.css`** (minor). Unrelated file; reverted.
- **Testing-library lint rule matches function names** (minor). A mock helper named `findById` was flagged as an unawaited query. Did: renamed it `lookUp`.
- **Existing graph nodes held instructions and "today" text** (minor), against the ursus skills. Did: reworded the ones in nodes I edited; DISC-LINKS and DISC-LINK-LOGIN still have such sentences.
