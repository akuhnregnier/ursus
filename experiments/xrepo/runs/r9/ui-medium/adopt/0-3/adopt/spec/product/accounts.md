# Accounts

## Goals

As a visitor I want to sign up and either start a team or join one, so that I can take part without being invited by hand.

## Rules

### Registration asks for name, email, password and a team

First name, last name, email and password are required.
The person either names a new team or switches to "Join Existing Team" and picks one from the list.

### Anybody can join any team

No invitation and no approval is needed.

### Team names need not be unique

Two teams may carry the same name, and the list shows both.

### An email address that already has an account can't register again

The person is told that the user already exists.

### Registering logs the person in

### A failed login doesn't say which part was wrong

An unknown email and a wrong password get the same message.

### After login or registration the person arrives where they wanted to go

Somebody who is sent to the login from a page of the application returns to that page afterwards, also if they register instead.
Without such a page they arrive on the dashboard.

### Somebody who is logged in doesn't see the login and registration pages

They are sent on at once.

### A login lasts across reloads

It ends when the person signs out, their account no longer exists, or the browser ends its session.

### Signing out leads to the login page

The page that was open is remembered, and the next login returns to it.

### A request without a valid login leads to the login page

This happens for example after the person's account was deleted while the application was open.
