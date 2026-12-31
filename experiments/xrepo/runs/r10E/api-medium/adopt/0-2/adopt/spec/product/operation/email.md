# Email

## Goals

As an operator I want to check that email is delivered, so that users don't first find out that it isn't.

## Rules

### Sending email needs a mail server and a sender address

Without both, no account announcement is sent.
The sender's name is the project name by default.

### Administrators can send a test email

Where sending email is set up, it goes to any address they name.
