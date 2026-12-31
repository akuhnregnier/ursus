# Open questions

Answer below each question.

## Profile and writing: may the sender set more than the app's forms offer?

The spec says that the app offers no way to change a role, and that in the app a discussion's author is its creator.
The mock server takes every field it is sent, so with a hand-made request a member can make themselves admin or change team, and anyone can post a comment under another's name.

- No: "The server takes only the fields a form offers; nobody can change their own role, team or a text's author."
- The mock server is no security boundary: "The mock server doesn't guard against hand-made requests."

## Discussions and comments: do team limits hold for every action?

The spec says that lists are shown by team and another team's discussion can't be opened.
With its identifier, an admin can delete another team's discussion, anyone signed in can read and write its comments, and an admin can delete them.

- Yes: "Nobody reads, writes or deletes anything of another team."
- No: "Only the lists and the discussion page are limited to one's own team."

## Signing in: which passwords are long enough?

Registration accepts 3 characters, sign-in demands 5, so an account with 3 or 4 can never sign in again. Both say only "Required".

- One limit for both: "A password has at least N characters." Say which N.

## Signing out: may the next person see what the previous one loaded?

Signing out keeps loaded data in the open tab. Somebody who signs in there next, also from another team, can be shown it.

- No: "After signing out, nothing of the previous session is shown."
- Yes: "Loaded data can stay visible until the page is reloaded."

## Profile: can two accounts share an email address?

The spec says an address can be registered once.
Changing the profile accepts another account's address, and sign-in then works for only one of the two.

- No: "An email address belongs to one account."
- Yes: say how those accounts sign in.

## Users: may members read the list of their team's accounts?

The spec says the list is a page for admins.
The server gives it, with email addresses, to any member, and the app even loads it when a member opens the page.

- No: "Only admins get the list of users."
- Yes: "Members may know who is in their team; only the page is for admins."

## Lists and pages: which date is shown?

The spec names no creation dates or times, though the app shows them for discussions, comments and accounts.
The month's number stands where the day belongs: 30 December reads "December 12".

- The real date: "Discussions, comments and accounts show the date and time they were created."

## Comments: who sees author and time?

The spec says members see the author only on their own comments.
Author and time are hidden together with the delete button, so members can't tell who wrote the others.

- Everybody: "Every comment shows its author and time to all who read it."
- Intended: "Members don't see who wrote other people's comments."

## Discussions: should members see "Update Discussion"?

The spec says only admins change discussions.
The button is offered to members too, unlike create and delete; the server then refuses.

- No: "The app offers editing only to admins."
- Yes: "Members see the button but their change is refused."

## Signing in: may the return address lead anywhere?

The spec says one arrives at the page asked for.
The address is taken from the link unchecked. Whether it can lead out of the app depends on the router library and was not tried.

- Only within the app: "After signing in, one never leaves the app."
- Anywhere: "The return address is followed as given."

## Are these guessed goals, constraints and reasons right?

They are read from the README, the guides and comments, or guessed:

1. The app exists to show developers recommended practices (all of `product/general.md`, Goals).
2. The goal of each part, as written at the top of its file (guessed).
3. The constraints: browser only; React with strict TypeScript; no imports between features, because the app is an example; users' texts never run as code.
4. The reason for the mock server: trying and testing without a backend (guessed).
5. The reason for the cookie: a real server can hide it from scripts.
6. Joining any team without approval is intended.

- Right: they stay. Otherwise name the number and what holds instead.
