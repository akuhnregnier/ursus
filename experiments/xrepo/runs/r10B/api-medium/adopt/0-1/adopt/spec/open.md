# Open questions

## Who may read a single item?

About "Only the owner and administrators change or delete an item" in [items](product/items/items.md).
Today every signed-in user who knows an item's identifier can read it, although a test expects a refusal.

- Only owner and administrators (looks meant): the sentence becomes "Only the owner and administrators see, change or delete an item", and the code follows.
- Every signed-in user: add "Every signed-in user who knows an item can read it", and the test goes.

## May the first administrator get the password `changethis` on FastAPI Cloud?

About "The server does not start with the example secrets" in [setup](product/operation/setup.md).
The deployment workflow prepares the database in development mode, taken from the settings file in the repository.
If the password secret is missing there, the administrator is created with `changethis` and only a warning appears.

- No: the sentence becomes "Outside development mode it refuses to start or to prepare the database ...", and the workflow follows.
- Accepted: add "Preparing the database on FastAPI Cloud does not check this".

## What does a user's item count include?

About "A user's list shows their own items" in [items](product/items/items.md).
For an ordinary user, the number given with the list counts everybody's items.

- Their own (looks meant): add "The list says how many items of theirs exist", and the code follows.
- All items: add "The list says how many items exist in the whole product".

## Does a new password end earlier sign-ins and reset links?

About "A sign-in lasts 8 days by default" and the reset link in [signing in](product/accounts/signing-in.md).
Today changing or resetting a password ends no sign-in, and a reset link works again and again until it expires.

- It should end them: add "A new password ends all sign-ins and reset links", and the code follows.
- Links only: add "A reset link works once", and the code follows.
- Keep: add "Sign-ins and reset links stay valid until they expire, also after a new password".

## May administrators set passwords shorter than 8 characters?

About "An administrator can set everything about an account" in [managing accounts](product/accounts/administration.md).
The limit holds when an account is created, but not when its password is changed: then even an empty one is taken.
The owner of a password shorter than 8 characters can't change it while signed in.

- No (looks meant): the last sentence becomes "A password that an administrator sets has 8 to 128 characters", and the code follows.
- Yes: add "A password changed by an administrator may be shorter".

## Should asking for a reset link hide which addresses have accounts when email is not set up?

About "A forgotten password is reset through a link sent by email" in [signing in](product/accounts/signing-in.md).
Without email, a known address gets a server error and an unknown one the usual answer.
Signing up tells anyway whether an address has an account.

- Always hide: the sentence becomes "The answer is the same whether the address has an account or not", and the code follows.
- Hiding doesn't matter: the sentence and the decision about the stand-in hash go.
- Only with email: nothing changes.

## Can the product be left without an administrator?

About "An administrator can't delete their own account" in [managing accounts](product/accounts/administration.md).
Administrators can't delete themselves, but can deactivate their own account or make it ordinary, also the last one.

- Never without one: add "Administrators can't deactivate or demote themselves", and the code follows.
- Allowed: add "Administrators can deactivate or demote themselves, also the last one".

## Do capital letters make a different address?

About "No two accounts have the same address" in [accounts](product/accounts/general.md).
Addresses that differ only in capitals before the `@` make separate accounts.
After it, capitals are evened out when an account is saved but not at sign-in, so typing them there fails.

- Capitals never matter: the sentence becomes "No two accounts have the same address, however it is capitalised", and the code follows.
- They matter before the `@` only: add that sentence, and sign-in follows.

## Is the preview of the reset email needed?

About the page on which an administrator can see the reset email of any account, which no entry states yet.
From reading the code, not from running it: the answer carries a malformed header, which a real web server is likely to reject.
The preview also contains a working link for that account.

- Keep: add "Administrators can see the reset email of any account as a page" to [signing in](product/accounts/signing-in.md), and the code is repaired.
- Remove: no sentence is added, and the code goes.

## Are these goals, constraints and reasons right?

They are guessed from the code and its documents.
This covers the goals in [accounts](product/accounts/general.md), [items](product/items/items.md) and [setup](product/operation/setup.md),
all constraints and the reasons of the decisions in [technical](technical/general.md) and [security](technical/security.md).

- Right: they stay as they stand.
- Wrong: correct or delete them here or in place.
