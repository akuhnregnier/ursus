The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/accounts/passwords.md, Rules, "A forgotten password is reset through a link sent by email"] An account that is switched off can't reset its password.
2. [product/accounts/passwords.md, Rules, "A forgotten password is reset through a link sent by email"] While the account has another email address, the link no longer changes its password.
3. [product/accounts/passwords.md, Rules, "A signed-in user can change their password"] The new one has to differ from it.
4. [product/operation/running.md, Rules, "Errors can be reported to Sentry"] This happens when a Sentry address is set and the server isn't in development mode.
5. [product/accounts/own-account.md, Rules, "Ordinary users can delete their own account"] Their items are deleted with it, for good.
6. [product/accounts/sign-up-and-sign-in.md, Rules, "Signing in takes email address and password"] A wrong password and an unknown address get the same message.
7. [product/accounts/own-account.md, Rules, "Users can change their own name and email address"] Users can't change their own rights or switch their account on or off this way.
8. [product/accounts/administration.md, Rules, "A new account's owner is told by email"] This happens when an administrator creates the account and the server is set up to send email.
9. [product/operation/running.md, Rules, "In development mode anybody can create accounts directly"] Outside development mode this way doesn't exist.
10. [product/general.md, Rules, "There are ordinary users and administrators"] What only an administrator may do is refused to everybody else.
11. [product/accounts/administration.md, Rules, "Only administrators manage other accounts"] An ordinary user can look up only their own account, and asking for any other is refused whether it exists or not.
12. [product/general.md, Rules, "Changes to an account count at once"] Switching an account off, or giving or taking administrator rights, applies from the next request, also for tokens that were issued before.
13. [product/accounts/sign-up-and-sign-in.md, Rules, "Signing in takes email address and password"] An account that is switched off can't sign in, and is told that it is inactive only after the right password.
14. [product/items/items.md, Rules, "The list shows the newest first"] An item from before creation times were recorded has none and comes before the others.
15. [product/operation/running.md, Rules, "Email is optional"] The server sends email only if a mail server and a sender address are set.
16. [product/accounts/passwords.md, Rules, "A forgotten password is reset through a link sent by email"] The link leads to the reset page of the web app.
17. [product/general.md, Rules, "Using an account needs a sign-in token"] The token of an account that is switched off is refused with status 400.
18. [product/accounts/administration.md, Rules, "Only administrators manage other accounts"] An address that another account has is refused.
19. [product/operation/running.md, Rules, "An administrator can send a test email"] It goes to any address they name, when the server is set up to send email.
20. [product/accounts/passwords.md, Rules, "A signed-in user can change their password"] The current password has to be given.
21. [product/accounts/passwords.md, Rules, "A forgotten password is reset through a link sent by email"] It works for 48 hours, unless whoever runs the server sets another time, and the email says how long.
22. [product/items/items.md, Rules, "An ordinary user's list shows their own items"] An administrator's list shows everybody's items, and says how many there are in all.
23. [product/accounts/general.md, Rules, "An account is known by its email address"] An address has at most 255 characters.
24. [product/accounts/own-account.md, Rules, "Users can change their own name and email address"] An address that another account has is refused.
25. [product/accounts/administration.md, Rules, "Only administrators manage other accounts"] They can set name, email address, password, administrator rights and whether an account is switched on.
26. [product/accounts/administration.md, Rules, "The list of users shows the newest first"] An account from before creation times were recorded has none and comes before the others.
27. [product/operation/running.md, Rules, "Preparing the database creates the first administrator"] If an account with that address exists already, it is left as it is.
28. [product/accounts/sign-up-and-sign-in.md, Rules, "Anybody can sign up"] A new account made this way is switched on and is an ordinary user.
29. [product/accounts/administration.md, Rules, "A new account's owner is told by email"] The email contains the address, the password and a link to the web app.
30. [product/accounts/sign-up-and-sign-in.md, Rules, "A sign-in token expires after 8 days"] Whoever runs the server can set another duration.
31. [product/general.md, Rules, "Using an account needs a sign-in token"] A token that is forged or has expired is refused with status 403.
32. [product/accounts/general.md, Rules, "Passwords for new accounts, own changes and resets have 8 to 128 characters"] This applies when somebody signs up, changes their own password or resets it, and when an administrator creates an account.
33. [product/operation/running.md, Rules, "In development mode anybody can create accounts directly"] This needs no sign-in, and neither the length of the password nor the form of the address is checked.
34. [product/items/items.md, Rules, "A new item belongs to whoever creates it"] Nobody can create an item for somebody else.
35. [product/accounts/passwords.md, Rules, "Asking for a link doesn't tell whether the address has an account"] The answer doesn't confirm that an email was delivered.
36. [product/accounts/administration.md, Rules, "Only administrators manage other accounts"] They can list, look up, create, change and delete accounts.
37. [product/general.md, Rules, "There are ordinary users and administrators"] Every account is one of the two.
38. [product/items/items.md, Rules, "Only the owner or an administrator changes or deletes an item"] A change touches only what is sent, and the owner stays the same.
39. [product/accounts/own-account.md, Rules, "Users can change their own name and email address"] A new address takes effect at once, without confirmation.
40. [product/accounts/own-account.md, Rules, "Ordinary users can delete their own account"] An administrator can't delete their own account.
41. [technical/general.md, Constraints, "It runs on FastAPI Cloud or on one's own server with Docker Compose"] On one's own server it is reached over HTTPS under one domain.
42. [technical/data-and-security.md, Decisions, "Sign-in and reset links are signed tokens that the server doesn't store"] Changing the signing key ends every sign-in and every open reset link.
43. [technical/general.md, Constraints, "One server delivers the programming interface and the web app"] From a browser, the only other web address that is let in is the configured address of the web app.
44. [technical/general.md, Decisions, "Emails are generated from React Email sources"] The files the server sends are not edited by hand.
45. [technical/general.md, Constraints, "Data is kept in PostgreSQL"] The database address may be written the way hosting providers usually give it.
46. [technical/data-and-security.md, Decisions, "Passwords are stored as Argon2 hashes"] Older bcrypt hashes are still accepted and are replaced at the next sign-in.
47. [technical/general.md, Constraints, "One server delivers the programming interface and the web app"] Both are reached under the same address, the interface under the path /api/v1.
48. [technical/general.md, Constraints, "No placeholder secrets outside development"] A server that isn't in development mode doesn't start while the signing key, the database password or the first administrator's password is "changethis".

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
