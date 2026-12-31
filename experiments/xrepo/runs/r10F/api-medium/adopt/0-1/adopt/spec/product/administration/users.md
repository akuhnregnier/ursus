# Managing accounts

## Goals

As an administrator I want to add, change and remove accounts, so that the right people have the right access.

## Rules

### Only administrators manage other accounts

Other users can't list, create, change or delete accounts, and can't look up anybody else's.
Taking away somebody's administrator rights takes effect at once.

### Administrators see all accounts

The list also says how many there are.

### Administrators create accounts

They choose address, password and name, and whether the account is active and an administrator.

### A new user is sent the password by email

This happens when an administrator creates the account and email is set up.
The email contains the address, the password and a link to the web app.

### Administrators can change any account

They can change address, name and password, activate or deactivate it, and give or take administrator rights.

### Administrators can delete any other account

This includes other administrators.
The account's items are deleted with it, for good.
Administrators can't delete their own account.

### Administrators can see the recovery email for any account

It contains a working recovery link, and nothing is sent.

### Administrators can send a test email

Where email is set up, it goes to any address they give, to try out the setup.
