# Open questions

## Items: who may read a single item

No entry says it yet.
Changing and deleting are limited to the owner and admins, and a test expects the same for reading, but any signed-in user who has an item's identifier can read it.

- Only owner and admins: the code has to change, and the spec will say "Only the owner or an admin reads, changes or deletes an item".
- Anybody signed in: the spec will say "Any signed-in user can read an item whose identifier they have", and the test has to change.

## Items: the total in a user's own list

The entry "Users list their own items, admins list all" gives a total for admins only.
A user who is not an admin gets their own items, but the total counts everybody's.

- Own items: the code has to change, and the spec will say "A list of items says how many there are in total that the person may list".
- Everybody's on purpose: the spec will say "Every list of items says how many items exist in the whole installation".

## Accounts: short passwords set by an admin

The entry "A chosen password has 8 to 128 characters" leaves out an admin changing somebody's password.
There any length up to 128 is accepted, even an empty one.

- Same limits: the code has to change, and the entry will say "This holds wherever a password is set".
- Admins may: the spec will say "An admin who changes a password can set a shorter one".

## Sign-in: recovery when email is not set up

The entry "Password recovery doesn't say who has an account" holds only with email set up.
Without it, a request for a registered address fails with a server error and one for an unknown address succeeds, so anyone can find out who has an account.

- Never tell: the code has to change, and the entry will say "The answer to a recovery request reads the same whether or not an account has that address".
- Acceptable: the spec will say "Without email, password recovery fails for registered addresses".

## Sign-in: using a reset link again

The entry "A reset link expires after 48 hours" says nothing about use.
The link keeps working until then, also after it was used or the password was changed.

- Once only: the code has to change, and the spec will say "A reset link works once, and not after the password has changed".
- Until it expires: the spec will say "A reset link can be used again until it expires".

## Sign-in: other sign-ins after a new password

The entry "A sign-in lasts eight days" names only deactivation and deletion as ending it early.
Changing or resetting the password leaves every earlier sign-in working, also one somebody else got hold of.

- End them: the code has to change, and the spec will say "A new password ends earlier sign-ins".
- Keep them: the spec will say "A new password does not end earlier sign-ins".

## Running the server: first admin after a change of address

The entry "A new installation has a first admin" speaks of new installations.
The setup step runs at every deployment, so if no account has the configured address any more (changed or deleted), it creates an admin again with the configured password.

- New installations only: the code has to change, and the entry stays.
- Restore it every time: the spec will say "Every deployment makes sure that an account with the configured admin address exists, creating an admin if not".

## Accounts: admins removing their own rights

The entry "Admins can't delete themselves" covers deletion only.
An admin can deactivate themselves or give up being an admin, even as the only one.

- Refuse: the code has to change, and the spec will say "There is always at least one active admin".
- Allow: the spec will say "An admin can deactivate themselves or stop being an admin, also as the last one".

## Accounts: capital letters in addresses

The entry "An address can't be taken twice" compares addresses exactly.
Addresses that differ only in capitals before the "@" make separate accounts, and signing in needs the stored spelling.

- One address: the code has to change and existing doubles need a decision; the spec will say "Capitals don't matter in email addresses".
- Exact: the entry will add "Addresses that differ in capitals count as different".

## Sign-in: admin preview of the reset email

No entry says it yet.
The server has a function for admins that shows the reset email of an account, with a working link, without sending it.
Judging from the code (not run), it always fails, because it labels the subject in a way web servers reject.

- Wanted: the code has to change, and the spec will say "An admin can get the reset email of any account, including a working link, without it being sent".
- Not wanted: the function is removed and the spec stays silent.

## Goals and reasons: please confirm

The goals of all files in `product/`, and the reasons under "Decisions" in `technical/general.md`, are mostly my guesses from the code and documents.
The constraints "It runs on FastAPI Cloud and on an own server" and "Settings come from outside the code" are read from the deployment documents.

- Confirmed: they stay as they are.
- Not so: give the right wording, and it replaces the sentence.
