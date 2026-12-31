# Running the product

## Goals

As whoever runs the product I want to set it up with a first administrator and see that it works, so that others can start using it.

## Rules

### Preparing the database creates the first administrator

Email address and password come from the settings.
If an account with that address exists already, it is left as it is.

### Email is optional

The server sends email only if a mail server and a sender address are set.
The sender's name is the project's name unless another is set.

### An administrator can send a test email

It goes to any address they name, when the server is set up to send email.

### A health check says that the server is running

It needs no sign-in and doesn't look at the database.

### Errors can be reported to Sentry

This happens when a Sentry address is set and the server isn't in development mode.

### In development mode anybody can create accounts directly

This needs no sign-in, and neither the length of the password nor the form of the address is checked.
Outside development mode this way doesn't exist.
