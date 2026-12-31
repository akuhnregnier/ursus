# Open questions

## 1. What may a request set? (Roles, Users change their own profile)

The app sends only the expected details, but the demo server stores whatever a request contains.
A member can make themselves admin, move to another team, set a password or take another account's email address; a comment can be posted in somebody else's name, and an admin can put a discussion into another team.

- Fix: "A request changes only what the app offers to change, and an email address belongs to one account."
- Leave it, because it is only a demo: "The demo server doesn't check which details a request sets."

## 2. Which names and texts must work? (Registering, A sign-in lasts over a reload)

The demo server in the browser packs the whole profile into the sign-in token. With a character outside the Western European ones (such as "Ł", Cyrillic or an emoji) in a name or the profile text, signing in fails, and so does it, by the browser's cookie limit, with a very long text.
Registering such a name creates the account and then reports an error.

- All must work: "Names and texts in any language and of any length work."
- Limit them: say what is allowed, and the forms have to refuse the rest.

## 3. Shortest password (Registering, Signing in)

Registering accepts 3 characters, signing in demands 5. Somebody with a password of 3 or 4 can't sign in again.

- 5 for both: "A password needs at least 5 characters."
- 3 for both: "A password needs at least 3 characters."

## 4. Are comments and deletion limited to one's own team? (A team's discussions are for that team)

Reading and changing a discussion is limited to the team. Deleting one is not, and neither is reading, writing or (for an admin) deleting comments, for whoever knows the identifier.

- Yes: "Nobody can read, write or delete anything of another team."
- No: say which of these is meant to be open.

## 5. May the server send out password fingerprints? (Users change their own profile)

The answers to changing a profile and to deleting a user contain the stored password fingerprint.

- No: "The server never sends out a password or its fingerprint."
- It doesn't matter in a demo: nothing is added.

## 6. What is left after signing out? (The pages of the app need a sign-in)

Signing out doesn't discard what was loaded. The next person signing in in the same tab can be shown the previous person's lists for up to a minute, and is taken to the page the previous person left.

- Discard it: "After signing out, nothing of the previous user is shown, and the next sign-in starts at the dashboard."
- Keep the page only: "After signing out, nothing of the previous user is shown."

## 7. Where does "Next" lead? (The list has ten discussions per page)

"Next" jumps to the last page, "Previous" goes back one.

- One page on: "Next leads to the following page."
- To the end is meant: "Next leads to the last page."

## 8. Do members see who wrote a comment? (Comments)

Author and time of a comment are shown only to those who may delete it, so members see neither on others' comments.

- Everyone: "Every comment shows its author and time."
- As now: "Author and time show only on comments that the user may delete."

## 9. May members see the team's email addresses? (The Users page is for the admin)

The page is for the admin, but the server gives the full list to any member, and discussions and comments carry their authors' addresses.

- No: "Members can't get other users' email addresses."
- Yes: "Everyone in a team can learn the others' names, email addresses and roles."

## 10. Should members see "Update Discussion"? (Only the admin creates, changes and deletes discussions)

Members see the button and get an error when they save. The create and delete buttons are hidden from them.

- Hide it: "The buttons for creating, changing and deleting are shown to the admin only."
- As now: "Members see the button for changing, and saving is refused."

## 11. Are these guesses right? (Goals and reasons)

The goals in all files of the product part, and the reasons under "Decisions" for the demo server, the hidden controls and the separate features, are my reading of the documents and code, not statements of yours. So is taking the two constraints as binding.

- Yes: they stay.
- No: write what is meant instead, and it replaces the guess.
