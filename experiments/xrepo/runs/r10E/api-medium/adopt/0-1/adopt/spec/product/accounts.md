# Accounts

## Goals

A person wants to create and look after their own account.

An administrator wants to decide who has access and with which rights.

## Rules

### Anybody can sign up

Sign-up takes an email address, a password and optionally a name.
The new account is an ordinary, active user and can sign in at once, without confirming the address.

### One account per email address

An account can't be created with, or changed to, the address of another account.
Addresses and names have at most 255 characters.

### People see and change their own account

They can change their name and email address, and the new address counts at once, without a password or a confirmation.
They can't change their own rights or activation this way.
An ordinary user can't see or change other accounts.

### Ordinary users can delete their own account

Administrators can't delete their own account.

### Administrators manage all accounts

They can list, view, create, change and delete accounts, including other administrators.
Changing covers email address, name, password, being active and being an administrator.
The list also says how many accounts exist.
They can also see the password reset email of any account, with a working link in it.

### A deleted or deactivated account loses access at once

This also holds for sign-ins made before.

### Deleting an account deletes its items for good

Nothing can be restored.

### The first administrator comes from the settings

When the database is prepared and no account has the configured address, an administrator is created with the configured password.
A configured password that doesn't have 8 to 128 characters makes the preparation fail.
An account that already has this address is left as it is.
