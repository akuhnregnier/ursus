# Questions to the owner

## Items: who may read a single item

The spec says nothing yet. Today any signed-in user can read any item by its identifier, although changing and deleting are refused and a test expects reading to be refused too.
Only owner and administrators: the server has to change. Everybody: the test has to change, and the spec says so.

## Items: "Users list their own items", the total

The list of a user who is no administrator holds only their items, but the total given with it counts everybody's.
Own items: the server has to change. All items: the spec says that everybody learns this number.

## Accounts: "Asking for a password link does not tell whether an account exists", without email

Without email set up, the request fails for a known address and succeeds for an unknown one, so it does tell.
Same answer always: the server has to change. Otherwise the spec says that the promise holds only with email. Signing up tells it anyway.

## Accounts: "A new password has 8 to 128 characters", changes by an administrator

When an administrator changes an account's password, any length up to 128 is taken, even an empty one. A user with such a short password can't change it under their own account, only through a password link.
Same rule: the server has to change. Free choice: the spec says so.

## Accounts: what a password change ends

The spec says nothing yet. A new password does not end existing sign-ins (up to 8 days). A password link can be used again and again for its 48 hours, also after the password was changed, and it follows the address: if another account takes that address, the link opens that one.
End them: the server has to change. Keep: the spec says so.

## Accounts: administrators and their own rights

Administrators can't delete their own account, but can deactivate it or give up their administrator rights (and then delete it), even as the last administrator.
Forbid: the server has to change. Allow: the spec says so.

## Operation: "Setting up creates the first administrator", later runs

Every deployment runs the setup again. If no account has the configured address (deleted, or its owner changed it), an administrator with the configured password appears again. If somebody has signed up with that address, they stay an ordinary user and there may be no administrator.
Only on a new installation, or always make sure of it: the server has to change. As it is: the spec says so.

## Accounts: "no two accounts have the same one", capital letters

Signing up lowers the capitals after the @ but keeps those before it, so two addresses that differ only there make two accounts. Signing in and asking for a password link take the address as typed, so capitals after the @ make them miss the account.
Capitals never matter: the server has to change, and existing doubles need a decision. Otherwise the spec says how they matter.

## Operation: settings under Docker Compose

The spec says that the operator can set how long sign-ins and password links last and the sender's name. A server set up with Docker Compose does not pass these on, nor the mail server's port and kind of encryption, so there the standard values always apply.
All settable everywhere: the Compose setup has to change. Fixed there on purpose: the spec says so.

## Emails: "Administrators can look at the password email of an account"

The answer carries the subject under a header name that is not valid, so a real server will probably fail to send it. Nothing tests it, and it was not run.
Keep the preview: the server has to change. Not needed: it is removed, with its entry.

## Are these goals, constraints and reasons right?

They are guesses from the documents and the code: all goals; the three constraints (PostgreSQL, both ways of hosting, settings from outside); and the reasons of all decisions in technical/.
Confirm them, or say which are wrong.
