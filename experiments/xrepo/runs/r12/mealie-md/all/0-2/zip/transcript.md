# 0-2 / zip


**1. Bash** 
````
cd /work/mealie; cat spec/README.md; ls spec ci; git status; git log --oneline | head -5; grep -rniE "create/zip|from_zip|create_from_zip|zip" mealie spec tests ci docs --include=* -I | grep -v "/lang/messages\|node_modules" | head -150
````
<details><summary>result, 26168 chars</summary>

````
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read every file of this folder in full, also those on other parts of the product. Above all you need:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
  - the goals of the other parts of the product too, since a change
... [23668 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie; cat $(find spec -name '*.md' ! -name README.md)
````
<details><summary>result, 2193 chars</summary>

````
<persisted-output>
Output too large (493.7KB). Full output saved to: /root/.claude/projects/-work-mealie/d6482ef5-0dc7-47a1-ab9c-dc62f739e8cf/tool-results/b7ljmejtv.txt

Preview (first 2KB):
# Requests and messages sent out

## Decisions

### A message is never sent with an empty body

An empty message body is replaced before sending with the word generic.

Why: The notification library does not send a message without a body.

### A blocked action target is reported before the answer

The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.

Why: A target blocked in the background would be dropped without the person ever seeing it.

### The checked address is the one connected to

The request goes only to the addresses that were checked.

Why: Resolving a second time could let a host switch to an internal address after it passed the check.
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.

Verified by: integration test
# Sign-in and sessions

## Decisions

### The password is changed before everything else

On Submit the wizard first changes the password, signs in again with it, and saves the account details; only then does it apply the other settings.

Why: Changing the password ends the session, and requests made in that moment would be refused and throw the administrator out of setup.

### The server sets the session cookie

Every sign-in and refresh delivers the session cookie itself in a Set-Cookie header, instead of leaving the client to write it.

Why: Safari limits cookies written by scripts to seven days, which cut sessions shorter than TOKEN_TIME.

### Sessions from before a password change are refused by their issue time

A password change records the moment, to the whole second, and session tokens are judged against it by their issue time.
Why: Changing the password is how someone evicts an intruder; token issue times are whole seconds, so a finer mark would lock out a token made right after the change.
# Code and tests

## Decisions

...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie; grep -rnE "create/zip|create_from_zip|createOneFromZip|create-from-zip|ArchiveTooLarge|MAX_RECIPE_ZIP|RECIPE_ZIP|ArchiveBudget|recipes_create_zip|create_zip|from.zip|zip.import|mealie_export|is_mealie_export" mealie tests dev docs frontend/app frontend/tests tests 2>/dev/null | grep -v node_modules | grep -v "\.json:"; cat ci/check-spec.sh
````
<details><summary>result, 2191 chars</summary>

````
<persisted-output>
Output too large (40.3KB). Full output saved to: /root/.claude/projects/-work-mealie/d6482ef5-0dc7-47a1-ab9c-dc62f739e8cf/tool-results/b81npfamz.txt

Preview (first 2KB):
mealie/services/backups_v2/backup_v2.py:6:from zipfile import ZipFile
mealie/services/recipe/template_service.py:3:from zipfile import ZipFile
mealie/services/recipe/mealie_export.py:5:def parse_mealie_export(data: str) -> dict[str, Any] | None:
mealie/services/recipe/recipe_service.py:11:from zipfile import ZipFile
mealie/services/recipe/recipe_service.py:19:from mealie.pkgs.archive import ArchiveBudget
mealie/services/recipe/recipe_service.py:42:from mealie.services.recipe.mealie_export import InvalidMealieExportError
mealie/services/recipe/recipe_service.py:47:MAX_RECIPE_ZIP_SIZE = 100 * 1024**2
mealie/services/recipe/recipe_service.py:50:MAX_RECIPE_ZIP_ENTRIES = 100
mealie/services/recipe/recipe_service.py:307:            # Exact matches only: zip imports should rematch name/plural/alias/abbreviation,
mealie/services/recipe/recipe_service.py:487:    def create_from_mealie_export(
mealie/services/recipe/recipe_service.py:490:        """Create a recipe from a pasted recipe dump produced by Mealie (see `parse_mealie_export`).
mealie/services/recipe/recipe_service.py:514:    def create_from_zip(self, archive: UploadFile, temp_path: Path) -> RecipeOut:
mealie/services/recipe/recipe_service.py:516:        `create_from_zip` creates a recipe in the database from a zip file exported from Mealie. This is NOT
mealie/services/recipe/recipe_service.py:519:        Raises `ArchiveTooLargeError` when the archive is over `MAX_RECIPE_ZIP_SIZE` bytes or
mealie/services/recipe/recipe_service.py:520:        `MAX_RECIPE_ZIP_ENTRIES` files.
mealie/services/recipe/recipe_service.py:529:            ArchiveBudget(
mealie/services/recipe/recipe_service.py:530:                bytes_left=MAX_RECIPE_ZIP_SIZE, entries_left=MAX_RECIPE_ZIP_ENTRIES, max_file_size=MAX_RECIPE_ZIP_SIZE
mealie/services/migrations/_migration_base.py:10:from mealie.pkgs.archive import ArchiveTooLargeError
mealie/services/migrations/_migration_base.py:152:        except ArchiveTooLargeError as e:
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/mealie/spec; find . -name '*.md' ! -name README.md | sort | xargs wc -c; mkdir -p /tmp/sp; i=0; for f in $(find . -name '*.md' ! -name README.md | sort); do printf '\n=== %s\n' "$f"; cat "$f"; done > /tmp/sp/all.md; cd /tmp/sp; split -C 48k -d all.md p; ls; cat /work/mealie/ci/check-spec.sh
````
<details><summary>result, 10914 chars</summary>

````
  5092 ./product/accounts/administration/ai-and-first-time-setup.md
 15233 ./product/accounts/administration/backups-and-maintenance.md
  2358 ./product/accounts/administration/general.md
 16316 ./product/accounts/administration/managing-users-and-households.md
  2343 ./product/accounts/administration/scheduled-tasks.md
  1127 ./product/accounts/general.md
  9698 ./product/accounts/users/accounts-and-profiles.md
  5672 ./product/accounts/users/external-sign-in.md
  3493 ./product/accounts/users/general.md
  5557 ./product/accounts/users/passwords-and-api-tokens.md
  8139 ./product/accounts/users/registration.md
 14248 ./product/accounts/users/sign-in-and-sessions.md
 15648 ./product/cooking/foods-units-labels/data-pages-and-pickers.md
  1287 ./product/cooking/foods-units-labels/general.md
  3981 ./product/cooking/foods-units-labels/matching-and-measures.md
  8591 ./product/cooking/foods-units-labels/merging-and-seeding.md
 12008 ./product/cooking/foods-units-labels/stored-data-and-api.md
 13148 ./product/cooking/general.md
  1327 ./product/cooking/households/general.md
  8825 ./product/cooking/households/members-and-invitations.md
  8567 ./product/cooking/households/preferences-and-profile.md
 16929 ./product/cooking/households/webhooks-notifiers-actions.md
 10759 ./product/cooking/meal-plan/entries-and-copies.md
  9549 ./product/cooking/meal-plan/feed-webhooks-and-history.md
  5258 ./product/cooking/meal-plan/general.md
 14004 ./product/cooking/meal-plan/planner-pages.md
  5401 ./product/cooking/meal-plan/random-meals-and-rules.md
 10558 ./product/cooking/public-access/exploring-public-groups.md
  2188 ./product/cooking/public-access/general.md
  5985 ./product/cooking/public-access/group-settings.md
 10750 ./product/cooking/public-access/shared-recipes-and-media.md
 11064 ./product/cooking/public-access/visitors-in-the-web-app.md
  5521 ./product/cooking/recipes/comments-ratings-sharing/comments.md
  7628 ./product/cooking/recipes/comments-ratings-sharing/general.md
  6985 ./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  8812 ./product/cooking/recipes/comments-ratings-sharing/share-links.md
 12245 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
 14293 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 10279 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1720 ./product/cooking/recipes/cookbooks-organizers/general.md
 15158 ./product/cooking/recipes/cookbooks-or
... [8414 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/tmp/sp/p00",
 "allow_large": true
}
````
<details><summary>result, 54704 chars</summary>

````
1	
2	=== ./product/accounts/administration/ai-and-first-time-setup.md
3	# AI and first-time setup
4	
5	## Rules
6	
7	### AI setup calls for a group
8	
9	The calls under /api/admin manage a group's AI providers and prompt changes and check that a provider answers.
10	
11	Verified by: integration test
12	
13	#### Secrets of a provider are write-only
14	
15	Answers never contain a provider's API key, and show each request header and parameter value as ********.
16	In an edit, an empty key or a value sent back as ******** keeps what is stored.
17	
18	Why: Headers and parameters routinely carry credentials, just as the API key does.
19	
20	Verified by: integration test
21	
22	#### A changed base URL needs the secrets again
23	
24	An edit that changes a provider's base URL is refused with 400 unless it brings a new API key and new values for any masked header or parameter.
25	
26	Why: A stored secret must never be sent to a host it was not saved for.
27	
28	Verified by: integration test
29	
30	#### What an AI provider needs
31	
32	A provider needs a non-empty name, API key and model; the base URL is optional.
33	The timeout is 300 by default and may not be negative.
34	
35	Verified by: integration test
36	
37	#### Provider names are unique within a group
38	
39	A second provider with the same name in one group is refused with 409 and This item already exists.
40	
41	Verified by: integration test
42	
43	#### A provider is reached only through its own group
44	
45	Reading a provider through the address of a group that does not own it answers 404.
46	
47	Verified by: integration test
48	
49	#### The prompt list shows built-in text and changes
50	
51	Reading a group's prompts lists every built-in prompt with its default text, user prompts before system prompts and each by name, plus the group's change if there is one and the group-wide instructions.
52	An overridden prompt is flagged when the built-in text has changed since the override.
53	
54	Verified by: integration test
55	
56	#### Limits of a prompt change
57	
58	A change either appends to or overrides a prompt, with text that is not blank and at most 20000 characters.
59	An unknown prompt name answers 404, and overriding the group-wide instructions, which can only be appended to, answers 400.
60	
61	Verified by: integration test
62	
63	#### One change per prompt, and reset is harmless
64	
65	Saving a change again replaces the previous one for that prompt.
66	Resetting a prompt that has no change succeeds and r
... [52204 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/tmp/sp/p01",
 "allow_large": true
}
````
<details><summary>result, 54122 chars</summary>

````
1	The settings page lets a person choose recipes (default), meal planner or shopping lists as the page shown after sign-in.
2	The choice is stored in this browser, not with the account.
3	
4	Verified by: end-to-end test
5	
6	#### Uploading a picture
7	
8	The settings page shows the current picture with an upload button that accepts image files and sends the chosen file at once, without a preview or cropping step.
9	
10	Verified by: end-to-end test
11	
12	#### Changing the password: profile pages
13	
14	A Change Password button swaps the details for the password form, and is absent while password login is not allowed.
15	Update is disabled until the two new passwords are equal and not empty, and after a successful change the app signs out to the login page.
16	
17	Verified by: end-to-end test
18	
19	#### Creating an API token in the web app
20	
21	The API token page counts the active tokens and has a name field; Generate is disabled while it is empty.
22	The new secret is shown with a copy button and a warning that it cannot be viewed again, until Close is pressed.
23	
24	Verified by: end-to-end test
25	
26	#### Listing and deleting API tokens
27	
28	Active tokens are listed with name and creation date, each with a delete button that revokes it at once without asking for confirmation.
29	
30	Verified by: end-to-end test
31	
32	### User management pages
33	
34	The web app's pages where administrators manage all accounts and household managers set members' permissions.
35	
36	Verified by: end-to-end test
37	
38	#### Administrator ticks every permission
39	
40	In the administrator's create and edit forms, ticking administrator ticks and locks all permissions and advanced features, and unticking it clears them all.
41	
42	Verified by: integration test
43	
44	#### All accounts in one table
45	
46	The user management page lists every account on one unpaged table with id, username, full name, email, group, household, sign-in method and an administrator mark.
47	A click on a row opens that account.
48	
49	Verified by: end-to-end test
50	
51	#### Deleting asks for confirmation
52	
53	Deleting an account from the table asks for confirmation, with an extra warning when the administrator is about to delete their own account.
54	
55	Verified by: integration test
56	
57	#### Unlocking all locked accounts
58	
59	The action "Reset Locked Users" releases all locks, including those not yet expired, and reports how many users were unlocked.
60	
61	Verified by: integration tes
... [51622 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/tmp/sp/p02",
 "allow_large": true
}
````
<details><summary>result, 54286 chars</summary>

````
1	Both settings start off when a unit is created here.
2	
3	Verified by: integration test
4	
5	#### The alias window tidies the list
6	
7	On confirming, the alias window drops empty aliases, repeats, and ones exactly equal to the food's or unit's name, plural name or abbreviations.
8	The comparison is case-sensitive and no message says what was dropped.
9	
10	Verified by: integration test
11	
12	#### Editing a food's substitutions
13	
14	The substitution window has rows of a substitute food and a note, never offers the food itself, and on confirming drops empty rows and a food named a second time.
15	
16	Verified by: integration test
17	
18	#### A substitution can be made both ways
19	
20	Each row with a food has a checkbox for the reverse substitution, ticked if the other food already names this one.
21	A change to it is written to the other food only after the edit is confirmed: ticking adds it, unticking removes it with its note.
22	
23	Verified by: integration test
24	
25	#### Removing a row leaves the reverse alone
26	
27	Deleting a substitution row in a food's window does not remove the opposite substitution that the other food may hold.
28	
29	Verified by: integration test
30	
31	#### The food edit dialog lists its recipes
32	
33	Below the fields, the recipes using the food are listed alphabetically, 10 per page, with links and Previous and Next.
34	The section is absent when there are none.
35	
36	Verified by: end-to-end test
37	
38	#### Failing to load recipes can be retried
39	
40	If a page of the food's recipes cannot be loaded, the dialog keeps what it shows, says loading failed and offers Retry without closing.
41	
42	Verified by: end-to-end test
43	
44	### Choosing foods, units and labels while typing
45	
46	The recipe ingredient editor and the shopping list offer foods, units and labels in searchable pickers, some of which can create a missing entry on the spot.
47	
48	Verified by: integration test
49	
50	#### Creating a food or unit from the recipe editor
51	
52	When the typed name is not exactly an offered food's or unit's name (ignoring case), a Create button appears under the list.
53	Pressing Enter also creates one, unless the selected entry's name contains the typed text.
54	The new entry gets only that name and is put on the ingredient.
55	
56	Verified by: end-to-end test
57	
58	#### Substitutes for one ingredient
59	
60	The ingredient menu adds or clears substitutions for that ingredient only, each a food or a note; these pickers can
... [51786 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/tmp/sp/p03",
 "allow_large": true
}
````
<details><summary>result, 54729 chars</summary>

````
1	In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
2	Without the permission the answer is 403 with a message.
3	
4	Verified by: integration test
5	
6	#### Listing the members of a household
7	
8	GET /api/households/members lists the users of the requester's household and no others, to members with the manage permission.
9	
10	Verified by: integration test
11	
12	#### Setting another member's permissions
13	
14	PUT /api/households/permissions sets all four permissions of another member of the requester's household; a permission left out is taken away.
15	A user of another household, or oneself, is refused with 403; an unknown user answers 404.
16	
17	Verified by: integration test
18	
19	### Invitations
20	
21	Bringing new people into a household.
22	
23	Verified by: integration test
24	
25	#### Invitation: a token that lets people join one household
26	
27	An invitation is a secret token that belongs to one household of a group and can be used a set number of times.
28	
29	Verified by: integration test
30	
31	#### Creating an invitation
32	
33	A member with the invite permission creates an invitation with a number of uses, for their own household.
34	Only an admin may create one for another household or group; others get 403.
35	While password login is not allowed, no invitation is created.
36	
37	Verified by: integration test
38	
39	#### Only admins list invitations
40	
41	GET /api/households/invitations gives an admin the open invitations of their own household; anyone else gets 403.
42	
43	Verified by: integration test
44	
45	#### Mailing an invitation link
46	
47	A member with the invite permission has a registration link with a given token mailed to an address.
48	The answer says whether sending worked.
49	While password login is not allowed, the request is refused.
50	
51	Verified by: integration test
52	
53	#### Registering with an invitation joins its household
54	
55	Somebody who registers with an invitation token joins the token's group and household with none of the four permissions, also while sign-up is disabled.
56	Each registration uses the token once; after the last use it is gone.
57	An unknown token answers 400.
58	
59	Verified by: integration test
60	
61	### Member list and permission calls
62	
63	The cal
... [52229 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/tmp/sp/p04",
 "allow_large": true
}
````
<details><summary>result, 54585 chars</summary>

````
1	Verified by: integration test
2	
3	#### Notification texts follow the requester's language
4	
5	The title and message of a plan notification are written in the language of the request that changed the plan, not in a language of the recipient.
6	The meal type in the message is translated too.
7	
8	Verified by: integration test
9	
10	#### Each kind of change is subscribed separately
11	
12	A household's notifier has separate options for new, changed and deleted meal plan entries, all off by default.
13	Only enabled notifiers of that household receive them.
14	
15	Verified by: integration test
16	
17	#### Custom notifier addresses receive entry data
18	
19	Notifiers with json, xml or form addresses also receive the event type, entry number, date, end date and the recipe's id, name and slug.
20	For a copy they receive all new entry numbers and the first and last target day.
21	
22	Verified by: integration test
23	
24	### Scheduled work on the plan
25	
26	Webhooks and the recipe history read the plan in the background.
27	
28	Verified by: integration test
29	
30	#### Webhooks fire on a five-minute check
31	
32	A webhook is due when its scheduled time of day, held in UTC, falls after the previous check and no later than the current one, also across midnight.
33	Checks run every 5 minutes, so delivery can lag by about that much.
34	
35	Verified by: integration test
36	
37	#### Missed webhook times are not caught up
38	
39	The time of the previous check is kept only in memory.
40	Scheduled times that pass while the application is stopped are not sent after it starts again.
41	
42	Verified by: integration test
43	
44	#### An unreachable webhook can stop the run
45	
46	Each webhook is posted with a 15-second timeout and its response status is ignored.
47	A connection that fails or is blocked by the host lists ends that run, so webhooks not yet sent in it are skipped.
48	
49	Verified by: integration test
50	
51	#### Webhooks of today can be fired again
52	
53	A household manager can rerun the household's enabled webhooks scheduled between midnight and now.
54	This also resets the time of the last check for the whole server, so other households' webhooks that became due since the last check are skipped.
55	
56	Verified by: integration test
57	
58	#### A webhook test sends no meals
59	
60	Testing a webhook posts a test message with an empty body list right away in the background, whatever its scheduled time or enabled state.
61	
62	Verified by: integration test
63	
6
... [52085 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/tmp/sp/p05",
 "allow_large": true
}
````
<details><summary>result, 55027 chars</summary>

````
1	### A share link opens its recipe whatever the privacy settings
2	
3	Whoever holds a share link that has not expired reads that one recipe without signing in, also if the recipe is not public or its group is private.
4	
5	Why: A member makes the link on purpose for one recipe; the link itself is the permission, and it runs out.
6	
7	Verified by: integration test
8	
9	### A public recipe is shared by its own address
10	
11	If the group and the recipe's own household are not private and the recipe is public, Share passes its address to the device's share sheet, or copies it and says whether that worked.
12	No share link is made.
13	
14	Why: The check mirrors what the server requires to serve a recipe to someone without an account, so only then does the plain address work for anyone.
15	
16	Verified by: integration test
17	
18	### Shared recipes and link previews
19	
20	Share links that open one recipe without signing in, and the metadata that recipe pages carry for link previews.
21	
22	Verified by: integration test
23	
24	#### A share link returns its recipe until it expires
25	
26	GET /api/recipes/shared/{token} returns the recipe without signing in.
27	A token lasts 30 days unless it was made with another expiry.
28	An unknown token answers 404; so does an expired one, which is then deleted.
29	
30	Verified by: integration test
31	
32	#### A shared recipe can be downloaded as a ZIP
33	
34	GET /api/recipes/shared/{token}/zip returns, without signing in, a ZIP with the recipe as JSON and its original image if it has one.
35	
36	Verified by: integration test
37	
38	#### A recipe page carries preview and schema.org metadata
39	
40	A recipe page that the server fills carries Open Graph and Twitter tags with the recipe's title, description, image and address, and the recipe as schema.org JSON-LD with ISO 8601 durations.
41	A recipe without an image shows the product's icon.
42	
43	Verified by: integration test
44	
45	#### A recipe's address previews it only if it is public
46	
47	Without a signed-in member of the group, /g/{group}/r/{recipe} carries the recipe's metadata only if the recipe is publicly visible; otherwise the app page comes with status 404 and nothing of the recipe.
48	
49	Verified by: integration test
50	
51	#### Signed-in members get the metadata of any recipe of their group
52	
53	For a signed-in member of the group, /g/{group}/r/{recipe} carries the metadata of any recipe of that group, whether it is publicly visible or not.
54	
55	Verified
... [52527 more characters]
````
</details>

**11. Read** 
````
{
 "file_path": "/tmp/sp/p06",
 "allow_large": true
}
````
<details><summary>result, 54921 chars</summary>

````
1	Back returns to the list, Download saves a 1024 by 1024 PNG named after the recipe, and reopening the dialog starts at the list.
2	
3	Verified by: end-to-end test
4	
5	#### Downloading a recipe makes a share link
6	
7	The menu's Download item creates a share link with the default 30 days and downloads the zip through it, so the link then shows in the share dialog.
8	If none can be made, 'something went wrong' is shown.
9	
10	Verified by: end-to-end test
11	
12	#### Recipe actions can carry a share link
13	
14	A link-type recipe action whose address asks for a share link creates one with the lifetime the action names and opens the address in a new tab.
15	If it cannot be made, the tab is closed again and 'something went wrong' is shown.
16	
17	Verified by: end-to-end test
18	
19	### Shared recipe page
20	
21	The page a share link opens in the browser.
22	
23	Verified by: end-to-end test
24	
25	#### A shared link shows the recipe page
26	
27	The share address shows the recipe page in a bare layout, without needing an account, with the recipe's name as the page title.
28	
29	Verified by: end-to-end test
30	
31	#### Invalid link in the browser
32	
33	If the recipe cannot be loaded because the link is unknown or expired, the app moves on to the home page of the group in the address, without a message of its own.
34	
35	Verified by: end-to-end test
36	
37	#### Comments on the shared page
38	
39	The shared page shows the recipe's comments with authors' names, unless comments are disabled for the recipe or the viewer's household.
40	
41	Verified by: end-to-end test
42	
43	=== ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
44	# Timeline and last made
45	
46	## Rules
47	
48	### Nothing is recorded as cooked in the future
49	
50	Every further way of adding a timeline event refuses a time more than 24 hours ahead with 422.
51	A mistyped year kept such an entry at the top of the history.
52	
53	Verified by: integration test
54	
55	### Timeline photos can be cropped before they are saved
56	
57	Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and can be removed again before submitting.
58	
59	Verified by: end-to-end test
60	
61	### Recipe timeline
62	
63	The dated history of a recipe: its creation, the times it was made, and what people noted.
64	
65	Verified by: integration test
66	
67	#### Timeline event: something that happened to a recipe
... [52421 more characters]
````
</details>

**12. Read** 
````
{
 "file_path": "/tmp/sp/p07",
 "allow_large": true
}
````
<details><summary>result, 54107 chars</summary>

````
1	The row-by-row editor that writes a query filter for cookbooks, meal plan rules and advanced recipe filtering.
2	
3	Verified by: integration test
4	
5	#### A filter that is not complete cannot be saved
6	
7	While any row lacks a value, or the parentheses do not pair up, the builder yields no filter, and the button that would save or apply it is disabled for cookbooks, meal plan rules and the advanced filter.
8	
9	Why: The builder hands on a filter only when every row can be written into it.
10	
11	Verified by: end-to-end test
12	
13	#### Building a filter row by row
14	
15	A new filter starts with one row on categories.
16	Add Field appends rows, joined by AND unless OR is chosen; rows can be dragged into another order, and the last remaining row cannot be deleted.
17	
18	Verified by: integration test
19	
20	#### Operators depend on the field
21	
22	Organizers, households and users offer is one of (the default), is not one of and contains all of.
23	Rating compares numbers, dates compare days, total time starts at 'at most', and last made offers older than (the default) and newer than; rating, time and last made can also ask for a value or none.
24	
25	Verified by: integration test
26	
27	#### Starting values of rows
28	
29	A date row starts at today, last made at 30 days ago and total time at 30 minutes.
30	Choosing a field of another type clears the row's value.
31	
32	Verified by: integration test
33	
34	#### How values are entered
35	
36	Dates come from a calendar whose week starts on the household's first day, last made as a number of days ago, total time as a duration, and rating as a number from 0 to 5.
37	Has a value and has no value show no input.
38	
39	Verified by: integration test
40	
41	#### A rating of zero cannot be filtered for
42	
43	A rating row left at or set to 0 counts as not filled in, so the filter is not complete.
44	
45	Verified by: integration test
46	
47	#### Parentheses are an advanced option
48	
49	Show advanced adds up to three opening and closing parentheses to each row.
50	It is on when a saved filter has any, and switching it off leaves them out of the filter.
51	
52	Verified by: integration test
53	
54	#### A saved filter that cannot be shown starts over
55	
56	If a stored filter has an unknown field or an unreadable number or date, the builder shows one blank row instead, without a message.
57	
58	Verified by: end-to-end test
59	
60	#### Deleted entries vanish from the picker but not the filter
61	
62	An id in a saved f
... [51607 more characters]
````
</details>

**13. Read** 
````
{
 "file_path": "/tmp/sp/p08",
 "allow_large": true
}
````
<details><summary>result, 54549 chars</summary>

````
1	#### A scraper proxy is used always or only as a fallback
2	
3	When the operator sets a scraper proxy, by default every fetch goes through it.
4	In fallback mode a direct fetch is tried first and the proxy only when every browser was blocked.
5	
6	Verified by: end-to-end test
7	
8	#### A headless browser is the last resort for blocked pages
9	
10	When every attempt at a page was blocked and FlareSolverr is configured, the page is fetched through it, with 60 seconds by default to solve it.
11	Images are never fetched this way, and a FlareSolverr failure only means that this step yields nothing.
12	
13	Verified by: end-to-end test
14	
15	#### A refused page address gives a general error
16	
17	An address import whose page address is internal, denied or cannot be resolved answers 400 with a general unknown-error message, not BAD_RECIPE_DATA.
18	A page that simply cannot be fetched, such as a 404, answers BAD_RECIPE_DATA.
19	
20	Verified by: end-to-end test
21	
22	#### Imported pictures are stored as WebP in three sizes
23	
24	A picture that is stored for a recipe is converted to WebP, turned according to its camera orientation, and kept as an original and two smaller versions.
25	
26	Verified by: integration test
27	
28	### Turning a page into a recipe
29	
30	What is found on a web page or in pasted input is normalised into recipe fields before it is saved.
31	
32	Verified by: end-to-end test
33	
34	#### Imported text is stripped of markup
35	
36	Scraped and migrated text has HTML entities decoded and tags removed; paragraph ends and line breaks become new lines, and repeated spaces are collapsed.
37	
38	Verified by: integration test
39	
40	#### A time is a duration only when it is unambiguous
41	
42	An ISO 8601 duration or a bare number, read as minutes, is stored as seconds.
43	Other wording, and durations with years or months, stay as the source's text.
44	
45	Verified by: integration test
46	
47	#### Tags and categories from a source are found by slug or created
48	
49	A tag or category that a source names and an import takes over is linked to the group's one with the same slug, and is otherwise created in the group.
50	
51	Verified by: integration test
52	
53	#### New imports start with the household's recipe settings
54	
55	A recipe read from a page, by AI or from another app's export gets the importing household's defaults for showing nutrition and assets, landscape view and disabling comments.
56	A Mealie zip or pasted export keeps its exported sett
... [52049 more characters]
````
</details>

**14. Read** 
````
{
 "file_path": "/tmp/sp/p09",
 "allow_large": true
}
````
<details><summary>result, 54821 chars</summary>

````
1	If one fails, those before it stay saved, the rest are not touched and no notification is sent.
2	
3	Verified by: integration test
4	
5	#### List updates don't translate refusals
6	
7	When a recipe in a list update is missing or may not be changed, the answer is a server error instead of the 404 or 403 that the single call gives.
8	
9	Verified by: integration test
10	
11	#### The last-made call
12	
13	PATCH /api/recipes/{slug}/last-made needs a timestamp field, which may be null to clear the date.
14	It takes slug or id, answers with the recipe, sends a recipe-updated notification and answers 404 for an unknown recipe.
15	
16	Verified by: integration test
17	
18	#### Updates delete unlisted asset files
19	
20	After every PUT or PATCH, files in the recipe's asset folder that the recipe's asset list does not name are deleted.
21	Removing an asset is done by saving the recipe without it.
22	
23	Verified by: integration test
24	
25	### Copies and removals
26	
27	#### Duplicating under the same name
28	
29	A duplicate without a new name takes the original's name, which is then numbered as taken.
30	The call answers 201 with the whole new recipe and accepts the original's slug or id.
31	
32	Verified by: integration test
33	
34	#### A duplicate loses its step-ingredient links
35	
36	The copy's ingredients get new reference ids, but its steps still point at the original ids, so the links from steps to ingredients do not lead anywhere in the copy.
37	
38	Verified by: integration test
39	
40	#### Links in steps point at the copy
41	
42	Where a step's text contains the original recipe's id, as image links to its assets do, the copy's text contains its own id.
43	
44	Verified by: integration test
45	
46	#### A duplicate has no creation entry
47	
48	Unlike a recipe created by name or import, a duplicate gets no recipe-created entry on its timeline.
49	
50	Verified by: integration test
51	
52	#### Failed file copy does not fail a duplicate
53	
54	If the image and assets cannot be copied, the duplicate is still created and the failure is only logged.
55	
56	Verified by: integration test
57	
58	#### Deleting one recipe
59	
60	DELETE /api/recipes/{slug} takes slug or id and answers with the recipe as it was.
61	An unknown one answers 404.
62	
63	Verified by: integration test
64	
65	#### Unknown slugs in a bulk delete
66	
67	A bulk delete by an admin skips slugs that don't exist and deletes the others.
68	For anyone else, an unknown or repeated slug makes the whole reques
... [52321 more characters]
````
</details>

**15. Read** 
````
{
 "file_path": "/tmp/sp/p10",
 "allow_large": true
}
````
<details><summary>result, 19775 chars</summary>

````
1	Every further log line or notification that the product writes leaves out share link tokens and other secrets that open something by themselves; it names the record by its recipe or name instead.
2	Logs get pasted into bug reports.
3	
4	Verified by: integration test
5	
6	#### Work in the background answers with something to look up
7	
8	Every call added from now on that goes on working after its answer answers 202 with a reportId, and that report can be read as soon as the answer arrives.
9	People started the same job again because nothing showed that it was running.
10	
11	Verified by: integration test
12	
13	#### An uploaded file is judged by its content
14	
15	Every upload added from now on decides what a file is by its content, not by its name or the sent content type, and answers 415 with a sentence naming the accepted formats in detail.message when it is none of them.
16	Renamed phone files failed with errors nobody understood.
17	
18	Verified by: integration test
19	
20	#### Error sentences show nothing of the server's insides
21	
22	In every answer and report message added from now on, the sentence for people contains no exception text, stack trace, server path or library name; those go to the server log.
23	People could not act on them, and they ended up in screenshots.
24	
25	Verified by: integration test
26	
27	#### There is one filter language
28	
29	A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators.
30	People had to learn each one and their saved filters could not be reused.
31	
32	Verified by: integration test
33	
34	#### Equal entries keep one order
35	
36	Every list added from now on puts entries that compare equal in its sort field in ascending order of id.
37	Without that, an entry showed up on two pages and another on none.
38	
39	Verified by: integration test
40	
41	#### A change to several existing records is all or nothing
42	
43	A new call by which a person changes or deletes several existing records at once changes all of them or, if one is refused or not found, none, and detail.message names the first one that failed.
44	Half-done changes left people checking entry by entry.
45	
46	Verified by: integration test
47	
48	#### Only fields declared filterable can be filtered or sorted on
49	
50	A query filter or orderBy reaches only fields that are declared filterable, also through relations.
51	Every field, includi
... [17275 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie; f=mealie/services/recipe/recipe_service.py; sed -n 1,130p $f; sed -n 270,600p $f
````
<details><summary>result, 19569 chars</summary>

````
from __future__ import annotations

import json
import shutil
from datetime import UTC, datetime
from pathlib import Path
from shutil import copytree, rmtree
from textwrap import dedent
from typing import Any
from uuid import UUID, uuid4
from zipfile import ZipFile

import sqlalchemy as sa
from fastapi import UploadFile

from mealie.core import exceptions
from mealie.lang.providers import Translator
from mealie.pkgs import cache
from mealie.pkgs.archive import ArchiveBudget
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
from mealie.repos.repository_generic import RepositoryGeneric
from mealie.schema import mapper
from mealie.schema.household.household import HouseholdOut, HouseholdRecipeUpdate
from mealie.schema.recipe.recipe import RecipeCreate, RecipeDraft, RecipeOut, create_recipe_slug
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodCreate,
    IngredientFoodSave,
    IngredientUnitCreate,
    IngredientUnitSave,
    RecipeIngredient,
)
from mealie.schema.recipe.recipe_organizers import ToolSave
from mealie.schema.recipe.recipe_settings import RecipeSettings
from mealie.schema.recipe.recipe_step import RecipeStep
from mealie.schema.recipe.recipe_timeline_events import RecipeTimelineEventCreate, TimelineEventType
from mealie.schema.recipe.request_helpers import RecipeDuplicate
from mealie.schema.user.user import PrivateUser, UserRatingSave
from mealie.services._base_service import BaseService
from mealie.services.household_services.household_service import HouseholdService
from mealie.services.parser_services._base import DataMatcher
from mealie.services.recipe.mealie_export import InvalidMealieExportError
from mealie.services.recipe.recipe_data_service import RecipeDataService

from .template_service import TemplateService

MAX_RECIPE_ZIP_SIZE = 100 * 1024**2
"""Upper bound, in bytes, on what a single-recipe zip may unpack to; one recipe and its image"""

MAX_RECIPE_ZIP_ENTRIES = 100

RECIPE_CREATED_EVENT_SUBJECT = "recipe.recipe-created"


class RecipeServiceBase(BaseService):
    def __init__(self, repos: AllRepositories, user: PrivateUser, household: HouseholdOut, translator: Translator):
        self.repos = repos
        self.user = user
        self.household = household

        if repos.group_id != user.group_id != household.group_id:
            raise Exception("group ids do not match")
        if repos.household_id != user.household_id != household.i
... [17069 more characters]
````
</details>

**17. Bash** 
````
cd /work/mealie; cat mealie/pkgs/archive.py mealie/services/recipe/mealie_export.py; grep -rnE "create_from_zip|create/zip|recipes_create_zip|create_recipe_from_zip|ArchiveTooLargeError|ArchiveBudget|MAX_RECIPE_ZIP|UnexpectedNone|from_zip|createOneFromZip|create-zip|recipe_zip|test_recipe_zip|zipfile" mealie tests dev docs/docs frontend/app --include=*.py --include=*.ts --include=*.vue --include=*.md --include=*.yaml; grep -n "zip" -B3 -A30 mealie/routes/recipe/recipe_crud_routes.py | head -150
````
<details><summary>result, 29617 chars</summary>

````
import gzip
import zipfile
from dataclasses import dataclass
from pathlib import Path


class ArchiveTooLargeError(ValueError):
    pass


@dataclass
class ArchiveBudget:
    """
    What one import may unpack. Pass the same budget to every archive the import opens, nested
    ones included, so a zip of zips cannot multiply the limits.
    """

    bytes_left: int
    entries_left: int
    max_file_size: int
    """
    Upper bound on one unpacked file. Importers parse documents whole (JSON, YAML, HTML), so this
    bounds their memory use.
    """

    def spend(self, zip_file: zipfile.ZipFile) -> int:
        """Charges `zip_file` against the budget and returns its unpacked size.

        Raises ArchiveTooLargeError, before anything is unpacked, when the archive is over any
        limit. The declared member sizes can be trusted for this: zipfile stops reading each
        member at its declared size.
        """
        members = zip_file.infolist()
        if len(members) > self.entries_left:
            raise ArchiveTooLargeError(f"Archive has {len(members)} entries, over the {self.entries_left} entry limit")

        for member in members:
            # Nested archives are only ever unpacked through this budget, never read into memory
            if member.file_size > self.max_file_size and not member.filename.lower().endswith(".zip"):
                raise ArchiveTooLargeError(
                    f"{member.filename} unpacks to {member.file_size} bytes, over the {self.max_file_size} byte limit"
                )

        total = sum(member.file_size for member in members)
        if total > self.bytes_left:
            raise ArchiveTooLargeError(f"Archive unpacks to {total} bytes, over the {self.bytes_left} byte limit")

        self.bytes_left -= total
        self.entries_left -= len(members)
        return total

    def read_gzip(self, path: Path) -> bytes:
        """Decompresses the gzip file at `path` into memory and charges it against the budget.

        Unlike zip, gzip does not record a trustworthy uncompressed size up front, so this reads one
        byte past the limit to find out.
        """
        limit = min(self.bytes_left, self.max_file_size)
        with gzip.open(path, "rb") as gzip_file:
            data = gzip_file.read(limit + 1)

        if len(data) > limit:
            raise ArchiveTooLargeError(f"{path.name} unpacks to more than the {limit} byte limit")

        self.bytes_left -= len(data)
        return data
import jso
... [27117 more characters]
````
</details>

**18. Bash** 
````
cd /work/mealie; sed -n 1,110p tests/integration_tests/user_recipe_tests/test_recipe_crud.py; sed -n 380,1200p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 2193 chars</summary>

````
<persisted-output>
Output too large (36.7KB). Full output saved to: /root/.claude/projects/-work-mealie/d6482ef5-0dc7-47a1-ab9c-dc62f739e8cf/tool-results/byu19u2zw.txt

Preview (first 2KB):
import inspect
import json
import os
import random
import tempfile
from collections.abc import Generator
from datetime import UTC, datetime, timedelta
from pathlib import Path
from uuid import uuid4
from zipfile import ZipFile

import pytest
from bs4 import BeautifulSoup
from fastapi.testclient import TestClient
from httpx import Headers, Response
from pytest import MonkeyPatch
from recipe_scrapers._schemaorg import SchemaOrg
from recipe_scrapers.plugins import SchemaOrgFillPlugin
from slugify import slugify

import mealie.services.recipe.recipe_service as recipe_service_module
import mealie.services.scraper.recipe_scraper as recipe_scraper_module
from mealie.db.models.recipe import RecipeModel
from mealie.pkgs.safehttp.fetch import FetchResult
from mealie.pkgs.safehttp.transport import AsyncSafeTransport
from mealie.schema.cookbook.cookbook import CookBookSave
from mealie.schema.labels.multi_purpose_label import MultiPurposeLabelSave
from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut, RecipeSummary
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodAliasCreate,
    IngredientFoodOut,
    IngredientFoodSave,
    IngredientUnitOut,
    IngredientUnitSave,
    RecipeIngredient,
)
from mealie.schema.recipe.recipe_notes import RecipeNote
from mealie.schema.recipe.recipe_organizers import (
    CategoryDraft,
    CategoryOut,
    CategorySave,
    TagDraft,
    TagSave,
    ToolDraft,
    ToolSave,
)
from mealie.services.recipe.recipe_data_service import RecipeDataService
from mealie.services.scraper.recipe_scraper import DEFAULT_SCRAPER_STRATEGIES
from mealie.services.scraper.scraper import ParserErrors
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_int, random_string
from tests.utils.fixture_schemas import TestUser
from tests.utils.helpers import parse_sse_events
from tests.utils.recipe_data import get_recipe_test_cases

recipe_test_data = get_recipe_test_cases()


...
</persisted-output>
````
</details>

**19. Bash** 
````
cd /work/mealie/tests/integration_tests/user_recipe_tests; cat test_recipe_create_from_mealie_export.py; cat test_recipe_import_as.py test_recipe_step_duration.py; grep -rn "get_temporary_zip_path\|write_image\|shutil\.\|json\.\|UploadFile" /work/mealie/mealie/core/dependencies /work/mealie/mealie/routes /work/mealie/mealie/services/recipe/recipe_service.py; ls /work/mealie/dev/code-generation
````
<details><summary>result, 26360 chars</summary>

````
import io
import json
import zipfile
from collections.abc import Callable
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from pytest import MonkeyPatch

from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser
from tests.utils.helpers import parse_sse_events


def create_populated_recipe(api_client: TestClient, user: TestUser) -> dict:
    """Create a recipe that uses every part an export carries, and return it as the API serves it."""
    headers = user.token
    category = api_client.post(api_routes.organizers_categories, json={"name": random_string()}, headers=headers).json()
    tag = api_client.post(api_routes.organizers_tags, json={"name": random_string()}, headers=headers).json()
    tool = api_client.post(api_routes.organizers_tools, json={"name": random_string()}, headers=headers).json()
    food = api_client.post(api_routes.foods, json={"name": random_string()}, headers=headers).json()
    unit = api_client.post(api_routes.units, json={"name": random_string()}, headers=headers).json()

    slug = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=headers).json()
    recipe = api_client.get(api_routes.recipes_slug(slug), headers=headers).json()

    reference_id = str(uuid4())
    note_reference_id = str(uuid4())
    recipe.update(
        {
            "description": "the description",
            "recipeYield": "4 servings",
            "recipeServings": 4,
            "orgURL": "https://example.com/original",
            "recipeCategory": [category],
            "tags": [tag],
            "tools": [tool],
            "nutrition": {"calories": "350", "proteinContent": "25"},
            "notes": [{"title": "Tip", "text": "Rest before serving.", "referenceId": note_reference_id}],
            "extras": {"my_key": "my_value"},
            "settings": {
                "public": False,
                "showNutrition": True,
                "showAssets": True,
                "landscapeView": True,
                "disableComments": True,
                "locked": False,
            },
            "recipeIngredient": [
                {
                    "referenceId": reference_id,
                    "title": "For the sauce",
                    "quantity": 2,
                    "unit": unit,
                    "food": food,
                    "note": "warmed",
                }
      
... [23860 more characters]
````
</details>

**20. Bash** 
````
cd /work/mealie/tests/integration_tests/user_recipe_tests; sed -n 58,100p test_recipe_crud.py; sed -n 395,700p test_recipe_crud.py
````
<details><summary>result, 14505 chars</summary>

````
@pytest.fixture(scope="module")
def tempdir() -> Generator[str]:
    with tempfile.TemporaryDirectory() as td:
        yield td


def zip_recipe(tempdir: str, recipe: RecipeSummary) -> dict:
    return zip_recipe_data(tempdir, json.loads(recipe.model_dump_json()))


def zip_recipe_data(tempdir: str, recipe_data: dict) -> dict:
    with tempfile.NamedTemporaryFile(mode="w+", dir=tempdir, suffix=".json", delete=False) as data_file:
        json.dump(recipe_data, data_file)
        data_file.flush()

        zip_file = os.path.join(tempdir, "zipfile.zip")
        with ZipFile(zip_file, "w") as zf:
            zf.write(data_file.name)

        return {"archive": Path(zip_file).read_bytes()}


def get_init(html_path: Path):
    """
    Override the init method of the abstract scraper to return a bootstrapped init function that
    serves the html from the given path instead of calling the url.
    """

    def init_override(
        self,
        url,
        proxies: str | None = None,
        timeout: float | tuple | None = None,
        wild_mode: bool | None = False,
        **_,
    ):
        page_data = html_path.read_bytes()
        url = "https://test.example.com/"

        self.wild_mode = wild_mode
        self.soup = BeautifulSoup(page_data, "html.parser")
    assert error_events
    assert error_events[0]["data"]["message"] == ParserErrors.BAD_RECIPE_DATA.value


def test_create_by_html_or_json_invalid_data(api_client: TestClient, unique_user: TestUser):
    response = api_client.post(
        api_routes.recipes_create_html_or_json,
        json={"data": json.dumps({"name": "Test"})},
        headers=unique_user.token,
    )

    assert response.status_code == 400
    assert response.json()["detail"]["message"] == ParserErrors.BAD_RECIPE_DATA.value


def test_create_recipe_from_zip(api_client: TestClient, unique_user: TestUser, tempdir: str):
    database = unique_user.repos
    recipe_name = random_string()
    recipe = RecipeDraft(
        id=uuid4(),
        user_id=unique_user.user_id,
        group_id=unique_user.group_id,
        name=recipe_name,
        slug=recipe_name,
    )

    r = api_client.post(api_routes.recipes_create_zip, files=zip_recipe(tempdir, recipe), headers=unique_user.token)
    assert r.status_code == 201

    fetched_recipe = database.recipes.get_by_slug(unique_user.group_id, recipe.slug)
    assert fetched_recipe


def test_create_recipe_from_zip_rejects_archive_over_size_limit(
    api_client: TestClient, unique_user: 
... [12005 more characters]
````
</details>

**21. Bash** 
````
cd /work/mealie/tests/integration_tests/user_recipe_tests; sed -n 700,1200p test_recipe_crud.py; grep -n "ZipFile\|zip_recipe\|tempdir\|recipe_service_module\|MealieExport\|tempfile\|RecipeDraft\|RecipeDataService" test_recipe_crud.py | awk -F: '$1<58 || $1>1200 || ($1>100 && $1<395)'
````
<details><summary>result, 21663 chars</summary>

````
                id=other_category.id, group_id=g2_user.group_id, name=other_category.name, slug=other_category.slug
            )
        ],
        tools=[ToolDraft(id=other_tool.id, group_id=g2_user.group_id, name=other_tool.name, slug=other_tool.slug)],
    )
    recipe_data = json.loads(recipe.model_dump_json(by_alias=True))
    r = api_client.post(
        api_routes.recipes_create_zip, files=zip_recipe_data(tempdir, recipe_data), headers=unique_user.token
    )
    assert r.status_code == 201

    imported = api_client.get(api_routes.recipes_slug(r.json()), headers=unique_user.token).json()
    assert [c["groupId"] for c in imported["recipeCategory"]] == [str(unique_user.group_id)]
    assert [t["groupId"] for t in imported["tools"]] == [str(unique_user.group_id)]
    assert imported["recipeCategory"][0]["id"] != str(other_category.id)
    assert imported["tools"][0]["id"] != str(other_tool.id)


@pytest.mark.parametrize("organizer", ["recipe_category", "tags", "tools"])
def test_create_recipe_from_zip_blank_organizer_from_another_group(
    api_client: TestClient, unique_user: TestUser, g2_user: TestUser, tempdir: str, organizer: str
):
    """An organizer with a blank name and slug cannot be resolved, so its foreign id must be dropped."""
    repo = {
        "recipe_category": g2_user.repos.categories,
        "tags": g2_user.repos.tags,
        "tools": g2_user.repos.tools,
    }[organizer]
    other_name = random_string()
    save_schema = ToolSave if organizer == "tools" else CategorySave
    other = repo.create(save_schema(name=other_name, group_id=g2_user.group_id))

    recipe_name = random_string()
    recipe_data = json.loads(
        RecipeDraft(
            id=uuid4(),
            user_id=unique_user.user_id,
            group_id=unique_user.group_id,
            name=recipe_name,
            slug=recipe_name,
        ).model_dump_json()
    )
    recipe_data[organizer] = [{"id": str(other.id), "name": "", "slug": ""}]
    api_client.post(
        api_routes.recipes_create_zip, files=zip_recipe_data(tempdir, recipe_data), headers=unique_user.token
    )

    untouched = repo.get_one(other.id)
    assert untouched
    assert str(untouched.group_id) == str(g2_user.group_id)
    assert untouched.name == other_name


def test_create_recipe_from_zip_keeps_own_tool(api_client: TestClient, unique_user: TestUser, tempdir: str):
    own_tool = unique_user.repos.tools.create(ToolSave(name=random_string(), group_id=unique_user.group_id))

    recip
... [19163 more characters]
````
</details>

**22. Bash** 
````
cd /work/mealie; cat > /tmp/sp/edit.py <<'EOF'
import re
from pathlib import Path
def sub(p, old, new, count=1):
    s = Path(p).read_text()
    assert s.count(old) >= 1, (p, old)
    Path(p).write_text(s.replace(old, new, count))
def cut(p, start, end):
    s = Path(p).read_text()
    a = s.index(start); b = s.index(end, a) if end else len(s)
    Path(p).write_text(s[:a] + s[b:])

S = "mealie/services/recipe/recipe_service.py"
cut(S, "    def create_from_zip(", "    def duplicate_one(")
cut(S, "MAX_RECIPE_ZIP_SIZE = ", "RECIPE_CREATED_EVENT_SUBJECT")
for line in ["import json\n", "import shutil\n", "from zipfile import ZipFile\n", "from fastapi import UploadFile\n", "from mealie.pkgs.archive import ArchiveBudget\n"]:
    sub(S, line, "")
sub(S, "# Exact matches only: zip imports should rematch name/plural/alias/abbreviation,",
       "# Exact matches only: an imported export should rematch name/plural/alias/abbreviation,")

R = "mealie/routes/recipe/recipe_crud_routes.py"
cut(R, '    @router.post("/create/zip"', '    @router.post("/create/image"')
sub(R, "from mealie.pkgs.archive import ArchiveTooLargeError\n", "")
sub(R, "    get_temporary_zip_path,\n", "")

T = "tests/integration_tests/user_recipe_tests/test_recipe_crud.py"
cut(T, "def test_create_recipe_from_zip(api_client", "def test_create_recipe_from_zip_reimport_into_same_instance")
s = Path(T).read_text()
a = s.index('@pytest.fixture(scope="module")\ndef tempdir'); b = s.index("def get_init(")
s = s[:a] + '''def paste_export(api_client: TestClient, user: TestUser, recipe: RecipeSummary) -> Response:
    return paste_export_data(api_client, user, json.loads(recipe.model_dump_json()))


def paste_export_data(api_client: TestClient, user: TestUser, recipe_data: dict) -> Response:
    """Paste `recipe_data` as a recipe exported from Mealie."""
    # only a dump with an ingredient that has a reference id is recognised as an export
    if not (recipe_data.get("recipe_ingredient") or recipe_data.get("recipeIngredient")):
        recipe_data["recipe_ingredient"] = [{"reference_id": str(uuid4()), "note": "an ingredient"}]

    return api_client.post(
        api_routes.recipes_create_html_or_json,
        json={"data": json.dumps(recipe_data), "include_tags": True, "include_categories": True},
        headers=user.token,
    )


''' + s[b:]
# the reimport tests paste the JSON out of the export zip
s = s.replace('''    assert export.status_code == 200

    r = api_client.post(api_routes.recipes_create_zip, files={"archive": export.content}, headers=unique_user.token)''',
'''    assert export.status_code == 200

    r = paste_export_data(api_client, unique_user, exported_json(export))''')
s = s.replace('''    r = api_client.post(api_routes.recipes_create_zip, files={"archive": export.content}, headers=unique_user.token)''',
'''    r = paste_export_data(api_client, unique_user, exported_json(export))''')
s = s.replace('''def paste_export(api_client''', '''def exported_json(export: Response) -> dict:
... [6067 more characters]
````
<details><summary>result, 4058 chars</summary>

````
35-
36-### An uploaded archive is bounded before it is unpacked
37-
38-Whatever unpacks an uploaded archive limits the unpacked size and the number of files, nested and compressed files included, and refuses an archive over a limit before it unpacks it.
39:A migration may unpack to 5 GiB in 100,000 files, none over 100 MiB.
40-
41-Verified by: unit test, integration test
42-
gen_py_pytest_data_paths.py
gen_py_pytest_routes.py
gen_py_schema_exports.py
gen_ts_locales.py
gen_ts_types.py
gen_ts_unit_systems.py
main.py
templates
unit_systems.py
utils
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.32ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
error: Failed to parse mealie/routes/recipe/recipe_crud_routes.py:32:1: Expected one or more symbol names after import
2 files reformatted, 708 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.24ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
mealie/routes/recipe/recipe_crud_routes.py:32:1: invalid-syntax: Expected one or more symbol names after import
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:2094:5: F821 Undefined name 
... [1558 more characters]
````
</details>

**23. Bash** 
````
cd /work/mealie; sed -n 28,36p mealie/routes/recipe/recipe_crud_routes.py; sed -i '/^from mealie.core.dependencies import ($/,+1{/^)$/d;s/^from mealie.core.dependencies import ($//}' mealie/routes/recipe/recipe_crud_routes.py; sed -i 's/^import json$/import json\nimport os/' tests/integration_tests/user_recipe_tests/test_recipe_crud.py; sed -n 25,36p mealie/routes/recipe/recipe_crud_routes.py; PRODUCTION=true uv run --frozen python dev/code-generation/gen_py_pytest_routes.py 2>&1 | tail -3; uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; git diff --stat tests/utils mealie/routes; cat tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py | sed -n 35,60p
````
<details><summary>result, 4052 chars</summary>

````
from slugify import slugify

from mealie.core import exceptions
from mealie.core.dependencies import (
)
from mealie.pkgs import cache, img, safehttp
from mealie.repos.all_repositories import get_repositories
from mealie.routes._base import controller
from mealie.routes._base.permissions import forbidden, not_found
from fastapi.sse import EventSourceResponse, ServerSentEvent
from PIL import UnidentifiedImageError
from pydantic import UUID4
from slugify import slugify

from mealie.core import exceptions

from mealie.pkgs import cache, img, safehttp
from mealie.repos.all_repositories import get_repositories
from mealie.routes._base import controller
from mealie.routes._base.permissions import forbidden, not_found
from mealie.routes._base.routers import MealieCrudRoute, UserAPIRouter
Installed 1 package in 1ms
WARNING  2027-01-01T16:39:44 - Secrets directory '/run/secrets' does not exist
WARNING  2027-01-01T16:39:44 - Secrets directory '/run/secrets' does not exist
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.54ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 4ms
711 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.29ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
mealie/routes/recipe/recipe_crud_routes.py:1:1: I001 [*] Import block is un-sorted or un-formatted
Found 1 error.
[*] 1 fixable with `--fix`.
 mealie/routes/recipe/recipe_crud_routes.py | 25 +------------------------
 tests/utils/api_routes/__init__.py         |  2 --
 2 files changed, 1 ins
... [1552 more characters]
````
</details>

**24. Bash** 
````
cd /work/mealie; sed -i 's/imported\["recipe_ingredient"\] = \[{"reference_id": str(uuid4()), "note": "an ingredient"}\]/imported["recipeIngredient"] = [{"referenceId": str(uuid4()), "note": "an ingredient"}]  # marks it as an export/' tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py; uv run --frozen ruff check --fix mealie tests 2>&1 | tail -3; uv run --frozen ruff format mealie tests 2>&1 | tail -1; uv run --frozen mypy mealie/routes/recipe mealie/services/recipe 2>&1 | tail -3; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests 2>&1 | tail -30; git diff mealie
````
<details><summary>result, 9871 chars</summary>

````
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
Found 1 error (1 fixed, 0 remaining).
711 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/services/recipe/recipe_data_service.py:69: error: Cannot determine type of "logger"  [has-type]
Found 1 error in 1 file (checked 36 source files)
[INFO|migration|L611] 2027-01-01T16:40:13: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T16:40:13: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T16:40:13: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T16:40:13: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T16:40:13: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T16:40:13: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T16:40:13: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T16:40:13: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T16:40:13: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T16:40:13: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T16:40:13: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T16:40:13: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T16:40:13: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T16:40:13: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T16:40:13: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T16:40:13: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd4
... [7371 more characters]
````
</details>

**25. Bash** 
````
cd /work/mealie; uv run --frozen pytest -q -p no:logging -n 2 tests > /tmp/sp/pytest.log 2>&1; grep -E "^(FAILED|ERROR)|passed|failed" /tmp/sp/pytest.log | grep -v "^\[" | tail -30
````
<details><summary>result, 3603 chars</summary>

````
ERROR tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_sends_one_notification
ERROR tests/integration_tests/user_household_tests/test_shopping_list_labels.py::test_new_list_creates_list_labels
ERROR tests/integration_tests/user_household_tests/test_shopping_list_labels.py::test_new_label_creates_list_labels
ERROR tests/integration_tests/user_household_tests/test_shopping_list_labels.py::test_new_label_creates_list_labels_in_all_households
ERROR tests/integration_tests/user_household_tests/test_group_mealplan_ical.py::test_ical_feed_disabled_by_default
ERROR tests/integration_tests/user_household_tests/test_group_mealplan_ical.py::test_ical_feed
ERROR tests/integration_tests/user_household_tests/test_shopping_list_labels.py::test_seed_label_creates_list_labels
ERROR tests/integration_tests/user_household_tests/test_group_mealplan_ical.py::test_ical_feed_filters_and_times
ERROR tests/integration_tests/user_household_tests/test_shopping_list_labels.py::test_delete_label_deletes_list_labels
ERROR tests/integration_tests/user_household_tests/test_group_mealplan_ical.py::test_ical_feed_templates
ERROR tests/integration_tests/user_household_tests/test_shopping_list_labels.py::test_update_list_doesnt_change_list_labels
ERROR tests/integration_tests/user_household_tests/test_shopping_list_labels.py::test_update_list_labels
ERROR tests/integration_tests/user_household_tests/test_shopping_list_labels.py::test_list_label_order
ERROR tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_paste_export_id_taken_in_another_group
ERROR tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_paste_export_tool_from_another_group
ERROR tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_paste_export_camel_case_organizers_from_another_group
ERROR tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_paste_export_subrecipe_from_another_group
ERROR tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_paste_export_existing_category_wrong_ids
ERROR tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_paste_export_existing_food_and_unit_wrong_ids
FAILED tests/integration_tests/category_tag_tool_tests/test_organizers_common.py::test_organizer_get_by_slug[category]
FAILED tests/integration_tests/category_tag_tool_tests/test_organizers_common.py::test_organizer_get_by_slug[tags]
FAILED tests/integration_tests/category_tag_tool_tests/test_organizers_common.py
... [1103 more characters]
````
</details>

**26. Bash** 
````
cd /work/mealie; grep -cE "^FAILED" /tmp/sp/pytest.log; grep -cE "^ERROR " /tmp/sp/pytest.log; tail -1 /tmp/sp/pytest.log; grep -E "^E  " /tmp/sp/pytest.log | cut -c1-150 | sort | uniq -c | sort -rn | head -20; ps aux | grep -c "[p]ytest"
````
<details><summary>result, 2396 chars</summary>

````
11
541
[INFO|init_users|L62] 2027-01-01T16:43:12: Generating Default User
    179 E       sqlite3.OperationalError: database or disk is full
    179 E       sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) database or disk is full
    179 E       (Background on this error at: https://sqlalche.me/e/21/e3q8)
     81 E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/4d5d6f29-5ddf-4e83-a35c-8ed44ac6d0a5'
     52 E   OSError: [Errno 28] No space left on device: '/work/mealie/tests/unit_tests/__pycache__'
     30 E           sqlalchemy.exc.InvalidRequestError: This session is in 'prepared' state; no further SQL can be emitted within this transaction.
     28 E   OSError: [Errno 28] No space left on device: '/work/mealie/tests/unit_tests/services_tests/__pycache__'
     20 E   OSError: [Errno 28] No space left on device: '/work/mealie/tests/unit_tests/repository_tests/__pycache__'
     20 E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/ce7caf2d-aa5a-4bbc-87c9-81fc8de6c155'
     18 E   OSError: [Errno 28] No space left on device: '/work/mealie/tests/unit_tests/schema_tests/__pycache__'
     16 E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/f1992f06-149d-4673-9556-568d7eb0a2d5'
     12 E   OSError: [Errno 28] No space left on device: '/work/mealie/tests/unit_tests/services_tests/scraper_tests/__pycache__'
     10 E   OSError: [Errno 28] No space left on device: '/work/mealie/tests/unit_tests/services_tests/scheduler/tasks/__pycache__'
      8 E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/225a0786-c2d6-4bd3-b78b-89f3b6c7c948'
      8 E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/64a1d1c4-e19c-4379-9bcd-a334db78b6c9'
      6 E   OSError: [Errno 28] No space left on device: '/work/mealie/tests/unit_tests/services_tests/backup_v2_tests/__pycache__'
      6 E   OSError: [Errno 28] No space left on device: '/work/mealie/tests/unit_tests/pkgs/safehttp/__pycache__'
      6 E   OSError: [Errno 28] No space left on device: '/work/mealie/tests/unit_tests/core/security/providers/__pycache__'
      6 E   OSError: [Errno 28] No space left on device: '/work/mealie/tests/unit_tests/core/__pycache__'
      6 E       fixture 'tempdir' not found
1
````
</details>

**27. Bash** 
````
cd /work/mealie; df -h . /tmp; du -sh tests/.temp /tmp /root/.cache 2>/dev/null; git status --short --ignored tests | head; grep -rn "tempdir" tests --include=*.py | head
````
<details><summary>result, 1614 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
/dev/vda        252G   68G  1.1G  99% /work/mealie
none            7.9G  5.1M  7.9G   1% /tmp
1.6M	tests/.temp
5.1M	/tmp
2.9G	/root/.cache
 M tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
 M tests/integration_tests/user_recipe_tests/test_recipe_crud.py
 D tests/integration_tests/user_recipe_tests/test_recipe_import_as.py
 M tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py
 M tests/utils/api_routes/__init__.py
!! tests/.temp/
!! tests/__pycache__/
!! tests/data/__pycache__/
!! tests/fixtures/__pycache__/
!! tests/integration_tests/__pycache__/
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:585:    api_client: TestClient, unique_user: TestUser, g2_user: TestUser, tempdir: str
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:612:    api_client: TestClient, unique_user: TestUser, g2_user: TestUser, tempdir: str
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:642:    api_client: TestClient, unique_user: TestUser, g2_user: TestUser, tempdir: str
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:726:    api_client: TestClient, unique_user: TestUser, g2_user: TestUser, tempdir: str
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:896:def test_paste_export_existing_category_wrong_ids(api_client: TestClient, unique_user: TestUser, tempdir: str):
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1008:def test_paste_export_existing_food_and_unit_wrong_ids(api_client: TestClient, unique_user: TestUser, tempdir: str):
````
</details>

The full run failed mostly because the disk filled up. It also showed a real slip in my test rewrite (a leftover `tempdir` fixture). Fixing that, then checking disk space.


**28. Bash** 
````
cd /work/mealie; f=tests/integration_tests/user_recipe_tests/test_recipe_crud.py; grep -n -B3 "tempdir" $f | head -30; grep -c "tempdir" $f
````
<details><summary>result, 1013 chars</summary>

````
582-
583-
584-def test_paste_export_id_taken_in_another_group(
585:    api_client: TestClient, unique_user: TestUser, g2_user: TestUser, tempdir: str
--
609-
610-
611-def test_paste_export_tool_from_another_group(
612:    api_client: TestClient, unique_user: TestUser, g2_user: TestUser, tempdir: str
--
639-
640-
641-def test_paste_export_camel_case_organizers_from_another_group(
642:    api_client: TestClient, unique_user: TestUser, g2_user: TestUser, tempdir: str
--
723-
724-
725-def test_paste_export_subrecipe_from_another_group(
726:    api_client: TestClient, unique_user: TestUser, g2_user: TestUser, tempdir: str
--
893-    assert str(fetched_recipe.tags[0].id) == str(tag.id)
894-
895-
896:def test_paste_export_existing_category_wrong_ids(api_client: TestClient, unique_user: TestUser, tempdir: str):
--
1005-    assert fetched_recipe.tags[0].slug == invalid_name
1006-
1007-
1008:def test_paste_export_existing_food_and_unit_wrong_ids(api_client: TestClient, unique_user: TestUser, tempdir: str):
6
````
</details>

**29. Bash** 
````
cd /work/mealie; f=tests/integration_tests/user_recipe_tests/test_recipe_crud.py; sed -i 's/, tempdir: str//' $f; grep -c tempdir $f; uv run --frozen ruff format $f 2>&1 | tail -1; uv run --frozen ruff check mealie tests 2>&1 | tail -1; git diff --stat $f; df -h . ; du -sh /work /work/mealie /work/mealie/* /var/tmp 2>/dev/null | sort -h | tail; ls /work
````
<details><summary>result, 323 chars</summary>

````
0
1 file reformatted
All checks passed!
 .../user_recipe_tests/test_recipe_crud.py          | 193 ++++++++-------------
 1 file changed, 68 insertions(+), 125 deletions(-)
Filesystem      Size  Used Avail Use% Mounted on
/dev/vda        252G   68G  1.8G  98% /work/mealie
4.0K	/var/tmp
808M	/work
handoff
mealie
tools
ursus
````
</details>

The disk now has 1.8 GB free and my leftover is fixed, so I'm rerunning the whole suite and logging free space.


**30. Bash** 
````
cd /work/mealie; PYTHONDONTWRITEBYTECODE=1 uv run --frozen pytest -q -p no:logging -p no:cacheprovider -n 2 tests > /tmp/sp/pytest.log 2>&1; grep -E "^(FAILED|ERROR) |[0-9]+ passed" /tmp/sp/pytest.log | cut -c1-220 | tail -30; df -h . | tail -1; du -sh tests/.temp
````
<details><summary>result, 3412 chars</summary>

````
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_paste_export_camel_case_organizers_from_another_group
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient0]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient1]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient2]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient3]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient4]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient5]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient6]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient7]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient8]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient9]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 teaspoon chopped fresh or dried rosemary-2 teaspoon fresh rosemary or dried rosemary chopped]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoon)-153 gram 00 flour (1 cup, 1 tablespoon)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams all-purpose flour (1 cup plus 1 tablespoon and 2 teaspoons)-153 gram all-purpose flour or 1 cup plus 1
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 cups chicken broth or beef broth-2 cup chicken broth or beef broth]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 tablespoons (30ml) vegetable oil-2 tablespoon vegetable oil (30 ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_n
... [912 more characters]
````
</details>

Everything that still fails is on the network list you gave, apart from one test I moved to pasting. Checking that one.


**31. Bash** 
````
cd /work/mealie; uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_crud.py -k camel_case_organizers 2>&1 | grep -E "^E |assert|passed|failed" | head -20; grep -E "(passed|failed).*in " /tmp/sp/pytest.log | tail -2
````
<details><summary>result, 126 chars</summary>

````
>       assert r.status_code == 201
E       assert 400 == 201
E        +  where 400 = <Response [400 Bad Request]>.status_code
````
</details>

**32. Bash** 
````
cd /work/mealie; cat > /tmp/sp/fix.py <<'EOF'
from pathlib import Path
p = Path("tests/integration_tests/user_recipe_tests/test_recipe_crud.py")
s = p.read_text()
old = '''        recipe_data["recipe_ingredient"] = [{"reference_id": str(uuid4()), "note": "an ingredient"}]
'''
new = '''        key = "recipeIngredient" if "recipeIngredient" in recipe_data else "recipe_ingredient"
        recipe_data[key] = [{"reference_id": str(uuid4()), "note": "an ingredient"}]
'''
assert old in s
s = s.replace(old, new)
old = '''    paste_export_data(api_client, unique_user, recipe_data)

    untouched'''
new = '''    r = paste_export_data(api_client, unique_user, recipe_data)
    assert r.status_code == 201

    untouched'''
assert old in s, "blank"
p.write_text(s.replace(old, new))
EOF
python3 /tmp/sp/fix.py; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py > /tmp/sp/one.log 2>&1; grep -E "^(FAILED|ERROR) |[0-9]+ passed" /tmp/sp/one.log | cut -c1-200 | tail; tail -c 300 /tmp/sp/one.log; uv run --frozen ruff check tests 2>&1 | tail -1;  uv run --frozen ruff format --check mealie tests 2>&1 | tail -1
cat > /tmp/sp/t.py <<'EOF'
from tests.utils.fixture_schemas import TestUser
def test_gone(api_client, unique_user):
    r = api_client.post("/api/recipes/create/zip", files={"archive": b"x"}, headers=unique_user.token)
    print("STATUS", r.status_code, r.text)
EOF
cp /tmp/sp/t.py tests/integration_tests/test_tmp_gone.py; uv run --frozen pytest -q -s -p no:logging tests/integration_tests/test_tmp_gone.py 2>&1 | grep -E "STATUS|passed|failed"; rm tests/integration_tests/test_tmp_gone.py
````
<details><summary>result, 735 chars</summary>

````
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T16:58:00: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T16:58:00: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T16:58:00: Generating Default User
All checks passed!
711 files already formatted
STATUS 404 {"detail":"Not Found"}
````
</details>

**33. Bash** 
````
cd /work/mealie; grep -cE "^(FAILED|ERROR) " /tmp/sp/one.log; grep -E "^(FAILED|ERROR) " /tmp/sp/one.log | head -8; grep -E "^E  " /tmp/sp/one.log | cut -c1-200 | sort | uniq -c | sort -rn | head -8; df -h . | tail -1
````
<details><summary>result, 512 chars</summary>

````
4
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
      4 E       assert 404 == 200
      4 E        +  where 404 = <Response [404 Not Found]>.status_code
/dev/vda        252G   65G  4.1G  95% /work/mealie
````
</details>

Those four depend on recipes that earlier tests create, so running a few files in parallel can split them apart. A final full run will confirm that.


**34. Bash** 
````
cd /work/mealie; PYTHONDONTWRITEBYTECODE=1 uv run --frozen pytest -q -p no:logging -p no:cacheprovider -n 2 tests > /tmp/sp/pytest.log 2>&1; grep -E "^(FAILED|ERROR) " /tmp/sp/pytest.log | grep -vE "test_nlp_parser|claims_logging|without_native_id" | cut -c1-200; grep -cE "^(FAILED|ERROR) " /tmp/sp/pytest.log; grep -aoE "[0-9]+ passed[^=]*" /tmp/sp/pytest.log | tail -1; grep -a "passed" /tmp/sp/pytest.log | tail -2 | cut -c1-200
````
<details><summary>result, 144 chars</summary>

````
22
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
````
</details>

No failures beyond the 22 network ones you listed. Next: a last search for leftovers, the commit style rules, then commit and run the spec check.


**35. Bash** 
````
cd /work/mealie; grep -rniE "zip" docs/docs --include=*.md | grep -iE "import|upload|create" | cut -c1-200 | head; grep -rniE "zip" spec/product/cooking/recipes | grep -viE "migrat|nested" | cut -c1-220; sed -n "/Writing Style/,+40p" CONTRIBUTING.md; git status --short; git log -1 --format='%an'; git branch
````
<details><summary>result, 6930 chars</summary>

````
docs/docs/documentation/getting-started/faq.md:90:    3. Upload the backup .zip and click to apply it (as as migration)
docs/docs/contributors/developers-guide/migration-guide.md:71:- `/recipes/create-from-zip` -> `/recipes/create/zip`
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:230:The group's creation page offers, from one drop-down, import from an address, bulk address import, HTML or JSON, AI, creating by name, a Mealie zip
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:248:#### The zip import page
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:250:The page accepts one .zip file, says it must have been exported from Mealie and enables the button once a file is chosen.
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:251:The server takes no recipe zip, so no upload creates a recipe; the page offers none of the other import options.
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:255:#### A zip upload says only that something went wrong
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:257:Every zip upload fails and shows the same general error message.
spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:75:A valid link also gives a zip of the recipe's data and, if it has one, its original image, without signing in.
spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:141:Without signing in, the holder of a share link gets the recipe as data, as a zip file or as a web page.
spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:153:An unknown, revoked or expired link answers 404 "Token Not Found" for both the recipe data and the zip.
spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:160:When a visitor asks for the data or zip of an expired link, the link is deleted at once.
spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:165:#### Contents of the shared zip
spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:167:The zip is named after the recipe's slug and holds one JSON file of the recipe and, if present, the full-size image.
spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:232:The menu's Download item creates a share link with the default 30 days and downloads the zip through it, so the link then shows in the share dialog
spec/product/cooking/recipes/recipe-basics/recipe-page.md:236:Download makes a new s
... [4430 more characters]
````
</details>

**36. Bash** 
````
cd /work/mealie; git add -A mealie spec tests && git status --short && git commit -q -F - <<'EOF'
feat!: remove recipe import from an export zip

BREAKING CHANGE: The server removes POST /api/recipes/create/zip. To copy a
recipe, paste its JSON with POST /api/recipes/create/html-or-json. A paste
does not bring the picture.

The web app page for the zip upload stays until a separate change removes it.
Until then, each upload on that page fails.

The tests for the export import now paste the JSON.
EOF
sh ci/check-spec.sh main; echo "exit $?"; git status --short
````
<details><summary>result, 1002 chars</summary>

````
M  mealie/routes/recipe/recipe_crud_routes.py
M  mealie/services/recipe/recipe_service.py
M  spec/product/cooking/foods-units-labels/matching-and-measures.md
M  spec/product/cooking/recipes/importing/general.md
R  spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md -> spec/product/cooking/recipes/importing/migrations-and-bulk.md
M  spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
M  spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
M  tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
M  tests/integration_tests/user_recipe_tests/test_recipe_crud.py
D  tests/integration_tests/user_recipe_tests/test_recipe_import_as.py
M  tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py
M  tests/utils/api_routes/__init__.py
🔍 2 Total (in 29ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
````
</details>

I removed `POST /api/recipes/create/zip` and the server code that only served it, and committed it on `zip-change`. The route now answers 404. Pasting, zip downloads and migrations are unchanged, and archive size limits still apply to migrations.

**Tests:** the full run has 22 failures, all of them the network-dependent tests you listed. `sh ci/check-spec.sh main` passes. The zip tests that covered behaviour pasting shares now paste the JSON. I dropped the ones only about the upload, and one household visibility test that a paste test already covers.

**Before you merge**
- **Web page:** it still offers the zip upload, and every upload now fails with the general error. It's worth merging the web change close behind this one.
- **Pictures:** a pasted recipe arrives without its picture, which the zip upload did bring.
- **Recipes without ingredients:** these can no longer be taken along. A paste only counts as a Mealie export if it has at least one ingredient with a reference id; otherwise the request fails with 400.

**Spec changes you didn't ask for**
- **The zip import page** now says no upload creates a recipe. It calls for an end-to-end test, and there is none.
- **A zip upload says only that something went wrong** now covers every upload.
- **Mealie export imports match exactly** replaces "Zip imports match exactly".
- The file of migration rules is now `migrations-and-bulk.md`.

No decisions or kinds of verification changed.

**Left for the web change:** the route constant in `frontend/app/lib/api/user/recipes/recipe.ts`, and the zip page with its spec entries. One line in `docs/docs/contributors/developers-guide/migration-guide.md` also still names the removed route.
