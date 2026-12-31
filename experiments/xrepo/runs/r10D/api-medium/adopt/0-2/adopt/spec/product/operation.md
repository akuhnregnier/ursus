# Running the server

## Goals

- As the operator I want to set up and watch an installation through its settings, so that I can run it safely without changing code.

## Rules

### A new installation has a first admin

The setup step creates an admin account with the configured address and password on a new installation.

### Placeholder secrets are refused

Outside development the server does not start while the signing key, the database password or the first admin's password is `changethis`.
In development it only warns.

### Email needs a mail server and a sender

Email is set up when both a mail server and a sender address are configured.
The sender's name is the project name by default.

### Admins can send a test email

With email set up, an admin can have the server send a test email to any address.

### Other systems can ask whether the server runs

A health check answers without sign-in while the server runs.
It does not check the database.

### The API describes itself

The API description and its interactive documentation pages are open to anyone, also outside development.

### Other websites can't read the server's answers

A browser lets a page from another address read the server's answers only if that address is the configured address of the web app.

### Development has an open way to create accounts

Only in development, anyone who reaches the server can create an account through a separate private address, without sign-in.

### Errors can be reported to Sentry

If a Sentry address is configured, the server reports errors and performance data there, except in development.
