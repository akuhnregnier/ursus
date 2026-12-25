# Administration and scheduled tasks

Administrators run the installation: accounts, backups, maintenance, e-mail and system information. The application also does recurring work on its own.

## New files for download are named by their time

The name of any further file that the administration offers for download starts with its time in UTC, so that sorting by name sorts by age. Nothing else about the installation is in the name.

## What an administrator does to a household is visible there

With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.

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

## Only administrators administer, across all groups and households

Everything under /api/admin, whatever is added there later, is for administrators only: a signed-in user who is not one gets 403. An administrator's requests there are not limited to their own group or household.

Applies to: Manage groups, households and users, Backups and restore, Maintenance, e-mail and system information.
