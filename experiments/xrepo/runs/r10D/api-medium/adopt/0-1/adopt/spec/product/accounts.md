# Accounts and sign-in

## Goals

As a person I want my own account that I can get back into when I forget the password, so that my data stays with me.

## Rules

### Anyone can create an account

It takes an email address and a password, and a full name if wanted.
The account is active at once and is not an admin.
The address is not confirmed and no email is sent.
An address that already has an account is refused with a message that says so.

### A password has 8 to 128 characters

This applies when somebody creates an account, when an admin creates one, and when a password is changed by its user or reset by link.

### Email addresses and full names have at most 255 characters

The full name is optional.

### Passwords are stored only as hashes

A password kept in the older bcrypt form still works and is converted at the next sign-in.

### Sign-in takes email address and password

A wrong password and an unknown address get the same message.
A deactivated account with the right password is told that it is inactive.

### A sign-in lasts 8 days by default

Changing or resetting the password does not extend it.

### Users change their own name and email address

A new address takes effect at once, without confirmation and without asking for the password.
An address that belongs to another account is refused.

### Changing the own password needs the current one

The new password must differ from the current one.

### A forgotten password is reset by a link sent by email

The link leads to the configured app address and works for 48 hours by default.
It no longer resets that account once the account's email address has changed.
A deactivated account can't use it.
When email is set up, asking for a link gets the same answer whether or not the address has an account.

### Users who aren't admins can delete their account

Their items are deleted with it, for good.
Admins can't delete their own account.
