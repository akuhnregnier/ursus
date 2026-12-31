# Accounts and sign-in

## Decisions

### Sign-ins and reset links are signed tokens that the server doesn't store

Both are signed with the one secret key, so changing it ends all of them.
Reason: any server process can check them without shared state.

### Passwords are stored only as Argon2 hashes

Older bcrypt hashes are still accepted and are replaced at the next sign-in.
Reason: existing accounts keep their password after the move to Argon2.
