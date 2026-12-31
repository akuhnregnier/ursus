# Sign-in

## Decisions

### Sign-ins are signed tokens that the server doesn't store

Reason: any server process can check them without a shared list of sessions.

### Passwords are stored as Argon2 hashes

Older bcrypt hashes are still accepted and replaced at the next sign-in.
Reason: accounts made with the earlier method keep working.

### An unknown email address costs a password check too

Reason: the time a failed sign-in takes should not show whether the address is registered.
