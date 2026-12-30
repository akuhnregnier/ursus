The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/items.md, Rules, "Whoever creates an item owns it"] Each item records when it was created.
2. [product/sign-in.md, Rules, "Signing in takes email address and password"] The answer is an access token that the client sends with every further request.
3. [product/accounts.md, Rules, "Administrators see all accounts"] It returns 100 accounts unless another number or a starting point is asked for.
4. [product/general.md, Rules, "Passwords have 8 to 128 characters"] This holds when an account is created by registration or by an administrator, and when its holder changes or resets the password.
5. [product/general.md, Rules, "There are users and administrators"] An administrator may manage all accounts and all items.
6. [product/accounts.md, Rules, "Users see and change their own account"] A new email address takes effect at once, without confirmation.
7. [product/operation.md, Rules, "Development mode allows creating accounts without a sign-in"] Anyone who reaches the server can then create a normal user, for automated tests.
8. [product/accounts.md, Rules, "Administrators delete accounts"] Deleting an account removes all its items permanently.
9. [product/accounts.md, Rules, "Administrators delete accounts"] An administrator can't delete their own account.
10. [product/general.md, Rules, "Email addresses and names are limited"] An email address has to be a valid one with at most 255 characters.
11. [product/operation.md, Rules, "Only the web app's address may call from a browser"] Browsers don't let pages from any other address use the interface.
12. [product/accounts.md, Rules, "Only administrators see and manage other accounts"] A normal user who asks for another account is refused, whether it exists or not.
13. [product/operation.md, Rules, "Errors can be reported to a monitoring service"] This happens when one is configured, and never in development mode.
14. [product/emails.md, Rules, "Email is optional"] Email is set up when a mail server and a sender address are configured.
15. [product/emails.md, Rules, "Administrators can send a test email"] It goes to any address they name.
16. [product/sign-in.md, Rules, "A forgotten password is reset by email"] The answer is the same whether such an account exists or not.
17. [product/accounts.md, Rules, "Anyone can register"] A visitor registers with an email address, a password and optionally a full name.
18. [product/items.md, Rules, "The list shows own items, and all of them to administrators"] It returns 100 items unless another number or a starting point is asked for.
19. [product/accounts.md, Rules, "Administrators create accounts"] Without a choice it is an active normal user.
20. [product/accounts.md, Rules, "Administrators create accounts"] They choose email address, password, full name, role and whether the account is active.
21. [technical/general.md, Decisions, "Records have random identifiers"] Reason: identifiers can't be guessed or counted.
22. [product/sign-in.md, Goals, ""] As a user I want to get into my account safely, also when I forgot my password, so that nobody else gets in and I am not locked out.
23. [product/items.md, Goals, ""] As a user I want to keep my own list of items, so that I find and maintain what I wrote down.
24. [product/accounts.md, Goals, ""] As a visitor I want my own account that I can keep up to date and remove, so that I control my data.
25. [technical/general.md, Constraints, "It runs on FastAPI Cloud or with Docker Compose"] Both ways of deployment have to keep working, the second on one's own server behind HTTPS.
26. [technical/general.md, Decisions, "Passwords are hashed with Argon2, and older Bcrypt hashes stay valid"] Reason: the hashing was strengthened without forcing anybody to reset their password.
27. [technical/general.md, Decisions, "Email layouts are generated"] The email templates of the server are exported from the React Email components in `packages/react-email/` and are not edited by hand.
28. [technical/general.md, Decisions, "Signing in checks a password even for an unknown address"] Reason: the response time must not tell whether an account exists.
29. [technical/general.md, Decisions, "Idle connections stay open longer than the proxy keeps them"] Reason: the proxy must not reuse a connection that the server has already closed.
30. [technical/general.md, Decisions, "Email layouts are generated"] Reason: the next export would overwrite the edit.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
