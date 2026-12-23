# Work log

- **minor, my own mistake:** one long command contained a stray `cat >` with no input. It waited on stdin until the 10-minute limit, so the later steps in it (last test file, format, checks) never ran. Stopped it and ran those separately.
- **minor, flaky test:** `discussions.test.tsx` ("should create, render and delete discussions") failed once in the first full run (row not found). It passed alone and in two further full runs. Cause not established; it matches the row name against a time to the minute taken in the test, so a minute boundary or load could do it.
- **minor, guess:** "anywhere else where the app points out what is new": I found no such place besides the new activity page (no badges or unread marks), so muting only filters `GET /activity`.
- **minor, guess:** pin/unpin is not recorded. It is not among the listed types and I read it as arranging the list, not doing something in a discussion.
- **minor, guess:** drafts record nothing; publishing records `discussion_created`.
