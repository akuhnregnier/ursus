# Security

## Decisions

### Sign-ins are signed tokens that the server doesn't store

Reason: any server process can check them with the signing key alone.
The account is still looked up on every request.

### New passwords are stored as Argon2 hashes

Older bcrypt hashes are still accepted and replaced at the next sign-in.
Reason: Argon2 is the stronger method, and nobody has to reset a password for the change.
