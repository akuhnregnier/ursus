# Open questions

## May a user read another user's item?

About "The list of items shows your own" and "Only the owner and superusers can change or delete an item".
Looking up a single item by its identifier checks only that somebody is signed in, while a test expects a refusal.

- No: "Only the owner and superusers can read, change or delete an item." The server has to follow.
- Yes: "Anybody signed in who knows an item's identifier can read it." The test has to go.

## What does the item count say to a normal user?

About "The list of items shows your own".
The list holds their own items, but the number beside it counts everybody's.

- Their own: "The list says how many items you can see in all." The server has to follow.
- Everybody's: "The list says how many items the whole product holds."

## Can a reset link be used more than once?

About "A reset link expires after 48 hours".
It can set the password again and again until it expires, also after the password was changed.

- Once: "A reset link stops working once the password has changed." The server has to follow.
- Again and again: "A reset link works any number of times until it expires."

## What happens to a password reset when e-mail isn't set up?

About "A forgotten password is reset by e-mail".
An address with an account gets a server error, an unknown one the usual answer, so anybody can tell them apart.

- Same answer: "The answer never says whether an account has the address." The server has to follow.
- Accepted: "A server without e-mail shows by an error that an account exists."

## Do password rules bind a superuser who changes an account?

About "The usual ways of setting a password ask for 8 to 128 characters".
When a superuser changes an existing account, even a one-character or empty password is accepted.
Its owner then can't change it in their settings.

- Yes: "Every password has 8 to 128 characters." The server has to follow.
- No: "A superuser may set a shorter password for an existing account."

## Does a new password end earlier sign-ins?

About "A sign-in lasts 8 days".
Changing or resetting a password leaves every earlier sign-in working until it expires.

- Yes: "A new password signs the account out everywhere else." The server has to follow.
- No: "Earlier sign-ins stay valid after a new password."

## Must there always be an active superuser?

About "A superuser can't delete their own account".
Superusers can take away their own rights or deactivate themselves, also the last one.

- Yes: "There is always at least one active superuser." The server has to follow.
- No: "Superusers can give up their own rights, even the last one."

## Do capital letters make another address?

About "An account is known by its e-mail address".
Addresses that differ in capitals before the @ make separate accounts.
The part after the @ is stored in small letters, but signing in compares what was typed exactly.

- No: "Capitals don't matter in an address." The server has to follow.
- Yes: "An address is compared letter by letter, capitals included." Signing in then has to treat it as it was stored.

## Should superusers be able to preview a reset e-mail?

About "A forgotten password is reset by e-mail".
There is a preview for superusers, holding a working reset link for any account.
Judging by the code alone, it fails on a real server because of a malformed response header.

- Yes: "Superusers can see the reset e-mail of any account, with a working link." The server has to be fixed.
- No: no sentence is added, and the preview is removed.

## Should setting up on FastAPI Cloud refuse default secrets?

About "The server refuses default secrets outside development".
The deployment workflow prepares the database with the project's development settings.
A default or missing superuser password then only warns, and the first superuser can be created with `changethis`.

- Yes: "Setting up a deployment refuses default and missing secrets." The workflow has to follow.
- No: "Only the running server refuses default secrets."

## Are these guessed goals and reasons right?

The code states no goals and hardly any reasons, so these are guesses:
the goals in the product, accounts, items and operation files,
the reasons of all decisions,
and that the two ways of hosting and the use of PostgreSQL are constraints and not only what the template happens to offer.

- Yes: they stay as they are.
- No: say which, and what holds instead.
