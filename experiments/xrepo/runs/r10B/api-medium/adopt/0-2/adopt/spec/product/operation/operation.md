# Running the server

## Goals

An operator puts the server into service and notices that it works, without leaving it open through default secrets.

## Rules

### The server refuses default secrets outside development

It doesn't start if the signing key, the database password or the first superuser's password is `changethis`.
In development mode it only warns.

### E-mail needs a mail server and a sender address

Without both, the server sends no announcement of new accounts, and accounts are created all the same.
The sender's name is the project's name unless the operator sets another.

### Superusers can send a test e-mail

If the server can send e-mail, it goes to any address they name.
The answer doesn't prove that the e-mail arrived.

### Anybody can ask whether the server is up

The answer says that the server responds, not that the database or e-mail works.

### Web pages elsewhere can't read what the server answers

A browser lets a page from another origin read answers only if that origin is the configured address of the web app.

### Errors can be reported to Sentry

This happens only if the operator configures it, and never in development mode.

### Development mode lets anybody create accounts

It is meant for tests.
A deployed server has it off unless the operator switches it on, and the local development settings switch it on.
