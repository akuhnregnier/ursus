The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/accounts/signing-in.md, Rules, "A request with a bad sign-in is refused"] One with a sign-in that is expired or not genuine is answered as forbidden (403).
2. [product/emails.md, Rules, "Email is optional"] It is set up when the operator gives both a mail server and a sender address.
3. [product/emails.md, Rules, "The sender is named after the project"] The operator can set another name.
4. [product/accounts/administration.md, Rules, "Administrators change any account"] An address that another account has is refused.
5. [product/accounts/general.md, Rules, "An account is active or not, administrator or not"] A deactivated account can't sign in, and a sign-in it already has stops working at once.
6. [product/operation.md, Rules, "Example secrets are refused"] Outside development mode the server does not start while the signing key, the database password or the first administrator's password is `changethis`.
7. [product/operation.md, Rules, "One address serves the application and its interface"] Web pages from other addresses may call the server from a browser only if they are at the configured address of the web application.
8. [product/accounts/general.md, Rules, "An account is known by its email address"] The address has to be a valid email address of at most 255 characters, and no two accounts have the same one.
9. [product/general.md, Rules, "Lists come newest first, in portions"] Accounts and items that have a creation time are listed by it, the newest first.
10. [product/general.md, Rules, "Only a few things work without signing in"] Everything else needs a signed-in, active account.
11. [product/accounts/administration.md, Rules, "Administrators see all accounts"] The list also says how many there are.
12. [product/general.md, Rules, "Lists come newest first, in portions"] A request gets the first 100 unless it asks to skip some or for another number.
13. [product/accounts/general.md, Rules, "An account is active or not, administrator or not"] The same holds for a deleted account.
14. [product/operation.md, Rules, "Errors can be reported to Sentry"] This happens outside development mode when the operator gives a Sentry address.
15. [product/accounts/signing-in.md, Rules, "A sign-in lasts 8 days"] The operator can set another duration.
16. [product/accounts/signing-in.md, Rules, "Asking for a password link does not tell whether an account exists"] With email set up, the answer is the same for a known and an unknown address.
17. [product/operation.md, Rules, "Development mode is off unless switched on"] The settings file that comes with the project for local work switches it on.
18. [product/accounts/administration.md, Rules, "Only administrators manage other people's accounts"] For any other identifier they are refused, whether or not an account has it.
19. [product/accounts/administration.md, Rules, "Administrators change any account"] They need not know the old password, and the user is not told.
20. [product/emails.md, Rules, "Three emails are sent"] A test: the address it went to, and that email delivery works.
21. [product/general.md, Goals, "A ready start for a new web application"] As a developer I want accounts, administration and a first kind of record to work from the start, so that I can build my own application on them.
22. [technical/accounts-and-data.md, Decisions, "Passwords are stored only as Argon2 hashes, and Bcrypt hashes are still accepted"] Reason: accounts from earlier versions keep working.
23. [technical/general.md, Constraints, "Settings come from outside the program"] Whoever runs it gives addresses, secrets and durations as environment variables or in a settings file, without changing code.
24. [technical/accounts-and-data.md, Decisions, "A sign-in is a signed token that the server does not store"] Password links are signed tokens of the same kind, with the same key.
25. [technical/accounts-and-data.md, Decisions, "The database changes only through migrations"] Reason: existing installations keep their data.
26. [technical/general.md, Decisions, "The server also delivers the web application"] Reason: there is only one thing to deploy and one address to secure.
27. [product/accounts/signing-in.md, Goals, "Get in without help"] As a visitor I want to make an account and to get back into it when I have forgotten my password, so that I need nobody to do it for me.
28. [technical/accounts-and-data.md, Decisions, "Passwords are stored only as Argon2 hashes, and Bcrypt hashes are still accepted"] A Bcrypt hash is replaced by an Argon2 one when its owner signs in.
29. [technical/accounts-and-data.md, Decisions, "A sign-in is a signed token that the server does not store"] The account is looked up on every request, so deactivating or deleting it takes effect at once.
30. [technical/general.md, Decisions, "The web application's client is generated from the interface description"] The name of each operation there is made of its group and its function name, so renaming either changes the client.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
