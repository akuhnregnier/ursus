# Technical: signing in

## Decisions

### A sign-in is a signed token that the server doesn't store

Reason: any server process can check it with the signing key alone.

### Passwords are stored as Argon2 hashes, and bcrypt hashes still work

A bcrypt hash is replaced by an Argon2 one at the next successful sign-in.
Reason: accounts from earlier versions keep their passwords.

### Sign-in checks a password even for an unknown address

Reason: the time of the answer shouldn't tell whether an account exists.
