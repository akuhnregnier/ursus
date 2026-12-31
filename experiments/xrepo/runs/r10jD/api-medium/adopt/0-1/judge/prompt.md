The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/administration.md, Rules, "Admins create accounts"] An admin sets the address, password and name, and whether the account is active and an admin.
2. [product/general.md, Rules, "Other programs can tell why a request was refused"] A request without a sign-in is answered with status 401.
3. [product/accounts.md, Rules, "Anyone can create an account"] An address that already has an account is refused with a message that says so.
4. [product/operation.md, Rules, "Errors are reported to Sentry when configured"] This needs a Sentry address and happens only outside development mode.
5. [product/general.md, Rules, "Only a few things work without signing in"] Without signing in, somebody can create an account, sign in, ask for a password reset link and set a new password with it.
6. [product/operation.md, Rules, "Preparing a deployment creates the first admin"] If an account with that address exists, it is left as it is.
7. [product/operation.md, Rules, "Email needs a mail server and a sender address"] The sender's name is the project name unless another one is configured.
8. [product/general.md, Rules, "Only a few things work without signing in"] The web app's pages, the interactive API documentation and the health check are public too, also in a deployment.
9. [product/accounts.md, Rules, "Anyone can create an account"] The account is active at once and is not an admin.
10. [product/general.md, Rules, "The server never shows passwords with account data"] The account data it returns holds neither the password nor its stored form.
11. [product/administration.md, Rules, "Deactivating blocks an account without deleting it"] It can't sign in, and sign-ins it already has are refused.
12. [product/operation.md, Rules, "Admins can send a test email"] It goes to the address they enter.
13. [product/operation.md, Rules, "Development mode lets anyone create accounts"] Outside development mode this way doesn't exist.
14. [product/accounts.md, Rules, "Users change their own name and email address"] A new address takes effect at once, without confirmation and without asking for the password.
15. [product/items.md, Rules, "The item list shows users their own items and admins all items"] For an admin the list also says how many items there are in total.
16. [product/operation.md, Rules, "Admins can send a test email"] The server's answer does not prove that the email arrived.
17. [product/accounts.md, Rules, "A forgotten password is reset by a link sent by email"] The link leads to the configured app address and works for 48 hours by default.
18. [product/accounts.md, Rules, "A forgotten password is reset by a link sent by email"] It no longer resets that account once the account's email address has changed.
19. [product/operation.md, Rules, "The health check says that the server answers"] It does not check the database or email.
20. [product/accounts.md, Rules, "A password has 8 to 128 characters"] This applies when somebody creates an account, when an admin creates one, and when a password is changed by its user or reset by link.
21. [product/general.md, Rules, "Only a few things work without signing in"] Everything else needs a signed-in, active account.
22. [product/administration.md, Rules, "Admins delete other accounts"] The account's items are deleted with it, for good.
23. [product/general.md, Rules, "Lists come newest first and in portions"] Entries from before that time was recorded have none and stand before all others.
24. [product/administration.md, Rules, "Admins change any account"] An address that belongs to another account is refused.
25. [product/accounts.md, Rules, "Users change their own name and email address"] An address that belongs to another account is refused.
26. [product/operation.md, Rules, "Email needs a mail server and a sender address"] Without both, no email is sent.
27. [product/accounts.md, Rules, "Sign-in takes email address and password"] A wrong password and an unknown address get the same message.
28. [product/administration.md, Rules, "Admins delete other accounts"] An admin can't delete themselves.
29. [product/administration.md, Rules, "Admins delete other accounts"] Other admins can be deleted too.
30. [product/accounts.md, Rules, "Changing the own password needs the current one"] The new password must differ from the current one.
31. [product/general.md, Rules, "The web app and the API share one address"] The API stands under `/api/v1`.
32. [product/accounts.md, Rules, "Sign-in takes email address and password"] A deactivated account with the right password is told that it is inactive.
33. [product/general.md, Rules, "Only a few things work without signing in"] Development mode adds one more way, described under operation.
34. [product/accounts.md, Rules, "Users who aren't admins can delete their account"] Admins can't delete their own account.
35. [product/items.md, Rules, "An item has a title and an optional description"] It belongs to the user who created it, and the owner can't be changed.
36. [product/accounts.md, Rules, "Anyone can create an account"] The address is not confirmed and no email is sent.
37. [product/general.md, Rules, "Only admins manage other accounts"] A user who isn't an admin can look up their own account by its identifier and no other one.
38. [product/general.md, Rules, "Other programs can tell why a request was refused"] An invalid or expired sign-in is answered with 403.
39. [product/accounts.md, Rules, "A forgotten password is reset by a link sent by email"] When email is set up, asking for a link gets the same answer whether or not the address has an account.
40. [product/accounts.md, Rules, "A forgotten password is reset by a link sent by email"] A deactivated account can't use it.
41. [technical/emails.md, Decisions, "Email layouts are written with React Email and exported to files the server fills in"] The exported files are not edited by hand.
42. [technical/general.md, Decisions, "Behind Docker Compose, idle connections stay open for 100 seconds by default"] Reason: this is longer than the proxy's 90 seconds.
43. [technical/accounts.md, Decisions, "Records are identified by random UUIDs"] Reason: identifiers can't be guessed or counted.
44. [technical/general.md, Decisions, "Database addresses in the common `postgres://` form are accepted"] The server rewrites them for its database driver.
45. [technical/accounts.md, Decisions, "A sign-in with an unknown address still checks a password"] Reason: a faster answer would reveal which addresses have no account.
46. [technical/accounts.md, Decisions, "Sign-ins and reset links are signed tokens that the server doesn't store"] Reason: any server process can check them without shared session storage.
47. [technical/accounts.md, Decisions, "A sign-in with an unknown address still checks a password"] It checks against a fixed dummy hash.
48. [technical/accounts.md, Decisions, "Passwords are hashed with Argon2, and bcrypt is still verified"] Reason: accounts with older bcrypt hashes must not be locked out.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
