# Questions for the owner

Answer under each question. Every sentence quoted as "then" is what will stand in the spec; the other answer means the code has to change first.

## Comments: who sees the author and time of a comment?

Name and time stand above a comment only for those who may delete it, so members can't tell who wrote the others.
Everybody should see them (then: "Every comment shows its author's name and when it was written.") or this is wanted (then: "Name and time of a comment are shown only to those who may delete it.").

## A team sees its own: may people reach into other teams by direct requests?

The stand-in server lets anybody signed in read and write comments on any team's discussion, and lets an admin delete any team's discussions and comments.
No (then: "Nobody can read, write or delete anything of another team.") or it doesn't matter for a stand-in (then: "The stand-in server doesn't keep teams apart for comments or deleting.").

## The profile: may a direct request change one's role or team?

The screen offers only names, email and bio, but the server saves whatever it is sent, so a member can make themself admin. New discussions and comments can likewise be sent under another person's name.
No (then: "Nobody can change their role or team, or write in another's name.") or it doesn't matter for a stand-in (then: "The stand-in server trusts what it is sent.").

## Logging in: how long must a password be?

Registering accepts three characters, logging in demands five: with three or four, a person can never log in again.
One limit for both (then: "A password has at least N characters."; say N) or keep both, which leaves those accounts locked out (then the two sentences stay as they are).

## Dates: what should be shown?

Where a date should show the day, it shows the number of the month (30 December reads "December 12").
The day (then: "Discussions, comments and people show the date and time of their creation.") or something else; say what.

## Signing out: may the next person see what the last one saw?

Fetched lists are not cleared when somebody signs out. Who logs in next in the same tab can be shown the other person's discussions or members for a while, even of another team.
No (then: "After signing out, nothing of that person's data is shown to the next.") or acceptable (then: "Until a reload, the next person may see what the last one saw.").

## Discussions: should members see "Update Discussion"?

Every member gets the button and the form, and the server then refuses. Create and delete are hidden from them.
Hide it (then: "Only admins are offered to start, change or delete discussions.") or keep it (then: "Members see the button to change a discussion, but are refused.").

## The list of discussions: where does "Next" lead?

It jumps to the last page, while "Previous" goes back one.
One page on (then: "Previous and Next go one page back and on.") or the last page (then: "Next leads to the last page.").

## The profile: may two accounts have the same email address?

Registering refuses a taken address, changing the profile accepts it, and logging in then finds only one of the two accounts.
No (then: "No two accounts have the same email address.") or yes (then: "A profile may take an address that another account uses.").

## The Users page: is the member list secret from members?

The page refuses members, but the server gives every member the whole list with email addresses.
Secret (then: "Only admins can get the list of members.") or only hidden (then: "Members may read the list, the application just doesn't show it to them.").

## Guessed goals, constraints and reasons: are they right?

These are not in the code and partly guessed from the documents: every goal; the constraints "It runs in the browser" and "The server is separate"; and every "Reason" in the technical file.
Also guessed: that the stand-in server's behaviour is what `product/` should promise.
Yes (then they stay) or correct the ones that are wrong.
