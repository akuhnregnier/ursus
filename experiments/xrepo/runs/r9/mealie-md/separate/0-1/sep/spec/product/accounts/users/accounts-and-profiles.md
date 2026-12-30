# Accounts and profiles

## Rules

### Nobody raises their own rights

No request of a user about their own account gives them a permission or, unless they are an administrator, moves them to another group or household.

### The user routes act only on one's own account

Changing a profile, uploading a picture, and reading or setting ratings and favorites under /api/users/{id} answer 403 for another user's id, also for administrators.
Administrators change other accounts through /api/admin/users.

### A new way to change one's address asks for the password

Every further call by which somebody changes the e-mail address of their own Mealie-method account needs currentPassword, and answers 400 without the right one.
People lost accounts through a tablet left signed in in the kitchen.

### An uploaded picture is upright and carries no metadata

Every further way of uploading a picture of a person turns it as its EXIF orientation says and then removes all metadata before storing it.
Portraits lay on their side, and phone photos told where the family lives.

### User account: who someone is and what they may do

An account belongs to one group and one household of that group.
Its username and its email address are unique in the installation.
It has one sign-in method (Mealie, LDAP, OIDC or reverse proxy); the Mealie password form accepts the password stored in Mealie only for accounts of method Mealie.
Its permissions are: administrator, manage household, manage group, invite, organize.
An administrator always has all of them.

### Profiles and account management

A user's own profile and picture, and what administrators do with all accounts.

#### Users read and edit their own profile

/api/users/self returns the signed-in user with the names of their API tokens.
PUT /api/users/{id} changes only one's own account, also for administrators; changing one's permissions, or as a non-administrator one's group or household, answers 403.

#### Users have a profile picture

A new account gets one of the default pictures.
A user can upload a picture for their own account only; it is stored as WebP.
Profile pictures are served at /api/media/users/{id}/profile.webp to anyone, without signing in.

#### Administrators manage the accounts of all groups

Only administrators use /api/admin/users.
They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknown or LDAP accounts).

#### Deleting an account keeps its recipes

When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
Its API tokens, reset tokens and picture are removed.

### Profile and account calls

Reading, replacing, creating and deleting accounts, and their pictures.

#### A profile update replaces the whole profile

PUT /api/users/{id} requires email, and omitted fields fall back to defaults, among them advanced off, announcements shown and sign-in method Mealie.
A non-administrator who omits a permission, group or household they have is refused with 403.

#### Users can change their own sign-in method

The profile update stores the sign-in method sent, so a user can move their own account for instance from OIDC to Mealie; it is not treated as a permission.

#### A taken name in a profile update

Changing one's username or email to one already stored answers 400 Failed to update user, not the 409 that creating an account gives.
The email is lower-cased; the username is kept as typed.

#### Creating an account as administrator

POST /api/admin/users answers 201, or 409 for a username or email that is taken.
The username keeps its letter case, the group and household are given by name, and no mail is sent.

#### Administrators are not stopped from deleting themselves

The delete call for accounts has no check against the caller's own id or against removing the last administrator.

#### Uploading a profile picture

POST /api/users/{id}/image takes a multipart file field profile, ignores its file name and converts the image to WebP.
It changes the account's cache key so that clients fetch the new picture.

### Profile pages

The web app's pages where a signed-in person sees their account, edits it, and manages password, picture, preferences and API tokens.

#### Links a person may not use are left out

The profile page leaves out what needs a permission the person lacks: household settings, webhooks and notifiers need manage household; members and group settings need manage; data management needs organize; the invite button needs invite.

#### Advanced features are hidden unless switched on

Links to API tokens, webhooks, notifiers and data migrations appear only for accounts with advanced features on, and opening the API token page without it leads to the start page.

#### Profile overview

The profile page greets the person by full name and shows the household's numbers of recipes, categories, tags and tools as cards that link to those lists.
The number of users is shown only to people who may manage the group.

#### Editing name and email

The settings page changes username, full name and email with an Update button.
A missing or malformed email is not saved.

#### Checkboxes save at once

Ticking or unticking "show announcements" or advanced features on the settings page saves the account immediately, without Update.

#### Default activity is per browser

The settings page lets a person choose recipes (default), meal planner or shopping lists as the page shown after sign-in.
The choice is stored in this browser, not with the account.

#### Uploading a picture

The settings page shows the current picture with an upload button that accepts image files and sends the chosen file at once, without a preview or cropping step.

#### Changing the password: profile pages

A Change Password button swaps the details for the password form, and is absent while password login is not allowed.
Update is disabled until the two new passwords are equal and not empty, and after a successful change the app signs out to the login page.

#### Creating an API token in the web app

The API token page counts the active tokens and has a name field; Generate is disabled while it is empty.
The new secret is shown with a copy button and a warning that it cannot be viewed again, until Close is pressed.

#### Listing and deleting API tokens

Active tokens are listed with name and creation date, each with a delete button that revokes it at once without asking for confirmation.

### User management pages

The web app's pages where administrators manage all accounts and household managers set members' permissions.

#### Administrator ticks every permission

In the administrator's create and edit forms, ticking administrator ticks and locks all permissions and advanced features, and unticking it clears them all.

#### All accounts in one table

The user management page lists every account on one unpaged table with id, username, full name, email, group, household, sign-in method and an administrator mark.
A click on a row opens that account.

#### Deleting asks for confirmation

Deleting an account from the table asks for confirmation, with an extra warning when the administrator is about to delete their own account.

#### Unlocking all locked accounts

The action "Reset Locked Users" releases all locks, including those not yet expired, and reports how many users were unlocked.

#### Creating an account

The create form needs a group before a household can be chosen, a username, full name, email and a password of at least 8 characters.
The sign-in method cannot be chosen, the account gets Mealie; success returns to the list.

#### Fixed fields when editing

When editing an account the group cannot be changed, while the household can be changed within it.
The administrator box is disabled for accounts that don't use the Mealie sign-in method; an unknown account shows "user not found".

#### Handing out a reset link

The edit page can generate a password reset link, shown with a copy button and, when the account has an email, a button that mails a reset link to that address.

#### Member permissions table

The household's member page lists members with picture, username, full name and role, and checkboxes for manage, organize, invite and manage household.
A change is saved at once; one's own row and administrators' rows are disabled.
