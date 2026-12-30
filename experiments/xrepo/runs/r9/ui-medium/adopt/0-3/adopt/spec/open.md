# Open questions

## Discussions and members stay within their team

The mock server lets any logged-in person read and write comments of another team's discussion, if they know its address.
It also lets an admin delete another team's discussions and comments.
Should comments and deleting be limited to the own team (then this is to be fixed), or is one of these meant?

## Only an admin sees the list of members

The application hides the list from users, but the server gives it, with all email addresses, to any member of the team who asks.
Should the server refuse users (fix), or may every member know who is in the team?

## A person can change their first name, last name, email and bio

The form offers these four, but the server takes whatever is sent, including the role and the team.
A user can so make themselves an admin.
Comments and discussions can likewise be sent under another author.
Should the server refuse everything else (fix), or is this acceptable for the mock?

## An email address that already has an account can't register again

Changing the profile doesn't check this, so two accounts can end up with the same address, and one of them may not be able to log in.
Should an address be unique everywhere (fix), or may it be shared?

## Registration asks for name, email, password and a team

Registration accepts a password of 3 characters, but the login form refuses anything under 5.
Such a person can never log in again after signing out.
What is the shortest password: 3 or 5, or something else?

## Signing out leads to the login page

What was loaded before stays in memory after signing out.
Somebody who logs in next in the same tab can be shown the previous person's discussions or member list.
Should signing out clear it (fix)?

## Only an admin creates, changes and deletes discussions

"Update Discussion" is shown to users too, and the server then refuses them.
Should the button be for admins only (fix), or may users change discussions?

## A user deletes their own comments, an admin any comment

A user sees author and date only on their own comments, because these are hidden together with the delete button.
Should everybody see who wrote a comment and when (fix), or is hiding it meant?

## A discussion page shows the discussion and its comments

All dates in the product show the month's number where the day belongs, such as "March 3" for every day in March.
Should they show the day (fix)?

## Discussions and comments stay when their author is deleted

They are then shown with "by" and no name.
Should they name a deleted member, leave the author out, or be deleted with the account?

## Goals, constraints and reasons that were guessed

The code states no goals, so every goal in the product files is a guess.
Also guessed: that the server has to refuse whatever a person may not do, the three constraints, and that the order oldest first and joining without invitation are wanted.
Please confirm them or say what to change.
