# Open questions

## "Only admins ...", "What you can see and change": does the server have to enforce this against crafted requests?

The server takes every field that a request sends.
A profile change can set one's own role, team or password, and its answer contains the stored password in scrambled form.
A new discussion or comment can name another author or team, and a changed discussion can be moved to another team.

- **Fault:** the spec will say "The server accepts only the fields that the app offers, and never sends out a password."
- **Meant, as this is a demo:** the spec will say "The stand-in server trusts what a request contains."

## "A team's discussions are its own": does this cover comments?

The server lets any signed-in person who knows a discussion's address read and add its comments, whatever their team, and lets any admin delete any comment.

- **Fault:** the spec will say "Comments are read, added and deleted only within the discussion's team."
- **Meant:** the spec will say "Comments are open to every signed-in person who knows the discussion."

## "Only admins start, change and delete discussions": may an admin delete another team's discussion?

Changing is limited to the own team, deleting is not.

- **Fault:** the spec will say "An admin can change and delete only discussions of their own team."
- **Meant:** the spec will say "Any admin can delete any discussion."

## "Signing out": should the next account see what the last one loaded?

Loaded data is kept after signing out. Whoever signs in next in the same open tab can be shown the former team's discussions or members.

- **Fault:** the spec will say "After signing out nothing of the former account is shown."
- **Meant:** the spec will say "Data loaded before signing out can still show afterwards."

## "What registration asks for": how long must a password be?

Registration accepts 3 characters, the sign-in form demands 5. Who chooses 3 or 4 cannot sign in again.

- **One minimum:** the spec will say "A password has at least N characters." Please give N.
- **Meant:** the spec will say "Signing in needs a password of at least 5 characters, although registration accepts 3."

## "A discussion's page": who sees author and time of a comment?

They show only to those who may delete the comment, so users see neither on comments of others.

- **Fault:** the spec will say "Every comment shows its author and time to everybody who can read it."
- **Meant:** the spec will say "Users see author and time only on their own comments."

## "Registering twice is refused": may a profile change take a used address?

Registration refuses a used address, a profile change accepts it. One of the two accounts can then no longer sign in.

- **Fault:** the spec will say "No two accounts have the same email address."
- **Meant:** the spec will say "A profile change can take over an address that is already used."

## "Only admins start, change and delete discussions": should users see "Update Discussion"?

The button shows to everybody; for users, saving ends in "Unauthorized".

- **Fault:** the spec will say "Users are not offered to change a discussion."
- **Meant:** the spec will say "Users are offered the form, and the server refuses it."

## "The list": where does "Next" lead?

In the discussion list, "Next" jumps to the last page instead of the following one.

- **Fault:** the spec will say "Next leads to the following page."
- **Meant:** the spec will say "Next leads to the last page."

## "Signing in returns you to where you were": only to pages of this app?

The address to return to is taken from the link without any check, so a prepared link may lead elsewhere after sign-in. This was read, not tried.

- **Fault:** the spec will say "After signing in you are only led to pages of this app."
- **Meant:** the spec will say "A link to sign-in can choose any address to continue to."

## All goals, constraints and reasons: are these guesses right?

The code states no goals. Please confirm or correct:

- The example-app goal comes from the README. The goals for team members, visitors, members and admins are guesses.
- The three constraints are read off the build and settings, not stated as demands anywhere.
- "Features do not use each other" and its reason come from the project's documents. The reason for shared sign-in code comes from a code comment.
- The reasons for the stand-in server are guesses, and so is the demand that a real server protect the cookie, which the security document only assumes.

- **Right:** the sentences stay.
- **Wrong:** say what you want instead, or which to drop.
