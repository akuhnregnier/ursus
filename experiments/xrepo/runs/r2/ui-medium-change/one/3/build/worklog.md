# Work log: personal pins

- (minor, guess) Tried to hold "only they see Pinned" against the app, not only the API. The request and graph say nothing about the React Query cache, which survives sign-out: the next person in the same tab would get the previous one's list. Wanted a stated rule. Did: `useLogout` drops all cached queries but the user; new node DISC-PIN-SWITCH.
- (minor, guess) "Clear to people that a pin is only their own" gives no wording. Chose one line above the table.
- (minor, guess) "Admins of that team" for carried-over pins: taken as the admins in the stored data at the time of the upgrade.
- (minor, repo) `prettier --write src` also reformatted `src/index.css`, which was not formatted at base. Wanted only my files touched. Reverted it.
- (minor, repo) `yarn playwright test` failed: the repo's Playwright wants chromium_headless_shell-1217, which is not installed. Ran with a temporary config pointing `executablePath` at /opt/pw-browsers/chromium (deleted afterwards); 3/3 passed.
- (minor, repo, not changed) The mocked `DELETE /discussions/:id` does not check the team: an admin can delete another team's discussion. Outside this request.
