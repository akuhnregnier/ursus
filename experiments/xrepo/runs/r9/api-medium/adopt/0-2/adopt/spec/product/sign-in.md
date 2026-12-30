# Signing in and passwords

## Goals

As a user I want to sign in and to get back in after forgetting my password, so that my account stays mine and reachable.

## Rules

### Signing in takes an email address and a password

It gives a pass that the caller shows with later requests.
A wrong password and an unknown address get the same message.
A deactivated account is refused, and is told so only after the right password.

### A sign-in lasts eight days by default

After that the user signs in again.

### A deactivated or deleted account loses access at once

This also holds for people who are already signed in.

### A password has at least 8 and at most 128 characters at sign-up, in a new account from an administrator and at a reset

The same holds when users change their own password.

### Changing your own password needs the current one

The new password has to differ from the current one.

### Asking for password recovery doesn't say whether the address has an account

While email is set up, the answer is the same for every address.
Only an address with an account gets an email.

### The recovery email holds a link to choose a new password

The link leads to the web app and by default works for 48 hours.
A damaged or expired link is refused, as is a link for an address that no account has.
A deactivated account can't use it.
