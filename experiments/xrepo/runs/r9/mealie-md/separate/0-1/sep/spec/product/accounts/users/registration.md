# Registration

## Rules

### New accounts

How an installation gets its first account, and how people register, with or without an invitation.

#### An empty installation starts with a default administrator

An installation without users creates the administrator changeme@example.com with the password MyPassword.
The app reports a first login as long as an account with that address exists.
In demo mode this account cannot be changed or deleted.

#### Registering with a new group

POST /api/users/register without an invitation is answered 403 unless ALLOW_SIGNUP is on (default off).
It names a new group and may name its household; the two passwords must match, email and username are stored in lower case, and a taken one answers 409.
The new user holds the household, group, invite and organize permissions, but is not an administrator.
Example foods and units in the chosen language are added on request.

#### An invitation lets someone join a household

A user with the invite permission creates an invitation for a number of uses, for their own household; only an administrator may choose another one, and only administrators list invitations.
It can be mailed as a registration link.
Registering with it works while open sign-up is off, puts the new user into its group and household without any permissions, and uses it once; a used-up or unknown token answers 400.
Invitations older than 4 days are removed daily.
With ALLOW_PASSWORD_LOGIN off, none can be created or mailed.

### Registration and first-start calls

Registering through the API, what it creates, and what a fresh installation reports.

#### How registration fields are read

Email and username are trimmed and lower-cased and the full name is trimmed.
The body needs a group name or an invitation token and matching passwords, an unknown locale (default en-US) is refused, and these failures answer 422.

#### An empty invitation token is refused as disabled sign-up

A registration that sends groupToken as an empty string answers 403 User Registration is Disabled, even when ALLOW_SIGNUP is on.

#### A taken group name is numbered

Registering with the name of an existing group never joins it: a new group is created with (1), (2) and so on appended.

#### Naming a household can leave the group with two

A new group always gets a household with the DEFAULT_HOUSEHOLD name.
If the registration names a different household, a second one is created and the new user is put into that one.

#### The registration switches set preferences

private (default false) makes the new group and household private and recipes not public. advanced (default false) turns on the user's advanced mode and, for a newly named household, shows nutrition and assets and disables comments.

#### A registration raises a user sign-up event

A successful registration dispatches a user_signup event in the new user's group and household, carrying the username and email address.
The answer is 201 with the account and no session, so the user signs in separately.

#### How an invitation is used up

Each successful registration with an invitation lowers its remaining uses by one, and the last use deletes it.
A group or household name sent along is ignored, and a registration refused for a taken username or email uses nothing.

### Registration pages

A step-by-step form in the web app for joining a household with an invitation or creating a new group, and the first-time setup of a new installation.

#### New passwords are typed twice

Wherever a person chooses their own password in the web app (registration, setup, reset, profile), it is typed a second time, and a mismatch is reported as "passwords must match".

#### Password strength is advice only

Registration, setup and the profile's password change rate the password as weak, good, strong or very strong.
Passwords under 6 characters or containing password, mealie, admin, qwerty or login score zero; the rating never blocks saving.

#### Server messages are shown as they are

When the server refuses an action with a message of its own, the web app shows that message as an error, so registration, profile and account pages need no text of their own for it.

#### Giving the invitation token

A token in the page's address leads directly to the account details.
Without one, joining asks for the token and Next stays disabled while it is blank.
The token is not checked against the server before the registration is submitted.

#### Group step

Creating a group asks for a group name, which may not be blank or taken ("group name is taken"), and offers to keep recipes private and to add example data, both unticked.
Choosing to create a group drops any invitation token.

#### Account step

The account details are username, full name, email, password, password confirmation and an unticked option for advanced content.
Next stays disabled until all required fields are valid.

#### Taken names are reported while typing

On leaving the username or email field of the registration form, the app asks the server and shows "Username is taken" or "Email is taken" at the field.

#### Summary before sending

A last step lists what was entered, without the password, and for a new group also its name, the example data and the privacy choice.
The new account takes the language the app is shown in.

#### After registering

Success empties the form, says that registration worked and leads to the login page; the person is not signed in automatically.
A refusal shows the server's message, or a general one if it sent none, and keeps the entries.

#### Setup wizard for administrators

The setup wizard is for administrators only; others are sent to the start page.
Its first step also offers to restore a backup or to go to the home page instead.

#### What the setup wizard asks

The wizard asks for the administrator's own account details and password, whether to allow public access (off) and add example data (on), and optionally AI providers, then shows a summary.
Nothing of the account and site settings is saved before Submit.

#### What submitting the setup does

Submit replaces the default password, signs in again with the new one, updates the account, sets the privacy of the first group and household and adds foods and units in the shown language if chosen.
A failed part shows a general error, and the wizard still moves to its final page.

### Invitation dialog

A dialog of the web app that makes a registration link and can mail it.

#### Where invitations are made

A person with the invite permission opens the dialog from their profile, and administrators also from the user management page.
Both buttons are absent while password login is not allowed.

#### A single-use link

The dialog shows a registration link good for one use, with a copy button.
For non-administrators it is created as soon as the dialog opens, so each opening makes a new one.
An administrator first picks a group and one of its households, and the link is created once the household is chosen.

#### Mailing the link

The Invite button stays disabled until the address field holds a valid email; Enter in the field also sends.
The app says "Email Sent" or "Error Sending Email" and closes the dialog either way.
