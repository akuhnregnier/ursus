Each folder here (`a`, `b`, ...) has a description of the same software, written by different people. `open.md` in it has questions to the owner.

For every folder and every fact below, say whether a reader learns the fact from it:

- `spec`: an entry says it, in whatever words, also if it is spread over several.
- `question`: only `open.md` says it.
- `part`: something important of it is missing.
- `no`: it isn't there, or the folder says something else.

THE FACTS:

1. A new password has at least 8 and at most 128 characters when somebody registers
2. A sign-in lasts 8 days unless configured otherwise
3. A password reset link works for 48 hours unless configured otherwise
4. Ordinary users get only their own items in the list, administrators get all
5. Only the owner or an administrator can change or delete an item
6. An item's title is required and has at most 255 characters
7. An administrator can't delete their own account
8. Deleting an account deletes its items
9. Changing one's own password needs the current one, and the new one has to differ
10. An email address belongs to only one account
11. Anybody can register, and the account is active at once
12. Outside development the server doesn't start with placeholder secrets
13. The first administrator is created from the settings
14. Lists give 100 entries unless asked otherwise, the newest first
15. A deactivated account can't sign in
16. Passwords are stored only as a hash and never returned
17. Any signed-in user can read a single item of somebody else
18. The total that an ordinary user gets with the list counts everybody's items
19. An administrator can give an account a password shorter than 8 characters

Change nothing. Write `/work/handoff/cover.json`: {"a": {"1": "spec", "2": "no", ...}, "b": {...}, ...}, all folders and all facts.
