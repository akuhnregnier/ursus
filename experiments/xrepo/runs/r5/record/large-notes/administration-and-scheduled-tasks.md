# Administration and scheduled tasks

Administrators run the installation: accounts, backups, maintenance, e-mail and system information. The application also does recurring work on its own.

## New files for download are named by their time

The name of any further file that the administration offers for download starts with its time in UTC, so that sorting by name sorts by age. Nothing else about the installation is in the name.

## What an administrator does to a household is visible there

With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.

## A backup is made before the installation is overwritten

Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing. Administrators only noticed that they had no fresh backup when they needed it.

## Only one job on the whole installation runs at a time

While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued. People clicked again on a slow button and two jobs worked on the same files.

## Secret settings are shown only as set or not set

A password, key or secret added from now on to what the administration shows about the configuration appears only as true or false, never in full or in part. Screenshots of that page end up in bug reports.

## The last administrator stays

Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left. An installation without one could only be repaired in the database.

## Connection tests answer within 30 seconds

Every further test of a connection to an outside service in the administration gives up after 30 seconds at most and answers 200 with success and, if it failed, error. A spinner that never stopped told nobody what was wrong.

## One bad file does not stop a maintenance action

A maintenance action added from now on that cannot handle a file carries on with the rest and names each such file, as a path relative to the data directory, in failed. One locked file used to leave people not knowing what had been done.

## The list of accounts says why somebody cannot sign in

Every further list of accounts for administrators has for each account authMethod and lockedAt, which is null while the account is not locked. Administrators reset passwords for people whose real problem was a lock or an external sign-in.

Applies to: Users and signing in.

## Scheduled messages are not sent late in a heap

A scheduled task added from now on that sends something to people or to their addresses drops what was due more than 60 minutes ago, for instance while the server was down. A burst of old reminders after a restart annoyed households.

Applies to: Households.

## Running a scheduled task twice adds nothing twice

A scheduled task added from now on that creates entries, run again for the same day, for instance after a restart, creates none a second time. Duplicates in the meal plan had to be removed by hand.

Applies to: Meal plan.

## Maintenance leaves the files of existing recipes

A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name. A clean-up that leaves broken pictures costs more than the space it frees.

Applies to: Recipes.

## A failure in one household does not stop a task for the others

A scheduled task added from now on that works household by household carries on after an error in one and logs that household's id with the error. One broken record used to mean that nobody after it was served.

Applies to: Meal plan, Shopping lists, Households.

## Logs hold no secrets

Log lines added from now on contain no password, token, secret address or e-mail address; a person or thing is named by its id. People attach their logs to public bug reports.

Applies to: the whole product.

## An expected problem is not a server error

A call added from now on answers a problem that the caller can fix, such as a wrong input or a missing setting, with a 4xx code and a sentence in detail.message, never with 500. A bare server error sent people searching the logs for their own typo.

Applies to: the whole product.

## Date-times in answers carry their time zone

Every date-time field added to an answer from now on is in UTC and says so with Z or +00:00. Times without a zone were shown hours off.

Applies to: the whole product.

## Admin pages turn others away

A signed-in user who is not an administrator and opens an administration page or the setup wizard is sent to the home page instead.

Applies to: Site settings page, User management pages, Group and household pages, Backups page, Maintenance page, Developer test pages, First-time setup wizard.

## Server messages appear as notices

When an answer of the server carries a message, such as the number of images cleaned or why a user could not be created, the web app shows it as a notice. A notice that the page itself raises right afterwards takes its place.

Applies to: User management pages, Group and household pages, Backups page, Maintenance page.

## Deleting from a list asks first

Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.

Applies to: User management pages, Group and household pages, Backups page.

## Admin tables show everything at once

The tables of users, groups, households and backups have no paging and no search field. All rows are on one page, ordered by clicking column headings where a column allows it.

Applies to: User management pages, Group and household pages, Backups page.

## A missing entry is reported as a missing user

Opening the edit page of a user, group or household that does not exist shows the notice "User not found", also for groups and households, and no form.

Applies to: User management pages, Group and household pages.

## Field errors do not stop saving

Saving an edited user, group or household, and creating a household, sends the request even when a field shows an error. What is accepted is decided by the server.

Applies to: User management pages, Group and household pages.

## Manage groups, households and users

Administrators set up and remove the groups, households and users of the installation.

### Groups hold households, households hold users

The installation has groups; a group has households; every user belongs to one household of one group. Group and household names are not empty. A group or household that still has users cannot be deleted: the answer is 400.

### A new group comes with preferences and a default household

When an administrator creates a group, it has its preferences and exactly one household, named as the configured default household.

Follows: Groups hold households, households hold users.

### A new household takes its privacy from its group

When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.

Follows: Groups hold households, households hold users.

### Editing a group or household changes its name and settings only

An administrator's edit of a group changes its name, preferences and AI provider settings; of a household, its name and preferences. A household stays in its group. Parts left out, and an empty name, change nothing.

Follows: Groups hold households, households hold users.

### An administrator creates users who can sign in

When an administrator creates a user in a group and household, the user can sign in with the given password, which is stored only as a hash. A username or e-mail already in use answers 409.

Follows: Groups hold households, households hold users.

### Administrators cannot remove their own admin right

When administrators edit their own account and change whether they are an administrator, the answer is 403 and nothing changes.

Follows: Groups hold households, households hold users.

### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.

Follows: Groups hold households, households hold users.

### Locked accounts open again after the lockout time or by an administrator

An hourly task unlocks the accounts whose lockout time (SECURITY_USER_LOCKOUT_TIME, 24 hours by default) has passed. An administrator can run the same at once, and with force unlock every locked account. Unlocking resets the failed sign-in count.

### An administrator can issue a password reset token

When an administrator asks for a reset token for a user's e-mail, the answer is the token itself, so it can be handed over without e-mail. For an unknown e-mail or an LDAP account no token is made and the answer is 500.

### In demo mode the default user cannot be changed

When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.

### Administrators manage the AI providers and prompts of any group

An administrator can create, read, change and delete the AI providers of any group, and override or reset that group's AI prompts.

## Backups and restore

Administrators save the whole installation to an archive and restore it from one.

### Every stored date-time survives a backup and restore

Every date-time column of the database, including each one added later, comes back from a backup as a date-time and not as text.

Applies to: the whole product.

### A backup holds the whole database and the data directory

A backup is a zip with the content of every database table as database.json, the same format for SQLite and PostgreSQL, and the files of the data directory. Zip files, logs, the SQLite database file and files directly in a backups or temp folder are left out. It contains the installation's secret.

### Administrators list, upload and delete backups

Backups are listed newest first with date and size. An uploaded file must be a .zip and is stored among the backups, replacing one of the same name. No name given for upload, download, delete or restore reaches a file outside the backup folder.

### A backup is downloaded with a short-lived file token

An administrator gets a token for one backup, valid for 30 minutes; whoever holds it can download that file. The download serves only files among the backups and group exports, and no other kind of token works.

### Restoring replaces the installation with the backup

A restore drops all database tables and loads the backup's, then replaces each data folder that the backup has, and the secret, with the backup's. A backup of an older version is migrated to the current one. Rows that point to a missing record are dropped. With SQLite a copy of the database file is put in the data directory first. A restore cannot be undone.

Builds on: A backup holds the whole database and the data directory.

### An archive that is not a backup is refused before anything is deleted

When the archive to restore lacks database.json or the data directory, the restore fails and database and files stay as they were.

## Maintenance, e-mail and system information

Administrators look after the data directory, test the e-mail setup and see how the installation is configured.

### Administrators see version, configuration and totals

The administration shows the running and latest version and the main settings, says which of e-mail, LDAP, OIDC, reverse proxy sign-in and base URL are set up, and counts recipes (also uncategorized and untagged), users, households and groups of the whole installation. The database address never shows the PostgreSQL user or password.

### A test e-mail reports whether sending works

An administrator sends a test e-mail to an address. The answer says whether it was sent, with the error text if sending failed; without configured SMTP nothing is sent and success is false.

### Maintenance shows storage use and removes leftovers on request

The summary and storage views report sizes and what could be cleaned, and delete nothing. On request an administrator removes recipe images that are not .webp, recipe folders whose name is not a UUID, or the content of the temp folder.

## Scheduled tasks

Work the application does on a schedule without anybody asking. Meal plan webhooks and the recipe history of planned meals are specified with the meal plan.

### Tasks run every five minutes, hourly and daily

While the application runs, meal plan webhooks are sent every 5 minutes, lockouts are checked hourly, and clean-ups and the recipe history run daily at DAILY_SCHEDULE_TIME (server local time, 23:45 by default and when not written as "Households":MM). A task that fails is logged and does not stop the others.

### A daily task deletes what has expired

Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.

Builds on: Tasks run every five minutes, hourly and daily.

### A daily task keeps at most 100 checked items per shopping list

Daily, each shopping list with more than 100 checked items loses the checked items changed longest ago. Unchecked items stay, and the removal is announced like any other.

Builds on: Tasks run every five minutes, hourly and daily.

## Group and household calls

The calls under /api/admin/groups and /api/admin/households list, read, create, edit and delete the groups and households of the installation.

### Administration lists are paged, newest first

The lists of groups, households and users return 50 entries per page from page 1, newest created first unless another order is asked for. perPage=-1 returns everything, page=-1 the last page, a page below 1 counts as 1, and an invalid queryFilter answers 400.

Applies to: Group and household calls, Account calls.

### An unknown id answers 404

Reading, or deleting, a group, household or user by an id that does not exist answers 404.

Applies to: Group and household calls, Account calls.

### A settings block that is sent replaces the whole block

When an administrator's edit of a group or household includes preferences, every preference left out of that block goes back to its default instead of keeping its stored value. For example, an empty block makes a group or household private again.

Applies to: Group and household calls.

### Names of new groups and households are trimmed

When a group or household is created, spaces around the name are removed. A name that is empty after that answers 422.

Applies to: Group and household calls.

### A taken name gets a number on creation

Creating a group with the name of an existing group, or a household with a name already used in its group, does not fail: it is saved as Name (1), then (2) and so on. After ten unsuccessful attempts the creation fails.

Applies to: Group and household calls.

### Renaming changes the slug

When an administrator renames a group or household, its slug is rebuilt from the new name, so addresses that used the old slug no longer match.

### Renaming to a taken name fails

Renaming a group to another group's name, or a household to another name in its group, fails with a server error and the name stays. Settings sent in the same request have already been saved.

Builds on: A settings block that is sent replaces the whole block.

### What a new group starts with

A group created by an administrator is private and shows announcements, and its AI provider settings start empty. Its default household is private with recipes not public.

### Deleting a group takes its empty households with it

A group whose households have no users can be deleted together with those households, and the answer is the deleted group. While any user belongs to it the answer is 400 with the message Cannot delete group with users.

### Defaults of household preferences

An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.

Builds on: A settings block that is sent replaces the whole block.

### AI provider settings are sent complete

In a group edit, a block of AI provider settings must name the default, audio and image provider, each as an id or empty. Enrichment of non-AI imports is switched off when it is left out.

Builds on: A settings block that is sent replaces the whole block.

## Account calls

The calls under /api/admin/users manage accounts, unlock locked ones and hand out password reset tokens.

### E-mail addresses are stored in lower case

An address given by an administrator for a new or edited user is trimmed and stored in lower case, so the same address in other capitals counts as taken on creation.

Applies to: Account calls.

### Administrators hold every permission

Saving a user as an administrator switches on inviting, managing, managing the household, organizing and the advanced setting, whatever the request says about them.

Applies to: Account calls.

### A user created without group or household goes to the default

When an administrator creates a user without naming a group or household, the configured default group and household are used. A group, or a household within that group, that does not exist answers 400 and no user is created.

### No password length rule on administrator creation

A password that an administrator sets when creating a user has no minimum length, unlike a password that users set as their new one, which needs at least 8 characters.

### New users sign in with Mealie unless told otherwise

An account created by an administrator uses the Mealie sign-in method unless the request names LDAP, OIDC or reverse proxy. It is answered with 201.

### Editing a user replaces the whole record

PUT /api/admin/users/{id} takes the full user. Optional values left out fall back to their defaults rather than staying: the permissions and the administrator flag become off and the sign-in method becomes Mealie.

### An administrator's edit does not set a password

Editing a user has no password field. An administrator who wants a user to get a new password can issue a reset token.

### Administrators can delete administrators, themselves included

Only the change of one's own administrator flag is blocked. Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.

### Unlocking reports how many accounts were opened

POST /api/admin/users/unlock answers with the number of accounts it unlocked, which can be 0. force is false by default, so only accounts whose lockout time has passed are opened.

### A new reset token voids earlier ones

Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail. The address is matched regardless of capitals and the answer is 201.

### A handed-over reset token is short-lived

A reset token from an administrator works for PASSWORD_RESET_TOKEN_TIME hours, 1 by default and never less than 1. No e-mail is sent for it.

## AI setup calls for a group

The calls under /api/admin manage a group's AI providers and prompt changes and check that a provider answers.

### Secrets of a provider are write-only

Answers never contain a provider's API key, and show each request header and parameter value as ********. In an edit, an empty key or a value sent back as ******** keeps what is stored.

Why: Headers and parameters routinely carry credentials, just as the API key does.

Applies to: AI setup calls for a group.

### A changed base URL needs the secrets again

An edit that changes a provider's base URL is refused with 400 unless it brings a new API key and new values for any masked header or parameter.

Why: A stored secret must never be sent to a host it was not saved for.

Applies to: AI setup calls for a group.

### What an AI provider needs

A provider needs a non-empty name, API key and model; the base URL is optional. The timeout is 300 by default and may not be negative.

### Provider names are unique within a group

A second provider with the same name in one group is refused with 409 and This item already exists.

### A provider is reached only through its own group

Reading a provider through the address of a group that does not own it answers 404.

### The prompt list shows built-in text and changes

Reading a group's prompts lists every built-in prompt with its default text, user prompts before system prompts and each by name, plus the group's change if there is one and the group-wide instructions. An overridden prompt is flagged when the built-in text has changed since the override.

### Limits of a prompt change

A change either appends to or overrides a prompt, with text that is not blank and at most 20000 characters. An unknown prompt name answers 404, and overriding the group-wide instructions, which can only be appended to, answers 400.

### One change per prompt, and reset is harmless

Saving a change again replaces the previous one for that prompt. Resetting a prompt that has no change succeeds and returns the unchanged list.

### Testing an AI provider

POST /api/admin/debug/openai/{provider id} sends a greeting, with an optional image, to a provider of any group. It answers 200 either way, with success and the reply, or with the failure or Provider not found as text.

## Backup and restore calls

The calls under /api/admin/backups create, list, upload, download, delete and restore backup archives.

### How a new backup is named

A new backup is called mealie_{version}_{year.month.day.hour.minute.second}.zip in UTC; development and nightly builds add the short commit hash. The call answers 201 when the archive is written, and 500 if that fails.

### Creating a backup first repairs data

Before the database is exported, known data fixes are applied to the live database. If they fail, the backup is made anyway.

### Zip files uploaded to recipes are not in backups

Every file ending in .zip is left out of a backup, also one stored as a recipe attachment. Because a restore replaces the recipe folder as a whole, such a file is gone afterwards.

### The backup list also names templates

The list shows only .zip files lying directly among the backups, with a readable size and the file's modification time, and separately the names of the template files that have an extension.

### What an upload checks

An upload is refused with 400 unless the file name ends in lower-case .zip. Folder parts in the name are dropped, and the content is not checked until a restore.

### A backup that is not there

Asking for a download token for a missing file answers 404, while deleting a missing file answers 400. A name that points outside the backup folder answers 400.

### Refusals of the download

A download token works repeatedly until it expires. A missing token answers 400, an invalid or expired one 401, and a file that no longer exists 400.

### The safety copy before an SQLite restore

The copy is named mealie_{year.month.day}.bak.db in the data directory, so a second restore on the same UTC day overwrites it. It is made even if the restore then fails, and PostgreSQL gets no such copy.

### What a restore leaves in the data directory

Folders of the data directory that the backup does not have stay as they are. Of the files lying directly in it, only the secret is taken from the backup.

### Archives repacked by Safari are accepted

An archive that gained a __MACOSX folder and wraps its content in one extra folder can still be restored.

### A restore that fails late leaves a broken database

The tables are dropped before the backup is loaded, and nothing puts them back if loading fails, for instance with a backup from a newer version. The answer is 500, as for any failed restore.

### A restored database without users gets the default administrator

After loading, the database is brought to the current version as at startup, and if it holds no users the default group, household and administrator are created.

## Maintenance calls

The calls under /api/admin/maintenance report the size of the data directory and clear leftovers from it.

### What image cleaning removes

It looks only at files directly in each recipe's images folder and deletes those not ending in lower-case .webp. It answers with the number removed, and the summary counts the same files beforehand.

### What folder cleaning removes

Every folder directly in the recipe data folder whose name is not a UUID is deleted with its content; loose files stay. It answers with the number of folders removed.

### Cleaning temp empties everything at once

The temp folder is deleted and created again, whatever the age of its files, so work still using them loses them.

### How sizes are reported

Sizes are text in bytes, KB, MB, GB or TB in steps of 1024 with up to two decimals. The storage view lists temp, backups, groups, recipes and users; a folder that does not exist counts as 0 bytes.

## About and e-mail calls

The calls under /api/admin/about and /api/admin/email report configuration, version, totals and whether e-mail works.

### How mail is sent

The test mail, like other mail, uses STARTTLS for the TLS strategy and an encrypted connection for SSL, signs in only when both user and password are set, and allows 10 seconds for the connection. Credentials may contain non-ASCII characters.

Applies to: About and e-mail calls.

### The latest version is asked for once a day

The newest release is fetched from GitHub with a 5 second limit and remembered for a day. A failure is remembered too and shown as a text such as error fetching version instead of a version.

Why: Otherwise an unreachable GitHub would be retried, and waited on, at every request.

Applies to: About and e-mail calls.

### When an installation counts as up to date

Development and nightly builds always count as up to date. A release does only if it equals the latest version, so it does not when that could not be fetched.

### When the base URL counts as set

The check reports the base URL as not set only when it is exactly http://localhost:8080.

### Asking whether e-mail is set up

GET /api/admin/email answers only whether SMTP is configured; it does not contact the mail server.

### What the test e-mail contains

The test message is written in the language of the request and has a button linking to the base URL. The address is not checked beforehand, and the call answers 200 also when sending fails.

## Scheduler

The running application starts recurring tasks itself, at fixed intervals and once a day.

### No task runs at the moment of startup

The five-minute and hourly tasks first run one interval after the application starts, and daily tasks at the next scheduled time. Runs missed while it was stopped are not made up.

Applies to: Scheduler.

### Tasks of one interval run one after another

The tasks of an interval run in turn, and the wait for the next run begins when the last one ends, so long runs push later ones back.

Applies to: Scheduler.

### The daily time is fixed at startup

The local daily time is turned into UTC once, at startup, and then repeats every 24 hours. After a daylight saving change the daily tasks run an hour off until a restart.

Builds on: Tasks of one interval run one after another.

### An impossible daily time stops the daily tasks

A DAILY_SCHEDULE_TIME that is not two numbers falls back to 23:45. One made of numbers outside the clock, such as 25:00, is not caught, and no daily task runs.

### Trimming lists also tidies recipe links

When the daily trim removes checked items, a list also drops references to recipes that none of its items use any more.

## Site settings page

The administration's start page shows configuration checks, a test e-mail form, totals, system information and a bug report text.

### A switched-off sign-in provider is not a warning

LDAP, OIDC and reverse proxy sign-in show one of three states: disabled in grey with the setting that enables it, ready, or enabled but incomplete as a warning.

Why: When a provider is disabled its incomplete configuration is not a problem.

Applies to: Site settings page.

### Way into the administration

Only administrators see "Admin settings" in the sidebar's settings menu, and it opens the site settings page.

### Admin sidebar

Inside the administration the sidebar lists Site Settings, Users, Households, Groups and Backups, and under a Developer heading Maintenance and Debug with AI Providers and Parser.

### Configuration checks

The page shows a check each for application version, secure site, server base URL, LDAP, OIDC and reverse proxy sign-in, with an icon, a colour and a sentence. An outdated version is a warning that names the running and the latest version; a missing base URL is an error.

### Secure site is judged by the browser

The secure site check passes when the page is opened over HTTPS or under the host name localhost, and otherwise warns that the clipboard and other browser functions may not work.

### Test e-mail needs setup and an address

The test button is disabled until e-mail is configured and a valid address has been typed. The section also says whether e-mail is ready.

### Test e-mail result is only succeeded or failed

After a test the page shows "Succeeded" or "Failed". The error text that the server returns for a failure is not shown.

### Totals link to their lists

Cards show the numbers of recipes, users, households, groups, uncategorized and untagged recipes. The cards for users, households and groups open the matching list; the others are not links.

### Bug report text is prepared

The bug report button opens a read-only text with the system information and yes or no for each configuration check, with buttons to copy it and to open the issue tracker. Nothing is sent by itself.

### Bug report leaves out some details

The bug report text omits the database URL, the default group name and the version check. It does include the default household name.

Builds on: Bug report text is prepared.

## User management pages

Administrators list, create, edit, delete, unlock and invite users in the web app.

### Switching a user to administrator grants everything

In the create and edit forms, switching on Administrator also switches on invite, manage, manage household, organize and advanced features, and locks those switches. Switching it off turns all of them off, not back to their earlier values.

Applies to: User management pages.

### No moving users between groups in the web app

The group of an existing user is shown but cannot be chosen.

Why: Changing a user's group cannot be handled properly in most scenarios.

Applies to: User management pages.

### Columns of the user table

The user table shows ID, username, full name, e-mail, group, household, sign-in method, whether the user is an administrator, and a delete button.

### Deleting your own account warns

Every user row can be deleted, the administrator's own included. For the own account the confirmation adds a warning that this permanently deletes it.

### Reset locked users

A menu action on the user list unlocks every locked account at once, without asking, also those whose lockout time has not passed. A notice says how many were unlocked.

### Invite is offered only with password login

The user list has an Invite button only when password login is allowed.

### Invitation link for a chosen household

In the invite dialog an administrator picks a group and then one of its households, and a single-use registration link is made and can be copied. Sending by e-mail without picking both makes a link for the administrator's own household.

Builds on: Invite is offered only with password login.

### New user: group before household

On the new user page the household choice is disabled, with a hint, until a group is chosen, and then offers that group's households. Both are required.

### New user: required fields

A new user needs username, full name, e-mail and a password of at least 8 characters; the form is not sent while one is missing. The sign-in method is fixed to Mealie, and after success the user list opens.

### What can be changed for an existing user

On the edit page the household can be changed to another one of the user's group, while the password field is disabled.

### No admin switch for external accounts

For an account whose sign-in method is not Mealie, the Administrator switch is disabled on the edit page. The sign-in method itself can be chosen among Mealie, LDAP and OIDC.

### Password reset link to copy

A button on the edit page makes a reset token and shows it as a full link to the password reset page, which can be copied or closed.

### Mailing a reset from the edit page

Beside the shown link, users with an address have an e-mail button. It starts the ordinary forgotten-password mail, which makes its own link rather than sending the shown one, and reports "Email sent" as soon as the request is accepted, even if delivery later fails.

Builds on: Password reset link to copy.

## Group and household pages

Administrators list, create, edit and delete groups and households in the web app.

### Delete is greyed out while something is inside

A group's delete button is disabled while it has any household or user, and a household's while it has any user. A tooltip gives the reason. For groups this is stricter than the server, so an empty household must be deleted first.

Applies to: Group and household pages.

### Group table

The groups are listed by name with their ID, name and numbers of households and users.

### Creating a group

A dialog asks only for the group's name, and the new group is added to the table without a reload.

### Household table

Households are listed by name with ID, group, number of users and "Webhooks Enabled". That column says Yes when the household has any webhook, whether or not the webhook is switched on.

### Creating a household

A dialog asks for the group and the name, starting empty each time. It closes on Create and the new household is added to the table.

### Editing a group

The group page shows the ID and lets the name, the private group and announcement switches and the AI provider choices be edited and saved with Update. A notice says whether the update worked.

### Renaming a group reloads the page

When saving changes the group's address name, the whole page is reloaded so that navigation links point to the new address.

Builds on: Editing a group.

### AI providers are saved immediately

On the group page adding, editing or deleting an AI provider takes effect at once, without Update and without a confirmation for deleting, and a notice reports success or failure.

### Choosing providers for a group

Default, audio and image provider are picked from the group's providers and can be cleared. Enriching imports without AI can only be ticked while a default provider is chosen.

### Editing a household

The household page shows the ID and the group greyed out, and lets the name, privacy, recipe lock, announcements, first day of the week and default recipe settings be changed. A notice says whether the update worked.

### The admin exception to the recipe lock is in a tooltip

That site administrators can edit or delete recipes of any household despite its lock is said only in a tooltip beside the lock setting.

Builds on: Editing a household.

## Backups page

Administrators create, upload, download, delete and restore backups in the web app.

### Backup table

Each backup is shown with name, creation date and size, and with buttons to delete, download and restore it. A link below leads to the recipe migrations page.

### Creating a backup

The create button spins while the backup is made. Then the list is refreshed with "Backup created successfully", or a notice says to see the log file.

### Uploading a backup

The upload button offers .zip files only, uploads as soon as one is picked and then refreshes the list.

### Deletion is reported even when it fails

After a confirmed deletion the page says "Backup deleted" and refreshes the list. It says so also when the request itself failed, replacing the error notice.

### Restore needs an acknowledgement

The restore dialog names the backup, warns that all data is overwritten and cannot be brought back, points PostgreSQL users to the documentation, and keeps its button disabled until a box is ticked. The tick stays when the dialog is opened again during the same visit.

### While and after restoring

During a restore a progress bar runs and the button is disabled. On success the page reloads after half a second; on failure the dialog closes with "Restore failed. Check your server logs for more details".

Builds on: Restore needs an acknowledgement.

## Maintenance page

Administrators look at storage use and run clean-up actions in the web app.

### Summary only on request

The data directory size and the numbers of cleanable directories and images are measured when Get Summary is pressed. Before that the page shows "unknown" and zeros.

### Storage details dialog

The Details button opens a dialog with the sizes of the temporary, backups, groups, recipes and user directories, fetched again each time it is opened.

### Clean-up runs without confirmation

Clean Directories, Clean Temporary Files and Clean Images each run as soon as Run is pressed. The page only warns above them that the actions are destructive and irreversible, and the summary is not refreshed afterwards.

## First-time setup wizard

A step-by-step page that leads the first administrator through account, site and AI settings.

### The password is changed before everything else

On Submit the wizard first changes the password, signs in again with it, and saves the account details; only then does it apply the other settings.

Why: Changing the password ends the session, and requests made in that moment would be refused and throw the administrator out of setup.

Applies to: First-time setup wizard.

### First sign-in leads to the wizard

An administrator who signs in while the installation still counts as at its first login is taken to the setup wizard, except in demo mode.

### Start of the wizard

The first step lets the administrator choose the language, go to the backups page to restore an earlier instance, or skip to the home page. The steps after it are account details, site settings, AI providers, summary and completion.

### Account step

The account step asks for username, full name, e-mail, a password of 8 to 258 characters typed twice, and whether to show advanced content. It does not advance while a field is invalid or the username or e-mail is taken.

### Site settings step

Two switches are offered: public access, off by default, which sets whether the group and household are private and their recipes public; and seed data, on by default, which adds foods and units in the chosen language.

### AI step is optional

The AI step lets providers be added, changed and removed, each saved at once, and can be passed without adding any.

### A failed step does not stop the wizard

If saving a part fails on Submit, a notice says that something went wrong, but the wizard still moves on to the completion page.

### Completion page

The last step links to backup restore, recipe migration, creating or importing a recipe, user management and the own profile, and its Home button opens the group's page.

## Developer test pages

Two pages under Debug let an administrator try out AI providers and the ingredient parser.

### Testing an AI provider

An administrator picks a group, then one of its providers, optionally attaches an image with a preview, and runs a test. The run button is disabled until a provider is chosen, and the answer's text is shown.

### Trying the ingredient parser

An ingredient text is parsed with NLP (preselected), brute force or AI and shown as quantity, unit, food and comment. Five example lines can be clicked to parse them, and an empty text does nothing.

## Only administrators administer, across all groups and households

Everything under /api/admin, whatever is added there later, is for administrators only: a signed-in user who is not one gets 403. An administrator's requests there are not limited to their own group or household.

Applies to: Manage groups, households and users, Backups and restore, Maintenance, e-mail and system information.
