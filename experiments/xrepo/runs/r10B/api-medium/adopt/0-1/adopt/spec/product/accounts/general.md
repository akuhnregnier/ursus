# Accounts

## Goals

- As a person I want an account of my own, so that what I store is kept for me.
- As an administrator I want to manage who has an account and what they may do, so that only the right people use the product.

## Rules

### An account has an email address, a password and, if wanted, a name

The address is how the person signs in.
No two accounts have the same address, written the same way.
Address and name have at most 255 characters each.

### There are two kinds of account

An account is an ordinary one or an administrator's, and it is active or deactivated.

### Passwords are not stored readably

The server keeps only a scrambled form from which the password can't be read back.
Account details read through the interface never include a password.
