# Accounts

## Goals

As a visitor I want my own account that I can keep up to date and remove, so that I control my data.

As an administrator I want to manage everybody's accounts, so that I decide who can use the product.

## Rules

### Anyone can register

A visitor registers with an email address, a password and optionally a full name.
The new account is active at once, without confirming the email address, and is a normal user.
Registering with an address that already has an account is refused, and the message says that it exists.

### Users see and change their own account

A signed-in person can see their account and change its full name and email address.
A new email address takes effect at once, without confirmation.
They can't change their own role or deactivate themselves this way.

### Changing the own password needs the current one

The new password has to differ from the current one.

### Users can delete their own account

The account and all its items are removed permanently.
Administrators can't delete their own account.

### Only administrators see and manage other accounts

A normal user who asks for another account is refused, whether it exists or not.

### Administrators see all accounts

The list shows the newest accounts first and says how many there are in total.
It returns 100 accounts unless another number or a starting point is asked for.

### Administrators create accounts

They choose email address, password, full name, role and whether the account is active.
Without a choice it is an active normal user.
If email is set up, the person gets a welcome email with their address, their password and a link to the product.

### Administrators change any account

They can change email address, full name, password, role and whether the account is active.
What they don't mention stays as it is.

### Administrators delete accounts

Deleting an account removes all its items permanently.
An administrator can't delete their own account.
