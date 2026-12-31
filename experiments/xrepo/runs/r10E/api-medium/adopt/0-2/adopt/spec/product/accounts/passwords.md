# Changing and recovering passwords

## Goals

As a user who forgot their password I want to set a new one by email, so that I don't need an administrator.

## Rules

### Users change their own password with the current one

The new password has 8 to 128 characters and differs from the current one.
Administrators can also set their own password as they set anybody's, without the current one.

### A recovery link can be requested for an email address

Where sending email is set up, the answer reads the same whether or not an account has that address.
The email goes only to an address that has an account, and links to the page for setting a new password under the configured address of the web app.
This doesn't work for an address that contains a slash.

### A recovery link sets a new password for 48 hours

48 hours is the default.
The link works only while the account keeps the address it was sent to.
The new password has 8 to 128 characters.
A link for a deactivated account is refused.

### Administrators can see a user's recovery email

They can ask for the text of the recovery email for any account, including its link, without it being sent.
