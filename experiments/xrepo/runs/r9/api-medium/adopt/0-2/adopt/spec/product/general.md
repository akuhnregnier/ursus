# The server as a whole

This spec covers the server: what the web app and other programs can ask of it.
The screens of the web app aren't described yet.

## Goals

As a team that starts a product, we want accounts, sign-in and a first kind of stored content ready to use, so that we can build our own features on them.

## Rules

### There are two kinds of account

Every account is either an ordinary user or an administrator.
Only an administrator can manage other people's accounts and send a test email.

### Only signing up, signing in and recovering a password are open to anyone

The health check, the description of the programming interface and the web app are open to anyone too.
Everything else in a server that runs for real needs a signed-in, active account.

### A refusal tells programs what kind it is

A request without any sign-in is "unauthorised" (401).
A damaged or expired sign-in and a missing right are "forbidden" (403).
A missing item is "not found" (404), and so is a missing account when an administrator asks for it.
A valid sign-in of an account that was deleted is "not found" too.
A valid sign-in of a deactivated account is a "bad request" (400).

### Lists come newest first and in pages

A list of accounts or items starts with the newest, as far as their creation dates are known.
The caller can skip entries and set how many to get; without saying, it gets 100.
The list also gives a total count.
