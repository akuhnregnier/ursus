# Open questions

Answer under each heading. The entries named don't yet say anything about these points.

## May a user open somebody else's item? (Items)

Changing and deleting are limited to the owner and administrators, but any signed-in user who knows an item's identifier can read it. A test expects this to be refused.

- No: "Only the owner or an administrator may see, change or delete an item", and the code gets the check.
- Yes: "Any signed-in user can open an item whose identifier they know".

## May the FastAPI Cloud deployment fall back to local settings? (Operation: It refuses to start with the placeholder secrets)

The step that prepares the live database also reads the repository's local settings, in development mode. If the first administrator's password is missing on GitHub, that administrator is created with the placeholder password and there is only a warning.

- No: "Preparing a deployed database fails when a secret is missing", and the code is changed.
- Yes: "Preparing the database on GitHub uses the local placeholder for a missing secret".

## Whose items does an ordinary user's total count? (Items: The list of items depends on who asks)

The list holds their own items, but the total beside it counts everybody's.

- Their own: "The list says how many items the user has", and the code is fixed.
- All: "Every user learns how many items exist".

## May the reset request reveal that an address has an account? (Sign-in: A forgotten password is reset)

Without email set up, the request fails for an existing address and succeeds for an unknown one.

- No: "The answer is the same whether or not the address has an account", and the code is fixed.
- Yes, without email: the entry stays as it is.

## Does a reset link work more than once? (Sign-in: A forgotten password is reset)

It works again and again until it expires, also after the password was changed. It is tied to the address, so it opens whichever account holds that address then.

- Once: "A link stops working once the password or address changes", and the code is changed.
- Until it expires: "A link can be used any number of times until it expires".

## Does a new password end other sign-ins? (Sign-in: A sign-in lasts 8 days)

After a change or reset, earlier sign-ins keep working until they expire.

- Yes: "Changing or resetting a password ends all earlier sign-ins", and the code is changed.
- No: "A new password doesn't end earlier sign-ins".

## Do password lengths bind administrators' changes too? (General: Passwords have 8 to 128 characters)

When changing an existing account, also their own, an administrator can set a password shorter than 8 characters, even an empty one.

- Yes: "Every password has 8 to 128 characters", and the code gets the check.
- No: "An administrator may set a shorter password on an existing account". Its owner then can't use it to change the password.

## May an administrator give up their own rights? (Accounts: Administrators manage all accounts)

They can't delete themselves, but can deactivate themselves or drop their administrator rights, also as the last one.

- No: "Administrators can't deactivate or demote themselves", and the code gets the check.
- Yes: "Administrators can deactivate or demote themselves, also the last one".

## Do capital letters make a different email address? (Accounts: One account per email address)

Two accounts can differ only in capitals before the @. At sign-up and in account management the part after it is stored in small letters, but sign-in and the reset request compare what is typed exactly.

- No: "Capitals don't matter in email addresses", and the code and existing data are changed.
- Yes: "Email addresses are compared letter by letter, capitals included".

## Are the guessed goals and reasons right?

These were not written down anywhere and are guesses: every goal; the reasons for one application, the generated client, unstored tokens and React Email; and that the 90 percent test coverage and HTTPS are constraints rather than habits.

- Yes: they stay.
- No: say what to change.
