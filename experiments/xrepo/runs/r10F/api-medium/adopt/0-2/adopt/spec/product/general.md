# The whole product

The server is what the web app and other programs talk to.
It manages accounts and the items that belong to them.

## Rules

### There are ordinary users and administrators

Every account is one of the two.
What only an administrator may do is refused to everybody else.

### Using an account needs a sign-in token

A request that needs a signed-in person and carries no token is refused with status 401.
A token that is forged or has expired is refused with status 403.
The token of an account that is switched off is refused with status 400.

### Changes to an account count at once

Switching an account off, or giving or taking administrator rights, applies from the next request, also for tokens that were issued before.
