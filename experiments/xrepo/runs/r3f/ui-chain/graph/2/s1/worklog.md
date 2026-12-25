# Work log

- **Graph had no root** (minor). Two new rules are about the whole app ("every form", "whatever we add"), and the only feature was about finding and pinning. Added feature APP, made it the root, and moved POL-DISC-CODE's link to it.
- **Mock API did not check ids** (minor). Wanted "same answer as a missing discussion" for hidden drafts, but POST /comments accepted any id, PATCH/DELETE of a missing id did not answer 404, and DELETE ignored the team. All now answer 404 `Discussion not found`.
- **Privacy depended on identity** (minor). Registration and profile update took a client-supplied `id`, so someone could assume an author's id. Both now ignore it. The mock token is still unsigned base64; left as is.
- **Mock DB outlives a test** (minor). `resetDb` only clears localStorage, so my first draft tests saw other tests' rows. Scoped assertions to the test's team.
- **Enter key not testable in jsdom** (minor). user-event does not treat `form=` buttons outside the form as the default button. Tested with `requestSubmit()` and checked the real key in Chromium.
- **My mistake with Prettier** (minor). An empty shell variable made `prettier --write` run on the whole app and reformat unrelated files; reverted them.
