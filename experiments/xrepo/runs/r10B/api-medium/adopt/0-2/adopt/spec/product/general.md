# The product as a whole

## Goals

People keep their own list of items behind their own account.

## Rules

### There are users and superusers

A superuser is an administrator: they manage all accounts and can list, change and delete everybody's items.
Every other user manages their own account and their own items.

### Accounts and items need a sign-in

Without signing in, somebody can only sign up, sign in, ask for a password reset, set a new password with a reset link and ask whether the server is up.
A server in development mode also lets them create accounts in a second way.
Looking up the description of the programming interface needs no sign-in either.

### Long lists come in pages

A list of accounts or items returns at most 100 entries unless the caller asks for another number.
The caller can skip entries to get the following ones.
Among entries whose creation time is known, the newest comes first.

### Other programs use the same interface as the web app

The web app and other programs sign in and work with accounts and items under the address path `/api/v1`.
The server publishes a machine-readable description of this interface and a page to try it out.
