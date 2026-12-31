# Questions to the owner

Answer under each heading.

## Sign-in: registration accepts what sign-in rejects

Registration accepts three characters, sign-in demands five, so whoever picks three or four can register but never sign in again.
An address such as one without a dot after the @ can likewise register but not sign in; if sign-in should take all that registration takes: "Whoever can register can sign in."
Five at both: "A password has at least five characters." Three at both: the same with three.

## Profile and new entries: may a request carry fields the forms don't offer

The mock backend stores whatever is sent, so a member can make themselves admin, move to another team, or write under another name. Its answer to a profile change also contains the stored password fingerprint. It also trusts a self-made sign-in cookie that names any user.
If it must not: "The backend accepts only the fields that the forms offer, never returns passwords and accepts only sign-ins it issued."
If the mock may stay open: "The mock backend does not guard fields; a real one has to."

## Comments: who sees author and date

Members see date and author only on their own comments, because both are hidden together with the delete button.
If everyone should: "Each comment shows its date, its author and its text." Else the entry stays as it is.

## Team walls: comments and deleting discussions

Reading and writing comments, and an admin deleting comments or discussions, work for any team if the identifier is known.
If teams are closed off: "Nothing of a team can be read, written or deleted from outside it." Else: "Only the lists are separated by team."

## Sign-out: what the next user of the same tab sees

Loaded discussions, comments and members are kept after signing out, so another user signing in without a reload can see the previous team's data for a while.
If that is wrong: "Signing out discards everything that was loaded." Else: "Loaded data stays until a reload."

## Dates: month number where the day belongs

Every date reads like "January 1, 2026" for any day of January.
If the day is meant: "Dates show month, day, year and time."

## Discussions: who sees "Update Discussion"

Members are offered the button too, and the backend then refuses their change.
If only admins: "The app offers changing only to admins." Else: "Everyone sees the button; only admins succeed."

## Profile: may two users have the same email address

Registration refuses a taken address, changing the profile doesn't, and sign-in then finds only one of the two.
If unique: "No two users have the same email address." Else the registration entry stays as it is.

## Sign-in: where may the return address lead

The app goes to whatever the address of the sign-in page names as the place to return to, without checking it. From reading the code, a crafted link may lead to a foreign site (not tried).
If only within: "After signing in the user stays within the app." Else: "The return address is followed as given."

## Privacy: what members learn about each other

The members page is for admins, but the backend gives any member the whole team list, and each discussion and comment carries its author's details including email.
If admins only: "Members learn only the names of others." Else: "Everyone in a team can learn the others' details."

## Guessed goals and reasons: are they right

The goals in all files of the product folder, and the reasons of the two technical decisions, are partly my reading of the project's documents.
The documents present the project mainly as a showcase of good React practice, which I did not make a goal.
Confirm, or correct the sentences; confirmed ones stay as they are.
