# Running the product

## Goals

As whoever runs the product, I want to set it up for my own installation and be warned of unsafe settings, so that it is safe to open to others.

## Rules

### Setting up creates the first superuser

The setup step run at each deployment creates a superuser with the configured email address and password, if no account has that address.
An account that already has the address is left as it is.

### The example secret is refused outside development

The server doesn't start if the signing key, the database password or the first superuser's password is still `changethis`.
In development it only warns.

### Email is optional

Email is set up when a mail server and a sender address are configured.
Without it, superusers can still create accounts, and no welcome message is sent.

### Superusers can send a test email

When email is set up, it goes to any address they name.

### Anyone can check whether the server is up

The answer doesn't say whether the database can be reached.

### Errors can be reported to Sentry

This happens when a Sentry address is configured, and never in development.

### Development has a shortcut for creating accounts

In development mode, anyone can create an account without signing in and without the usual checks.
Outside development mode the shortcut doesn't exist.
