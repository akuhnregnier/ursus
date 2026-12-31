# Questions to the owner

## Profile: an email address that another account has

Registration refuses a taken address, saving a profile doesn't.
A member can take another's address, and then one of the two may be unable to sign in.

- Addresses are unique: the code is fixed, and the spec says "No two accounts have the same email address."
- Sharing is allowed: the spec says "A profile change may take an address that another account has."

## The server takes whatever a request contains

The forms send only their own fields, but the stand-in server stores any field it is sent.
By a direct request a user can make themselves admin or move to another team, and write comments under another name.
The answer to saving a profile also contains the stored password hash.

- The server must refuse this: the handlers are fixed, and the spec says "The server takes from a request only what the form offers, and never returns a password."
- The stand-in may be careless: the spec says "What a real server has to refuse, the stand-in may accept."

## A discussion belongs to one team: comments and deleting

Reading discussions is limited to the team.
The server lets any signed-in person read and write comments of any discussion, and lets an admin delete discussions and comments of other teams, if they know the identifier.

- Teams are closed to each other: the code is fixed, and the spec says "Nobody can read, write or delete anything of another team."
- Only reading discussions is meant to be closed: the spec says "Comments are not protected between teams."

## Admins change discussions: the button for users

Users are shown "Update Discussion" too, and get an error when they submit.
The start page inside the app doesn't list editing among what users can do.

- Only admins see it: the code is fixed, and the spec says "Only admins are offered to change a discussion."
- It stays: the spec says "Users are offered the form, and the server refuses their change."

## Comments: who and when

The author's name and the time of a comment are shown only to those who may delete it, so users don't see who wrote the others' comments.

- Everybody sees them: the code is fixed, and the spec says "Every comment shows its author and time."
- Intended: the spec says "Author and time show only to the author of a comment and to admins."

## How dates are shown

Dates read as month name, month number, year and time: every day in March shows as "March 3".

- The day is meant: the code is fixed, and the spec says "Dates show month, day, year and time."
- Intended: the spec says "Dates show the month and the year, not the day."

## Passwords and addresses: registration and sign-in disagree

Registration accepts passwords of three or four characters, which the sign-in form then refuses.
It also accepts some addresses, such as one without a dot after the `@`, that the sign-in form calls invalid.

- One rule for both: the code is fixed, and the spec says "Passwords have at least N characters and addresses are checked alike" (name N).
- Intended: the spec says "Some accounts can be registered that can't sign in again after signing out."

## Signing out: what stays in the browser

Loaded lists and discussions are kept after signing out.
Somebody who signs in next in the same tab, also from another team, can be shown them.

- Nothing may stay: the code is fixed, and the spec says "After signing out, nothing of the previous member is shown."
- Acceptable: the spec says "Data loaded before signing out may show to the next member in the same tab."

## The list of members: who may get it

The page is for admins, but the server gives the list with all email addresses to every member.

- Admins only: the code is fixed, and the spec says "Only admins can get the list of members."
- Every member may: the spec says "Every member of a team can get its list of members; the page is shown to admins."

## Discussion list: the "Next" link

"Next" jumps to the last page, not to the following one.

- The following page: the code is fixed, and the spec says "Previous and Next move by one page."
- Intended: the spec says "Next leads to the last page."

## Are these guesses right

No document or comment states these as they stand; please confirm or correct each.

- The goals of accounts, members, discussions and comments, and that the general goal (from the project README) is still the point.
- "Features stay independent", "strict mode", "works without a real server" and "runs in the browser" are constraints, not merely how it is built today.
- The reasons given for the query cache, the cookie, loading pages one by one, the one stand-in, and the stand-in protecting nothing.

Confirmed entries stay as they are; corrected ones are rewritten.
