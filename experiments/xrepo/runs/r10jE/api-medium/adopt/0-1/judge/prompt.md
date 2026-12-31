The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/general.md, Rules, "Lists show the newest first, a part at a time"] Lists of accounts and of items put the newest first, among the entries whose creation time is recorded.
2. [product/emails.md, Rules, "Email is optional"] By default the sender name is the project name.
3. [product/accounts.md, Rules, "The first administrator comes from the settings"] A configured password that doesn't have 8 to 128 characters makes the preparation fail.
4. [product/accounts.md, Rules, "Administrators manage all accounts"] They can also see the password reset email of any account, with a working link in it.
5. [product/general.md, Rules, "There are two kinds of account"] An account is either an ordinary user or an administrator.
6. [product/items.md, Rules, "The list of items depends on who asks"] An ordinary user's list holds only their own items.
7. [product/accounts.md, Rules, "Administrators manage all accounts"] Changing covers email address, name, password, being active and being an administrator.
8. [product/sign-in.md, Rules, "A signed-in person can change their password"] Administrators can also set their own password through account management, without these two conditions.
9. [product/sign-in.md, Rules, "A forgotten password is reset through an emailed link"] When email is set up, the answer is the same whether or not the address has an account.
10. [product/operation.md, Rules, "Development mode lets anybody create accounts"] Development mode is on only where a setting says so, and the repository's `.env` file says so for whatever is run from a copy of the repository.
11. [product/accounts.md, Rules, "The first administrator comes from the settings"] An account that already has this address is left as it is.
12. [product/accounts.md, Rules, "People see and change their own account"] They can change their name and email address, and the new address counts at once, without a password or a confirmation.
13. [product/operation.md, Rules, "It refuses to start with the placeholder secrets"] In development mode it only warns.
14. [product/emails.md, Rules, "Email is optional"] It is on when a mail server and a sender address are set.
15. [product/emails.md, Rules, "A person whose account an administrator creates gets their credentials by email"] Signing up oneself sends no message.
16. [product/sign-in.md, Rules, "A forgotten password is reset through an emailed link"] Anybody can ask for a link by giving an email address that contains no slash.
17. [product/operation.md, Rules, "Browsers let only the own web app use the API"] A page from another address than the server's own can read the API's answers in a browser only if that address is the one set for the web app.
18. [product/sign-in.md, Rules, "A sign-in lasts 8 days by default"] After that the person signs in again.
19. [product/accounts.md, Rules, "Ordinary users can delete their own account"] Administrators can't delete their own account.
20. [product/accounts.md, Rules, "One account per email address"] An account can't be created with, or changed to, the address of another account.
21. [product/accounts.md, Rules, "Anybody can sign up"] The new account is an ordinary, active user and can sign in at once, without confirming the address.
22. [product/sign-in.md, Rules, "A forgotten password is reset through an emailed link"] A deactivated account can't be given a new password this way.
23. [product/sign-in.md, Rules, "People sign in with email address and password"] A wrong password and an unknown address get the same answer, for passwords of up to 72 plain characters.
24. [product/accounts.md, Rules, "Anybody can sign up"] Sign-up takes an email address, a password and optionally a name.
25. [product/general.md, Rules, "Lists show the newest first, a part at a time"] A request says how many entries to skip and how many to return, and gets 100 if it doesn't say how many.
26. [product/accounts.md, Rules, "One account per email address"] Addresses and names have at most 255 characters.
27. [product/accounts.md, Rules, "People see and change their own account"] They can't change their own rights or activation this way.
28. [product/emails.md, Rules, "A person whose account an administrator creates gets their credentials by email"] The message holds the address, the password, not hidden, and a link to the web app.
29. [product/items.md, Rules, "Only the owner or an administrator may change or delete an item"] A change touches only the fields that are sent.
30. [product/sign-in.md, Rules, "People sign in with email address and password"] A deactivated account can't sign in.
31. [product/operation.md, Rules, "Errors can be reported to Sentry"] This happens only when a Sentry address is set and development mode is off, and performance traces are sent with it.
32. [product/accounts.md, Rules, "People see and change their own account"] An ordinary user can't see or change other accounts.
33. [product/operation.md, Rules, "Anybody can check that the server is running"] The health check answers without a sign-in and doesn't look at the database or the mail server.
34. [product/operation.md, Rules, "Development mode lets anybody create accounts"] It adds a way to create an account without signing in and without the checks of sign-up.
35. [product/operation.md, Rules, "Browsers let only the own web app use the API"] When none is set, it is the local development address of the web app.
36. [product/operation.md, Rules, "Development mode lets anybody create accounts"] The Docker image and the upload to FastAPI Cloud leave that file out.
37. [product/operation.md, Rules, "The API description is public"] The description of the API and its interactive pages are open to anybody, also in production.
38. [product/general.md, Rules, "Everything needs a sign-in, with few exceptions"] The exceptions are signing up, signing in, asking for and using a password reset link, the health check, the API description, the web app's own pages and files, and account creation in development mode.
39. [product/items.md, Rules, "An item belongs to whoever created it"] The owner can't be changed.
40. [product/sign-in.md, Rules, "A signed-in person can change their password"] For this they give the current password, and the new one has to differ from it.
41. [technical/general.md, Decisions, "The web app's client is generated from the API description"] Reason: server and web app can't drift apart unnoticed.
42. [technical/email.md, Decisions, "Email layouts are written with React Email and exported to HTML"] The server fills in the exported files, which are not edited by hand.
43. [technical/general.md, Decisions, "The web app's client is generated from the API description"] Operations are named after their group and function, and the generated client uses these names, so renaming one changes the web app.
44. [technical/accounts.md, Decisions, "Passwords are stored only as Argon2 hashes"] Older bcrypt hashes are still accepted and are replaced at the next sign-in.
45. [technical/general.md, Decisions, "One application serves the API and the web app"] Reason: one thing to deploy, and the web app needs no second origin.
46. [technical/general.md, Constraints, "Settings come from the environment"] Secrets and addresses of a deployment are not written into the code.
47. [technical/accounts.md, Decisions, "Sign-ins and reset links are signed tokens that the server doesn't store"] Both are signed with the one secret key, so changing it ends all of them.
48. [technical/accounts.md, Decisions, "Passwords are stored only as Argon2 hashes"] Reason: existing accounts keep their password after the move to Argon2.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
