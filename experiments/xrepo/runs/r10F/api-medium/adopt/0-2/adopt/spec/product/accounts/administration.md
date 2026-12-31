# Managing users

## Goals

As an administrator I want to manage everybody's accounts, so that the right people have access.

## Rules

### Only administrators manage other accounts

They can list, look up, create, change and delete accounts.
They can set name, email address, password, administrator rights and whether an account is switched on.
An address that another account has is refused.
An ordinary user can look up only their own account, and asking for any other is refused whether it exists or not.

### A new account's owner is told by email

This happens when an administrator creates the account and the server is set up to send email.
The email contains the address, the password and a link to the web app.

### Deleting a user deletes their items

Both are gone for good.

### The list of users shows the newest first

It comes in pages of 100 unless another size is asked for, and says how many accounts there are in all.
An account from before creation times were recorded has none and comes before the others.
