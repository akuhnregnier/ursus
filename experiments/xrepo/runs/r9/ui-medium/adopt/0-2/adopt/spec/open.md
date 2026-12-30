# Open questions

The most consequential first.

## A team sees only its own discussions and members

The server limits reading and changing discussions to the own team, but not deleting them, nor reading, writing or (for admins) deleting comments.
Somebody who knows an identifier can reach another team's content without the app's pages.
If the rule holds there too, this is a fault to fix; if not, the rule has to name the exceptions.

## Users can change their own profile

The server stores whatever a profile change contains, so a member can make themselves admin or move to another team by a hand-made request.
Should only the four profile details be accepted (fix), or is that left to the real server and fine for the stand-in?

## An email address registers only once

A profile change can take an address that another account uses; one of the two people then can't sign in.
Registration also takes the same address again if it differs in capital letters.
Should addresses stay unique (refuse the change), or may they be shared?

## Sign-in uses email address and password

Registration accepts passwords from 3 characters, sign-in only from 5, so some accounts can never sign in again.
Which minimum holds for both?

## Only admins create, change and delete discussions

Members see "Update Discussion" on a discussion and get an error when they submit it.
Should the button be hidden from members (fix), or may members change discussions?

## Comments show who wrote them and when

The spec says nothing yet: author and date are shown only to those who may delete the comment, so members don't see them on others' comments.
Should everybody see them (fix), or is hiding them wanted?

## When a page can't be loaded

The spec says nothing yet: a discussion that is gone or a failed request leaves only "Something went wrong!", without navigation or a way back.
This also happens if only the comments can't be loaded.
Should the user keep the navigation and get a way on (fix), or is the bare message enough?

## Signing out

Nothing in the app discards what was loaded when somebody signs out (read from the code, not tried).
The next person in the same tab, also of another team, may briefly or for up to a minute see the previous lists.
Should signing out discard everything (fix), or is that acceptable?

## Only admins get the list of members

The page is closed to members, but the server gives the list, with email addresses, to every member of the team.
May members see it (say so), or must the server refuse (fix)?

## The list shows the team's discussions, ten per page

"Next" jumps to the last page instead of the following one.
Should it go one page on (fix), or is jumping to the end wanted (then it should be labelled so)?

## Are these goals and reasons right?

The goals in all product files and the reasons of the decisions are partly my reading of the README, the documents and the code.
The same goes for these being wanted and not accidents: anybody can join any team, discussions stand oldest first, a list starts at its first page after signing in,
and signing out remembers the page for whoever signs in next.
Not tried: whether a changed discussion moves to the end of the list in the stand-in server.
Confirm them, or correct the ones that are wrong.
