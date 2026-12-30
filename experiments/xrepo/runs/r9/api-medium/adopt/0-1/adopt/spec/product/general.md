# The whole server

This spec describes the server and its programming interface, not yet the web app.

## Goals

As somebody who starts a new product I want accounts, sign-in and a first kind of personal record ready to use, so that I can build my own features on top.

## Rules

### There are users and administrators

Every account is either a normal user or an administrator.
An administrator may manage all accounts and all items.

### Everything needs a sign-in unless stated otherwise

Without signing in, somebody can only register, sign in, ask for a password reset, set a new password with a reset link, check that the server is up, open the web app and read the interface documentation.
In development mode one can also create accounts without signing in.

### A deactivated account can do nothing

A deactivated account can't sign in, can't use a sign-in it already has and can't set a new password.
Its data is kept.

### Passwords have 8 to 128 characters

This holds when an account is created by registration or by an administrator, and when its holder changes or resets the password.
Accounts created without a sign-in in development mode are not checked.

### Email addresses and names are limited

An email address has to be a valid one with at most 255 characters.
A full name is optional and has at most 255 characters.
Accounts created without a sign-in in development mode are not checked.

### Each email address belongs to one account

Registering, creating or changing an account with the email address of another account is refused.

### Passwords are never shown or stored readably

The server keeps only a one-way hash of a password and never returns it.
The one place where a password is sent out is the welcome email for an account that an administrator created.
