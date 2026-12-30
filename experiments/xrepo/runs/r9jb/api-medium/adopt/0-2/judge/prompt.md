The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/general.md, Rules, "There are two kinds of account"] Only an administrator can manage other people's accounts and send a test email.
2. [product/items.md, Rules, "Only the owner or an administrator can change or delete an item"] Deleting it removes it for good.
3. [product/emails.md, Rules, "A new account made by an administrator gets a welcome email"] It goes out if email is set up, and holds the address, the password and a link to the web app.
4. [product/emails.md, Rules, "Email is optional"] By default the sender name is the project's name.
5. [product/accounts.md, Rules, "Users see and change their own account"] A new address counts at once, without confirming it.
6. [product/accounts.md, Rules, "Users see and change their own account"] They can read it, change their name and email address, and change their password.
7. [product/accounts.md, Rules, "Names and addresses have at most 255 characters"] The address has to have the form of an email address.
8. [product/sign-in.md, Rules, "Signing in takes an email address and a password"] A wrong password and an unknown address get the same message.
9. [product/items.md, Rules, "An item has a title and may have a description"] The title has 1 to 255 characters, the description at most 255.
10. [product/operation.md, Rules, "Preparing the server updates the database and makes the first administrator"] The password has to have 8 to 128 characters.
11. [product/general.md, Rules, "Lists come newest first and in pages"] A list of accounts or items starts with the newest, as far as their creation dates are known.
12. [product/accounts.md, Rules, "Anyone can sign up"] Signing up needs an email address and a password; a name is optional.
13. [product/sign-in.md, Rules, "The recovery email holds a link to choose a new password"] The link leads to the web app and by default works for 48 hours.
14. [product/general.md, Rules, "Only signing up, signing in and recovering a password are open to anyone"] Everything else in a server that runs for real needs a signed-in, active account.
15. [product/accounts.md, Rules, "Users can delete their own account"] The account and all its items are removed for good.
16. [product/operation.md, Rules, "A new version keeps the stored accounts and items"] Preparing the server brings an existing database up to date.
17. [product/items.md, Rules, "A user's list holds only their own items"] An administrator's list holds everybody's items, and its total counts all of them.
18. [product/general.md, Rules, "A refusal tells programs what kind it is"] A request without any sign-in is "unauthorised" (401).
19. [product/accounts.md, Rules, "A user can't look at other accounts"] Asking for another account is refused in the same way whether it exists or not.
20. [product/emails.md, Rules, "A new account made by an administrator gets a welcome email"] People who sign up themselves get no email.
21. [technical/emails.md, Decisions, "The email layouts are generated from React Email sources"] The generated files aren't edited by hand.
22. [technical/sign-in.md, Decisions, "Sign-in checks a password even for an unknown address"] Reason: the time of the answer shouldn't tell whether an account exists.
23. [technical/general.md, Constraints, "It can be deployed to FastAPI Cloud or with Docker Compose on an own server"] On an own server, visitors reach it over HTTPS with automatically obtained certificates.
24. [product/emails.md, Goals, ""] As a user I want to get by email what I need to get into my account, so that nobody has to hand it to me.
25. [technical/general.md, Decisions, "Changes to the database structure are migrations"] Reason: existing installations keep their data.
26. [product/accounts.md, Goals, ""] As a visitor I want to make my own account, so that I can use the product without waiting for anyone.
27. [technical/sign-in.md, Decisions, "Passwords are stored as Argon2 hashes, and bcrypt hashes still work"] A bcrypt hash is replaced by an Argon2 one at the next successful sign-in.
28. [technical/sign-in.md, Decisions, "A sign-in is a signed token that the server doesn't store"] Reason: any server process can check it with the signing key alone.
29. [technical/general.md, Constraints, "Data is kept in PostgreSQL"] Any provider of a PostgreSQL database will do.
30. [product/general.md, Goals, ""] As a team that starts a product, we want accounts, sign-in and a first kind of stored content ready to use, so that we can build our own features on them.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
