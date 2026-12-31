# Open questions

## Who may read a single item

"Only the owner or a superuser changes or deletes an item" says nothing about reading.
Today any signed-in user who knows an item's identifier can read it, although a test expects a refusal.

- Only owner and superuser (the server has to change): "Only the owner or a superuser sees, changes or deletes an item."
- Everybody signed in: "Every signed-in user can read any item whose identifier they know."

## The number of items a user is told

"The list of items holds one's own" gives a count only for superusers.
Today a regular user is told the number of everybody's items.

- Their own (the server has to change): "The list tells how many items it has in all."
- Everybody's: "The list tells how many items exist in the whole product."

## Using a reset link twice

"A forgotten password is reset through a link by email" gives only the time limit.
Today the link keeps working after it was used, until it expires.

- Once (the server has to change): "The link works once."
- As often as wanted: "The link works any number of times until it expires."

## Short passwords set by a superuser

"Passwords have 8 to 128 characters" leaves out one case.
A superuser who changes an account can give it a password of any length up to 128, even an empty one.

- Same limit (the server has to change): "Every password has 8 to 128 characters."
- Allowed: "A superuser who changes an account may set a shorter password."

## Superusers who demote or deactivate themselves

"Superusers can't delete their own account" protects only against deleting.
A superuser can deactivate their own account or take away their own right, also as the last one.

- Refuse it (the server has to change): "Superusers can't delete, deactivate or demote themselves."
- Allow it: "A superuser may give up their right or deactivate themselves, also as the last one."

## Hiding which addresses are registered

The server's notes say password recovery must not show who is registered.
Creating an account says that an address is taken, and without email set up, recovery fails only for registered addresses.

- Hide it everywhere (the server has to change): "Nobody can find out whether an address is registered."
- Only in recovery (recovery without email has to change): "Password recovery doesn't show whether an address is registered; creating an account does."
- Not important: "Anyone can find out whether an address is registered."

## Capital letters in email addresses

"An email address belongs to one account" does not say when two addresses are the same.
Today addresses that differ in capitals before the @ count as different, also at sign-in.

- Same address (the server has to change): "Capital letters make no difference in an email address."
- Different: "Addresses that differ in capital letters before the @ are different accounts."

## Previewing the reset email

Superusers have a function that returns the reset email for an account, with a working link.
Read from the code, it very likely fails on a running server because of how it sends the subject. No test covers it, and it was not run.

- Wanted (the server has to be fixed): "Superusers can see the password reset email of any account, including a working link."
- Not wanted (the function goes): no sentence.

## Guessed goals and reasons

The goals in all files under product, the constraints, and the reasons of the decisions about migrations, identifiers, tokens, password hashes and email layouts are partly or wholly guesses.

- Confirmed: they stay as they are.
- Otherwise: say which to change, and your wording stands there.
