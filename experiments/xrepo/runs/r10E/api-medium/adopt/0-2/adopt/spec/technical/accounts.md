# Accounts and sign-in

## Decisions

### Sign-ins and recovery links are signed tokens that the server doesn't store

Reason: the server needs no record of sessions.
Changing the signing key makes all of them invalid.

### Passwords are hashed with Argon2

Reason: it is the current standard, and older bcrypt hashes are converted as users sign in.

### Users and items have random identifiers

Reason: identifiers can't be guessed and don't show how many records there are.
