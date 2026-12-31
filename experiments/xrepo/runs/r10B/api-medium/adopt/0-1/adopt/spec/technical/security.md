# Security

## Decisions

### Sign-ins and reset links are signed tokens that the server does not store

Reason: any server process can check them with the signing key alone.

### Passwords are hashed with Argon2; older bcrypt hashes are accepted and replaced at sign-in

Reason: Argon2 is the stronger one, and nobody has to reset a password because of the change.

### A sign-in with an unknown address still checks the password against a stand-in hash

Reason: the time of the answer should not tell which addresses have accounts.
