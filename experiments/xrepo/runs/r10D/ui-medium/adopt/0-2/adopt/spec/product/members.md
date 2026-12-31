# Members of the team

## Goals

### Keep the team's membership in order

As an admin I want to see who is in my team and remove people, so that only the right ones take part.

## Rules

### The members page is for the admin

It lists everybody in the team with first name, last name, email and role.
Only the admin finds it in the menu, and a user who opens its address reads "Only admin can view this.".

### The admin can remove any other member of the team

The app asks for confirmation and offers no way to remove yourself.
The server removes nobody for a user, and nobody outside the admin's team.

### A removed member is locked out

They can't sign in with that account any more, and the next time the app asks the server on their behalf, they end up on the login page.

### Removing a member keeps what they wrote
