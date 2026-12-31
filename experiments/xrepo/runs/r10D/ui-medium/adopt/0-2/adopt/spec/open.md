# Open questions

## Lists and pages that show when something was created: the date

Where the day belongs, the month's number is shown: 5 March reads "March 3, 2026". This affects discussions, comments and members.

- A fault: "Times are shown with month, day, year and time of day, in the reader's local time."
- Intended: "Dates show the month and year but not the day."

## Signing up and signing in: password length

Signing up accepts 3 characters, the login form demands 5. Whoever picks 3 or 4 can't sign in again after signing out.
The message for a short password says "Required".

- One minimum for both: "A password has at least N characters." (say N)
- Intended: "Signing up accepts 3 characters, signing in needs 5."

## The server lists and opens a team's discussions only for its members: comments and deleting

The stand-in server lets any signed-in person read and add comments on any team's discussion, and lets any admin delete any team's discussions and comments. The app's pages don't lead there.

- A fault: "Nothing of a team can be read, added or deleted from outside it."
- The stand-in need not check: "Team limits on comments and deletion are up to the real server."

## Everybody belongs to one team and has one role: what a profile change may contain

The app sends only names, email and bio, but the stand-in server stores whatever it receives. A user can make themselves admin or move to another team.

- A fault: "The server changes nothing but names, email and bio."
- The stand-in need not check: the same sentence, as a demand on the real server only.

## The sign-in cookie: it can be forged

The stand-in's cookie is the readable account data without a signature. Whoever knows a member's internal id, which teammates can see, can act as them.

- A fault: "Nobody can act as another person without their password."
- Good enough for a stand-in: "The stand-in's sign-in protects nothing and is not for real data."

## The server lists and opens a team's discussions only for its members: after changing accounts

Signing out keeps the loaded lists in the open tab. Somebody who signs in next can be shown the previous person's discussions or members.

- A fault: "After signing out, nothing of that account is shown."
- Accepted: "Loaded pages can stay visible to the next person in the same tab."

## A discussion's page: who wrote a comment

Author and time of a comment are shown only to those who may delete it. A user sees neither on other people's comments.

- A fault: "Every comment shows its author and time."
- Intended: "Only the writer and the admin see who wrote a comment and when."

## Only the admin changes discussions: the button for users

Users see "Update Discussion" and can fill it in; saving then fails with "Unauthorized". Creating and deleting are hidden from them.

- A fault: "Users are not offered creating, changing or deleting."
- Intended: "Users see the change button, but saving is refused."

## An email that already has an account: changing your email

Signing up refuses a taken email, changing your profile accepts it. Signing in then finds only one of the two accounts.

- A fault: "No two accounts have the same email."
- Intended: "A profile change may take an email that is in use."

## The list shows ten discussions a page: "Next"

"Next" jumps to the last page, not the following one.

- A fault: "Next leads to the following page."
- Intended: "Next leads to the last page." (the label would better say so)

## All goals and reasons: are these guesses right?

The goals in all files of `product/` are my wording, based on the project's overview document.
The reasons under both decisions are partly guessed: the cookie reason follows the security document, the one for the stand-in is my guess.
I took the two constraints from the setup, the deployment files and the tests.
I left out that the project is meant as an example of good React architecture; if that is a goal, it reads "As a React developer I want to see a realistic app built well, so that I can copy its practices."

- Right: they stay, and the last sentence is added or not, as you say.
- Wrong: write the sentence you mean.
