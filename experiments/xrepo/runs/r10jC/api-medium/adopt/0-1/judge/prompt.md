The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/accounts.md, Rules, "The list of accounts is shown newest first"] Among accounts whose time of creation is recorded, the newest comes first.
2. [product/accounts.md, Rules, "The list of accounts is shown newest first"] The list gives 100 accounts unless another number is asked for, can start further down, and tells how many accounts there are in all.
3. [product/accounts.md, Rules, "An email address belongs to one account"] Creating a second account with it is refused, and so is changing another account to it.
4. [product/operation.md, Rules, "Development has a shortcut for creating accounts"] In development mode, anyone can create an account without signing in and without the usual checks.
5. [product/items.md, Rules, "Only the owner or a superuser changes or deletes an item"] A change touches only what is sent, and the description can be emptied.
6. [product/accounts.md, Rules, "Regular users manage only their own account"] They can see it, change its name and email address, change its password and delete it.
7. [product/operation.md, Rules, "Email is optional"] Email is set up when a mail server and a sender address are configured.
8. [product/accounts.md, Rules, "Anyone can create an account"] It needs an email address and a password, and may have a name.
9. [product/operation.md, Rules, "Email is optional"] Without it, superusers can still create accounts, and no welcome message is sent.
10. [product/operation.md, Rules, "Setting up creates the first superuser"] The setup step run at each deployment creates a superuser with the configured email address and password, if no account has that address.
11. [product/operation.md, Rules, "Superusers can send a test email"] When email is set up, it goes to any address they name.
12. [product/operation.md, Rules, "Setting up creates the first superuser"] An account that already has the address is left as it is.
13. [product/items.md, Rules, "An item has a title and may have a description"] The title has 1 to 255 characters, the description at most 255.
14. [product/general.md, Rules, "Using the product needs a signed-in account"] In development, creating accounts through the development shortcut is open too.
15. [product/accounts.md, Rules, "Deleting an account deletes its items"] Both are removed for good.
16. [product/general.md, Rules, "Using the product needs a signed-in account"] Open to everybody are: creating one's own account, signing in, asking for and using a password reset link, the check whether the server is up, the description of the programming interface, and the pages of the web app itself.
17. [product/operation.md, Rules, "Development has a shortcut for creating accounts"] Outside development mode the shortcut doesn't exist.
18. [product/accounts.md, Rules, "Anyone can create an account"] The address is not confirmed.
19. [product/items.md, Rules, "An item belongs to whoever created it"] The owner stays the same, also when a superuser changes the item.
20. [product/general.md, Rules, "There are users and superusers"] Superusers manage accounts and may see, change and delete what others own.
21. [product/accounts.md, Rules, "Changing one's own password needs the current one"] The new password has to differ from it.
22. [product/sign-in.md, Rules, "A failed sign-in doesn't tell which part was wrong"] An unknown email address and a wrong password get the same answer.
23. [product/general.md, Rules, "Other programs use the same interface as the web app"] Its description and its interactive documentation pages are public, also in a deployment.
24. [product/general.md, Rules, "There are users and superusers"] Every account is either a regular user or a superuser.
25. [product/operation.md, Rules, "The example secret is refused outside development"] The server doesn't start if the signing key, the database password or the first superuser's password is still `changethis`.
26. [product/accounts.md, Rules, "A superuser's new account is announced by email"] When email is set up and a superuser creates an account, its address gets a welcome message with the email address, the password in readable form and a link to the web app.
27. [product/accounts.md, Rules, "Regular users manage only their own account"] A change of name or email address needs neither the password nor a confirmation.
28. [product/sign-in.md, Rules, "A forgotten password is reset through a link by email"] When email is set up, asking for a link gets the same answer for every address, and a registered address receives the link.
29. [product/operation.md, Rules, "The example secret is refused outside development"] In development it only warns.
30. [product/general.md, Rules, "Other programs use the same interface as the web app"] Everything the server offers for accounts, sign-in and items is reachable below the address `/api/v1`.
31. [product/accounts.md, Rules, "Regular users manage only their own account"] They can't make themselves a superuser or change whether the account is active.
32. [product/items.md, Rules, "The list of items holds one's own"] For a superuser it also tells how many items there are in all.
33. [product/accounts.md, Rules, "Anyone can create an account"] The new account is active and is not a superuser.
34. [product/general.md, Rules, "Browsers admit only the web app's address"] A web page from another address than the server's own can read the server's answers only if it comes from the configured address of the web app.
35. [product/items.md, Rules, "The list of items holds one's own"] A user's list holds only their own items, a superuser's holds everybody's.
36. [product/accounts.md, Rules, "Superusers manage all accounts"] They can list, see, create, change and delete accounts, set a new password, and decide whether an account is active or a superuser.
37. [product/sign-in.md, Rules, "A deactivated account is shut out at once"] It can't sign in, its running sign-ins are refused, and its password can't be reset.
38. [product/sign-in.md, Rules, "Users sign in with email address and password"] A sign-in lasts 8 days, unless the installation sets another time.
39. [product/operation.md, Rules, "Anyone can check whether the server is up"] The answer doesn't say whether the database can be reached.
40. [product/accounts.md, Rules, "Passwords have 8 to 128 characters"] This holds when somebody creates their own account, when a superuser creates one, and when a password is changed by its owner or reset.
41. [technical/sign-in.md, Decisions, "Passwords are stored as Argon2 hashes"] Older bcrypt hashes are still accepted and replaced at the next sign-in.
42. [technical/general.md, Decisions, "The database is changed only through migrations"] Reason: installations that hold data can be brought to the new version.
43. [technical/email.md, Decisions, "Email layouts are written with React Email"] Reason: the layouts share their parts and can be previewed, and a manual edit would be lost at the next generation.
44. [technical/sign-in.md, Decisions, "Passwords are stored as Argon2 hashes"] Reason: accounts made with the earlier method keep working.
45. [technical/email.md, Decisions, "Email layouts are written with React Email"] The HTML that the server sends is generated from them and not edited by hand.
46. [technical/sign-in.md, Decisions, "Sign-ins are signed tokens that the server doesn't store"] Reason: any server process can check them without a shared list of sessions.
47. [technical/general.md, Constraints, "It runs on FastAPI Cloud and on one's own server"] On one's own server it runs with Docker Compose and is reached over HTTPS.
48. [technical/general.md, Decisions, "Accounts and items are identified by random UUIDs"] Reason: they can't be guessed or counted.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
