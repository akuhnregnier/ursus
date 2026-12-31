# Open questions

Answer below each question. The sentences named then go into the spec, and the code follows where needed.

## Who may read a single item

The spec says that owners and superusers can read an item.
The server lets every signed-in user read any item whose identifier they know, while an existing test expects a refusal.

- Only owner and superuser: "Somebody else who tries to read, change or delete it is refused."
- Everybody signed in: "Every signed-in user can read any item whose identifier they know."

## The number of items shown to an ordinary user

The list says how many items there are in all, and the spec states this for superusers only.
An ordinary user is told the number of everybody's items, not of their own.

- Own items: "The list says how many items the user may see."
- All items: "Every user is told how many items there are in all."

## Password recovery and test email without email set up

The server tries to send anyway and fails.
For recovery, only an existing account gets the error, so anybody can find out who has one.

- Same answer always: "Without email set up, recovery answers as usual and sends nothing, and a test email is refused with a message."
- As it is: "Without email set up, recovery fails for registered emails."

## Placeholder secrets when the database is prepared during deployment

The server refuses `changethis` outside development mode.
The deployment to FastAPI Cloud prepares the database with the repository's local settings, which turn development mode on.
A secret that was not set there falls back to `changethis`, so the first superuser can be created with that password.

- Must refuse: "Preparing a deployed database stops when a secret is missing or a placeholder."
- Acceptable: "The refusal covers the running server only."

## Short passwords set by a superuser

Passwords have 8 to 128 characters everywhere but when a superuser changes an account, where any shorter one is accepted.
Its user then can't change it in their own account.

- Same limit: "A password set by a superuser has 8 to 128 characters too."
- No lower limit: "A superuser can set a shorter password."

## Tokens after a password change

Changing or recovering a password leaves earlier sign-ins working until they expire.

- Sign out: "A new password ends all earlier sign-ins."
- Keep: "Earlier sign-ins stay valid after a new password."

## Using a recovery link again

A link works any number of times until it expires, also after the password was changed.

- Once: "A recovery link works once, and not after the password changed."
- Until it expires: "A recovery link works as often as wanted until it expires."

## A superuser removing their own rights

A superuser can't delete their own account, but can deactivate it or take away its superuser right, also when it is the last one.

- Refuse: "A superuser can't deactivate themselves or give up their superuser right."
- Allow: "A superuser can do both, also as the last superuser."

## A test email that could not be delivered

The server does not look at the mail server's reply and answers that the test email was sent.

- Report it: "A test email that the mail server doesn't take is reported as failed."
- As it is: "The answer doesn't tell whether the test email was taken."

## Choosing encryption for the mail server

There are two settings, for STARTTLS and for implicit TLS.
The first is on by default and wins, so turning on only the second has no effect.

- Second wins when turned on: "Turning on implicit TLS is enough to use it."
- As it is: "Implicit TLS is used only when STARTTLS is turned off."

## Are these goals and reasons right

The code doesn't say why, so these are guesses; confirm them or correct them.

- All goals in the product files.
- One application for both: only one thing to deploy.
- Migrations: existing data has to survive a new version.
- UUIDs: identifiers can't be guessed and don't show counts.
- Old hashes accepted: nobody has to set a new password.
- Unstored tokens: no store of sessions is needed.
- Running on FastAPI Cloud and on an own server are both requirements, not just two examples.
