# Emails

## Goals

As a user I want to get by email what I need to get into my account, so that nobody has to hand it to me.

## Rules

### Email is optional

It is set up when the server has a mail server and a sender address.
By default the sender name is the project's name.

### A new account made by an administrator gets a welcome email

It goes out if email is set up, and holds the address, the password and a link to the web app.
People who sign up themselves get no email.

### An administrator can send a test email

It goes to any address the administrator names.

### An administrator can look at an account's recovery email

The answer is meant to show the email, with a working recovery link, instead of sending it.
