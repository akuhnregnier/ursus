# Accounts and sign-in

## Decisions

### Sign-ins and reset links are signed tokens that the server doesn't store

One secret key signs both.
Reason: any server process can check them without shared session storage.

### Passwords are hashed with Argon2, and bcrypt is still verified

Reason: accounts with older bcrypt hashes must not be locked out.

### A sign-in with an unknown address still checks a password

It checks against a fixed dummy hash.
Reason: a faster answer would reveal which addresses have no account.

### Records are identified by random UUIDs

Reason: identifiers can't be guessed or counted.
