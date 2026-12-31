# Teams and members

## Goals

As the admin of a team I want to see who belongs to it and remove people, so that I decide who takes part.

## Rules

### Whoever founds a team is its admin

Registering with a new team name creates that team and makes the user its admin.
Registering into an existing team makes the user a normal member.

### Anyone can join any team

Registration offers the existing teams by name, and joining needs no invitation or approval.

### Team and role are chosen once

The app has no way to move to another team, to change a role, or to rename or delete a team.

### The member page is for the admin

After the app is loaded anew, it lists the members of the admin's team with first name, last name, email, role and the date they joined.
A normal member who opens it is told that only an admin can view it.

### The admin can remove other members

Removing asks for confirmation.
The app doesn't offer admins to remove themselves.

### A removed member is locked out, their texts stay

The removed account can't sign in any more.
It is sent to sign-in when the app next asks the server for something that needs a sign-in.
Its discussions and comments remain, without the author's name.
