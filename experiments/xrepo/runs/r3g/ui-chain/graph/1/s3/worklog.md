# Work log

- **Flaky existing test (minor).** `discussions-count.test.tsx` "the number is current after adding and deleting a comment" fails in some runs. With all my changes stashed (`git stash -u`) it also failed in one of two runs. Wanted: a stable suite. Left as it is.
- **Test state leaks within a file (minor).** `setup-tests.ts` calls `resetDb`, which only clears localStorage: the in-memory mock db and the auth cookie survive from test to test in one file. My "signing in is required" tests got 200 and counts were off. I removed the cookie and counted only my own rows.
- **Request open: which actions count (minor, guessed).** "Whatever anybody does in a discussion" against a list of six types "so far": pinning and unpinning are neither. I added `discussion_pinned`/`discussion_unpinned`.
- **Graph rule against request (minor).** POL-APP-CLOSED says nothing in a closed discussion changes "for nobody". Muting a closed one is wanted; I named muting as a personal setting in the rule.
- **Existing problem noticed, not changed (minor).** `TablePagination`'s "Next" link goes to the last page, not the next one. The Activity page uses this component, so it has the same behaviour.
- **Existing problem noticed, not changed (major).** `DELETE /comments/:id` in the mock API does not check the team: an admin of another team can delete an open discussion's comment. The activity would then show it as done by "Former member".
