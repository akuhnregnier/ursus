# The product

Teams hold discussions and comment on them.

## Goals

As a React developer I want to see a realistic app built in a recommended way, so that I can carry that way into my own app.

## Rules

### A member is either an admin or a user

Whoever founds a team is its admin, whoever joins one is a user.
The app offers no way to change a role or to move to another team.

### Success and failure are announced

A message confirms creating or deleting a discussion or comment, changing a discussion or your profile, and removing a member.
A request that the server answers with an error shows an error message with the reason it gives.
A message stays until it is closed or the page is loaded anew.
A failed request is not tried again by itself.

### Pages don't update live

The app doesn't ask the server for news at intervals or when its window gets the focus again.
What others change may show only later.

### Unknown addresses

An address that leads nowhere shows "404 - Not Found" and a link to the start page.
