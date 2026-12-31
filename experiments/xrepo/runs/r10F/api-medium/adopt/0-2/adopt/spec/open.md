# Questions to the owner

## Who may read a single item?

The entries on items say nothing about reading one item.
Today every signed-in user can read any item whose identifier they have; a test expects this to be refused.
"Owner and administrators only": the spec will say "Only the owner or an administrator reads, changes or deletes an item", and the server has to check it.
"Everybody signed in": it will say "Every signed-in user can read an item whose identifier they know", and the test goes.

## Which number of items does an ordinary user's list report?

"An ordinary user's list shows their own items" says nothing about their number.
Today an ordinary user is told the number of everybody's items.
"Their own": the spec will add "and says how many of them there are".
"All items": it will add "and says how many items there are in the whole product".

## May preparing the database for FastAPI Cloud use placeholder secrets?

"No placeholder secrets outside development" speaks of the server only.
The automatic deployment prepares the database with the project's local settings file, which says development.
A secret that was forgotten there is filled with "changethis" with only a warning, so the first administrator can get that password.
"No": the spec will add "Preparing a deployed database fails too".
"Yes": it will add "Preparing the database may use them".

## Does the password length also bind an administrator who changes a password?

"Passwords for new accounts, own changes and resets have 8 to 128 characters" leaves this case out.
Today an administrator can give an existing account a shorter or empty password; its owner then can't change it themselves.
"Yes": the entry will say "Every password has 8 to 128 characters".
"No": it will add "An administrator may give an existing account a shorter one".

## What does a new password end?

The entries on passwords and sign-in say nothing about this.
Today sign-ins stay valid after a change or reset, and a reset link works again and again until it expires.
It even works for another account that later takes the old address.
"End them": the spec will say "A new password ends all earlier sign-ins and reset links, and a link works once".
"Keep them": it will say "Sign-ins and reset links stay valid until they expire".

## Should it stay hidden whether an address has an account?

"Asking for a link doesn't tell" holds only while email is set up.
Without it, the request fails for an existing account and succeeds otherwise; signing up names existing accounts too.
"Hide it on reset only": the entry will say "Asking for a link never tells", also without email.
"Hide it everywhere": signing up will have to answer alike as well, and both entries will say so.
"Not needed": the entry goes.

## May the last administrator lose their rights?

The spec doesn't promise that an administrator always exists.
Today administrators can't delete themselves, but can take away their own rights or switch themselves off.
"No": the spec will say "Administrators can't remove their own rights or switch themselves off".
"Yes": it will say "They can, even if no administrator is left".

## Do capital letters matter in email addresses?

"No two accounts have the same email address written the same way" is all that is said.
Today two accounts can differ only in capitals before the @, and signing in with capitals after the @ can fail for the address as it was typed.
"They don't matter": the spec will say "Capitals make no difference in an email address".
"They do": it will say "Addresses that differ in capitals are different", with the part after the @ excepted.

## Is the preview of the recovery email still wanted?

The spec doesn't mention it.
It lets an administrator see the recovery email, with a working link, for any account.
Read from the code and the web server library, not tried: it fails on a real server because of a malformed header.
"Keep": the spec will say "An administrator can see the recovery email of any account, including its link".
"Remove": nothing is added, and it goes from the server.

## Are these guessed goals and reasons right?

Nothing in the project states them: the goals under accounts, passwords, user management, items and running.
Also the reasons for the generated web client, the generated emails, unstored tokens, Argon2, random identifiers and migrations.
"Yes": they stay as written.
"No": say which, and the sentence is replaced by yours.
