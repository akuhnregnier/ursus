# Open questions

## Who may read a single item

No rule stands for this yet.
The server lets any signed-in user read any item whose identifier they know; a test expects a refusal.
"Owner and administrators only": the server has to refuse others.
"Every signed-in user": this becomes a rule and the test changes.

## Minimum length when an administrator changes a password

"A password has at least 8 and at most 128 characters at sign-up, in a new account from an administrator and at a reset".
Changing another account accepts any password up to 128 characters, even an empty one. The development-only account creation checks neither the password nor the form of the address.
"Always 8": the server has to refuse shorter ones.
"Administrators may": say so in the rule.

## Preparing a deployment accepts sample secrets

"The server refuses to start with the sample secrets".
The FastAPI Cloud workflow prepares the database with the committed local settings, which switch on development mode. A secret left unset there falls back to "changethis", so the first administrator can get that password in the real database.
"Refuse": preparation has to run outside development mode.
"Accept": say so in the rule.

## Total count of a user's item list

"A user's list holds only their own items".
The total an ordinary user gets counts everybody's items.
"Own items": the count has to be limited to them.
"All items": it becomes a rule.

## Password recovery without email set up

"Asking for password recovery doesn't say whether the address has an account".
Without email, a known address gets a server error and an unknown one the usual answer. The test email fails the same way.
"Never tell": both have to get the same answer.
"Only with email": the rule stays.

## Sign-up reveals which addresses have accounts

Password recovery hides whether an address has an account, but sign-up refuses a taken address and says why.
"Fine": nothing changes.
"Hide it": sign-up has to answer alike, which needs confirmation by email.

## What ends a sign-in or a recovery link

No rule stands for this yet.
Changing or resetting a password leaves existing sign-ins valid, and a recovery link can be used again and again until it expires.
"Fine": both become rules.
"End them": say whether this means sign-ins, used links or both.

## Capital letters in email addresses

"An email address belongs to one account only".
Capitals before the @ make a different address. After the @, sign-up and account changes lower them, but sign-in and recovery don't, so typing them there fails.
"Ignore capitals": the server has to treat all spellings as one.
"Exact before the @ only": sign-in and recovery have to lower the rest.

## Administrators can lock themselves out

"An administrator can't delete their own account".
They can still deactivate themselves or give up the administrator right, also as the last one.
"Prevent it": the server has to refuse.
"Allowed": it becomes a rule.

## Looking at the recovery email fails on a real server

"An administrator can look at an account's recovery email".
The answer carries a malformed header that the web server rejects, going by its source; this wasn't run.
"Keep it": the header has to be fixed.
"Not needed": the operation and the rule go.

## Are the goals, constraints and reasons right

The goals, the constraints and the reasons of the decisions were mostly guessed from the code and the project's documents.
Please correct any that are wrong; "yes" confirms them all.
