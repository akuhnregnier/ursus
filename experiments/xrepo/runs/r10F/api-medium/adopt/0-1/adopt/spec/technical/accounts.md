# Accounts and sign-in

## Decisions

### Sign-ins are signed tokens that the server doesn't store

Every request that needs a sign-in looks up the account again, so deactivating or deleting it counts at once.
Reason: the server keeps no session state.

### Passwords are stored as Argon2 hashes

Older bcrypt hashes are still accepted and replaced at the next sign-in.
Reason: existing users keep their passwords while the protection gets stronger.
