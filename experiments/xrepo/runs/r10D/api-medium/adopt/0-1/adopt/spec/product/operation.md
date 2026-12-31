# Operating the server

## Goals

As the operator I want to set up and watch a deployment safely, so that nobody gets in through a forgotten default.

## Rules

### Preparing a deployment creates the first admin

The preparation step brings the database up to date and creates an admin with the configured address and password.
If an account with that address exists, it is left as it is.

### Default secrets are refused outside development mode

The server does not start while the signing key, the database password or the first admin's password is `changethis`.
In development mode it only warns.

### Development mode lets anyone create accounts

In this mode an account can be created without signing in, without the checks that apply elsewhere.
Outside development mode this way doesn't exist.

### Email needs a mail server and a sender address

Without both, no email is sent.
The sender's name is the project name unless another one is configured.

### Admins can send a test email

It goes to the address they enter.
The server's answer does not prove that the email arrived.

### The health check says that the server answers

It does not check the database or email.

### Errors are reported to Sentry when configured

This needs a Sentry address and happens only outside development mode.
