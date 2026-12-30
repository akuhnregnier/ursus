# Signing up and signing in

## Goals

### Get in without help

As a visitor I want to make an account and to get back into it when I have forgotten my password, so that I need nobody to do it for me.

## Rules

### Anyone can sign up

The new account is active at once and is no administrator.
The address is not confirmed by email, and signing up does not sign the person in.
An address that already has an account is refused, and the answer says so.

### Signing in takes the address and the password

A wrong password and an unknown address get the same answer.
At sign-in, that an account is deactivated is told only after its right password.

### A sign-in lasts 8 days

The operator can set another duration.
The server has no sign-out: a program signs out by forgetting what it was given.

### A request with a bad sign-in is refused

One without a sign-in is answered as not signed in (401).
One with a sign-in that is expired or not genuine is answered as forbidden (403).

### A forgotten password is replaced through a link sent by email

The link leads to the web application, at the configured address, and works for 48 hours unless the operator sets another time.
A deactivated account can't set a password with it.

### Asking for a password link does not tell whether an account exists

With email set up, the answer is the same for a known and an unknown address.
