# The members of a team

## Goals

As an admin I want to see who is in my team and remove people, so that only the right ones take part.

## Rules

### Only admins are shown the members

Admins see the members of their own team with first name, last name, email address, role and the time they registered.
Others are not offered the page, and see "Only admin can view this." if they open its address.

### Only admins remove members

An admin can remove any other member of their team; the list offers no removal of yourself.
The server refuses removal by users, and removes nobody from another team.

### A removed member is out

At their next request to the server they are sent to sign-in, and they cannot sign in again.
What they wrote stays.
