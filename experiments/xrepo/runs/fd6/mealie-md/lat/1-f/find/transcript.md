# 1-f / find


**1. Bash** 
````
lat search "shopping list checked items, finishing a trip, history" ; lat search "household scoping, API conventions, migrations, deleting data"; ls -R lat.md; cat AGENTS.md | head -40
````
<details><summary>result, 7792 chars</summary>

````
## Search results for "shopping list checked items, finishing a trip, history":

* Section: [[lat.md/shopping-lists#Shopping lists#Items#Only the latest 100 checked items of a list are kept]] (hybrid match)
  Defined in lat.md/shopping-lists.md:279-284
  Matched lines: 281-283

  > A daily task deletes from each list the checked items beyond the 100 most recently changed. Unchecked items are never deleted by it.
  > 
  > Follows: [[shopping-lists#Shopping lists#Shopping list item: one thing to buy|Shopping list item: one thing to buy]].

* Section: [[lat.md/shopping-lists#Shopping lists#A shopping list's page#Deleting checked items]] (hybrid match)
  Defined in lat.md/shopping-lists.md:679-684
  Matched lines: 681-683

  > The checked section's Delete Checked button asks “Are you sure you want to delete all checked items?” and removes every checked item on confirmation.
  > 
  > Builds on: [[shopping-lists#Shopping lists#A shopping list's page#Checked items are folded away|Checked items are folded away]].

* Section: [[lat.md/shopping-lists#Shopping lists#A shopping list's page#Checked items are folded away]] (hybrid match)
  Defined in lat.md/shopping-lists.md:647-650
  Matched lines: 649-649

  > Checked items sit in a section below, closed by default, headed by their count and listed with the most recently changed first. Each is struck through and shows “Completed on” with the date.

* Section: [[lat.md/administration-and-scheduled-tasks#Administration and scheduled tasks#Scheduled tasks#A daily task keeps at most 100 checked items per shopping list]] (hybrid match)
  Defined in lat.md/administration-and-scheduled-tasks.md:257-262
  Matched lines: 259-261

  > Daily, each shopping list with more than 100 checked items loses the checked items changed longest ago. Unchecked items stay, and the removal is announced like any other.
  > 
  > Builds on: [[administration-and-scheduled-tasks#Administration and scheduled tasks#Scheduled tasks#Tasks run every five minutes, hourly and daily|Tasks run every five minutes, hourly and daily]].

* Section: [[lat.md/shopping-lists#Shopping lists#A shopping list's page#Unchecking all items]] (hybrid match)
  Defined in lat.md/shopping-lists.md:673-678
  Matched lines: 675-677

  > The checked section's Uncheck All Items button asks for confirmation and then unchecks every checked item, numbering them after the already unchecked ones.
  > 
  > Builds on: [[shopping-lists#Shopping lists#A shopping list's page#Checked items
... [5292 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/lat.md && wc -c *.md; cat lat.md general.md; grep -n '^#' shopping-lists.md
````
<details><summary>result, 11375 chars</summary>

````
 48226 administration-and-scheduled-tasks.md
 50146 cookbooks-and-organizers.md
 51952 foods-units-and-labels.md
  2982 general.md
 59138 getting-recipes-in.md
 50718 households.md
   771 lat.md
 51616 meal-plan.md
 57210 public-access-and-the-group-s-pages.md
 46903 recipes.md
 47769 shopping-lists.md
 55294 users-and-signing-in.md
 58906 what-people-add-to-recipes-and-share-lin.md
581631 total
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application.

- [[general]] — Rules for the whole product
- [[meal-plan]] — Meal plan
- [[recipes]] — Recipes
- [[what-people-add-to-recipes-and-share-lin]] — What people add to recipes, and share links
- [[getting-recipes-in]] — Getting recipes in
- [[cookbooks-and-organizers]] — Cookbooks and organizers
- [[foods-units-and-labels]] — Foods, units and labels
- [[shopping-lists]] — Shopping lists
- [[households]] — Households
- [[users-and-signing-in]] — Users and signing in
- [[administration-and-scheduled-tasks]] — Administration and scheduled tasks
- [[public-access-and-the-group-s-pages]] — Public access and the group's pages
# Rules for the whole product

Rules that hold in every area.

## Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.

A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

## Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only. All other locales are managed through Crowdin and are never modified. Tests do not hardcode non-English translations.

## Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation. They are never edited by hand.

## Database changes come with migrations for both databases

The product runs on SQLite and on PostgreSQL. Every change of the database schema comes with a migration that works on both.

## An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty r
... [8875 more characters]
````
</details>

**3. Bash** 
````
sed -n 1,200p shopping-lists.md; sed -n 200,600p shopping-lists.md
````
<details><summary>result, 2106 chars</summary>

````
<persisted-output>
Output too large (31.8KB). Full output saved to: /root/.claude/projects/-work-mealie/8db10e69-5704-4410-aabd-2971da76215b/tool-results/b9hv5nxiu.txt

Preview (first 2KB):
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.

## A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list. Creating a list makes the requester its owner.

The owner can only be changed to another member of the same household. Every member of the household may use all of its lists and items. Items are only added or moved to lists of the household.

## A shopping list as a whole belongs to whoever made it

Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.

The older calls for renaming and deleting a list don't check that yet.

## Unknown item ids are skipped

Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds. Only reading a single item answers 404.

Applies to: [[shopping-lists#Shopping lists#Item calls|Item calls]].

## A foreign list refuses the whole request

If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.

Applies to: [[shopping-lists#Shopping lists#Item calls|Item calls]], [[shopping-lists#Shopping lists#Adding recipes in detail|Adding recipes in detail]].

## Numbers are not range-checked

Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers. A negative value is not refused; what it does depends on the call.

...
</persisted-output>
````
</details>

**4. Bash** 
````
grep -h '^##\+ ' administration-and-scheduled-tasks.md households.md users-and-signing-in.md meal-plan.md public-access-and-the-group-s-pages.md foods-units-and-labels.md; grep -nHiE 'from now on|every (new|list|entry|record)|any new|newest first|latest first|history|is deleted with|deleting a (household|group|user)|removes? (also )?(its|their)' *.md | grep -v '^shopping-lists' | cut -c1-260
````
<details><summary>result, 2187 chars</summary>

````
<persisted-output>
Output too large (70.5KB). Full output saved to: /root/.claude/projects/-work-mealie/8db10e69-5704-4410-aabd-2971da76215b/tool-results/bsk53jfnx.txt

Preview (first 2KB):
## New files for download are named by their time
## What an administrator does to a household is visible there
## A backup is made before the installation is overwritten
## Only one job on the whole installation runs at a time
## Secret settings are shown only as set or not set
## The last administrator stays
## Connection tests answer within 30 seconds
## One bad file does not stop a maintenance action
## The list of accounts says why somebody cannot sign in
## Scheduled messages are not sent late in a heap
## Running a scheduled task twice adds nothing twice
## Maintenance leaves the files of existing recipes
## A failure in one household does not stop a task for the others
## Logs hold no secrets
## An expected problem is not a server error
## Date-times in answers carry their time zone
## Admin pages turn others away
## Server messages appear as notices
## Deleting from a list asks first
## Admin tables show everything at once
## A missing entry is reported as a missing user
## Field errors do not stop saving
## Manage groups, households and users
### Groups hold households, households hold users
### A new group comes with preferences and a default household
### A new household takes its privacy from its group
### Editing a group or household changes its name and settings only
### An administrator creates users who can sign in
### Administrators cannot remove their own admin right
### A deleted user's recipes pass to another member of the group
### Locked accounts open again after the lockout time or by an administrator
### An administrator can issue a password reset token
### In demo mode the default user cannot be changed
### Administrators manage the AI providers and prompts of any group
## Backups and restore
### Every stored date-time survives a backup and restore
### A backup holds the whole database and the data directory
### Administrators list, upload and delete backups
### A backup is downloaded with a short-lived file token
...
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/8db10e69-5704-4410-aabd-2971da76215b/tool-results/b9hv5nxiu.txt"
}
````
<details><summary>result, 34815 chars</summary>

````
1	# Shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.
4	
5	## A list belongs to the household of its owner, and its items with it
6	
7	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list. Creating a list makes the requester its owner.
8	
9	The owner can only be changed to another member of the same household. Every member of the household may use all of its lists and items. Items are only added or moved to lists of the household.
10	
11	## A shopping list as a whole belongs to whoever made it
12	
13	Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
14	
15	The older calls for renaming and deleting a list don't check that yet.
16	
17	## Unknown item ids are skipped
18	
19	Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds. Only reading a single item answers 404.
20	
21	Applies to: [[shopping-lists#Shopping lists#Item calls|Item calls]].
22	
23	## A foreign list refuses the whole request
24	
25	If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
26	
27	Applies to: [[shopping-lists#Shopping lists#Item calls|Item calls]], [[shopping-lists#Shopping lists#Adding recipes in detail|Adding recipes in detail]].
28	
29	## Numbers are not range-checked
30	
31	Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers. A negative value is not refused; what it does depends on the call.
32	
33	Applies to: [[shopping-lists#Shopping lists#Item calls|Item calls]], [[shopping-lists#Shopping lists#Adding recipes in detail|Adding recipes in detail]], [[shopping-lists#Shopping lists#Removing recipes in detail|Removing recipes in detail]], [[shopping-lists#Shopping lists#List calls|List calls]].
34	
35	## Paged reads of lists and items
36	
37	Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
38	
39	They accept que
... [32315 more characters]
````
</details>

**6. Bash** 
````
f=/root/.claude/projects/-work-mealie/8db10e69-5704-4410-aabd-2971da76215b/tool-results/bsk53jfnx.txt; head -c 28000 $f
````
<details><summary>result, 28000 chars</summary>

````
## New files for download are named by their time
## What an administrator does to a household is visible there
## A backup is made before the installation is overwritten
## Only one job on the whole installation runs at a time
## Secret settings are shown only as set or not set
## The last administrator stays
## Connection tests answer within 30 seconds
## One bad file does not stop a maintenance action
## The list of accounts says why somebody cannot sign in
## Scheduled messages are not sent late in a heap
## Running a scheduled task twice adds nothing twice
## Maintenance leaves the files of existing recipes
## A failure in one household does not stop a task for the others
## Logs hold no secrets
## An expected problem is not a server error
## Date-times in answers carry their time zone
## Admin pages turn others away
## Server messages appear as notices
## Deleting from a list asks first
## Admin tables show everything at once
## A missing entry is reported as a missing user
## Field errors do not stop saving
## Manage groups, households and users
### Groups hold households, households hold users
### A new group comes with preferences and a default household
### A new household takes its privacy from its group
### Editing a group or household changes its name and settings only
### An administrator creates users who can sign in
### Administrators cannot remove their own admin right
### A deleted user's recipes pass to another member of the group
### Locked accounts open again after the lockout time or by an administrator
### An administrator can issue a password reset token
### In demo mode the default user cannot be changed
### Administrators manage the AI providers and prompts of any group
## Backups and restore
### Every stored date-time survives a backup and restore
### A backup holds the whole database and the data directory
### Administrators list, upload and delete backups
### A backup is downloaded with a short-lived file token
### Restoring replaces the installation with the backup
### An archive that is not a backup is refused before anything is deleted
## Maintenance, e-mail and system information
### Administrators see version, configuration and totals
### A test e-mail reports whether sending works
### Maintenance shows storage use and removes leftovers on request
## Scheduled tasks
### Tasks run every five minutes, hourly and daily
### A daily task deletes what has expired
### A daily task keeps at most 100 checked items per shopping list
... [25500 more characters]
````
</details>

**7. Bash** 
````
f=/root/.claude/projects/-work-mealie/8db10e69-5704-4410-aabd-2971da76215b/tool-results/bsk53jfnx.txt; tail -c +28000 $f | head -c 28000
````
<details><summary>result, 27999 chars</summary>

````
ole week
### The calendar marks planned days
### Finding a recipe in the dialog
### The recipe list obeys the plan rules
### Ignore Planner Rules
### Rule changes reach the dialog after a reload
### Scale in the dialog
## Planning and shopping from the plan and recipes
### Add to Plan from a recipe
### Result of adding from a recipe
### The add dialog keeps the last choices
### Add All to List
### Add Day or Week to List
### Choosing meal plan notifications
## Meal Plan Settings page: the plan rules
### Creating a rule
### Weekday rules warn about week meals
### Rules are listed with a summary
### Editing and deleting a rule
### Unsaved rule edits stay on screen
## Subscribe to Calendar dialog
### The link carries only what differs from the defaults
### Turning the link on and off
### Choosing what the calendar shows
### Feed choices live only in the address
## An entry belongs to the household of its user
## The order a household gave its meals stays
## Week entries are not handed to whoever expects entries of a day
## What a visitor may not see looks as if it did not exist
## Recipe text in a link preview stays text
## Nothing becomes public by itself
## What people write to each other stays behind the sign-in
## Public pages say nothing about what is missing
## Public lists come in pages of at most 100
## New public pages stay out of search engines
## Making something private works at once
## Link previews load nothing from elsewhere
## A group preference that is left out stays
## Storage figures come as bytes and as text
## A secret link does not travel on
## A replaced picture gets a new address
## Visitors count only what they can open
## Opening up says how much becomes visible
## Addresses that leave the app use BASE_URL
## Uploaded photos lose their hidden data
## An update changes nobody's setting
## Lists by name ignore case and accents
## Outside one's own group a signed-in user is a visitor
## Last made is not offered as a sort to visitors
## Member pages send visitors to sign in and back
## Viewing choices are remembered in the browser
## Organizing pages of a group are for its members
## More recipes load on scrolling
## Recipes without a total time sort last
## Random opens one of the listed recipes
## An unexplorable group leads to the login page
## Visitors filter with the group's public lists
## Public visibility is a condition apart from the visitor's query
## Organizers, foods and labels are public with their group
## A share link open
... [25499 more characters]
````
</details>

**8. Bash** 
````
f=/root/.claude/projects/-work-mealie/8db10e69-5704-4410-aabd-2971da76215b/tool-results/bsk53jfnx.txt; tail -c +56000 $f
````
<details><summary>result, 16143 chars</summary>

````
hold that has members; a call that would not is answered 409 with a sentence in detail.message and changes nothing.
households.md:89:Every new call that changes household preferences changes only the fields in its body and never sets a missing one back to its default. A household became private again because an app didn't send the field.
households.md:93:A preference that is added from now on starts, for every household that already exists, with the value under which the product behaves as it did before. People disliked finding that an update had changed how their kitchen works.
households.md:101:Every new test call for something that sends data out waits at most 10 seconds and answers 200 with success (true or false) and error, the reason as a sentence or null. An empty answer left people guessing whether their address was wrong.
households.md:105:Every new call that saves a meal plan rule answers with matchingRecipes, the number of recipes that satisfy that rule at that moment, and saves it also when the number is 0. People found out only days later that their rule matched nothing.
households.md:111:Whatever from now on groups or counts days by week starts the week on the household's preference firstDayOfWeek, not on Monday or on the server's locale. A week that began on the wrong day split the weekend's cooking.
households.md:123:Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets them. A moved member could suddenly manage people they had just met.
households.md:135:Every field added from now on that holds a password, key or token for another service is never returned, only whether it is set, as a boolean; a change that leaves it out keeps the stored one.
households.md:149:A count added from now on equals the number of entries that the same person gets in the list it stands for. A badge saying 5 above a list of 3 was reported as lost data.
households.md:487:### Deleting a household removes its integrations
households.md:489:Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks and open invitations.
meal-plan.md:33:An entry stores only a date. Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.
meal-plan.md:49:No scheduled task, import or change of a setting 
... [13643 more characters]
````
</details>

**9. Bash** 
````
cat > /tmp/r.awk <<'E'
FNR==1{print "=== " FILENAME}
/^## /{h=substr($0,4);next}
h!="" && NF && !/^#/{print h " :: " substr($0,1,230); h=""}
E
awk -f /tmp/r.awk $(ls *.md | grep -vE '^(lat|general|shopping-lists)\.md') > /tmp/all.txt; wc -c /tmp/all.txt; head -c 29000 /tmp/all.txt
````
<details><summary>result, 29015 chars</summary>

````
98646 /tmp/all.txt
=== administration-and-scheduled-tasks.md
New files for download are named by their time :: The name of any further file that the administration offers for download starts with its time in UTC, so that sorting by name sorts by age. Nothing else about the installation is in the name.
What an administrator does to a household is visible there :: With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.
A backup is made before the installation is overwritten :: Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
Only one job on the whole installation runs at a time :: While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued. People clicked again on a slow button and two jobs worked on the
Secret settings are shown only as set or not set :: A password, key or secret added from now on to what the administration shows about the configuration appears only as true or false, never in full or in part. Screenshots of that page end up in bug reports.
The last administrator stays :: Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left. An installation without one could only be repaired in the database.
Connection tests answer within 30 seconds :: Every further test of a connection to an outside service in the administration gives up after 30 seconds at most and answers 200 with success and, if it failed, error. A spinner that never stopped told nobody what was wrong.
One bad file does not stop a maintenance action :: A maintenance action added from now on that cannot handle a file carries on with the rest and names each such file, as a path relative to the data directory, in failed. One locked file used to leave people not knowing what had bee
The list of accounts says why somebody cannot sign in :: Every further list of accounts for administrators has for each account authMethod and lockedAt, which is null while the account is not locked. Administrators reset passwords for people whose real problem was a lock or an external 
Scheduled messages are not sent late in a heap :: A scheduled task added from now on that sends some
... [26515 more characters]
````
</details>

**10. Bash** 
````
tail -c +29001 /tmp/all.txt | head -c 29500
````
<details><summary>result, 29500 chars</summary>

````
and the sidebar's Create button appears only in one's own group.
A failed import keeps what was entered :: When an import from an address, pasted data or AI fails, the page stays, shows an error box and keeps the input and options for another try.
Reports and AI providers are deleted without confirmation :: The delete buttons on report lists and on AI providers remove the item at once. A failure shows a message on the bulk page and for providers, but not on the migrations page.
A pasted Mealie export is imported as it is, not scraped :: Pasted JSON that is recognisably a complete recipe of Mealie (slug, group id and ingredients with reference ids, in either key style, without schema.org markers) goes to Mealie's own import.
Import options are remembered in the browser :: The checkboxes for keywords as tags, original categories, staying in edit mode, parsing afterwards, translating and creating organizers are kept in the browser and shared by the import pages that show them.
Going back does not import again :: Before it opens the new recipe, the app replaces the history entry of the import page with a clean one, so going back shows an empty form.
Import report: what an import did, entry by entry :: A bulk address import and a migration leave a report of their group, with one entry per thing that succeeded or failed. Its status is in progress until the end, then success when all entries succeeded, failure when none did, parti
Web addresses and pasted pages :: Creating recipes from one or many web addresses, or from HTML or JSON that the user pastes.
Imports with AI providers :: A group connects its own AI providers; they read images, documents, videos and pages into recipes.
Migrations from other apps :: Importing an export archive of another recipe app, and the reports that say what happened.
Single imports can report their progress as they run :: The imports from an address, from pasted input and with AI also exist as streams (the same address ending in /stream). They send progress events and end with exactly one outcome: done with the new slug, or an error with a message.
A recipe is created from a Mealie export zip :: When a user uploads the zip of a recipe that Mealie exported (POST /api/recipes/create/zip), a new recipe is created from its JSON and image, keeping contents such as extras; organizers, foods and units are matched within the impo
A pasted Mealie export keeps the recipe's structure :: A pasted export keeps ingredients with foods and units, 
... [27000 more characters]
````
</details>

Still gathering rules: I've read the general and shopping-list ones, and I'm now checking which rules from other areas also apply here.


**11. Bash** 
````
awk '/^##+ /{h=$0;f=FILENAME} /^Applies to:.*(whole product|shopping-lists)/{if(f!="shopping-lists.md")print f" | "h" | "substr($0,1,200)}' *.md; for t in "What was bought is on hand" "Equal entries keep one order" "Every stored date-time survives" "Whoever did something" "One action sends at most one" "Another household's item" "A new kind of organizer"; do echo "--- $t"; awk -v t="$t" '/^#/{p=index($0,t)>0} p' *.md | head -14; done
````
<details><summary>result, 8740 chars</summary>

````
administration-and-scheduled-tasks.md | ## A failure in one household does not stop a task for the others | Applies to: [[meal-plan#Meal plan|Meal plan]], [[shopping-lists#Shopping lists|Shopping lists]], [[households#Households|Households]].
administration-and-scheduled-tasks.md | ## Logs hold no secrets | Applies to: the whole product.
administration-and-scheduled-tasks.md | ## An expected problem is not a server error | Applies to: the whole product.
administration-and-scheduled-tasks.md | ## Date-times in answers carry their time zone | Applies to: the whole product.
administration-and-scheduled-tasks.md | ### Every stored date-time survives a backup and restore | Applies to: the whole product.
cookbooks-and-organizers.md | ## There is one filter language | Applies to: the whole product.
cookbooks-and-organizers.md | ## Equal entries keep one order | Applies to: the whole product.
cookbooks-and-organizers.md | ## A change to several existing records is all or nothing | Applies to: the whole product.
cookbooks-and-organizers.md | ### Only fields declared filterable can be filtered or sorted on | Applies to: the whole product.
foods-units-and-labels.md | ## What was bought is on hand | Applies to: [[shopping-lists#Shopping lists|Shopping lists]].
foods-units-and-labels.md | ## Computed amounts have at most three decimal places | Applies to: [[recipes#Recipes|Recipes]], [[shopping-lists#Shopping lists|Shopping lists]].
foods-units-and-labels.md | ## A label set by hand on an item stays | Applies to: [[shopping-lists#Shopping lists|Shopping lists]].
foods-units-and-labels.md | ## No conversion between volume and weight by guess | Applies to: [[recipes#Recipes|Recipes]], [[shopping-lists#Shopping lists|Shopping lists]].
foods-units-and-labels.md | ## Search ignores accents | Applies to: the whole product.
foods-units-and-labels.md | ## Colours are six-digit hex | Applies to: the whole product.
foods-units-and-labels.md | ## Ready-made content comes in the chosen language | Applies to: the whole product.
getting-recipes-in.md | ## Work in the background answers with something to look up | Applies to: the whole product.
getting-recipes-in.md | ## An uploaded file is judged by its content | Applies to: the whole product.
getting-recipes-in.md | ## Error sentences show nothing of the server's insides | Applies to: the whole product.
households.md | ## One action sends at most one notification | Applies to: the whole product.
households.md | ## A private househo
... [6240 more characters]
````
</details>

**12. Bash** 
````
for t in "Pages neither repeat" "Deleting never takes along" "A change to several existing records is all" "A call that changes several things is all" "Headings are not things to buy" "Only fields declared filterable" "A new field that is left out" "An update changes nobody" "Addresses that leave"; do awk -v t="$t" '/^#/{p=index($0,t)>0} p' *.md | head -10; done; grep -n 'Paged\|perPage' households.md | head; grep -rn "display\b\|heading" shopping-lists.md | head
````
<details><summary>result, 3652 chars</summary>

````
## Pages neither repeat nor skip

Every paged list added from now on uses the id as the last key of whatever order is asked for. Entries with equal names or dates showed up twice while others never appeared.

Applies to: the whole product.

## Deleting never takes along what somebody else wrote

When a person deletes something, what other people wrote stays and can still be read in the same place. If it hangs on what was deleted, that leaves an empty place behind or the rest moves up.

The one exception is a recipe: it goes with all that was written about it.

Applies to: the whole product.

## A change to several existing records is all or nothing

A new call by which a person changes or deletes several existing records at once changes all of them or, if one is refused or not found, none, and detail.message names the first one that failed.

Half-done changes left people checking entry by entry.

Applies to: the whole product.

## A call that changes several things is all or nothing

Every new call that creates, changes or removes several things in one request does all of it or, if one part fails, none of it. Half-done changes had to be found and repaired by hand.

Applies to: the whole product.

## Headings are not things to buy

Any further way of putting a recipe's ingredients on a shopping list makes no item from a section title or an empty line. People found "For the sauce" on their list in the shop.

Applies to: [[shopping-lists#Shopping lists|Shopping lists]].

### Only fields declared filterable can be filtered or sorted on

A query filter or orderBy reaches only fields that are declared filterable, also through relations.

Every field, including any added later, is closed until declared; secrets such as passwords, e-mail addresses and tokens of users are never declared. A request naming another field gets 400.

Applies to: the whole product.

## A new field that is left out stays as it is

When a field is added to an existing change call (PUT or PATCH), a request without that field keeps the stored value; only an explicit null or empty value clears it. Older apps wiped what they didn't know about.

Applies to: the whole product.

## An update changes nobody's setting

A setting added from now on starts, for existing groups, households and users, at the value that behaves as before the update. People dislike finding that an update changed what their installation does.

Applies to: the whole product.

## Addresses that leave the app use BASE_URL

Ev
... [1152 more characters]
````
</details>

**13. Bash** 
````
mkdir -p /work/handoff && cat > /tmp/w.py <<'E'
import json,glob,re
R=[
("A shopping list as a whole belongs to whoever made it","Finishing acts on the list as a whole, so only the list's maker or a household manager may do it (others get 403), even though any member may delete single items."),
("An action that finds nothing to do says so","Finishing a list with no checked items must answer 409 with a sentence in detail.message and leave no empty trip and no notification."),
("What was bought is on hand","A finished trip is a purchase, so the foods of its items must become on hand for this household, keeping the other households' marks."),
("A repeated request adds only once","Finish is a POST that adds a trip, so it must honour an Idempotency-Key: same user, key and call within 24 hours returns the first answer and adds nothing."),
("Whoever did something is shown with id and full name","Each trip, in both answers, also needs createdBy (who finished it) with exactly id and fullName."),
("One action sends at most one notification","Removing many checked items by finishing may send only one notification naming the action, not one per item or per kind of change."),
("A call that changes several things is all or nothing","Creating the trip, removing the items and the other effects of finishing must all happen or none."),
("Deleting never takes along what somebody else wrote","Trips must survive deletion of the list or of the user who owned it or finished it (deleting a user removes their lists)."),
("Items come with a display text","An item's text is the server-built display text (quantity, unit, food, note), stored as it was at finishing rather than derived later."),
("Checked items stay as they are and remember their recipes","Removing bought items must not lower the list's recipe counts or otherwise treat them as recipe removal."),
("A list shows a recipe while unchecked items draw on it","After the checked items leave, the list's recipes must still be tidied as after any item change."),
("A change of items counts as a change of the list","Finishing must move the list's last-updated time forward."),
("Changes to lists and items are announced","The household's event notifiers are told about item removals, so finishing must be announced (within the one-notification limit)."),
("Pages neither repeat nor skip","If trips are paged, trips with the same finishedAt must be ordered with id as the last key."),
("Times carry their time zone","finishedAt must be returned as ISO 8601 UTC ending in Z."),
("Every stored date-time survives a backup and restore","The new finishedAt (and any other date-time) column must come back from a backup restore as a date-time, not text."),
("Database changes come with migrations for both databases","Storing trips needs a migration that works on SQLite and PostgreSQL."),
("Deleting a household removes its integrations","Deleting a household without users removes what hangs on it, so stored trips must not block that deletion 
... [688 more characters]
````
<details><summary>result, 2 chars</summary>

````
20
````
</details>

I wrote 20 rules to `/work/handoff/rules.json`, the most important first. All the titles match headings in `lat.md/`. I changed nothing in the project.

The ones most likely to make the result wrong if missed:

- **Who may finish:** only whoever made the list, or a household manager. Others get 403, even though any member can delete single items.
- **Nothing checked:** finishing answers 409 and creates no trip and no notification.
- **On hand:** the foods bought become on hand for the household.
- **Retries:** finish has to honour `Idempotency-Key`.
- **Trip contents:** each trip also needs `createdBy` (id and full name), which your request's list of fields doesn't mention.
- **Notifications:** finishing sends at most one, however many items leave.

I left out two rules, "What the product picks for removal, it shows first" and the 14-day rule that goes with it. I read finishing as the person choosing what to remove by ticking items, so no `confirm` or age limit applies. If you see it as the product picking what gets deleted, both would need to be added, and they would change how finish behaves.

I didn't read every section of every area in full. I read the general rules and most of the shopping list section, then picked rules from the other areas by their opening lines and "Applies to" notes.
