# Signing up and signing in

## Goals

As a visitor I want to get my own account and get back into it, so that what I keep there is there for me.

## Rules

### Anybody can create an account

It takes an email address and a password, and optionally a name.
The account is active at once, without confirming the address, and is not an administrator.

### A sign-in lasts 8 days

After that the user signs in again.

### A failed sign-in doesn't say which part was wrong

An unknown address and a wrong password get the same answer.
The server checks a password also for an unknown address, so that the time it takes doesn't easily give the difference away.
