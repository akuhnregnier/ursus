# Managing users and households

## Rules

### What an administrator does to a household is visible there

With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.

### The last administrator stays

Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
An installation without one could only be repaired in the database.

### A missing entry is reported as a missing user

Opening the edit page of a user, group or household that does not exist shows the notice "User not found", also for groups and households, and no form.

### Field errors do not stop saving

Saving an edited user, group or household, and creating a household, sends the request even when a field shows an error.
What is accepted is decided by the server.

### Manage groups, households and users

Administrators set up and remove the groups, households and users of the installation.

#### Groups hold households, households hold users

The installation has groups; a group has households; every user belongs to one household of one group.
Group and household names are not empty.
A group or household that still has users cannot be deleted: the answer is 400.

#### A new group comes with preferences and a default household

When an administrator creates a group, it has its preferences and exactly one household, named as the configured default household.

#### A new household takes its privacy from its group

When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.

#### Editing a group or household changes its name and settings only

An administrator's edit of a group changes its name, preferences and AI provider settings; of a household, its name and preferences.
A household stays in its group.
Parts left out, and an empty name, change nothing.

#### An administrator creates users who can sign in

When an administrator creates a user in a group and household, the user can sign in with the given password, which is stored only as a hash.
A username or e-mail already in use answers 409.

#### Administrators cannot remove their own admin right

When administrators edit their own account and change whether they are an administrator, the answer is 403 and nothing changes.

#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.

#### Locked accounts open again after the lockout time or by an administrator

An hourly task unlocks the accounts whose lockout time (SECURITY_USER_LOCKOUT_TIME, 24 hours by default) has passed.
An administrator can run the same at once, and with force unlock every locked account.
Unlocking resets the failed sign-in count.

#### An administrator can issue a password reset token

When an administrator asks for a reset token for a user's e-mail, the answer is the token itself, so it can be handed over without e-mail.
For an unknown e-mail or an LDAP account no token is made and the answer is 500.

#### In demo mode the default user cannot be changed

When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.

#### Administrators manage the AI providers and prompts of any group

An administrator can create, read, change and delete the AI providers of any group, and override or reset that group's AI prompts.

### Group and household calls

The calls under /api/admin/groups and /api/admin/households list, read, create, edit and delete the groups and households of the installation.

#### Administration lists are paged, newest first

The lists of groups, households and users return 50 entries per page from page 1, newest created first unless another order is asked for. perPage=-1 returns everything, page=-1 the last page, a page below 1 counts as 1, and an invalid queryFilter answers 400.

#### An unknown id answers 404

Reading, or deleting, a group, household or user by an id that does not exist answers 404.

#### A settings block that is sent replaces the whole block

When an administrator's edit of a group or household includes preferences, every preference left out of that block goes back to its default instead of keeping its stored value.
For example, an empty block makes a group or household private again.

#### Names of new groups and households are trimmed

When a group or household is created, spaces around the name are removed.
A name that is empty after that answers 422.

#### A taken name gets a number on creation

Creating a group with the name of an existing group, or a household with a name already used in its group, does not fail: it is saved as Name (1), then (2) and so on.
After ten unsuccessful attempts the creation fails.

#### Renaming changes the slug

When an administrator renames a group or household, its slug is rebuilt from the new name, so addresses that used the old slug no longer match.

#### Renaming to a taken name fails

Renaming a group to another group's name, or a household to another name in its group, fails with a server error and the name stays.
Settings sent in the same request have already been saved.

#### What a new group starts with

A group created by an administrator is private and shows announcements, and its AI provider settings start empty.
Its default household is private with recipes not public.

#### Deleting a group takes its empty households with it

A group whose households have no users can be deleted together with those households, and the answer is the deleted group.
While any user belongs to it the answer is 400 with the message Cannot delete group with users.

#### Defaults of household preferences

An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.

#### AI provider settings are sent complete

In a group edit, a block of AI provider settings must name the default, audio and image provider, each as an id or empty.
Enrichment of non-AI imports is switched off when it is left out.

### Account calls

The calls under /api/admin/users manage accounts, unlock locked ones and hand out password reset tokens.

#### E-mail addresses are stored in lower case

An address given by an administrator for a new or edited user is trimmed and stored in lower case, so the same address in other capitals counts as taken on creation.

#### Administrators hold every permission

Saving a user as an administrator switches on inviting, managing, managing the household, organizing and the advanced setting, whatever the request says about them.

#### A user created without group or household goes to the default

When an administrator creates a user without naming a group or household, the configured default group and household are used.
A group, or a household within that group, that does not exist answers 400 and no user is created.

#### No password length rule on administrator creation

A password that an administrator sets when creating a user has no minimum length, unlike a password that users set as their new one, which needs at least 8 characters.

#### New users sign in with Mealie unless told otherwise

An account created by an administrator uses the Mealie sign-in method unless the request names LDAP, OIDC or reverse proxy.
It is answered with 201.

#### Editing a user replaces the whole record

PUT /api/admin/users/{id} takes the full user.
Optional values left out fall back to their defaults rather than staying: the permissions and the administrator flag become off and the sign-in method becomes Mealie.

#### An administrator's edit does not set a password

Editing a user has no password field.
An administrator who wants a user to get a new password can issue a reset token.

#### Administrators can delete administrators, themselves included

Only the change of one's own administrator flag is blocked.
Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.

#### Unlocking reports how many accounts were opened

POST /api/admin/users/unlock answers with the number of accounts it unlocked, which can be 0. force is false by default, so only accounts whose lockout time has passed are opened.

#### A new reset token voids earlier ones

Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.
The address is matched regardless of capitals and the answer is 201.

#### A handed-over reset token is short-lived

A reset token from an administrator works for PASSWORD_RESET_TOKEN_TIME hours, 1 by default and never less than 1.
No e-mail is sent for it.

### User management pages

Administrators list, create, edit, delete, unlock and invite users in the web app.

#### Switching a user to administrator grants everything

In the create and edit forms, switching on Administrator also switches on invite, manage, manage household, organize and advanced features, and locks those switches.
Switching it off turns all of them off, not back to their earlier values.

#### No moving users between groups in the web app

The group of an existing user is shown but cannot be chosen.

Why: Changing a user's group cannot be handled properly in most scenarios.

#### Columns of the user table

The user table shows ID, username, full name, e-mail, group, household, sign-in method, whether the user is an administrator, and a delete button.

#### Deleting your own account warns

Every user row can be deleted, the administrator's own included.
For the own account the confirmation adds a warning that this permanently deletes it.

#### Reset locked users

A menu action on the user list unlocks every locked account at once, without asking, also those whose lockout time has not passed.
A notice says how many were unlocked.

#### Invite is offered only with password login

The user list has an Invite button only when password login is allowed.

#### Invitation link for a chosen household

In the invite dialog an administrator picks a group and then one of its households, and a single-use registration link is made and can be copied.
Sending by e-mail without picking both makes a link for the administrator's own household.

#### New user: group before household

On the new user page the household choice is disabled, with a hint, until a group is chosen, and then offers that group's households.
Both are required.

#### New user: required fields

A new user needs username, full name, e-mail and a password of at least 8 characters; the form is not sent while one is missing.
The sign-in method is fixed to Mealie, and after success the user list opens.

#### What can be changed for an existing user

On the edit page the household can be changed to another one of the user's group, while the password field is disabled.

#### No admin switch for external accounts

For an account whose sign-in method is not Mealie, the Administrator switch is disabled on the edit page.
The sign-in method itself can be chosen among Mealie, LDAP and OIDC.

#### Password reset link to copy

A button on the edit page makes a reset token and shows it as a full link to the password reset page, which can be copied or closed.

#### Mailing a reset from the edit page

Beside the shown link, users with an address have an e-mail button.
It starts the ordinary forgotten-password mail, which makes its own link rather than sending the shown one, and reports "Email sent" as soon as the request is accepted, even if delivery later fails.

### Group and household pages

Administrators list, create, edit and delete groups and households in the web app.

#### Delete is greyed out while something is inside

A group's delete button is disabled while it has any household or user, and a household's while it has any user.
A tooltip gives the reason.
For groups this is stricter than the server, so an empty household must be deleted first.

#### Group table

The groups are listed by name with their ID, name and numbers of households and users.

#### Creating a group

A dialog asks only for the group's name, and the new group is added to the table without a reload.

#### Household table

Households are listed by name with ID, group, number of users and "Webhooks Enabled".
That column says Yes when the household has any webhook, whether or not the webhook is switched on.

#### Creating a household

A dialog asks for the group and the name, starting empty each time.
It closes on Create and the new household is added to the table.

#### Editing a group

The group page shows the ID and lets the name, the private group and announcement switches and the AI provider choices be edited and saved with Update.
A notice says whether the update worked.

#### Renaming a group reloads the page

When saving changes the group's address name, the whole page is reloaded so that navigation links point to the new address.

#### AI providers are saved immediately

On the group page adding, editing or deleting an AI provider takes effect at once, without Update and without a confirmation for deleting, and a notice reports success or failure.

#### Choosing providers for a group

Default, audio and image provider are picked from the group's providers and can be cleared.
Enriching imports without AI can only be ticked while a default provider is chosen.

#### Editing a household

The household page shows the ID and the group greyed out, and lets the name, privacy, recipe lock, announcements, first day of the week and default recipe settings be changed.
A notice says whether the update worked.

#### The admin exception to the recipe lock is in a tooltip

That site administrators can edit or delete recipes of any household despite its lock is said only in a tooltip beside the lock setting.
