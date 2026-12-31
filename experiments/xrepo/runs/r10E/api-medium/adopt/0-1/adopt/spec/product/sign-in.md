# Signing in and passwords

## Goals

A person wants to get into their account, also after forgetting the password, without asking an administrator.

## Rules

### People sign in with email address and password

A wrong password and an unknown address get the same answer, for passwords of up to 72 plain characters.
A deactivated account can't sign in.

### A sign-in lasts 8 days by default

After that the person signs in again.

### A forgotten password is reset through an emailed link

Anybody can ask for a link by giving an email address that contains no slash.
When email is set up, the answer is the same whether or not the address has an account.
The link leads to the web app, is by default valid for 48 hours, and lets whoever holds it choose a new password.
A deactivated account can't be given a new password this way.

### A signed-in person can change their password

For this they give the current password, and the new one has to differ from it.
Administrators can also set their own password through account management, without these two conditions.
