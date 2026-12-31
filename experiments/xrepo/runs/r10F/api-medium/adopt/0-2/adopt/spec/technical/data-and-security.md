# Data and security

## Decisions

### Sign-in and reset links are signed tokens that the server doesn't store

Reason: the server needs no session storage.
Changing the signing key ends every sign-in and every open reset link.

### Passwords are stored as Argon2 hashes

Older bcrypt hashes are still accepted and are replaced at the next sign-in.
Reason: Argon2 is the stronger method, and nobody has to reset a password for the change.

### Accounts and items are identified by random UUIDs

Reason: identifiers can't be guessed or counted.

### The database changes only through migrations

They are applied while the database is prepared, before the server starts.
Reason: existing installations keep their data when the model changes.
