The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/accounts.md, Rules, "Deactivated accounts are shut out"] A deactivated account can't sign in, use an earlier sign-in, or reset its password.
2. [product/operation.md, Rules, "Email needs a mail server and a sender"] The sender's name is the project name by default.
3. [product/operation.md, Rules, "Other websites can't read the server's answers"] A browser lets a page from another address read the server's answers only if that address is the configured address of the web app.
4. [product/accounts.md, Rules, "Users can delete their own account"] A user who is not an admin can delete their account.
5. [product/general.md, Rules, "The web app and the API share one address"] The server delivers the web app and, below `/api/v1`, the API at the same address.
6. [product/accounts.md, Rules, "Only admins see and manage other accounts"] Only an admin can list accounts, and view, change or delete another account.
7. [product/sign-in.md, Rules, "A failed sign-in doesn't say what was wrong"] An unknown address and a wrong password get the same answer.
8. [product/operation.md, Rules, "Errors can be reported to Sentry"] If a Sentry address is configured, the server reports errors and performance data there, except in development.
9. [product/general.md, Rules, "Lists come in pieces"] A list of items or accounts returns at most 100 entries unless the caller asks for another number.
10. [product/sign-in.md, Rules, "Changing the password needs the current one"] A signed-in user gives the current password, and the new one has to differ from it.
11. [product/sign-in.md, Rules, "Password recovery doesn't say who has an account"] With email set up, the answer to a recovery request reads the same whether or not an account has that address.
12. [product/sign-in.md, Rules, "A chosen password has 8 to 128 characters"] This holds when a person signs up, changes or resets their password, and when an admin creates an account.
13. [product/accounts.md, Rules, "Users manage their own account"] A signed-in user can see their account and change its name and email address.
14. [product/items.md, Rules, "Only the owner or an admin changes or deletes an item"] A change replaces only what was sent.
15. [product/accounts.md, Rules, "Anyone can create an account"] The account is active at once, is not an admin, and its email address is not confirmed.
16. [product/items.md, Rules, "An item has a title and may have a description"] The title has 1 to 255 characters, the description at most 255.
17. [product/accounts.md, Rules, "An address can't be taken twice"] The refusal says that the address is in use.
18. [product/sign-in.md, Rules, "People sign in with email address and password"] Other programs can sign in the same way and use the API with the access they get.
19. [product/general.md, Rules, "Lists show the newest first"] Entries with a recorded creation time are ordered from newest to oldest.
20. [product/items.md, Rules, "Users list their own items, admins list all"] The list of an admin holds everybody's items and says how many there are in total.
21. [product/accounts.md, Rules, "New users are told about their account"] When an admin creates an account and email is set up, the new user is sent an email with their sign-in details and a link to the web app.
22. [product/operation.md, Rules, "Other systems can ask whether the server runs"] A health check answers without sign-in while the server runs.
23. [product/accounts.md, Rules, "Deleting an account removes its items"] The items are removed for good together with the account.
24. [product/accounts.md, Rules, "Anyone can create an account"] No invitation or approval is needed.
25. [product/accounts.md, Rules, "An address can't be taken twice"] Signing up, creating an account as an admin, or changing an address is refused if another account has exactly that address.
26. [product/operation.md, Rules, "Placeholder secrets are refused"] Outside development the server does not start while the signing key, the database password or the first admin's password is `changethis`.
27. [product/operation.md, Rules, "Email needs a mail server and a sender"] Email is set up when both a mail server and a sender address are configured.
28. [product/operation.md, Rules, "The API describes itself"] The API description and its interactive documentation pages are open to anyone, also outside development.
29. [product/accounts.md, Rules, "Only admins see and manage other accounts"] Only an admin can deactivate an account or make it an admin.
30. [product/sign-in.md, Rules, "A sign-in lasts eight days"] This is the default; after that the person signs in again.
31. [product/items.md, Rules, "Items need a sign-in"] Nobody can list, view, create, change or delete items without signing in.
32. [product/operation.md, Rules, "Development has an open way to create accounts"] Only in development, anyone who reaches the server can create an account through a separate private address, without sign-in.
33. [product/accounts.md, Rules, "Admins can't delete themselves"] An admin can't delete their own account.
34. [product/operation.md, Rules, "Placeholder secrets are refused"] In development it only warns.
35. [product/general.md, Rules, "Lists come in pieces"] The caller can also say how many entries to skip.
36. [product/sign-in.md, Rules, "A forgotten password is reset by email"] With email set up, whoever enters the address of an account has a link sent to it, which opens the web app to choose a new password.
37. [product/operation.md, Rules, "A new installation has a first admin"] The setup step creates an admin account with the configured address and password on a new installation.
38. [product/sign-in.md, Rules, "A sign-in lasts eight days"] It stops working earlier when the account is deactivated or deleted.
39. [product/items.md, Rules, "Only the owner or an admin changes or deletes an item"] A deleted item is gone for good.
40. [product/operation.md, Rules, "Admins can send a test email"] With email set up, an admin can have the server send a test email to any address.
41. [technical/general.md, Constraints, "Settings come from outside the code"] Secrets of a deployment are not stored in the repository.
42. [technical/general.md, Decisions, "Passwords are stored as Argon2 hashes"] Reason: moving to the newer method without making anybody reset a password.
43. [technical/general.md, Decisions, "The server delivers the web app"] The built web app is part of the server, not a service of its own.
44. [technical/general.md, Decisions, "Email layouts are generated"] The HTML that the server sends is built from the React Email components in `packages/react-email` and is not edited by hand.
45. [technical/general.md, Decisions, "Records are identified by random UUIDs"] Reason: identifiers that others can't guess or count.
46. [technical/general.md, Constraints, "Data lives in PostgreSQL"] The server works with a PostgreSQL database that is given to it by its connection address.
47. [technical/general.md, Decisions, "A sign-in is a signed token that the server does not store"] Reason: any server process can check it with the signing key alone.
48. [technical/general.md, Decisions, "The database structure changes only through migrations"] Reason: existing installations keep their data when the structure changes.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
