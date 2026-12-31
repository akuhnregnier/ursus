# Email

## Goals

As somebody who runs the product I want to use my own mail provider, so that users get messages from me.

## Rules

### Email is on when a mail server and a sender address are configured

Without them the product runs, and accounts can still be created.

### Emails carry the product's name

The subject starts with it.

### A mail server that fails doesn't make the request fail

When the server can't be reached or refuses the message, the failure is only written to the log.
An account that an administrator created stays.
