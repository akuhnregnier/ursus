# The product as a whole

## Rules

### Only a few things work without signing in

Without signing in, somebody can create an account, sign in, ask for a password reset link and set a new password with it.
The web app's pages, the interactive API documentation and the health check are public too, also in a deployment.
Development mode adds one more way, described under operation.
Everything else needs a signed-in, active account.

### Only admins manage other accounts

Listing, creating, changing and deleting accounts through account management is for admins only.
A user who isn't an admin can look up their own account by its identifier and no other one.

### Other programs can tell why a request was refused

A request without a sign-in is answered with status 401.
An invalid or expired sign-in is answered with 403.
A sign-in of a deleted account is answered with 404, one of a deactivated account with 400.

### The server never shows passwords with account data

The account data it returns holds neither the password nor its stored form.

### Lists come newest first and in portions

Accounts and items are ordered by the time they were created, newest first.
Entries from before that time was recorded have none and stand before all others.
A list returns 100 entries unless the caller asks for another number, and the caller can skip entries.
The server sets no highest number.

### The web app and the API share one address

The API stands under `/api/v1`.
In a browser, a web page from another address can read the server's answers only if it is the configured app address.
