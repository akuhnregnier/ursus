# Open questions

## May a user read another user's item?

The item rules limit the list, changing and deleting, and say nothing about opening one item.
Today any signed-in user who knows an item's identifier can read it, although a test expects a refusal.
If no: "Only the owner or an admin can open an item", and the code follows.
If yes: "Any signed-in user can open an item whose identifier they know".

## What should the item count tell a user who isn't an admin?

The list rule states the total only for admins.
Today other users get the number of everybody's items beside their own list.
If their own: "The list says how many items the reader can see", and the code follows.
If all: "Every user learns how many items exist in total".

## What happens to "forgot password" when email isn't set up?

Today a registered address gets a server error and an unknown one the normal answer, which reveals who has an account.
If the same answer: "Asking for a link always gets the same answer", and the code follows.
If an error is wanted: "Without email, asking for a link fails for every address", and the code follows.

## May a reset link be used more than once?

Today it works again and again until it expires, also after the password was changed.
If once: "A reset link works once", and the code follows.
If not: "A reset link works repeatedly until it expires".

## Should a new password end existing sign-ins?

Today changing or resetting a password leaves all sign-ins valid until they expire.
If yes: "A new password ends all other sign-ins", and the code follows.
If no: "Sign-ins stay valid after a password change".

## Does the password length apply when an admin changes a password?

Today an admin can set a password shorter than 8 characters there, and its user then can't change it in their own settings.
If yes: "A password has 8 to 128 characters, however it is set", and the code follows.
If no: "An admin may set a shorter password when changing an account".

## Must there always be an active admin?

Admins can't delete themselves, but can deactivate themselves or give up their admin right, even as the last one.
If yes: "Admins can't deactivate themselves or give up their own right", and the code follows.
If no: "An admin can give up their own access, also as the last admin".

## Do capitals matter in email addresses?

Today the part after the @ is stored in lower case but compared as typed at sign-in, and the part before it may differ in capitals between two accounts.
If they don't: "Capitals in email addresses make no difference", and the code follows.
If they do: "Sign-in needs the address exactly as stored".

## May signing up reveal that an address has an account?

Asking for a reset link hides it, but signing up and changing the own address say it openly.
If it may: the sentences stay as they are.
If not: "No answer to a visitor reveals whether an address has an account", and the code follows.

## Are the goals, constraints and reasons right?

They are mostly not written in the code, so these are guesses or readings of the documents.
Guesses: the goals in accounts, administration, items and operation.
From the deployment documents: the three constraints.
Guessed reasons: migrations, `postgres://` addresses, unstored tokens, bcrypt, random identifiers.
From comments and documents: the reasons for the 100 seconds, the dummy check and the email export.
If right: they stay. If not: name the ones to change.
