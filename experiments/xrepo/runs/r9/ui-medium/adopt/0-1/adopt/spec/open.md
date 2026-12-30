# Open questions

Answer under each heading.

## A user changes their own name, email address and text

The server takes whatever a profile change sends, including role and team.
A member can so make themselves an administrator, or move into another team, with a request of their own.
Fault: the server should accept only the four profile fields. Intended: the entry has to say that the server allows more.

## The list shows the own team's discussions: comments

Reading and writing comments is not limited to the own team, and an administrator can delete comments of any team.
Whoever knows a discussion's identifier reaches its comments, with the authors' email addresses.
Fault: comments follow their discussion's team. Intended: say that comments are open across teams.

## Only an administrator creates, changes or deletes discussions: other teams

Changing is limited to the own team, deleting is not: an administrator can delete any team's discussion.
Fault: deleting is limited like changing. Intended: the entry has to say so.

## Registering needs a name, an email address, a password and a team: password

Registering accepts a password of 3 characters, signing in demands at least 5.
Somebody with 3 or 4 characters can register but never sign in again from the form.
Say which minimum holds for both.

## Only an administrator creates, changes or deletes discussions: button

Members are offered "Update Discussion" too, and sending it ends in an error. Creating and deleting are hidden from them.
Fault: hide the button. Intended: say that members see it.

## An email address registers only once: profile

A profile change can take over another person's address, which registration refuses.
The form also checks the address format at sign-in and in the profile, but not on the server side of registration or in its rules.
Should an address be unique and well formed everywhere, or only be checked where it is now?

## Comments load ten at a time: page links of the discussion list

In the discussion list, "Next" jumps to the last page, while "Previous" goes back one page.
Fault: "Next" goes one page on. Intended: say that it goes to the end.

## An administrator removes people of their own team: what they wrote

Their discussions and comments stay, with an empty author name.
Deleting a discussion also keeps its comments in storage.
Should what a removed person wrote stay, stay under their name, or go? Should comments go with their discussion?

## The list of people is for administrators: server

The app shows the list to administrators only, but the server hands it, with email addresses, to every member of the team.
Fault: the server refuses members. Intended: say that members may get it.

## Everybody of the team can comment: name and time

Name and time stand only on comments that the reader may delete, so members see others' comments without them.
Fault: every comment shows both. Intended: the entry has to say that members see the text only.

## Guesses to confirm

These were inferred and are written as if decided. Say which are wrong.

- All goals: the one for the whole product comes from the project's description, the others are guesses.
- Oldest first: no order is chosen in the code, it follows from how the data is stored.
- Anybody can join any team without approval.
- A reload keeps the person signed in; how long a sign-in lasts is left to the real server.
- Roles don't change in the app.
- The stand-in API shows how a real server has to behave, and both decisions' reasons.
