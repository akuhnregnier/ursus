# Work log

- **Profile update accepted `role` and `teamId` (major).** Read the mock handlers while planning who may see reports. `PATCH /users/profile` wrote the request body as is, so any member could make themselves admin and read reports. Wanted: only profile fields writable. Fixed it (outside the request, needed for "403 for others") and added a test.
- **Comment reading and deleting don't check the team (major, not fixed).** Read in `handlers/comments.ts`: `GET /comments` returns any discussion's comments to any signed-in user, and an admin of another team can delete a comment in an open discussion (which now also removes its reports). Left as is, outside the request.
- **My reports page test failed once (minor).** It expected the "Reports" nav link while rendering the route alone, which has no navigation. Wrapped it in `DashboardLayout`.
- **Prettier warns about `src/index.css` (minor).** Seen with `prettier --check src`; I did not touch the file. Left it.
- **Browser check: notification toast covers the user menu (minor).** The scripted sign-out timed out because the "Discussion Created" toast intercepted the click. Reloaded the page before signing out. Existing behavior, not changed.
