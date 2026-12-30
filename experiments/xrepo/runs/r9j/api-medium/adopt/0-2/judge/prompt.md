The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/emails.md, Rules, "Email is optional"] It is set up when the server has a mail server and a sender address.
2. [product/general.md, Rules, "A refusal tells programs what kind it is"] A damaged or expired sign-in and a missing right are "forbidden" (403).
3. [product/accounts.md, Rules, "Administrators manage all accounts"] They can set another account's password, make it an administrator and deactivate it.
4. [product/accounts.md, Rules, "Administrators manage all accounts"] They can list, read, create, change and delete accounts.
5. [product/accounts.md, Rules, "An email address belongs to one account only"] Signing up, creating an account or changing an address to one that another account has is refused.
6. [product/operation.md, Rules, "The server refuses to start with the sample secrets"] This holds for the signing key, the database password and the first administrator's password while they are still "changethis".
7. [product/operation.md, Rules, "Preparing the server updates the database and makes the first administrator"] If an account with that address exists, it is left as it is.
8. [product/operation.md, Rules, "The web app comes from the same server"] A browser that opens an address of the web app gets the web app, also after a reload.
9. [product/accounts.md, Rules, "Anyone can sign up"] Sign-up can't make an administrator.
10. [product/sign-in.md, Rules, "Changing your own password needs the current one"] The new password has to differ from the current one.
11. [product/operation.md, Rules, "Preparing the server updates the database and makes the first administrator"] The administrator gets the address and password from the settings.
12. [product/accounts.md, Rules, "Anyone can sign up"] The new account is an active, ordinary user at once, without confirming the address.
13. [product/sign-in.md, Rules, "A password has at least 8 and at most 128 characters at sign-up, in a new account from an administrator and at a reset"] The same holds when users change their own password.
14. [product/items.md, Rules, "A new item belongs to the account that creates it"] Nobody can create an item for somebody else or give an item to another account.
15. [product/sign-in.md, Rules, "A deactivated or deleted account loses access at once"] This also holds for people who are already signed in.
16. [product/general.md, Rules, "Only signing up, signing in and recovering a password are open to anyone"] The health check, the description of the programming interface and the web app are open to anyone too.
17. [product/general.md, Rules, "A refusal tells programs what kind it is"] A missing item is "not found" (404), and so is a missing account when an administrator asks for it.
18. [product/operation.md, Rules, "Errors are reported to Sentry only if set up"] This needs a Sentry address, and never happens in development mode.
19. [product/emails.md, Rules, "An administrator can look at an account's recovery email"] The answer is meant to show the email, with a working recovery link, instead of sending it.
20. [product/sign-in.md, Rules, "Signing in takes an email address and a password"] It gives a pass that the caller shows with later requests.
21. [technical/general.md, Constraints, "The programming interface lives under /api/v1"] Programs that use the server rely on these addresses.
22. [technical/general.md, Decisions, "Accounts and items have random identifiers"] Reason: numbers in sequence can be guessed and tell how many there are.
23. [product/operation.md, Goals, ""] As the person who runs the product I want the server to set itself up and to refuse unsafe settings, so that a new installation is usable and not open to strangers.
24. [technical/sign-in.md, Decisions, "Passwords are stored as Argon2 hashes, and bcrypt hashes still work"] Reason: accounts from earlier versions keep their passwords.
25. [technical/emails.md, Decisions, "The email layouts are generated from React Email sources"] Reason: the next export would overwrite the edit.
26. [technical/general.md, Constraints, "The programming interface lives under /api/v1"] The web app and the server share one address.
27. [technical/general.md, Decisions, "The web app's calls are generated from the server's interface description"] Operation names are built from the area and the name of each operation.
28. [product/items.md, Goals, ""] As a user I want to keep a list of my own items, so that I find them again.
29. [technical/general.md, Decisions, "The web app's calls are generated from the server's interface description"] Reason: the web app's generated functions get stable, readable names.
30. [product/sign-in.md, Goals, ""] As a user I want to sign in and to get back in after forgetting my password, so that my account stays mine and reachable.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
