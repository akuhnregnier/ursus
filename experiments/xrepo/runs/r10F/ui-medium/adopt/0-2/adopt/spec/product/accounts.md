# Accounts

## Goals

As a visitor I want to create my own account and come back to it, so that what I write is known as mine.

## Rules

### Registering asks for name, email, password and a team

First name, last name, email address and password have to be filled in.
The user either names a new team or picks an existing one.
A successful registration signs the user in.

### Registering refuses an email address that is taken

An address that an account already has, written the same way, can't be registered again.

### A refused sign-in doesn't say which part was wrong

When the server refuses a sign-in, the message is the same for an unknown address and a wrong password.

### After signing in you arrive where you were going

A visitor who was sent to sign-in from a page returns to that page after signing in or registering, without anything that followed a "?" in its address.
Without such a page the dashboard opens.
Somebody who is already signed in and opens sign-in or registration is sent on in the same way.

### A sign-in survives a reload

Reloading the page doesn't sign the user out.

### Signing out leads to the sign-in page

Signing in again from there returns to the page where the user signed out.

### Users change their own name, email and bio

The profile page shows first name, last name, email, role and bio.
The profile form changes the two names, the email address and the bio.
The names and a well-formed email address are required, the bio may be empty.
The profile page shows a saved change without a reload.
