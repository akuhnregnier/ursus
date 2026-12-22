# Work log: personal pins

- **Stray `cat` hung a script** (minor). My own error: a `cat >file` without input in a long command waited on stdin until the 400s timeout. Killed the process; the rest of the script then ran.
- **Guess: cached lists across sign-out** (major). Query keys don't include the user, so the next person to sign in in the same tab could see the previous one's "Pinned". The request doesn't mention it; I clear the query cache on sign-out in `dashboard-layout.tsx` and added a test.
- **Guess: how to make "a pin is only your own" clear** (minor). No wording given; added one line above the list.
- **Prettier warning on `src/index.css`** (minor). `prettier --check src` flags a file I did not touch; left as is.
- **Noticed, not changed** (minor). `DELETE /discussions/:id` in the mock API does not check the discussion's team, so an admin of another team can delete it. Outside this request.
