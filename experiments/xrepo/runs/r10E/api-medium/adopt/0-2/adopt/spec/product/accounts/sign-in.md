# Sign-in

## Goals

As a user I want to sign in with my email address and password, so that only I get at my account.

## Rules

### Signing in takes email address and password

A wrong password of up to 72 bytes and an unknown address get the same answer.
A deactivated account is told that it is inactive, but only after the right password.

### A sign-in lasts eight days

Eight days is the default.
After that the user has to sign in again.

### The database keeps passwords only as hashes

A user record that the server returns contains neither the password nor its hash.

### Passwords stored in the older format keep working

A password of up to 72 bytes stored as a bcrypt hash is accepted, and is stored in the current format at the next successful sign-in.
