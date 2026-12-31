# Sign-in and password recovery

## Goals

As a user, I want to get back into my account when I have forgotten my password, so that I don't need anyone's help.

## Rules

### Users sign in with email address and password

A sign-in lasts 8 days, unless the installation sets another time.

### A failed sign-in doesn't tell which part was wrong

An unknown email address and a wrong password get the same answer.

### A deactivated account is shut out at once

It can't sign in, its running sign-ins are refused, and its password can't be reset.

### A new password leaves running sign-ins alone

Sign-ins made before a password was changed or reset last until they expire.

### A forgotten password is reset through a link by email

When email is set up, asking for a link gets the same answer for every address, and a registered address receives the link.
The link leads to the web app and lets its holder choose a new password.
It expires after 48 hours, unless the installation sets another time.
