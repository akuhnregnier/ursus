# Accounts and signing in

## Goals

### Join or start a team

As a newcomer I want to sign up and either start a team or join one, so that I can take part right away.

## Rules

### Signing up asks for first name, last name, email, password and a team

All of them are required.
The team is either the name of a new one or one chosen from the existing ones.

### Anybody can join any existing team

All teams are offered, without invitation or approval.

### An email that already has an account can't sign up again

This holds for the email written exactly the same, capitals included.

### Signing in takes email and password

The server answers a wrong pair with "Invalid username or password", without saying which of the two was wrong.

### The pages under /app need a signed-in user

Anybody else is sent to the login page.
The start page is open to everybody, and its "Get started" leads to the dashboard or to the login page.

### After signing in or up you arrive where you were headed

This also holds after switching between the login and the sign-up page.
Without such a page you arrive at the dashboard.
Only the page is remembered, not additions to its address such as the page number of a list.

### A signed-in user skips the login and sign-up pages

### A reload keeps you signed in

### Signing out leads to the login page

The page you left is remembered for the next sign-in.

### You can change your first name, last name, email and bio

Names and email are required, the bio may be empty.
The profile page shows these and your role.
A change shows there without reloading.

### A password can't be changed or reset

### An unknown address shows "404 - Not Found" with a way to the start page
