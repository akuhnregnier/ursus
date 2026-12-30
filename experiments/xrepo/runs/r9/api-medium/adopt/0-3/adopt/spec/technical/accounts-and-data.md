# Accounts and data

## Decisions

### A sign-in is a signed token that the server does not store

The account is looked up on every request, so deactivating or deleting it takes effect at once.
Password links are signed tokens of the same kind, with the same key.
Reason: the server needs no store of sessions.

### Passwords are stored only as Argon2 hashes, and Bcrypt hashes are still accepted

A Bcrypt hash is replaced by an Argon2 one when its owner signs in.
Reason: accounts from earlier versions keep working.

### Records are identified by random UUIDs

Reason: an identifier can't be guessed and does not tell how many records there are.

### The database changes only through migrations

The deployment steps run them before a new version starts to serve.
Reason: existing installations keep their data.
