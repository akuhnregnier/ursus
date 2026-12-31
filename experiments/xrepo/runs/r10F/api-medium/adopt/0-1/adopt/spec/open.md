# Open questions

## Items: who may read a single item

Changing and deleting are limited to the owner and administrators.
Reading one item by its identifier works for every signed-in user, although a test expects a refusal.

- Owner and administrators only: "Only the owner or an administrator can read, change or delete an item."
- Every signed-in user: "Any signed-in user who knows an item can read it."

## Items: the number shown with a user's own list

A user who isn't an administrator gets their own items, but the number beside them counts everybody's.

- Own items: "A list of items says how many items the user can see in it."
- Everybody's, on purpose: "Every user learns how many items there are in total."

## Setup: the deployment to FastAPI Cloud runs in development mode

Its database preparation reads the development settings file from the repository.
If a secret is missing there, "changethis" is accepted, and the first administrator can be created with that password.

- A fault: "A deployment stops when a secret is missing or still an example."
- Accepted: "The preparation before a deployment to FastAPI Cloud accepts example secrets."

## Forgotten passwords: a used link keeps working

A recovery link can be used again until it expires, also after the password was changed.

- Once only: "A recovery link stops working once the password has changed."
- As it is: "A recovery link can be used any number of times until it expires."

## Sign-in: a new password doesn't end other sign-ins

After a password change or reset, earlier sign-ins go on until they expire.

- End them: "A new password signs the account out everywhere else."
- As it is: "Changing a password leaves existing sign-ins valid."

## Passwords: administrators can set one of any short length

When changing an account, an administrator can set a password shorter than 8 characters, even an empty one.
Its owner then can't use it to change the password.

- Same limits: "A password has 8 to 128 characters, however it is set."
- Exception wanted: "An administrator changing an account can set a shorter password."

## Forgotten passwords: without email set up, the answer gives accounts away

A request for a registered address then fails with an error, while an unknown one gets the usual message.

- Always the same: "The answer never says whether the address has an account."
- Say it is unavailable: "Without email, every request for a link is refused alike."

## Signing up: it says that an address is taken

Sign-in and recovery avoid telling who has an account, but signing up answers that the address exists already.

- Accepted: "Signing up tells whether an address has an account."
- Hide it: "Nothing that a visitor can do tells whether an address has an account."

## Managing accounts: administrators can lock themselves out

They can't delete themselves, but can deactivate their own account or give up their rights, even as the last one.

- Prevent it: "Administrators can't deactivate or demote themselves."
- Allow it: "Administrators can deactivate or demote themselves, also the last one."

## Accounts: capital letters in email addresses

Addresses that differ in capitals before the "@" count as different accounts.
Capitals after it are made small when the address is saved, but not when somebody signs in or asks for a recovery link.

- Ignore capitals: "Capital letters in an email address make no difference."
- As it is: "An email address has to be typed with the same capitals as it was saved."

## Goals and reasons: are these guesses right

Written from the code, so please confirm or correct them: every goal in `product/`; all constraints, that is both hosting ways, PostgreSQL, settings from the environment and 90 percent test coverage; the reasons of the decisions about one server for both, unstored sign-ins, Argon2, UUIDs, migrations and generated email layouts.

- Right: the sentences stay and this question goes.
- Wrong: your wording replaces them.
