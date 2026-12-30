# 1-f / find


**1. Bash** 
````
cd /work/mealie/docs/product; cat README.md; ls -R .; wc -c $(find . -type f); grep -rh '^#' . 
````
<details><summary>result, 2185 chars</summary>

````
<persisted-output>
Output too large (83KB). Full output saved to: /root/.claude/projects/-work-mealie/aaf7263b-6b5c-422d-a8c6-08a5fef48f2c/tool-results/brtedqm0e.txt

Preview (start and end):
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it bind
[… 81.1KB omitted …]
### A compact card view can be switched on
### Favorites are the recipe page with a filter
## Reading a recipe as a visitor
### A recipe a visitor may not see leads to the group page
### A visitor's recipe menu only prints
### Visitors see neither owner nor last made
### Edit and parse links do nothing for visitors
### Visitors read comments but cannot write
### The household comment switch follows the viewer
## Public cookbooks and the recipe finder
### A public cookbook page is read-only for visitors
### Cookbook buttons depend on group and household
### Cookbook recipes follow the shared sort choice
### The search dialog searches public recipes for visitors
### The finder has no on-hand options for visitors
## Sharing a recipe from the web app
### A non-public recipe opens the share dialog
### A new share link is proposed for 30 days
### A share link can be sent, copied or deleted
### A share link can be shown as a QR code
### The shared recipe page is bare
### A dead share link leads to the group page
## Group settings in the web app
### Group settings need the manage permission
### Two checkboxes for the group
### Preferences are saved with Update
### The group can switch announcements off for everyone
### The profile page gathers the group's pages
### The web app does not show the group's storage use
# Rules and decisions of the product
## How these files work
## Code and record belong together
## How a change is reviewed
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; cat README.md general.md; find . -type f | xargs wc -c
````
<details><summary>result, 2186 chars</summary>

````
<persisted-output>
Output too large (40KB). Full output saved to: /root/.claude/projects/-work-mealie/aaf7263b-6b5c-422d-a8c6-08a5fef48f2c/tool-results/bdsj6ja83.txt

Preview (start and end):
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it bind
[… 38.1KB omitted …]
### Uploaded photos lose their hidden data

Every new way of storing an uploaded photo removes its EXIF data, the GPS position included, after applying the orientation.
Pictures that are served without sign-in would otherwise tell where the family lives.

Holds in: [Public access and the group's pages](public-access-and-the-group-s-pages.md), [Recipes](recipes.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Users and signing in](users-and-signing-in.md).

### Lists by name ignore case and accents

A new list that is ordered by name ignores upper and lower case and accents, so that apple, Éclair and Zucchini come in this order.
Entries at the very end because of a small letter or an accent were taken for missing.

Holds in: [Public access and the group's pages](public-access-and-the-group-s-pages.md), [Recipes](recipes.md), [Cookbooks and organizers](cookbooks-and-organizers.md), [Foods, units and labels](foods-units-and-labels.md), [Households](households.md).
 42638 ./getting-recipes-in.md
 36550 ./households.md
 36200 ./administration-and-scheduled-tasks.md
 37696 ./meal-plan.md
 41740 ./users-and-signing-in.md
 35336 ./what-people-add-to-recipes-and-share-lin.md
 34946 ./shopping-lists.md
 36169 ./foods-units-and-labels.md
 37259 ./recipes.md
 36602 ./cookbooks-and-organizers.md
 37072 ./general.md
 35532 ./public-access-and-the-group-s-pages.md
  3495 ./README.md
451235 total
</persisted-output>
````
</details>

**3. Read** 
````
{
 "file_path": "/work/mealie/docs/product/README.md"
}
````
<details><summary>result, 3588 chars</summary>

````
1	# Rules and decisions of the product
2	
3	Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.
4	
5	## How these files work
6	
7	- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
8	- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
9	- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
10	- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
11	- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
12	- A file has at most 45 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.
13	
14	## Code and record belong together
15	
16	After every change both are true. Work may start on either side, and the other one follows before the merge.
17	
18	- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
19	- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
20	- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
21	- A commit that rightly touches only one side says so in its message: `Spec: none (<reason>)` or `Code: none (<reason>)`.
22	
23	## How a change is reviewed
24	
25	After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:
26	
27	1. **Record to code.** For every sentence that the change adds here
... [1088 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/docs/product/shopping-lists.md",
 "allow_large": true
}
````
<details><summary>result, 37953 chars</summary>

````
1	# Shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
4	The API is under /api/households/shopping.
5	
6	## A list belongs to the household of its owner, and its items with it
7	
8	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
9	Creating a list makes the requester its owner.
10	The owner can only be changed to another member of the same household.
11	Every member of the household may use all of its lists and items.
12	Items are only added or moved to lists of the household.
13	
14	## A shopping list as a whole belongs to whoever made it
15	
16	Every member of the household may add, check, change and delete single items of a shopping list.
17	What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
18	The older calls for renaming and deleting a list don't check that yet.
19	
20	## Unknown item ids are skipped
21	
22	Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
23	Only reading a single item answers 404.
24	
25	## A foreign list refuses the whole request
26	
27	If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
28	
29	## Numbers are not range-checked
30	
31	Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
32	A negative value is not refused; what it does depends on the call.
33	
34	## Paged reads of lists and items
35	
36	Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
37	They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.
38	
39	## Extras are replaced as a whole
40	
41	The extras of lists and items are free key-value pairs.
42	A change stores exactly the pairs sent, and a change without extras removes all of them.
43	
44	## Calls on a list answer with the whole list
45	
46	Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.
47	
48	## New items go to the end of the 
... [35453 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md",
 "allow_large": true
}
````
<details><summary>result, 39706 chars</summary>

````
1	# Rules for the whole product
2	
3	## In every area
4	
5	### Groups and households are isolated
6	
7	Groups are completely isolated from each other.
8	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
9	A request never reads or changes what is outside the requester's scope.
10	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
11	
12	### Only the en-US texts are edited by hand
13	
14	A new or changed text is added to the en-US locale files only.
15	All other locales are managed through Crowdin and are never modified.
16	Tests do not hardcode non-English translations.
17	
18	### Generated types and exports follow the schemas
19	
20	After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
21	They are never edited by hand.
22	
23	### Database changes come with migrations for both databases
24	
25	The product runs on SQLite and on PostgreSQL.
26	Every change of the database schema comes with a migration that works on both.
27	
28	### An action that finds nothing to do says so
29	
30	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
31	People took a silent 200 for done.
32	Saving an entry without a change is not an action.
33	
34	### Names have at most 100 characters, texts at most 2000
35	
36	Names and titles that people type have at most 100 characters, longer texts at most 2000.
37	More is refused with 422, never cut off.
38	This holds for every field added from now on, also where an older field of the same kind takes more.
39	
40	### Whoever did something is shown with id and full name
41	
42	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
43	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
44	Comments keep their older field user.
45	
46	### The product numbers a name that is taken
47	
48	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
49	It is never refused for that and never 
... [37206 more characters]
````
</details>

**6. Grep** 
````
{
 "pattern": "on hand|[Ss]hopping|[Dd]eleting a (household|user|group)|notifier|[Bb]ackup",
 "path": "/work/mealie/docs/product",
 "glob": "!{general,shopping-lists}.md",
 "output_mode": "content"
}
````
<details><summary>result, 2173 chars</summary>

````
<persisted-output>
Output too large (23.2KB). Full output saved to: /root/.claude/projects/-work-mealie/aaf7263b-6b5c-422d-a8c6-08a5fef48f2c/tool-results/toolu_01LM4AWsb2RVj7tWjei3u23X.txt

Preview (first 2KB):
README.md:3:Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.
administration-and-scheduled-tasks.md:3:Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
administration-and-scheduled-tasks.md:15:## A backup is made before the installation is overwritten
administration-and-scheduled-tasks.md:17:Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
administration-and-scheduled-tasks.md:18:Administrators only noticed that they had no fresh backup when they needed it.
administration-and-scheduled-tasks.md:22:While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued.
administration-and-scheduled-tasks.md:56:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
administration-and-scheduled-tasks.md:60:The tables of users, groups, households and backups have no paging and no search field.
administration-and-scheduled-tasks.md:128:## Backups and restore
administration-and-scheduled-tasks.md:132:### A backup holds the whole database and the data directory
administration-and-scheduled-tasks.md:134:A backup is a zip with the content of every database table as database.json, the same format for SQLite and PostgreSQL, and the files of the data directory.
administration-and-scheduled-tasks.md:135:Zip files, logs, the SQLite database file and files directly in a backups or temp folder are left out.
administration-and-scheduled-tasks.md:138:### Administrators list, upload and delete backups
administration-and-scheduled-tasks.md:140:Backups are listed newest first with date and size.
...
</persisted-output>
````
</details>

**7. Grep** 
````
{
 "pattern": "on hand|[Ss]hopping|notifier",
 "path": "/work/mealie/docs/product",
 "glob": "{households,foods-units-and-labels,meal-plan,recipes,users-and-signing-in,what-people*}.md",
 "output_mode": "content",
 "-B": 2
}
````
<details><summary>result, 17473 chars</summary>

````
foods-units-and-labels.md-1-# Foods, units and labels
foods-units-and-labels.md-2-
foods-units-and-labels.md:3:The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.
--
foods-units-and-labels.md-11-## When a food counts as used
foods-units-and-labels.md-12-
foods-units-and-labels.md:13:A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
--
foods-units-and-labels.md-42-
foods-units-and-labels.md-43-The product never makes up a plural name or plural abbreviation by adding letters; it takes it from a person or a language file, and else leaves it empty.
foods-units-and-labels.md:44:Guesses like 'tomatos' showed up on shopping lists.
--
foods-units-and-labels.md-55-## Create buttons in pickers are not hidden by permission
foods-units-and-labels.md-56-
foods-units-and-labels.md:57:The pickers in the recipe editor and on shopping lists offer to create a food or unit without checking the organize permission first; for a member without it the server refuses the creation.
--
foods-units-and-labels.md-59-## Picker search ranks matches the same way
foods-units-and-labels.md-60-
foods-units-and-labels.md:61:The food, unit and label fields of the shopping list item editor and the food and unit fields of the recipe ingredient editor ignore case and accents and match names, plurals, abbreviations and aliases.
--
foods-units-and-labels.md-66-Deleting one entry, deleting a selection and deleting unused entries each open a red Confirm dialog, and nothing is removed until it is confirmed.
foods-units-and-labels.md-67-
foods-units-and-labels.md:68:Why: Deletion removes data that recipes and shopping lists may point to.
--
foods-units-and-labels.md-70-## Free text becomes a food only on an exact match
foods-units-and-labels.md-71-
foods-units-and-labels.md:72:Text typed into the shopping list's add field is taken as an existing food only if it equals that food's name, plural name or an alias, ignoring case, accents and surrounding spaces; close matches are never substituted silently.
--
foods-units-and-labels.md-82-## Foods and units
foods-units-and-labels.md-83-
foods-units-and-labels.md:84:Keeping the foods and units of a group and what is known about each: names and aliases, substit
... [14973 more characters]
````
</details>

I'm checking the households and foods rules that could affect finishing a trip, then writing the list.


**8. Read** 
````
{
 "file_path": "/work/mealie/docs/product/households.md",
 "limit": 20
}
````
<details><summary>result, 1008 chars</summary>

````
1	# Households
2	
3	The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.
4	
5	## Members change and remove what they entered themselves
6	
7	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
8	Otherwise the answer is 403.
9	Shopping list items are the exception, there everybody may do everything.
10	
11	## An invitation gives no more than the inviter has
12	
13	In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
14	Permissions are given afterwards by somebody who may manage the household.
15	
16	## A new kind of webhook that fails is tried again once
17	
18	For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.
19	
20	## Integration and rule lists are paged, newest first
````
</details>

**9. Grep** 
````
{
 "pattern": "^#{2,3} .*([Ee]vent|[Nn]otif|[Dd]elet|[Mm]ov|[Bb]ackup|record|[Hh]istory)",
 "path": "/work/mealie/docs/product",
 "output_mode": "content"
}
````
<details><summary>result, 15922 chars</summary>

````
README.md:14:## Code and record belong together
administration-and-scheduled-tasks.md:15:## A backup is made before the installation is overwritten
administration-and-scheduled-tasks.md:54:## Deleting from a list asks first
administration-and-scheduled-tasks.md:101:### Administrators cannot remove their own admin right
administration-and-scheduled-tasks.md:105:### A deleted user's recipes pass to another member of the group
administration-and-scheduled-tasks.md:128:## Backups and restore
administration-and-scheduled-tasks.md:132:### A backup holds the whole database and the data directory
administration-and-scheduled-tasks.md:138:### Administrators list, upload and delete backups
administration-and-scheduled-tasks.md:144:### A backup is downloaded with a short-lived file token
administration-and-scheduled-tasks.md:149:### Restoring replaces the installation with the backup
administration-and-scheduled-tasks.md:157:### An archive that is not a backup is refused before anything is deleted
administration-and-scheduled-tasks.md:175:### Maintenance shows storage use and removes leftovers on request
administration-and-scheduled-tasks.md:190:### A daily task deletes what has expired
administration-and-scheduled-tasks.md:240:### Deleting a group takes its empty households with it
administration-and-scheduled-tasks.md:280:### Editing a user replaces the whole record
administration-and-scheduled-tasks.md:290:### Administrators can delete administrators, themselves included
administration-and-scheduled-tasks.md:359:## Backup and restore calls
administration-and-scheduled-tasks.md:363:### How a new backup is named
administration-and-scheduled-tasks.md:368:### Creating a backup first repairs data
administration-and-scheduled-tasks.md:373:### Zip files uploaded to recipes are not in backups
administration-and-scheduled-tasks.md:378:### The backup list also names templates
administration-and-scheduled-tasks.md:387:### A backup that is not there
administration-and-scheduled-tasks.md:424:### What image cleaning removes
administration-and-scheduled-tasks.md:429:### What folder cleaning removes
administration-and-scheduled-tasks.md:565:### No moving users between groups in the web app
administration-and-scheduled-tasks.md:575:### Deleting your own account warns
administration-and-scheduled-tasks.md:626:### Delete is greyed out while something is inside
administration-and-scheduled-tasks.md:677:## Backups page
administration-and-scheduled-tasks.md:681:### Backup table
adminis
... [13422 more characters]
````
</details>

**10. Bash** 
````
mkdir -p /work/handoff; python3 -I - <<'E'
import json,re,glob
r=[
("What was bought is on hand","Finishing is the moment the product knows items were bought, so the foods of the checked items must become on hand for the list's household, added to the households that already have them."),
("An action that finds nothing to do says so","Finishing a list with no checked items answers 409 with a sentence in detail.message and creates no empty trip and no notification."),
("A shopping list as a whole belongs to whoever made it","Finishing acts on the whole list, so only the list's maker or someone who may manage the household may do it; other household members get 403."),
("A refusal names the missing permission","That 403 must carry a detail.message naming the permission the caller would need."),
("A repeated request adds only once","The finish POST adds a trip, so it must accept an Idempotency-Key and give the same user's repeat within 24 hours the first answer without a second trip."),
("Whoever did something is shown with id and full name","A trip records something a person did that others see, so it needs createdBy with exactly id and fullName, although the request's field list omits it."),
("One action sends at most one notification","Finishing removes many items but may send at most one notification, naming the action rather than each item."),
("Changes to lists and items are announced","The household's event notifiers must still be told that the list changed when the checked items leave it."),
("Sending out never holds up or undoes an action","The notification goes out after the answer with a 10 second limit, and its failure leaves the trip finished."),
("A call that changes several things is all or nothing","Saving the trip, removing the items and the other resulting changes must all happen or none of them."),
("A list shows a recipe while unchecked items draw on it","After the checked items are removed, recipes that no unchecked item records must leave the list."),
("A change of items counts as a change of the list","Removing items by finishing must move the list's last-updated time forward, which offline clients also rely on."),
("Items come with a display text","A trip item's text is this display text (quantity, unit, food and note with its omission and plural rules), stored as it was at finishing."),
("Times are sent with their time zone","finishedAt must be returned in ISO 8601 UTC ending in Z."),
("Every stored date-time survives a backup and restore","The stored finishing time must come back from a backup as a date-time, not as text."),
("Database changes come with migrations for both databases","Storing trips needs a migration that works on SQLite and PostgreSQL."),
("Pages neither repeat nor skip","If GET /trips is paged like other lists with items, id must be the last sort key so trips with equal finishedAt are neither repeated nor skipped."),
("Equal entries keep one order","Trips with the same finishedAt, and any other equal entri
... [852 more characters]
````
<details><summary>result, 5 chars</summary>

````
[] 21
````
</details>

I wrote 21 rules to `/work/handoff/rules.json`, most important first. All titles match headings in `docs/product/`. Nothing in the project was changed.

The ones most likely to make the result wrong if missed:

- **Food on hand:** foods on the checked items become on hand for the household once the trip is finished.
- **Nothing checked:** finishing answers 409 and records no trip.
- **Permission:** I read finishing as an action on the whole list, so only the list's maker or a household manager may do it. Others get a 403 that names the missing permission. This is my interpretation, since single items can be deleted by any member.
- **Repeated requests:** an `Idempotency-Key` must stop a retry from creating a second trip.
- **Who finished:** the trip needs `createdBy` (id and full name), although the request's field list leaves it out.
- **Notifications:** finishing sends at most one, however many items leave the list.

I read the general rules and the shopping list rules in full. I only searched the other files for related topics.
