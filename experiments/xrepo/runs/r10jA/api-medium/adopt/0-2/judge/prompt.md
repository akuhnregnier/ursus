The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/sign-in.md, Rules, "Asking for password recovery doesn't say whether the address has an account"] Only an address with an account gets an email.
2. [product/general.md, Rules, "A refusal tells programs what kind it is"] A missing item is "not found" (404), and so is a missing account when an administrator asks for it.
3. [product/operation.md, Rules, "Preparing the server updates the database and makes the first administrator"] If an account with that address exists, it is left as it is.
4. [product/accounts.md, Rules, "Administrators manage all accounts"] They can list, read, create, change and delete accounts.
5. [product/items.md, Rules, "Only the owner or an administrator can change or delete an item"] Deleting it removes it for good.
6. [product/sign-in.md, Rules, "The recovery email holds a link to choose a new password"] The link leads to the web app and by default works for 48 hours.
7. [product/operation.md, Rules, "A new version keeps the stored accounts and items"] Preparing the server brings an existing database up to date.
8. [product/operation.md, Rules, "Development mode can create accounts without signing in"] Only in development mode, anyone can create an ordinary account through a separate address, for tests.
9. [product/operation.md, Rules, "Errors are reported to Sentry only if set up"] This needs a Sentry address, and never happens in development mode.
10. [product/emails.md, Rules, "An administrator can send a test email"] It goes to any address the administrator names.
11. [product/emails.md, Rules, "A new account made by an administrator gets a welcome email"] People who sign up themselves get no email.
12. [product/emails.md, Rules, "An administrator can look at an account's recovery email"] The answer is meant to show the email, with a working recovery link, instead of sending it.
13. [product/accounts.md, Rules, "Users can delete their own account"] An administrator can't delete their own account.
14. [product/accounts.md, Rules, "An email address belongs to one account only"] Signing up, creating an account or changing an address to one that another account has is refused.
15. [product/accounts.md, Rules, "Users see and change their own account"] They can't change whether their account is active or an administrator.
16. [product/emails.md, Rules, "Email is optional"] By default the sender name is the project's name.
17. [product/operation.md, Rules, "The server refuses to start with the sample secrets"] This holds for the signing key, the database password and the first administrator's password while they are still "changethis".
18. [product/accounts.md, Rules, "Account details never include the password"] What the server tells about an account holds neither the password nor its stored form.
19. [product/operation.md, Rules, "Preparing the server updates the database and makes the first administrator"] The password has to have 8 to 128 characters.
20. [product/general.md, Rules, "Lists come newest first and in pages"] The caller can skip entries and set how many to get; without saying, it gets 100.
21. [product/general.md, Rules, "Lists come newest first and in pages"] The list also gives a total count.
22. [product/accounts.md, Rules, "Names and addresses have at most 255 characters"] The address has to have the form of an email address.
23. [product/sign-in.md, Rules, "The recovery email holds a link to choose a new password"] A damaged or expired link is refused, as is a link for an address that no account has.
24. [product/accounts.md, Rules, "Administrators manage all accounts"] Deleting an account removes its items too.
25. [product/sign-in.md, Rules, "Changing your own password needs the current one"] The new password has to differ from the current one.
26. [product/general.md, Rules, "A refusal tells programs what kind it is"] A valid sign-in of an account that was deleted is "not found" too.
27. [product/accounts.md, Rules, "Anyone can sign up"] The new account is an active, ordinary user at once, without confirming the address.
28. [product/items.md, Rules, "Only the owner or an administrator can change or delete an item"] Changing an item changes only what is sent.
29. [product/sign-in.md, Rules, "The recovery email holds a link to choose a new password"] A deactivated account can't use it.
30. [product/operation.md, Rules, "Other websites can't use the server from a browser"] A browser lets only the configured web app address, besides the server's own, read its answers.
31. [product/items.md, Rules, "A user's list holds only their own items"] An administrator's list holds everybody's items, and its total counts all of them.
32. [product/general.md, Rules, "Lists come newest first and in pages"] A list of accounts or items starts with the newest, as far as their creation dates are known.
33. [product/general.md, Rules, "A refusal tells programs what kind it is"] A valid sign-in of a deactivated account is a "bad request" (400).
34. [product/operation.md, Rules, "The description of the programming interface is public"] Interactive pages that show it are open to anyone.
35. [product/items.md, Rules, "A new item belongs to the account that creates it"] Nobody can create an item for somebody else or give an item to another account.
36. [product/emails.md, Rules, "A new account made by an administrator gets a welcome email"] It goes out if email is set up, and holds the address, the password and a link to the web app.
37. [product/accounts.md, Rules, "Administrators manage all accounts"] They can set another account's password, make it an administrator and deactivate it.
38. [product/emails.md, Rules, "Email is optional"] It is set up when the server has a mail server and a sender address.
39. [product/operation.md, Rules, "The server refuses to start with the sample secrets"] In development mode it only warns.
40. [product/general.md, Rules, "Only signing up, signing in and recovering a password are open to anyone"] The health check, the description of the programming interface and the web app are open to anyone too.
41. [technical/general.md, Constraints, "The programming interface lives under /api/v1"] Programs that use the server rely on these addresses.
42. [technical/general.md, Constraints, "The programming interface lives under /api/v1"] The web app and the server share one address.
43. [technical/general.md, Constraints, "Data is kept in PostgreSQL"] Any provider of a PostgreSQL database will do.
44. [technical/sign-in.md, Decisions, "Sign-in checks a password even for an unknown address"] Reason: the time of the answer shouldn't tell whether an account exists.
45. [technical/sign-in.md, Decisions, "Passwords are stored as Argon2 hashes, and bcrypt hashes still work"] Reason: accounts from earlier versions keep their passwords.
46. [technical/general.md, Decisions, "Changes to the database structure are migrations"] Reason: existing installations keep their data.
47. [technical/emails.md, Decisions, "The email layouts are generated from React Email sources"] Reason: the next export would overwrite the edit.
48. [technical/general.md, Constraints, "It can be deployed to FastAPI Cloud or with Docker Compose on an own server"] On an own server, visitors reach it over HTTPS with automatically obtained certificates.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
