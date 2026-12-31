The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/operation.md, Rules, "Example secrets are refused"] Outside development mode the server does not start while the signing key, the database password or the first administrator's password is `changethis`.
2. [product/accounts/own-account.md, Rules, "Users can delete their account, administrators can't"] An administrator's request to delete their own account is refused.
3. [product/general.md, Rules, "The interface other programs use is under `/api/v1`"] Its machine-readable description is at `/api/v1/openapi.json`, and pages to read it are at `/docs` and `/redoc`.
4. [product/accounts/signing-in.md, Rules, "Signing in takes the address and the password"] At sign-in, that an account is deactivated is told only after its right password.
5. [product/operation.md, Rules, "One address serves the application and its interface"] Web pages from other addresses may call the server from a browser only if they are at the configured address of the web application.
6. [product/emails.md, Rules, "Three emails are sent"] Each subject starts with the name of the project.
7. [product/accounts/signing-in.md, Rules, "A sign-in lasts 8 days"] The server has no sign-out: a program signs out by forgetting what it was given.
8. [product/accounts/general.md, Rules, "An account is known by its email address"] A name is optional and has at most 255 characters.
9. [product/accounts/general.md, Rules, "An account is known by its email address"] Accounts made without signing in in development mode skip the check of the address and of the password length, and need a name.
10. [product/accounts/signing-in.md, Rules, "Asking for a password link does not tell whether an account exists"] With email set up, the answer is the same for a known and an unknown address.
11. [product/accounts/administration.md, Rules, "Only administrators manage other people's accounts"] For any other identifier they are refused, whether or not an account has it.
12. [product/accounts/signing-in.md, Rules, "Signing in takes the address and the password"] A wrong password and an unknown address get the same answer.
13. [product/accounts/signing-in.md, Rules, "A forgotten password is replaced through a link sent by email"] A deactivated account can't set a password with it.
14. [product/emails.md, Rules, "Three emails are sent"] A forgotten password: the password link and how long it works.
15. [product/accounts/signing-in.md, Rules, "A sign-in lasts 8 days"] The operator can set another duration.
16. [product/operation.md, Rules, "Errors can be reported to Sentry"] This happens outside development mode when the operator gives a Sentry address.
17. [product/accounts/administration.md, Rules, "Administrators create accounts"] They choose the address, the password, the name, and whether the account is active and an administrator.
18. [product/accounts/signing-in.md, Rules, "A request with a bad sign-in is refused"] One with a sign-in that is expired or not genuine is answered as forbidden (403).
19. [product/items/items.md, Rules, "Only the owner or an administrator changes or deletes an item"] A deleted item is gone for good.
20. [product/operation.md, Rules, "Setting up creates the first administrator"] Preparing a new installation brings the database up to date and creates an administrator with the configured address and password.
21. [product/accounts/own-account.md, Rules, "Changing the password takes the current one"] The new password has to differ from the current one.
22. [product/items/items.md, Rules, "Users list their own items, administrators all items"] The order is that of all lists, and changing an item does not move it.
23. [product/accounts/administration.md, Rules, "Administrators change any account"] They can change the address, the name, the password, and whether it is active and an administrator.
24. [product/accounts/administration.md, Rules, "Administrators see all accounts"] The list also says how many there are.
25. [product/emails.md, Rules, "Email is optional"] Without it, accounts are still created, and nobody is sent their password.
26. [product/operation.md, Rules, "Anyone can ask whether the server is running"] The answer does not say whether the database can be reached.
27. [product/accounts/own-account.md, Rules, "Users see and change their own name and address"] A change of address takes effect at once, without the password and without a confirmation by email.
28. [product/accounts/own-account.md, Rules, "Users see and change their own name and address"] Users can't change whether they are active or an administrator this way.
29. [product/emails.md, Rules, "Three emails are sent"] A test: the address it went to, and that email delivery works.
30. [product/general.md, Rules, "Lists come newest first, in portions"] A request gets the first 100 unless it asks to skip some or for another number.
31. [product/accounts/administration.md, Rules, "Administrators delete accounts, but not their own"] Deleting an account also deletes its items.
32. [product/accounts/administration.md, Rules, "Administrators create accounts"] With email set up, the new user is sent their address and password.
33. [product/accounts/signing-in.md, Rules, "Anyone can sign up"] An address that already has an account is refused, and the answer says so.
34. [product/accounts/general.md, Rules, "An account is active or not, administrator or not"] Apart from the setup, which creates the first administrator, only an administrator deactivates an account or makes it an administrator.
35. [product/accounts/general.md, Rules, "A new password has 8 to 128 characters"] This holds when somebody signs up, changes their own password or sets one with a password link, and when an administrator creates an account.
36. [product/accounts/signing-in.md, Rules, "A request with a bad sign-in is refused"] One without a sign-in is answered as not signed in (401).
37. [product/accounts/general.md, Rules, "An account is known by its email address"] The address has to be a valid email address of at most 255 characters, and no two accounts have the same one.
38. [product/general.md, Rules, "Only a few things work without signing in"] Everything else needs a signed-in, active account.
39. [product/emails.md, Rules, "Email is optional"] It is set up when the operator gives both a mail server and a sender address.
40. [product/operation.md, Rules, "Development mode is off unless switched on"] In it, anyone can create accounts without signing in and without the usual checks, for automated tests.
41. [technical/accounts-and-data.md, Decisions, "Passwords are stored only as Argon2 hashes, and Bcrypt hashes are still accepted"] Reason: accounts from earlier versions keep working.
42. [technical/general.md, Decisions, "Emails are designed as React Email components"] The HTML the server sends is generated from them, stored with the server and not edited by hand.
43. [technical/accounts-and-data.md, Decisions, "The database changes only through migrations"] Reason: existing installations keep their data.
44. [technical/accounts-and-data.md, Decisions, "A sign-in is a signed token that the server does not store"] Password links are signed tokens of the same kind, with the same key.
45. [technical/accounts-and-data.md, Decisions, "The database changes only through migrations"] The deployment steps run them before a new version starts to serve.
46. [technical/accounts-and-data.md, Decisions, "A sign-in is a signed token that the server does not store"] Reason: the server needs no store of sessions.
47. [technical/general.md, Decisions, "The web application's client is generated from the interface description"] Reason: client and server can't drift apart unnoticed.
48. [technical/general.md, Constraints, "Settings come from outside the program"] Whoever runs it gives addresses, secrets and durations as environment variables or in a settings file, without changing code.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
