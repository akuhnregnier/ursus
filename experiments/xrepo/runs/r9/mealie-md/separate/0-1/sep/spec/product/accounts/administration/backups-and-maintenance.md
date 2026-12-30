# Backups and maintenance

## Rules

### New files for download are named by their time

The name of any further file that the administration offers for download starts with its time in UTC, so that sorting by name sorts by age.
Nothing else about the installation is in the name.

### Only one job on the whole installation runs at a time

While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued.
People clicked again on a slow button and two jobs worked on the same files.

### Secret settings are shown only as set or not set

A password, key or secret added from now on to what the administration shows about the configuration appears only as true or false, never in full or in part.
Screenshots of that page end up in bug reports.

### One bad file does not stop a maintenance action

A maintenance action added from now on that cannot handle a file carries on with the rest and names each such file, as a path relative to the data directory, in failed.
One locked file used to leave people not knowing what had been done.

### Backups and restore

Administrators save the whole installation to an archive and restore it from one.

#### A backup holds the whole database and the data directory

A backup is a zip with the content of every database table as database.json, the same format for SQLite and PostgreSQL, and the files of the data directory.
Zip files, logs, the SQLite database file and files directly in a backups or temp folder are left out.
It contains the installation's secret.

#### Administrators list, upload and delete backups

Backups are listed newest first with date and size.
An uploaded file must be a .zip and is stored among the backups, replacing one of the same name.
No name given for upload, download, delete or restore reaches a file outside the backup folder.

#### A backup is downloaded with a short-lived file token

An administrator gets a token for one backup, valid for 30 minutes; whoever holds it can download that file.
The download serves only files among the backups and group exports, and no other kind of token works.

#### Restoring replaces the installation with the backup

A restore drops all database tables and loads the backup's, then replaces each data folder that the backup has, and the secret, with the backup's.
A backup of an older version is migrated to the current one.
Rows that point to a missing record are dropped.
With SQLite a copy of the database file is put in the data directory first.
A restore cannot be undone.

#### An archive that is not a backup is refused before anything is deleted

When the archive to restore lacks database.json or the data directory, the restore fails and database and files stay as they were.

### Maintenance, e-mail and system information

Administrators look after the data directory, test the e-mail setup and see how the installation is configured.

#### Administrators see version, configuration and totals

The administration shows the running and latest version and the main settings, says which of e-mail, LDAP, OIDC, reverse proxy sign-in and base URL are set up, and counts recipes (also uncategorized and untagged), users, households and groups of the whole installation.
The database address never shows the PostgreSQL user or password.

#### A test e-mail reports whether sending works

An administrator sends a test e-mail to an address.
The answer says whether it was sent, with the error text if sending failed; without configured SMTP nothing is sent and success is false.

#### Maintenance shows storage use and removes leftovers on request

The summary and storage views report sizes and what could be cleaned, and delete nothing.
On request an administrator removes recipe images that are not .webp, recipe folders whose name is not a UUID, or the content of the temp folder.

### Backup and restore calls

The calls under /api/admin/backups create, list, upload, download, delete and restore backup archives.

#### How a new backup is named

A new backup is called mealie_{version}_{year.month.day.hour.minute.second}.zip in UTC; development and nightly builds add the short commit hash.
The call answers 201 when the archive is written, and 500 if that fails.

#### Creating a backup first repairs data

Before the database is exported, known data fixes are applied to the live database.
If they fail, the backup is made anyway.

#### Zip files uploaded to recipes are not in backups

Every file ending in .zip is left out of a backup, also one stored as a recipe attachment.
Because a restore replaces the recipe folder as a whole, such a file is gone afterwards.

#### The backup list also names templates

The list shows only .zip files lying directly among the backups, with a readable size and the file's modification time, and separately the names of the template files that have an extension.

#### What an upload checks

An upload is refused with 400 unless the file name ends in lower-case .zip.
Folder parts in the name are dropped, and the content is not checked until a restore.

#### A backup that is not there

Asking for a download token for a missing file answers 404, while deleting a missing file answers 400.
A name that points outside the backup folder answers 400.

#### Refusals of the download

A download token works repeatedly until it expires.
A missing token answers 400, an invalid or expired one 401, and a file that no longer exists 400.

#### The safety copy before an SQLite restore

The copy is named mealie_{year.month.day}.bak.db in the data directory, so a second restore on the same UTC day overwrites it.
It is made even if the restore then fails, and PostgreSQL gets no such copy.

#### What a restore leaves in the data directory

Folders of the data directory that the backup does not have stay as they are.
Of the files lying directly in it, only the secret is taken from the backup.

#### Archives repacked by Safari are accepted

An archive that gained a __MACOSX folder and wraps its content in one extra folder can still be restored.

#### A restore that fails late leaves a broken database

The tables are dropped before the backup is loaded, and nothing puts them back if loading fails, for instance with a backup from a newer version.
The answer is 500, as for any failed restore.

#### A restored database without users gets the default administrator

After loading, the database is brought to the current version as at startup, and if it holds no users the default group, household and administrator are created.

### Maintenance calls

The calls under /api/admin/maintenance report the size of the data directory and clear leftovers from it.

#### What image cleaning removes

It looks only at files directly in each recipe's images folder and deletes those not ending in lower-case .webp.
It answers with the number removed, and the summary counts the same files beforehand.

#### What folder cleaning removes

Every folder directly in the recipe data folder whose name is not a UUID is deleted with its content; loose files stay.
It answers with the number of folders removed.

#### Cleaning temp empties everything at once

The temp folder is deleted and created again, whatever the age of its files, so work still using them loses them.

#### How sizes are reported

Sizes are text in bytes, KB, MB, GB or TB in steps of 1024 with up to two decimals.
The storage view lists temp, backups, groups, recipes and users; a folder that does not exist counts as 0 bytes.

### About and e-mail calls

The calls under /api/admin/about and /api/admin/email report configuration, version, totals and whether e-mail works.

#### How mail is sent

The test mail, like other mail, uses STARTTLS for the TLS strategy and an encrypted connection for SSL, signs in only when both user and password are set, and allows 10 seconds for the connection.
Credentials may contain non-ASCII characters.

#### The latest version is asked for once a day

The newest release is fetched from GitHub with a 5 second limit and remembered for a day.
A failure is remembered too and shown as a text such as error fetching version instead of a version.

Why: Otherwise an unreachable GitHub would be retried, and waited on, at every request.

#### When an installation counts as up to date

Development and nightly builds always count as up to date.
A release does only if it equals the latest version, so it does not when that could not be fetched.

#### When the base URL counts as set

The check reports the base URL as not set only when it is exactly http://localhost:8080.

#### Asking whether e-mail is set up

GET /api/admin/email answers only whether SMTP is configured; it does not contact the mail server.

#### What the test e-mail contains

The test message is written in the language of the request and has a button linking to the base URL.
The address is not checked beforehand, and the call answers 200 also when sending fails.

### Site settings page

The administration's start page shows configuration checks, a test e-mail form, totals, system information and a bug report text.

#### A switched-off sign-in provider is not a warning

LDAP, OIDC and reverse proxy sign-in show one of three states: disabled in grey with the setting that enables it, ready, or enabled but incomplete as a warning.

Why: When a provider is disabled its incomplete configuration is not a problem.

#### Way into the administration

Only administrators see "Admin settings" in the sidebar's settings menu, and it opens the site settings page.

#### Admin sidebar

Inside the administration the sidebar lists Site Settings, Users, Households, Groups and Backups, and under a Developer heading Maintenance and Debug with AI Providers and Parser.

#### Configuration checks

The page shows a check each for application version, secure site, server base URL, LDAP, OIDC and reverse proxy sign-in, with an icon, a colour and a sentence.
An outdated version is a warning that names the running and the latest version; a missing base URL is an error.

#### Secure site is judged by the browser

The secure site check passes when the page is opened over HTTPS or under the host name localhost, and otherwise warns that the clipboard and other browser functions may not work.

#### Test e-mail needs setup and an address

The test button is disabled until e-mail is configured and a valid address has been typed.
The section also says whether e-mail is ready.

#### Test e-mail result is only succeeded or failed

After a test the page shows "Succeeded" or "Failed".
The error text that the server returns for a failure is not shown.

#### Totals link to their lists

Cards show the numbers of recipes, users, households, groups, uncategorized and untagged recipes.
The cards for users, households and groups open the matching list; the others are not links.

#### Bug report text is prepared

The bug report button opens a read-only text with the system information and yes or no for each configuration check, with buttons to copy it and to open the issue tracker.
Nothing is sent by itself.

#### Bug report leaves out some details

The bug report text omits the database URL, the default group name and the version check.
It does include the default household name.

### Backups page

Administrators create, upload, download, delete and restore backups in the web app.

#### Backup table

Each backup is shown with name, creation date and size, and with buttons to delete, download and restore it.
A link below leads to the recipe migrations page.

#### Creating a backup

The create button spins while the backup is made.
Then the list is refreshed with "Backup created successfully", or a notice says to see the log file.

#### Uploading a backup

The upload button offers .zip files only, uploads as soon as one is picked and then refreshes the list.

#### Deletion is reported even when it fails

After a confirmed deletion the page says "Backup deleted" and refreshes the list.
It says so also when the request itself failed, replacing the error notice.

#### Restore needs an acknowledgement

The restore dialog names the backup, warns that all data is overwritten and cannot be brought back, points PostgreSQL users to the documentation, and keeps its button disabled until a box is ticked.
The tick stays when the dialog is opened again during the same visit.

#### While and after restoring

During a restore a progress bar runs and the button is disabled.
On success the page reloads after half a second; on failure the dialog closes with "Restore failed.
Check your server logs for more details".

### Maintenance page

Administrators look at storage use and run clean-up actions in the web app.

#### Summary only on request

The data directory size and the numbers of cleanable directories and images are measured when Get Summary is pressed.
Before that the page shows "unknown" and zeros.

#### Storage details dialog

The Details button opens a dialog with the sizes of the temporary, backups, groups, recipes and user directories, fetched again each time it is opened.

#### Clean-up runs without confirmation

Clean Directories, Clean Temporary Files and Clean Images each run as soon as Run is pressed.
The page only warns above them that the actions are destructive and irreversible, and the summary is not refreshed afterwards.
