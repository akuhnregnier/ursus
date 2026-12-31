# Users and profiles

## Goals

- As an admin I want to see who is in my team and remove people, so that only the right people stay.
- As a team member I want to keep my own details current, so that others know who I am.

## Rules

### The admin has a list of the team

It shows everybody in the team with first name, last name, email address, role and when they joined.
Only admins find it in the menu, and a user who opens its address is told that only admins can view it.

### Admins remove people from their team

The list offers no way to remove oneself, and the server removes nobody of another team.
A removed person can't sign in any more, and the server treats them as not signed in.
What they wrote stays.

### Everybody can change their own profile

The profile shows first name, last name, email address, role and a short text about the person.
First name, last name and email address can't be left empty, and the address must look like one.
The short text may be empty.

### Role, team and password stay as they are

The app offers no way to change a role, to move to another team, or to change or reset a password.
