# Open questions

## Placeholder secrets are refused: also when the database is prepared?

The FastAPI Cloud workflow prepares the database with the repository's `.env` file, which marks it as development.
If the first administrator's password is not given there, the live database gets an administrator with password "changethis".
Refuse: the code changes, and the spec says "No deployment creates an administrator with a placeholder password".
Intended: the spec says "Preparing the database for FastAPI Cloud accepts placeholder values".

## Reading a single item: who may?

Changing and deleting are for the owner or an administrator, but any signed-in user can open any item whose identifier they have.
A test expects a refusal, so this looks like a fault.
Owner or administrator only: the code changes, and "Only the owner or an administrator changes or deletes an item" also says "opens".
Anyone signed in: the spec says "Any signed-in user can open any item", and the test changes.

## A user's item count

A regular user's list holds their own items, but its count is the number of everybody's items.
Own items: the code changes, and the spec says "A user's count is the number of their own items".
All items: the spec says "Every user's count is the number of all items".

## Password length when an administrator changes a user

Everywhere else a password needs 8 characters, here even one character or none is accepted.
Such a user can't change that password themselves.
At least 8: the code changes, and the spec says "Every password that is set has 8 to 128 characters".
Intended: the spec says "An administrator can give a user a password of any length up to 128".

## What a password change ends

After a change or recovery, earlier sign-ins keep working until they expire.
A used recovery link also works again until it expires.
End them: the code changes, and the spec says "A new password ends earlier sign-ins and recovery links".
Keep them: the spec says "A new password ends neither earlier sign-ins nor recovery links".

## Recovery when email is not set up

A known address then gets a server error and an unknown one the normal answer, which shows who has an account.
Signing up also says that an address is taken.
Hide it: the code changes, and the spec says "The answer to a recovery request never shows whether an account exists".
Not important: the spec says "Without email, a request for a known address fails".

## Administrators locking themselves out

They can't delete their own account, but can deactivate it or take away their own rights, possibly leaving no administrator.
Forbid it: the code changes, and the spec says "Administrators can't deactivate or demote themselves".
Allow it: the spec says "Administrators can deactivate or demote themselves".

## Repeated wrong passwords and recovery requests

The server itself limits neither sign-in attempts nor recovery emails.
Limit them: you name the limit, the code changes, and the spec states it.
No limit: the spec says "Attempts and recovery requests are not limited".

## Capital letters in email addresses

Addresses that differ only in capitals before the "@" count as different accounts.
Sign-in and recovery need the stored spelling, in which the part after the "@" is in small letters.
Ignore capitals: the code changes, and the spec says "Capitals in an email address make no difference".
Keep: the spec says "Email addresses are compared with their capitals".

## Does the recovery email preview work?

"Administrators can see a user's recovery email" returns the subject in a header whose name contains a colon.
A real web server is likely to reject that and answer with an error; this was read, not run.
Keep the feature: the code is fixed and the sentence stays.
Not needed: the feature and the sentence go.

## Are the goals and reasons right?

They were guessed: all goals; that FastAPI Cloud and own servers must both stay supported; PostgreSQL, migrations, settings and test coverage as constraints; and the reasons under "Signed tokens", "Argon2", "Random identifiers", "Operation names", "React Email".
Right: they stay. Wrong: name the ones to change, and the spec takes your wording.
