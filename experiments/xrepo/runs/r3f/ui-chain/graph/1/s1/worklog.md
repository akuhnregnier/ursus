# Work log: drafts

1. **Mocked comments API accepts unknown discussions** (repo, minor). "Same answer as for a discussion that doesn't exist" had no sensible baseline: POST /comments on an unknown id answered 200 and stored an orphan. Wanted: a 404 to mirror. Did: unknown, other-team and hidden-draft ids now all answer 404.
2. **Sign-out keeps the React Query cache** (repo, major for this task). The next user in the same tab could be shown the author's drafts from cache. Did: `useLogout` now drops all queries but the user; added to the graph (DRAFT-SIGNOUT).
3. **Storybook used a non-data router** (repo, minor). `useBlocker` needs a data router. Did: changed `.storybook/preview.tsx`. Storybook itself was not started.
4. **`prettier --write src` rewrote src/index.css** (repo, minor). The file is not Prettier-clean. Reverted.
5. **react-hook-form `isDirty` under StrictMode** (library, major). An untouched form without default values counted as changed, so an empty Create Discussion asked "Discard changes?". The jsdom tests passed; only the real browser showed it. Did: `Form` compares values with what it opened with; the drawer tests now render in StrictMode.
6. **Repo's Playwright wants a browser that is not installed** (environment, minor). Used a temporary config pointing at /opt/pw-browsers/chromium, removed afterwards.
7. **One unexplained browser failure** (unresolved, unknown severity). Once, in my temporary Playwright spec, a click outside right after typing into a reopened Create Discussion drawer closed it without asking. It did not recur in about 30 repeats. I narrowed one timing window afterwards (the close handler reads a ref), but I have not shown that this was the cause.
8. **`ursus` graph had no product root** (graph, minor). Rules for "every form" and "whatever we add" had nowhere to attach. Did: added feature APP as root and moved POL-DISC-CODE onto it.
