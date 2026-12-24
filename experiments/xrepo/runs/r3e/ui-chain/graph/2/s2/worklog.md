# Work log

- **Guess: what "can't be taken back" covers** (major). The request names publishing drafts only as the example. Submit in Create Discussion also publishes, but the discussion can be deleted again, and the e2e smoke test and graph rely on Submit acting at once. Decided: Publish (new) and the existing deletes ask; Submit does not. Recorded in POL-CONFIRM.
- **Repository rule "no imports between features"** (minor). Comment changes and user removal must refresh discussion data. Used the literal query keys `['discussions']` / `['comments']`, with a comment at each place.
- **Own change made a test flaky** (minor). Returning the invalidation promise from the comment mutations kept the drawer open until the discussion had reloaded. Fixed by not returning it.
- **`prettier --write src`** (minor) also reformatted the untouched `src/index.css`; reverted.
- **e2e setup** (minor). The repo's Playwright wants another Chromium build than the preinstalled one, and `use.baseURL` is commented out in playwright.config.ts. Ran with a temporary config (executablePath, baseURL), removed afterwards.
- **Seen, not changed** (minor). The mocked API lets an admin of another team delete comments and anybody signed in read them by discussion id. In the app, members see no date or author on other people's comments (the header sits inside the delete permission check).
