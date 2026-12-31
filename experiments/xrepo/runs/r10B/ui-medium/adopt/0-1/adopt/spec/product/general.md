# The whole application

## Goals

As a developer of React applications I want to see a small but complete application built with good practices, so that I can take them over into my own.

## Rules

### The application itself needs an account

The start page, logging in, registering and the page for unknown addresses are open to everybody.
A visitor who opens any other page of the application without being signed in ends up at the log-in page.

### The start page leads in

"Get started" opens the dashboard for somebody who is signed in, and the log-in page for everybody else.

### The dashboard says who you are

It greets a person by first and last name, names their role and lists things that the role allows.

### An unknown address says so

It shows "404 - Not Found" with a link to the start page.

### A failed request is announced

A message titled "Error" gives the server's reason, or what went wrong if the server gave none.

### Saving and deleting are confirmed

Creating, changing or deleting something inside the application shows a message that says what was done.

### Messages stay until they are closed

No message disappears after a while.

### Forms open in a side panel

Creating and changing discussions, writing comments and changing the profile happen in a panel beside the page.
The panel closes once saving succeeded, and stays open if it was refused.
Closing it throws away what was typed.
A required field that is left empty is marked "Required", and nothing is sent.

### Deleting asks first

A discussion, comment or person is deleted only after a second confirming click.

### Written text can't run code

Nothing that one person writes can run as a program in another person's browser.

### Open pages don't follow other people

The application doesn't regularly ask for news while a page stays open.
Reloading shows what others have changed.
