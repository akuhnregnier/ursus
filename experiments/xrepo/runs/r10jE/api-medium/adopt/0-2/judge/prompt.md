The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/general.md, Rules, "A deactivated account can't act"] It can't sign in, and a sign-in made before the deactivation doesn't work while the account is deactivated.
2. [product/general.md, Rules, "Everything about accounts and items needs a sign-in"] Only signing in, signing up, asking for a password recovery link, setting a new password with such a link the health check and the web app's own pages are open to anyone.
3. [product/operation/setup.md, Rules, "The first administrator is created from the settings"] An account that already has the address is left as it is, also its password and rights.
4. [product/accounts/users.md, Rules, "An email address belongs to one account"] Signing up, creating a user or changing an address to one that another account has is refused with a message that says so.
5. [product/accounts/users.md, Rules, "Users see and change their own account"] They can't change their own rights or active state this way.
6. [product/operation/email.md, Rules, "Administrators can send a test email"] Where sending email is set up, it goes to any address they name.
7. [product/items/items.md, Rules, "An item has a title and optionally a description"] The title has 1 to 255 characters, the description at most 255.
8. [product/accounts/passwords.md, Rules, "Users change their own password with the current one"] Administrators can also set their own password as they set anybody's, without the current one.
9. [product/accounts/passwords.md, Rules, "A recovery link sets a new password for 48 hours"] A link for a deactivated account is refused.
10. [product/accounts/sign-in.md, Rules, "Signing in takes email address and password"] A wrong password of up to 72 bytes and an unknown address get the same answer.
11. [product/general.md, Rules, "Lists come in pages, newest first"] Entries from before creation times were recorded have no such time and stand ahead of the others.
12. [product/accounts/sign-in.md, Rules, "A sign-in lasts eight days"] After that the user has to sign in again.
13. [product/accounts/sign-in.md, Rules, "Signing in takes email address and password"] A deactivated account is told that it is inactive, but only after the right password.
14. [product/general.md, Rules, "Deleting an account deletes its items"] This holds whether users delete their own account or an administrator does it, and it can't be undone.
15. [product/items/items.md, Rules, "Any signed-in user can create items"] The creator owns the item, and the owner can't be changed.
16. [product/operation/setup.md, Rules, "Placeholder secrets are refused"] In development it only warns.
17. [product/operation/setup.md, Rules, "The first administrator is created from the settings"] Preparing the database creates an administrator with the configured address and password, if no account has that address.
18. [product/accounts/sign-in.md, Rules, "A sign-in lasts eight days"] Eight days is the default.
19. [product/operation/setup.md, Rules, "Development installations have an unchecked way to create users"] It needs no sign-in and doesn't check what is sent as signing up does.
20. [product/accounts/users.md, Rules, "An email address belongs to one account"] The extra way of creating users in development installations skips this check.
21. [product/general.md, Rules, "Lists come in pages, newest first"] A list of users or items gives at most 100 entries, unless the caller asks for another number, and can skip entries from the start.
22. [product/accounts/users.md, Rules, "Users see and change their own account"] They can change their name and email address, without giving their password or confirming the new address.
23. [product/operation/setup.md, Rules, "Errors can be reported to Sentry"] They are sent only if a Sentry address is configured and the installation is not marked as development.
24. [product/accounts/users.md, Rules, "Only administrators see and manage other accounts"] A regular user who asks for another account is refused, whether or not it exists.
25. [product/general.md, Rules, "Lists come in pages, newest first"] Each list also states a total count.
26. [product/accounts/users.md, Rules, "Anyone can sign up"] The address is not verified.
27. [product/accounts/sign-in.md, Rules, "Passwords stored in the older format keep working"] A password of up to 72 bytes stored as a bcrypt hash is accepted, and is stored in the current format at the next successful sign-in.
28. [product/operation/setup.md, Rules, "A health check answers without sign-in"] It says that the server is running, and doesn't check the database.
29. [product/operation/setup.md, Rules, "Web app and interface share one address"] Browser pages from another address may call it only if that address is the configured address of the web app.
30. [product/accounts/passwords.md, Rules, "Administrators can see a user's recovery email"] They can ask for the text of the recovery email for any account, including its link, without it being sent.
31. [product/accounts/passwords.md, Rules, "A recovery link can be requested for an email address"] This doesn't work for an address that contains a slash.
32. [product/accounts/passwords.md, Rules, "A recovery link can be requested for an email address"] The email goes only to an address that has an account, and links to the page for setting a new password under the configured address of the web app.
33. [product/operation/email.md, Rules, "Sending email needs a mail server and a sender address"] Without both, no account announcement is sent.
34. [product/accounts/sign-in.md, Rules, "The database keeps passwords only as hashes"] A user record that the server returns contains neither the password nor its hash.
35. [product/accounts/passwords.md, Rules, "Users change their own password with the current one"] The new password has 8 to 128 characters and differs from the current one.
36. [product/accounts/passwords.md, Rules, "A recovery link sets a new password for 48 hours"] The new password has 8 to 128 characters.
37. [product/accounts/users.md, Rules, "A new account made by an administrator is announced by email"] Where sending email is set up, the new user is sent an email with their address, their password and a link to the web app.
38. [product/accounts/users.md, Rules, "Users can delete their own account"] Administrators can't delete their own account.
39. [product/accounts/users.md, Rules, "Only administrators see and manage other accounts"] They decide who is an administrator and who is active.
40. [product/items/items.md, Rules, "A user's list holds their own items"] The list of an administrator holds everybody's items, and its count is the number of all of them.
41. [technical/general.md, Constraints, "It is configured by settings from the environment"] Secrets of a deployment are not stored in the repository.
42. [technical/general.md, Decisions, "Email layouts are written in React Email"] Reason: a hand edit is lost at the next export.
43. [technical/accounts.md, Decisions, "Users and items have random identifiers"] Reason: identifiers can't be guessed and don't show how many records there are.
44. [technical/general.md, Decisions, "The web app's client is generated from the interface description"] Reason: the generated client takes its names from them, so renaming either breaks the web app.
45. [technical/general.md, Decisions, "The web app's client is generated from the interface description"] Operation names in the description are made of the group and the function name.
46. [technical/general.md, Constraints, "It runs on a server of one's own and on FastAPI Cloud"] One way is Docker Compose with automatic HTTPS, the other the hosted service.
47. [technical/accounts.md, Decisions, "Sign-ins and recovery links are signed tokens that the server doesn't store"] Changing the signing key makes all of them invalid.
48. [technical/general.md, Decisions, "Email layouts are written in React Email"] The HTML that the server sends is generated from them and not edited by hand.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
