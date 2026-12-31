The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/accounts.md, Rules, "A superuser can list, create, change and delete accounts"] A new account takes a password of 8 to 128 characters, and is an active ordinary user unless the superuser says otherwise.
2. [product/emails.md, Rules, "Email is set up with a mail server and a sender address"] Both have to be configured.
3. [product/emails.md, Rules, "The server writes three kinds of email"] Each carries the project's name in its subject.
4. [product/emails.md, Rules, "The server writes three kinds of email"] The test email says to which address it was sent.
5. [product/general.md, Rules, "A superuser manages the whole product"] Every account is either a superuser or an ordinary user.
6. [product/operation.md, Rules, "Preparing the database creates the first superuser"] If an account with that email exists already, it is left as it is.
7. [product/general.md, Rules, "The programming interface needs signing in, with few exceptions"] Without signing in, somebody can sign in, create an account, ask for a password recovery email, set a new password with a recovery link, and ask whether the server is up.
8. [product/items.md, Rules, "The list shows own items, and all items to a superuser"] It comes in pages, 100 at a time unless asked otherwise.
9. [product/items.md, Rules, "Owners and superusers work with an item"] A change keeps what it doesn't mention.
10. [product/sign-in.md, Rules, "Signing in with email and password gives a token"] The server has no way to sign out a single token.
11. [product/sign-in.md, Rules, "Anybody can ask for a password recovery email"] With [email set up](emails.md), the answer is the same whether or not an account has that email.
12. [product/operation.md, Rules, "Errors can be reported to Sentry"] They are reported when a Sentry address is configured, except in development mode.
13. [product/emails.md, Rules, "Email is set up with a mail server and a sender address"] The sender's name is the project's name, unless configured otherwise.
14. [product/sign-in.md, Rules, "A recovery link sets a new password"] The new password has 8 to 128 characters.
15. [product/accounts.md, Rules, "An ordinary user can delete their own account"] A superuser can't delete their own account.
16. [product/accounts.md, Rules, "A superuser can list, create, change and delete accounts"] An email of another account is refused.
17. [product/accounts.md, Rules, "A new account made by a superuser is announced by email"] The password is sent in it as plain text.
18. [product/general.md, Rules, "Input that breaks a limit is refused"] A value that is missing, too short, too long or not an email address where one is asked for is refused with status 422.
19. [product/general.md, Rules, "A superuser manages the whole product"] What only a superuser may do is refused to everybody else.
20. [product/emails.md, Rules, "The server writes three kinds of email"] The announcement of a new account holds the email, the password and a link to the web app.
21. [product/operation.md, Rules, "Preparing the database creates the first superuser"] The configured email and password are used.
22. [product/accounts.md, Rules, "Anybody can create an account"] It takes an email, a password of 8 to 128 characters and optionally a full name.
23. [product/sign-in.md, Rules, "A failed sign-in doesn't say what was wrong"] An unknown email and a wrong password get the same answer.
24. [product/sign-in.md, Rules, "A superuser can see the recovery email of any account"] It is shown to the superuser instead of being sent, and its link works like a sent one.
25. [product/general.md, Rules, "Browsers may call the server from one other address only"] The configured address of the web app is the only other origin whose pages may call the server from a browser.
26. [product/items.md, Rules, "The list shows own items, and all items to a superuser"] For a superuser it says how many items there are in all.
27. [product/accounts.md, Rules, "An account has an email, a password and optionally a full name"] Email and full name have at most 255 characters.
28. [product/emails.md, Rules, "A superuser can send a test email to any address"] This takes [email set up](#email-is-set-up-with-a-mail-server-and-a-sender-address).
29. [product/accounts.md, Rules, "A superuser can list, create, change and delete accounts"] The list shows the number of all accounts, and the accounts in pages, 100 at a time unless asked otherwise.
30. [product/items.md, Rules, "The list shows own items, and all items to a superuser"] Items that have a creation time are listed newest first among each other.
31. [product/accounts.md, Rules, "An ordinary user can delete their own account"] Their [items](items.md) are deleted with it.
32. [product/emails.md, Rules, "The server writes three kinds of email"] The password recovery email holds the recovery link and says for how many hours it is valid.
33. [product/accounts.md, Rules, "Changing the own password needs the current one"] The new password has 8 to 128 characters and differs from the current one.
34. [product/accounts.md, Rules, "Anybody can create an account"] The new account is active and an ordinary user, and can sign in at once, without confirming the email.
35. [product/accounts.md, Rules, "An account has an email, a password and optionally a full name"] An account is shown without its password.
36. [product/accounts.md, Rules, "Users see and change their own account"] An ordinary user can't see or change other accounts.
37. [product/sign-in.md, Rules, "Anybody can ask for a password recovery email"] The link leads to the web app.
38. [product/operation.md, Rules, "Development mode lets anybody create accounts"] It exists only in development mode.
39. [product/sign-in.md, Rules, "A failed sign-in doesn't say what was wrong"] An inactive account is told that it is inactive, but only after the right password.
40. [product/items.md, Rules, "Owners and superusers work with an item"] A deleted item is gone for good.
41. [technical/general.md, Constraints, "Data is kept in PostgreSQL"] The connection is given as one URL.
42. [technical/general.md, Constraints, "It runs on FastAPI Cloud or on the operator's own server"] On an own server it runs with Docker Compose, and browsers are sent to HTTPS.
43. [technical/general.md, Decisions, "The database changes only through migrations"] Reason: existing data has to survive a new version.
44. [technical/general.md, Decisions, "Passwords are stored as Argon2 hashes"] Reason: nobody has to set a new password because the method changed.
45. [technical/general.md, Constraints, "Secrets and settings come from the environment"] Deployment secrets are not kept in the repository.
46. [technical/general.md, Decisions, "Emails are designed in React Email and sent from the exported files"] The files that the server sends are exported from `packages/react-email` and not edited by hand.
47. [technical/general.md, Decisions, "Emails are designed in React Email and sent from the exported files"] Reason: an edit would be lost with the next export.
48. [technical/general.md, Decisions, "One application serves the programming interface and the web app"] In a deployment both have the same address.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
