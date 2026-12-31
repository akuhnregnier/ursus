The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/operation/operation.md, Rules, "Web pages elsewhere can't read what the server answers"] A browser lets a page from another origin read answers only if that origin is the configured address of the web app.
2. [product/accounts/sign-in.md, Rules, "Signing in takes the address and the password"] A wrong password and an unknown address get the same answer.
3. [product/accounts/managing.md, Rules, "Deleting an account deletes its items"] This is so whether users delete themselves or a superuser does it.
4. [product/operation/operation.md, Rules, "Superusers can send a test e-mail"] The answer doesn't prove that the e-mail arrived.
5. [product/items/items.md, Rules, "An item belongs to whoever created it"] No change of an item gives it to somebody else.
6. [product/accounts/general.md, Rules, "The usual ways of setting a password ask for 8 to 128 characters"] This holds when somebody signs up, when a superuser creates an account, when users change their own password and when they reset it.
7. [product/general.md, Rules, "Long lists come in pages"] A list of accounts or items returns at most 100 entries unless the caller asks for another number.
8. [product/operation/operation.md, Rules, "Errors can be reported to Sentry"] This happens only if the operator configures it, and never in development mode.
9. [product/accounts/managing.md, Rules, "A superuser can't delete their own account"] This holds for as long as they are a superuser.
10. [product/operation/operation.md, Rules, "Development mode lets anybody create accounts"] A deployed server has it off unless the operator switches it on, and the local development settings switch it on.
11. [product/accounts/managing.md, Rules, "Users can edit and delete their own account"] A user who is not a superuser can delete their account.
12. [product/operation/operation.md, Rules, "The server refuses default secrets outside development"] In development mode it only warns.
13. [product/general.md, Rules, "Accounts and items need a sign-in"] Looking up the description of the programming interface needs no sign-in either.
14. [product/general.md, Rules, "Accounts and items need a sign-in"] A server in development mode also lets them create accounts in a second way.
15. [product/accounts/sign-in.md, Rules, "Signing in takes the address and the password"] A deactivated account with the right password is told that it is inactive.
16. [product/accounts/managing.md, Rules, "The first superuser is created when the server is set up"] The operator names the address and password.
17. [product/accounts/managing.md, Rules, "Only superusers manage other accounts"] An address that belongs to another account is refused.
18. [product/accounts/general.md, Rules, "An account is known by its e-mail address"] An address and a full name have at most 255 characters each, and the full name may be left out.
19. [product/accounts/managing.md, Rules, "Only superusers manage other accounts"] They set the address, full name, password, and whether the account is active and a superuser.
20. [product/operation/operation.md, Rules, "Anybody can ask whether the server is up"] The answer says that the server responds, not that the database or e-mail works.
21. [product/accounts/managing.md, Rules, "Only superusers manage other accounts"] They can list all accounts, look any of them up, create, change and delete them.
22. [product/accounts/managing.md, Rules, "Anybody can sign up"] The address is not checked by sending an e-mail to it.
23. [product/accounts/general.md, Rules, "An account is known by its e-mail address"] No two accounts have exactly the same address.
24. [product/general.md, Rules, "Long lists come in pages"] Among entries whose creation time is known, the newest comes first.
25. [product/general.md, Rules, "There are users and superusers"] Every other user manages their own account and their own items.
26. [product/operation/operation.md, Rules, "Superusers can send a test e-mail"] If the server can send e-mail, it goes to any address they name.
27. [product/accounts/managing.md, Rules, "Users can edit and delete their own account"] An address that belongs to another account is refused.
28. [product/general.md, Rules, "Accounts and items need a sign-in"] Without signing in, somebody can only sign up, sign in, ask for a password reset, set a new password with a reset link and ask whether the server is up.
29. [product/general.md, Rules, "There are users and superusers"] A superuser is an administrator: they manage all accounts and can list, change and delete everybody's items.
30. [product/items/items.md, Rules, "Only the owner and superusers can change or delete an item"] A deleted item is gone for good.
31. [product/general.md, Rules, "Long lists come in pages"] The caller can skip entries to get the following ones.
32. [product/accounts/sign-in.md, Rules, "A sign-in lasts 8 days"] After that the user has to sign in again.
33. [product/accounts/managing.md, Rules, "Users can edit and delete their own account"] They can see it and change its address and full name, but not whether it is active or a superuser.
34. [product/accounts/passwords.md, Rules, "A forgotten password is reset by e-mail"] An account with that address is sent an e-mail with a link to the web app, where a new password can be set.
35. [product/operation/operation.md, Rules, "The server refuses default secrets outside development"] It doesn't start if the signing key, the database password or the first superuser's password is `changethis`.
36. [product/accounts/passwords.md, Rules, "Changing your own password needs the current one"] The new password has to differ from the current one.
37. [product/accounts/managing.md, Rules, "A new account made by a superuser is announced by e-mail"] If the server can send e-mail, the person is sent one with their address, their password and a link to the web app.
38. [product/accounts/managing.md, Rules, "Only superusers manage other accounts"] Looking up any other is refused in the same way whether or not it exists.
39. [product/accounts/managing.md, Rules, "The first superuser is created when the server is set up"] If an account with that address exists already, setting up again leaves it as it is.
40. [product/items/items.md, Rules, "An item has a title and may have a description"] The title has 1 to 255 characters, the description at most 255.
41. [technical/general.md, Constraints, "Data is kept in PostgreSQL"] The operator gives its address, which may come from a hosting provider.
42. [technical/security.md, Decisions, "Sign-ins are signed tokens that the server doesn't store"] Reason: any server process can check them with the signing key alone.
43. [technical/general.md, Decisions, "Changes to the database layout are migrations"] Reason: an existing installation is upgraded and keeps its data.
44. [technical/general.md, Decisions, "Accounts and items are identified by random UUIDs"] Reason: identifiers that can't be guessed or counted.
45. [technical/security.md, Decisions, "New passwords are stored as Argon2 hashes"] Reason: Argon2 is the stronger method, and nobody has to reset a password for the change.
46. [technical/general.md, Constraints, "It runs on FastAPI Cloud and with Docker Compose on one's own server"] In both, the database is brought up to date before the new version starts.
47. [technical/general.md, Constraints, "Settings come from the environment"] A local `.env` file supplies defaults for development and holds no secrets of a deployment.
48. [technical/security.md, Decisions, "Sign-ins are signed tokens that the server doesn't store"] The account is still looked up on every request.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
