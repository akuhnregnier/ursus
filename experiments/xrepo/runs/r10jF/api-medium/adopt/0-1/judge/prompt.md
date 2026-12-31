The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/general.md, Rules, "A deactivated account can do nothing that needs a sign-in"] It can't sign in, and sign-ins it already has stop working at once.
2. [product/accounts/password-recovery.md, Rules, "Where email is set up, a recovery link is sent on request"] The link leads to the web app, at the address set for it.
3. [product/administration/users.md, Rules, "Administrators see all accounts"] The list also says how many there are.
4. [product/general.md, Rules, "A deactivated account can do nothing that needs a sign-in"] It can't set a new password through a recovery link.
5. [product/administration/users.md, Rules, "Administrators can delete any other account"] Administrators can't delete their own account.
6. [product/general.md, Rules, "Lists show newer entries first, 100 at a time"] This holds for the list of items and the list of accounts.
7. [product/items/items.md, Rules, "Only the owner or an administrator can change or delete an item"] A deleted item is gone for good.
8. [product/operation/setup.md, Rules, "On one's own server, the database can be administered in a browser"] The Docker Compose deployment publishes an administration page at the subdomain "adminer", which asks for the database's sign-in.
9. [product/accounts/password-recovery.md, Rules, "Where email is set up, the answer doesn't say whether the address has an account"] A registered and an unknown address get the same message.
10. [product/administration/users.md, Rules, "Administrators can change any account"] They can change address, name and password, activate or deactivate it, and give or take administrator rights.
11. [product/administration/users.md, Rules, "Administrators can see the recovery email for any account"] It contains a working recovery link, and nothing is sent.
12. [product/accounts/signing-in.md, Rules, "Anybody can create an account"] It takes an email address and a password, and optionally a name.
13. [product/operation/email.md, Rules, "Email is on when a mail server and a sender address are configured"] Without them the product runs, and accounts can still be created.
14. [product/operation/setup.md, Rules, "Unchanged example secrets are refused outside development mode"] In development mode they only warn.
15. [product/accounts/password-recovery.md, Rules, "A recovery link expires after 48 hours"] The email says how long the link works.
16. [product/administration/users.md, Rules, "Administrators create accounts"] They choose address, password and name, and whether the account is active and an administrator.
17. [product/accounts/signing-in.md, Rules, "A sign-in lasts 8 days"] After that the user signs in again.
18. [product/administration/users.md, Rules, "Administrators can send a test email"] Where email is set up, it goes to any address they give, to try out the setup.
19. [product/general.md, Rules, "A newly chosen password has 8 to 128 characters"] This holds when somebody signs up, when an administrator creates an account, when users change their own password and when a password is set through a recovery link.
20. [product/accounts/own-account.md, Rules, "Users can change their own name and email address"] A new address needs no confirmation.
21. [product/items/items.md, Rules, "Any signed-in user can create items"] An item has a title, which can't be empty, and optionally a description.
22. [product/items/items.md, Rules, "Only the owner or an administrator can change or delete an item"] A change leaves alone what it doesn't mention.
23. [product/accounts/password-recovery.md, Rules, "Where email is set up, a recovery link is sent on request"] Anybody can ask for one by giving an email address.
24. [product/general.md, Rules, "Names, addresses and titles have at most 255 characters"] This holds for email addresses, people's names, item titles and item descriptions.
25. [product/general.md, Rules, "Programs reach the server under /api/v1"] The web app and other programs use the same interface.
26. [product/operation/setup.md, Rules, "Preparing an installation creates the first administrator"] If an account with that address exists already, it is left as it is.
27. [product/accounts/own-account.md, Rules, "Users can change their own name and email address"] Users can't make themselves administrators or change whether their account is active this way.
28. [product/operation/setup.md, Rules, "Anybody can read the description of the interface"] This includes the interactive documentation pages.
29. [product/accounts/password-recovery.md, Rules, "A recovery link expires after 48 hours"] Whoever has the link can set a new password without signing in.
30. [product/operation/setup.md, Rules, "Browser pages from elsewhere are kept out"] Of the pages that come from another address than the server's own, a browser lets only those of the configured web app read the server's answers.
31. [product/operation/setup.md, Rules, "Anybody can ask whether the server is running"] The answer doesn't say whether the database can be reached.
32. [product/general.md, Rules, "Lists show newer entries first, 100 at a time"] Whoever asks can skip entries and ask for another number of them.
33. [product/general.md, Rules, "Programs reach the server under /api/v1"] Signing in there follows the usual OAuth2 form with a user name, which is the email address, and a password.
34. [product/accounts/signing-in.md, Rules, "A failed sign-in doesn't say which part was wrong"] An unknown address and a wrong password get the same answer.
35. [product/administration/users.md, Rules, "Only administrators manage other accounts"] Taking away somebody's administrator rights takes effect at once.
36. [product/administration/users.md, Rules, "A new user is sent the password by email"] The email contains the address, the password and a link to the web app.
37. [product/accounts/own-account.md, Rules, "Users who aren't administrators can delete their account"] Their items are deleted with it, for good.
38. [product/administration/users.md, Rules, "Only administrators manage other accounts"] Other users can't list, create, change or delete accounts, and can't look up anybody else's.
39. [product/items/items.md, Rules, "Any signed-in user can create items"] It belongs to whoever created it, and its owner can't be changed.
40. [product/items/items.md, Rules, "A user's list holds only their own items"] The list of an administrator holds everybody's items.
41. [technical/data.md, Decisions, "The database is changed only by migrations"] Reason: existing installations keep their data when they are updated.
42. [technical/email.md, Decisions, "Email layouts are written with React Email"] Reason: a change made by hand is lost at the next export.
43. [technical/accounts.md, Decisions, "Passwords are stored as Argon2 hashes"] Reason: existing users keep their passwords while the protection gets stronger.
44. [technical/accounts.md, Decisions, "Sign-ins are signed tokens that the server doesn't store"] Every request that needs a sign-in looks up the account again, so deactivating or deleting it counts at once.
45. [technical/accounts.md, Decisions, "Sign-ins are signed tokens that the server doesn't store"] Reason: the server keeps no session state.
46. [technical/general.md, Constraints, "Settings come from the environment"] Secrets of a deployment are not stored in the repository.
47. [technical/email.md, Decisions, "Email layouts are written with React Email"] The files that the server sends are generated from them and are not edited by hand.
48. [technical/data.md, Decisions, "The database is changed only by migrations"] Every change to what is stored comes with a migration that the setup command applies.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
