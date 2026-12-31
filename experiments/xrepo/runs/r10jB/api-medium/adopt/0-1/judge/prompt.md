The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/operation/emails.md, Rules, "A new account made by an administrator is announced by email"] Signing up oneself sends no email.
2. [product/operation/setup.md, Rules, "A health check answers without signing in"] It says that the server is running, not that the database or email work.
3. [product/accounts/administration.md, Rules, "An administrator can set everything about an account"] An address that another account has is refused.
4. [product/items/items.md, Rules, "An item has a title and, if wanted, a description"] The item belongs to whoever created it, and this can't be changed.
5. [product/accounts/administration.md, Rules, "An administrator can set everything about an account"] This holds for other administrators' accounts too.
6. [product/accounts/own-account.md, Rules, "People change their own name and address"] They can't change their own kind of account or deactivate it this way.
7. [product/operation/setup.md, Rules, "Preparing the database creates the first administrator"] If an account with that address exists already, preparing leaves it as it is.
8. [product/accounts/signing-in.md, Rules, "A forgotten password is reset through a link sent by email"] The link leads to the web app and works for 48 hours by default.
9. [product/general.md, Rules, "Other programs can use everything through one interface"] The interface is found under `/api/v1`.
10. [product/accounts/general.md, Rules, "An account has an email address, a password and, if wanted, a name"] No two accounts have the same address, written the same way.
11. [product/operation/emails.md, Rules, "Administrators can send a test email to any address"] Its arrival shows that sending works.
12. [product/operation/emails.md, Rules, "A new account made by an administrator is announced by email"] While email is set up, the person gets their address, their password as the administrator typed it, and a link to the web app.
13. [product/general.md, Rules, "Lists come in pages, the newest first"] Entries are ordered by the time they were made, the newest first.
14. [product/operation/emails.md, Rules, "Email is optional"] The sender name is the project's name unless another one is set.
15. [product/accounts/administration.md, Rules, "Only administrators manage other accounts"] They list all accounts, look at one, create, change and delete them.
16. [product/general.md, Rules, "A web page from another address can't use the interface"] A browser lets pages call it only if they come from the server's own address or from the one address that the operator names for the web app.
17. [product/accounts/own-account.md, Rules, "Anyone can sign up"] The new account is ordinary and active at once; the address is not confirmed.
18. [product/operation/emails.md, Rules, "Email is optional"] It is set up when the operator names a mail server and a sender address.
19. [product/accounts/own-account.md, Rules, "Anyone can sign up"] The password has 8 to 128 characters.
20. [product/accounts/general.md, Rules, "Passwords are not stored readably"] The server keeps only a scrambled form from which the password can't be read back.
21. [product/general.md, Rules, "Lists come in pages, the newest first"] The product sets no highest number.
22. [product/accounts/own-account.md, Rules, "Anyone can sign up"] Signing up with an address that has an account is refused and says so.
23. [product/accounts/general.md, Rules, "An account has an email address, a password and, if wanted, a name"] Address and name have at most 255 characters each.
24. [product/items/items.md, Rules, "A user's list shows their own items, an administrator's shows everybody's"] The list comes in [pages](../general.md#lists-come-in-pages-the-newest-first).
25. [product/operation/setup.md, Rules, "The server does not start with the example secrets"] In development mode it only warns.
26. [product/general.md, Rules, "Lists come in pages, the newest first"] A list of accounts or items gives up to 100 entries unless the caller asks for another number, and the caller can skip entries to get the following ones.
27. [product/accounts/signing-in.md, Rules, "A forgotten password is reset through a link sent by email"] While email is set up and working, the answer is the same whether the address has an account or not.
28. [product/accounts/own-account.md, Rules, "Anyone can sign up"] No sign-in and no invitation are needed.
29. [product/operation/setup.md, Rules, "In development mode, accounts can be created without signing in"] This exists for automated tests, and outside development mode it is not there at all.
30. [product/accounts/administration.md, Rules, "An administrator can't delete their own account"] They can delete any other, also another administrator's, and its items go with it.
31. [product/accounts/signing-in.md, Rules, "Deleting, deactivating or changing the kind of an account takes effect at once"] This also holds for people who are signed in: a deleted or deactivated account can do nothing that needs a sign-in, and rights are those the account has now.
32. [product/accounts/own-account.md, Rules, "Changing one's password takes the current one"] The new password has 8 to 128 characters and differs from the current one.
33. [product/accounts/signing-in.md, Rules, "Signing in takes address and password"] The result is a token that the program sends with each later request.
34. [product/operation/setup.md, Rules, "On one's own server a database administration page comes with it"] It is reached at the address `adminer` in front of the product's domain, and it asks for the database's own sign-in.
35. [product/items/items.md, Rules, "Only the owner and administrators change or delete an item"] A change touches only what is sent; the rest stays.
36. [product/accounts/signing-in.md, Rules, "Signing in takes address and password"] A wrong address and a wrong password get the same answer.
37. [product/operation/setup.md, Rules, "Preparing the database creates the first administrator"] The operator names address and password.
38. [product/general.md, Rules, "Lists come in pages, the newest first"] Entries without a recorded time come before them.
39. [product/accounts/own-account.md, Rules, "Ordinary users see no account but their own"] Asking for another one is refused in the same way whether it exists or not.
40. [product/accounts/general.md, Rules, "There are two kinds of account"] An account is an ordinary one or an administrator's, and it is active or deactivated.
41. [technical/security.md, Decisions, "A sign-in with an unknown address still checks the password against a stand-in hash"] Reason: the time of the answer should not tell which addresses have accounts.
42. [technical/security.md, Decisions, "Passwords are hashed with Argon2; older bcrypt hashes are accepted and replaced at sign-in"] Reason: Argon2 is the stronger one, and nobody has to reset a password because of the change.
43. [technical/general.md, Decisions, "The database changes only through migrations, run before the new version starts"] Reason: data that exists is carried over in a known way.
44. [technical/general.md, Constraints, "On one's own server it is reached over HTTPS only"] Requests over plain HTTP are redirected.
45. [technical/general.md, Decisions, "Emails are written as React Email components, and the HTML the server sends is generated from them"] Reason: an edit to the generated HTML would be lost at the next generation.
46. [technical/general.md, Decisions, "Records are identified by random UUIDs"] Reason: identifiers can't be guessed or counted.
47. [technical/general.md, Decisions, "Each operation is named after its group and its function"] Reason: the web app's generated client takes its function names from these.
48. [technical/security.md, Decisions, "Sign-ins and reset links are signed tokens that the server does not store"] Reason: any server process can check them with the signing key alone.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
