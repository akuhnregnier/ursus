# Open questions

## Who may read a single item

The spec only says who may change or delete an item.
The server lets every signed-in person read any item whose identifier they know, while a test expects them to be refused.
"Owner and administrators only": the server has to be fixed.
"Everybody signed in": it becomes a rule, and the test has to change.

## The total number in the item list

The spec says that the list comes with a total number of items.
A normal user gets the number of everybody's items, not of their own.
"Own items": the server has to be fixed.
"All items": it becomes a rule, and normal users learn how many items exist.

## Password reset while email isn't set up

The spec says that the answer doesn't reveal whether an account exists.
Without email, asking for a reset fails with a server error for an existing address and succeeds for an unknown one.
"Same answer always": the server has to be fixed.
"Doesn't matter without email": the rule gets that exception.

## Password length when an administrator changes it

The spec names 8 to 128 characters for creating, changing and resetting.
An administrator who edits an account can set a password of any length up to 128, even an empty one.
"Same limits": the server has to be fixed.
"Administrators may": it becomes a rule.

## Using a reset link twice

The spec says that a reset link works for 48 hours.
It keeps working after it was used, so whoever gets hold of the email can set the password again.
"Once only": the server has to be changed.
"As often as wanted": it becomes a rule.

## Sign-ins after a password change

The spec says that a sign-in lasts 8 days.
It also stays valid after the password was changed or reset, for example because somebody else knew it.
"End them": the server has to be changed.
"Keep them": it becomes a rule, and only deactivating or deleting the account stops them.

## Administrators demoting or deactivating themselves

The spec says that administrators can't delete their own account.
They can still deactivate it or make it a normal user, so that possibly no administrator is left.
"Refuse that too": the server has to be fixed.
"Allowed": it becomes a rule.

## Registration reveals who has an account

The spec says that registering with a known address is refused and says so, while a password reset hides whether an account exists.
"Hide it everywhere": registering has to be changed, likely with a confirmation email.
"Accept it": both rules stay, and the hiding at password reset protects little.

## Upper and lower case in email addresses

The spec says that each email address belongs to one account.
Addresses that differ only in the case of the part before the @ count as different, also when signing in.
"Same address": the server has to be fixed and existing doubles merged.
"Different": it becomes a rule.

## Are the guessed goals, constraints and reasons right

Few of them are written down in the project, so most are guesses.
Guessed are all goals, all constraints and the reasons for one shared service, unstored tokens, random identifiers and migrations.
"Right": nothing changes.
"Wrong": name the sentences, and they are corrected or removed.
