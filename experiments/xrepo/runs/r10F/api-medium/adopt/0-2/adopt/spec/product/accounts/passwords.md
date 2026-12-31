# Passwords

## Goals

As a person who forgot their password I want to set a new one by email, so that I get back into my account without help.

## Rules

### A signed-in user can change their password

The current password has to be given.
The new one has to differ from it.

### A forgotten password is reset through a link sent by email

The link leads to the reset page of the web app.
It works for 48 hours, unless whoever runs the server sets another time, and the email says how long.
While the account has another email address, the link no longer changes its password.
An account that is switched off can't reset its password.

### Asking for a link doesn't tell whether the address has an account

This holds for the answer to the request while the server is set up to send email.
The answer doesn't confirm that an email was delivered.
