# The product as a whole

This spec describes the server so far, not the web app.

## Goals

- As a developer I want a working base with accounts and sign-in, so that I can start on what is special about my own product.

## Rules

### The programming interface needs signing in, with few exceptions

Without signing in, somebody can sign in, create an account, ask for a password recovery email, set a new password with a recovery link, and ask whether the server is up.
The description of the programming interface and its interactive documentation are open to everybody too.
Development mode adds one more such address, see [operation](operation.md).

### A superuser manages the whole product

Every account is either a superuser or an ordinary user.
What only a superuser may do is refused to everybody else.

### A token is checked against the account on every use

A request without a token is refused.
A token that is damaged or expired is refused with status 403.
A token of a deleted account is refused with status 404, and one of an inactive account with status 400.
Deactivating an account or changing its superuser right takes effect on its next request.

### Input that breaks a limit is refused

A value that is missing, too short, too long or not an email address where one is asked for is refused with status 422.

### Browsers may call the server from one other address only

The configured address of the web app is the only other origin whose pages may call the server from a browser.
