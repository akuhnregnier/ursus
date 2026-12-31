# Open questions

## product/general: goals and reasons that were guessed

The goals in every file of `product/` and the reasons under Decisions are partly taken from the project's documents and partly guessed.
The guesses are the team's goal in general, and all goals in accounts, discussions, comments and people.
Yes: they stay. No: write the right sentence in their place.

## product/people, "Role, team and password stay as they are": a profile change can set more

The app's form sends only name, email and short text.
The server takes whatever it is sent, so a user can make themselves admin or move into another team.
Fault: the server will ignore the rest, and "A profile change can't alter role or team" is added.
Intended for a stand-in: nothing is added.

## product/discussions, "Only admins create, change and delete discussions": deleting reaches other teams

Changing is limited to the admin's own team, deleting isn't.
Own team only: "An admin can change and delete only discussions of their own team."
Intended: "An admin can delete any team's discussion."

## product/comments: comments are not limited to the team

Somebody signed in who knows a discussion's identifier can read and write its comments, and an admin can delete comments of any team.
Own team only: "Comments are read, written and deleted only within one's own team."
Intended: "Comments are open to everybody who is signed in."

## product/accounts, "Signing out is in the user menu": the next person may see old data

Signing out keeps what the app has loaded, so somebody who signs in next without a reload can be shown the previous person's lists.
Fault: "After signing out, nothing loaded before is shown again."
Accepted: nothing is added.

## product/accounts: some letters and signs lock people out

With the stand-in in the browser, a name or profile text with characters such as "Ł", Chinese letters or emoji makes signing in fail.
At registration the account is still created.
Fault: "Names and profile texts can use any characters."
Accepted: "Names and profile texts are limited to Western European characters."

## product/comments: users don't see who wrote other people's comments

Name and time of a comment are shown only to those who may delete it.
Fault: "Every comment shows its author and time."
Intended: "Users see name and time only on their own comments."

## product/general: dates show the month in place of the day

Every date reads like "March 3, 2026" for any day in March.
Fault: "Dates show month, day, year and time."
Intended: "Dates show no day of the month."

## product/discussions, "Only admins create, change and delete discussions": users see the change button

Creating and deleting are hidden from users, "Update Discussion" isn't, and sending it only gives an error.
Fault: "A user is offered none of these."
Intended: "Users see the change button, though they can't use it."

## product/accounts: a short password registers but can't sign in

Registering accepts three characters, signing in asks for five.
The answer is one number: "A password has at least N characters", the same in both places.

## product/accounts: a profile change can take another person's email address

Registering refuses a used address, changing the profile doesn't, and then one of the two may be unable to sign in.
Fault: "No two accounts have the same email address."
Intended: nothing is added.
