# The whole product

## Goals

As a developer of React applications I want to see a realistic application built in a way that scales, so that I can take over its practices in my own.

## Rules

### The product is a place where teams discuss

People register, belong to one team, and talk in that team's discussions by commenting on them.
Everybody is either an administrator or a member of their team.
The pages for this are open only to signed-in people.

### Changes are confirmed by a message

After somebody creates, changes or deletes something, the app says that it worked.

### Failures show the server's reason

When a request fails, an error message shows what the server answered.
If it failed because the person is not signed in, the app goes to the sign-in page.

### Messages stay until closed

A message doesn't disappear by itself.

### Deleting asks first

A discussion, a comment or a person is only deleted after a confirmation.

### Others' changes don't appear by themselves

A page that stays open keeps showing what it loaded, also when the person comes back to the browser window.
Opening a page again within a minute may show what was loaded before.

### A failed request is not repeated

The app doesn't try again on its own.

### An unknown address says so

The app shows that the page doesn't exist and links to the start page.
