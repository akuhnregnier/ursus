# Emails

## Goals

- As a user I want to get by email what I need to get into my account, so that nobody has to hand it to me.

## Rules

### Email is set up with a mail server and a sender address

Both have to be configured.
The sender's name is the project's name, unless configured otherwise.

### The server writes three kinds of email

The announcement of a new account holds the email, the password and a link to the web app.
The password recovery email holds the recovery link and says for how many hours it is valid.
The test email says to which address it was sent.
Each carries the project's name in its subject.

### A superuser can send a test email to any address

This takes [email set up](#email-is-set-up-with-a-mail-server-and-a-sender-address).
The address needs no account.
