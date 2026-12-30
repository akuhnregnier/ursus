# Members and invitations

## Rules

### An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
Permissions are given afterwards by somebody who may manage the household.

### A household keeps somebody who can manage its members

Every new way of taking away permissions or removing a member leaves at least one member with canManage in a household that has members; a call that would not is answered 409 with a sentence in detail.message and changes nothing.
Households were left with nobody who could give permissions back.

### Members and permissions

Who belongs to a household and what each member may do.

#### Household actions that need a permission are refused without the member's flag

A member has four permissions: manage household, manage, invite and organize.
In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
Without the permission the answer is 403 with a message.

#### Listing the members of a household

GET /api/households/members lists the users of the requester's household and no others, to members with the manage permission.

#### Setting another member's permissions

PUT /api/households/permissions sets all four permissions of another member of the requester's household; a permission left out is taken away.
A user of another household, or oneself, is refused with 403; an unknown user answers 404.

### Invitations

Bringing new people into a household.

#### Invitation: a token that lets people join one household

An invitation is a secret token that belongs to one household of a group and can be used a set number of times.

#### Creating an invitation

A member with the invite permission creates an invitation with a number of uses, for their own household.
Only an admin may create one for another household or group; others get 403.
While password login is not allowed, no invitation is created.

#### Only admins list invitations

GET /api/households/invitations gives an admin the open invitations of their own household; anyone else gets 403.

#### Mailing an invitation link

A member with the invite permission has a registration link with a given token mailed to an address.
The answer says whether sending worked.
While password login is not allowed, the request is refused.

#### Registering with an invitation joins its household

Somebody who registers with an invitation token joins the token's group and household with none of the four permissions, also while sign-up is disabled.
Each registration uses the token once; after the last use it is gone.
An unknown token answers 400.

### Member list and permission calls

The calls that list a household's members and set what each of them may do.

#### The member list can be narrowed but not widened

A query filter on GET /api/households/members is combined with the restriction to the requester's household, so it never shows users of another one.

#### Setting permissions answers with the updated member

PUT /api/households/permissions needs the target's userId, changes only the four household permissions, not administrator status, and returns the user as saved.

#### Administrators get no shortcut on member permissions

PUT /api/households/permissions refuses a user of another group or household with 403 even when the requester is an administrator, and the call itself needs the requester's manage permission.

### Invitation calls and token life

How invitation tokens are made, listed, mailed and used up.

#### A new invitation answers with its token

Creating an invitation answers 201 with the random token, the uses left, and the group and household, which default to the requester's.
The number of uses is required.

#### Zero or negative uses never run out

The number of uses is not checked.
A token created with 0 or fewer uses is accepted at registration again and again, because it is removed only when its count reaches exactly 0, so only the age clean-up ends it.

#### An invitation cannot be withdrawn

The invitation calls only list, create and mail; there is none to change or delete a token.
It ends by being used up or by the clean-up of old invitations.

#### The mailed link and language

The mailed link is the server's BASE_URL followed by /register?token= and the token given.
The mail's language follows the request's Accept-Language header.

#### The mailed token and address are not checked

Mailing an invitation does not verify that the token exists or belongs to the requester's household, nor the form of the address; it sends the link as given.

#### A mail that is not sent still answers 200

The mail call answers 200 with success false when sending fails; error carries the failure text if sending raised one and is empty when e-mail is not set up.

### Members page

A table of the household's members where their permissions are set.
A link on it leads to editing one's own profile.

#### Columns and sorting

The table shows avatar, username, full name, whether the user is Admin or User, and boxes for manage, organize, invite and manage household.
Username, full name and the admin column can be sorted; all members are on one page.

#### Permissions are explained

The page's introduction describes the permissions, and each of the four permission columns has an information icon with a tooltip.

#### Own and admin rows are disabled

The permission boxes are disabled in one's own row and in the rows of admins.

#### A tick is saved at once

Ticking or unticking a box immediately sends all four of that member's permissions; there is no save button.
No message confirms it or reports a refusal, and the box stays as clicked.

#### The page itself needs only sign-in

Any signed-in user can open the members page by its address.
Without the manage permission the list can't be fetched and no members are shown.

#### Announcements point to the members page

Announcements about changed permissions give members with the manage permission a button to the members page.
Others who lack the permission in question are told to ask a group manager or the server admin.

### Inviting from the web app

A dialog that shows a registration link for a new person and can mail it.
Users with the invite permission open it from the profile page, and it is also offered in the admin's user management.

#### A one-use link on opening

For a member who is not an admin, each opening of the dialog creates a new invitation with one use and shows its registration link, read-only with a copy button.

#### Admins choose group and household

An admin first chooses a group and then one of that group's households; the link is created once the household is chosen.

#### The invite button needs an email address

The button that mails the link stays disabled until a valid email address is entered.
Pressing Enter in the field sends without that check.

#### Mailing without a chosen household

If an admin mails an invitation before a household is chosen, a one-use invitation for the admin's own household is created and sent.

#### Dialog closes after sending

After mailing, a message says Email Sent or Error Sending Email and the dialog closes in both cases.

#### The link skips to the account details

Opening a registration link with a token goes straight to entering the account details for joining, without asking for the token.
Choosing to create a new group instead drops the token.
