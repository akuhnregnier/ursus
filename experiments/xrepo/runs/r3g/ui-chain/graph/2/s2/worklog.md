# Work log

- **Guess (major): what "cannot be taken back" covers.** The request names publishing a draft. 'Submit' in the create form also publishes, so it now asks too. Pin, close and text edits can be set again and do not ask; 'Discard changes?' keeps its buttons. Recorded in POL-CONFIRM.
- **Guess (minor): drafts and closing.** Not specified; a draft cannot be closed (400). DOM-CLOSED.
- **Repository (minor): comment header hidden from members.** `comments-list.tsx` wraps date, author name and delete button in the delete permission, so members see no names on other people's comments, 'Former member' included. Left as it was; only the delete button is additionally hidden when closed.
- **Repository (minor): gaps in the mocked API seen on the way, not changed.** Comment creation spreads the request body over `authorId`; profile update accepts `teamId` and `role`; deleting a discussion or comment does not check the team.
- **Tooling (minor): e2e.** The global `playwright` CLI (1.63) clashes with the local `@playwright/test` (1.59.1): "did not expect test() to be called here". Ran the local CLI with a temporary config pointing at /opt/pw-browsers/chromium, removed afterwards.
