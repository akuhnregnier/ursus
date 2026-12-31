# Open questions

## Profile and creation requests: may the sender set any field?

The app's forms send only their own fields, but the server saves whatever arrives.
A member can make themselves admin or move to another team, and a new discussion or comment can be given another team or author.

- "No": the spec will say "The server changes only what the form offers; role, team and author can't be set by the sender."
- "Yes": it will say "The server trusts the fields it is sent."

## "A discussion belongs to the team of its author": are other teams shut out completely?

Reading and changing discussions checks the team.
Deleting a discussion, and reading, writing and deleting comments, don't: whoever has the right role and knows the id can do it across teams.

- "Shut out": the spec will say "Nobody can read, add, change or delete anything of another team."
- "Intended": it will say which of these work across teams.

## "After the app is loaded anew": may the next user see the previous user's data?

Signing out keeps loaded discussions, comments and members in memory.
Somebody who signs in next without reloading can be shown them, also from another team.

- "No": the spec will say "A user sees only their own team's content, also right after somebody else signed out."
- "Acceptable": it will say "Until a reload, data of the previous sign-in can appear."

## "The member page is for the admin": are member details private?

The page is closed to normal members, but the server gives any member the whole list, and authors come with email, role and bio.

- "Private": the spec will say "Only the admin gets members' email addresses and details."
- "Open within the team": it will say "Members may learn each other's details; the page is just not offered to them."

## "Registering refuses an email address that is taken": also in the profile?

A user can change their address to one that another account has; then one of the two can't sign in.

- "Unique": the spec will say "No two accounts have the same email address."
- "Only at registration": it will say "The profile may take an address that is in use."

## Accounts: how long must a password be?

Registering accepts three characters, the sign-in form demands five: such a user can't sign in again.

- A number: the spec will say "A password has at least that many characters", and both forms follow it.

## Comments: who sees author and date?

They are shown only to those who may delete the comment, so members don't see who wrote others' comments.

- "Everyone": the spec will say "Every comment shows its author and date."
- "Intended": it will say "Author and date show only on comments you may delete."

## "Admins create, change and delete discussions": should members see the change button?

Creating and deleting are hidden from members, but "Update Discussion" is shown to them and then fails.

- "Hide it": the spec will say "The app offers creating, changing and deleting to admins only."
- "Keep it": it will say "Members see the button, and saving is refused."

## "The list shows ten discussions per page": where does "Next" lead?

It jumps to the last page, not to the following one.

- "Following page": the spec will say "Next and Previous move by one page."
- "Last page": it will say "Next goes to the last page."

## Sign-in: does the stand-in backend have to resist forged sign-ins?

Its token is not signed: whoever knows a user's id, which comes with every text they wrote, can act as that user.

- "Yes": the spec will say "Only a sign-in with the password gives access to an account."
- "No, a real backend does that": it will say "The stand-in protects no account and is not for real data."

## Goals, constraint and reasons: are these guesses right?

The code doesn't say why; these were taken from the documents or guessed. Confirm or correct them.

- All goals: the developer's from the README, those of members, admins and visitors are guesses.
- "Served as static files": from the deployment and project documents, assumed to be binding.
- "Code is grouped by feature", "Shared components", "A stand-in" and "token in a cookie": reasons from the documents in `docs/`.
- "Anyone can join any team" is taken as intended, as the application overview suggests.
