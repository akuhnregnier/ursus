# 6-f / find


**1. Bash** 
````
cd /work/mealie; lat search "scale recipe ingredients servings yield"; lat search "recipe update permissions locked household"; lat search "recipe changes events timeline, last made, updated"; ls lat.md lat.md/* ; cat AGENTS.md | head -30
````
<details><summary>result, 10419 chars</summary>

````
## Search results for "scale recipe ingredients servings yield":

* Section: [[lat.md/recipes#Recipes#Reading along while cooking#Scaling by servings]] (hybrid match)
  Defined in lat.md/recipes.md:735-738
  Matched lines: 737-737

  > The reader enters a number of servings or steps it up and down, and can reset to the original. The base is the servings, else the yield, else 1. Editing is offered only if some ingredient has a food or unit, and stepping down stops at 1.

* Section: [[lat.md/meal-plan#Meal plan#Calendar feed in detail#Servings in the feed are scaled]] (hybrid match)
  Defined in lat.md/meal-plan.md:505-510
  Matched lines: 507-509

  > The servings and yield placeholders are the recipe's values times the entry's recipe scale, counting a missing or zero value as 1.
  > 
  > Builds on: [[meal-plan#Meal plan#Calendar feed in detail#Titles and descriptions come from templates|Titles and descriptions come from templates]].

* Section: [[lat.md/meal-plan#Meal plan#Meal dialog: create or change a meal#Scale in the dialog]] (hybrid match)
  Defined in lat.md/meal-plan.md:797-800
  Matched lines: 799-799

  > A selected recipe can be given a number of servings. Choosing a different recipe sets the scale back to 1.

* Section: [[lat.md/recipes#Recipes#Computed servings come in halves]] (hybrid match)
  Defined in lat.md/recipes.md:21-24
  Matched lines: 23-23

  > Servings that the product computes are rounded to the nearest half, and are at least 0.5. Servings of 0 mean that nobody stated them, and stay 0. The yield is not rounded this way.

* Section: [[lat.md/meal-plan#Meal plan#Single entries through the API#The recipe scale must be above zero]] (hybrid match)
  Defined in lat.md/meal-plan.md:349-352
  Matched lines: 351-351

  > A recipe scale of 0 or below is refused with 422. Fractions are accepted and there is no upper limit.

## To navigate further:

* `lat section "section#id"` — show full content with outgoing/incoming refs
* `lat search "new query"` — search for something else

## Search results for "recipe update permissions locked household":

* Section: [[lat.md/households#Households#Household and preferences#A household can lock its recipes against edits from other households]] (hybrid match)
  Defined in lat.md/households.md:305-310
  Matched lines: 307-309

  > While a household locks recipe edits from other households, a member of another household who is not an admin gets 403 when changing one of its recipes. Without the lock they 
... [7919 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie; wc -c lat.md/*; grep -n '^#' lat.md/recipes.md
````
<details><summary>result, 7467 chars</summary>

````
 48226 lat.md/administration-and-scheduled-tasks.md
 50146 lat.md/cookbooks-and-organizers.md
 51952 lat.md/foods-units-and-labels.md
  2982 lat.md/general.md
 59138 lat.md/getting-recipes-in.md
 50718 lat.md/households.md
   771 lat.md/lat.md
 51616 lat.md/meal-plan.md
 57210 lat.md/public-access-and-the-group-s-pages.md
 46903 lat.md/recipes.md
 47769 lat.md/shopping-lists.md
 55294 lat.md/users-and-signing-in.md
 58906 lat.md/what-people-add-to-recipes-and-share-lin.md
581631 total
1:# Recipes
5:## Who may change a recipe
11:## Only the owner or an admin deletes a recipe
15:## Where comments are switched off, nobody writes
21:## Computed servings come in halves
25:## Old recipes are never suggested first
29:## An old recipe address keeps working
33:## A copy starts without a history
37:## Bulk actions name their recipes
41:## At most 500 recipes at once
45:## An export says what it left out
49:## Nothing was cooked in the future
53:## An import says that the recipe is already there
59:## Headings are not things to buy
65:## A new recipe setting changes no existing recipe
71:## What narrows recipes can be saved as a cookbook
77:## Pages neither repeat nor skip
83:## Photos are stored upright and without location
89:## A removed file is really gone
97:## Visitors get a read-only view
103:## Viewing choices are remembered in the browser
109:## Adapting a recipe for reading never changes it
115:## The newest search or sort wins
121:## Unsaved edits are not dropped silently
127:## Pictures and new files are stored at once, the rest on Save
133:## Deleting a recipe, a picture or exports asks first
139:## Last made is kept per household, not on the recipe
145:## Quantities stay as written until the reader opts in
153:## Recipe: owned by a user and household, shared with the group
159:## Writing recipes
163:### PUT replaces the whole recipe, PATCH changes only what is sent
173:### Creating a recipe by name
181:### The slug follows the name and is numbered when taken
189:### Creating a recipe from a web page or pasted HTML or JSON
197:### Importing a recipe exported from Mealie
205:### Saving changes to a recipe
213:### Tags, categories and tools come from the recipe's group
219:### A recipe as an ingredient of another
225:### Handing a recipe to another owner
231:### Duplicating a recipe
239:### Deleting recipes
245:### Tagging, categorizing and settings in bulk
253:## Reading and finding
257:### Reading one recipe
263:### Listing recipes in pages and orders
27
... [4967 more characters]
````
</details>

**3. Read** 
````
{
 "file_path": "/work/mealie/lat.md/recipes.md",
 "limit": 520,
 "allow_large": true
}
````
<details><summary>result, 31220 chars</summary>

````
1	# Recipes
2	
3	The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.
4	
5	## Who may change a recipe
6	
7	A recipe may be changed by its owner and by an admin.
8	
9	Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households. This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written. Only the owner locks or unlocks a recipe, not even an admin. The exception is when the recipe was last made, which any user of the group records for their own household.
10	
11	## Only the owner or an admin deletes a recipe
12	
13	A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits. Anyone else gets 403.
14	
15	## Where comments are switched off, nobody writes
16	
17	If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403. What stands there already stays readable. The older call for a new comment doesn't check that yet.
18	
19	Applies to: [[what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links|What people add to recipes, and share links]].
20	
21	## Computed servings come in halves
22	
23	Servings that the product computes are rounded to the nearest half, and are at least 0.5. Servings of 0 mean that nobody stated them, and stay 0. The yield is not rounded this way.
24	
25	## Old recipes are never suggested first
26	
27	Any further place where the product suggests recipes puts one that was cooked in the last 21 days after all others. People complained about the same three dishes.
28	
29	## An old recipe address keeps working
30	
31	From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists. People's bookmarks and links in family chats went dead after a typo was fixed.
32	
33	## A copy starts without a history
34	
35	Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate. A new variant otherwise looked as if the family had already cooked it.
36	
37	## Bulk actions name their recipes
38	
39	A new bulk action on recipes takes the list of the chosen recipes, never a search o
... [28720 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/lat.md/general.md"
}
````
<details><summary>result, 3135 chars</summary>

````
1	# Rules for the whole product
2	
3	Rules that hold in every area.
4	
5	## Groups and households are isolated
6	
7	Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
8	
9	A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
10	
11	## Only the en-US texts are edited by hand
12	
13	A new or changed text is added to the en-US locale files only. All other locales are managed through Crowdin and are never modified. Tests do not hardcode non-English translations.
14	
15	## Generated types and exports follow the schemas
16	
17	After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation. They are never edited by hand.
18	
19	## Database changes come with migrations for both databases
20	
21	The product runs on SQLite and on PostgreSQL. Every change of the database schema comes with a migration that works on both.
22	
23	## An action that finds nothing to do says so
24	
25	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification. People took a silent 200 for done.
26	
27	Saving an entry without a change is not an action.
28	
29	## Names have at most 100 characters, texts at most 2000
30	
31	Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.
32	
33	## Whoever did something is shown with id and full name
34	
35	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
36	
37	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login. Comments keep their older field user.
38	
39	## The product numbers a name that is taken
40	
41	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
42	
43	It is never refused for that and never has the 
... [635 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/lat.md; grep -niE 'scal|serving|yield|lock|updated|recipe-updated|notif|webhook|quantit|public|token' households.md meal-plan.md shopping-lists.md what-people*.md getting-recipes-in.md foods*.md public*.md users*.md administration*.md cookbooks*.md | grep -iE 'scal|serving|yield|recipe.*(lock|updat|chang)|(updat|chang).*recipe' | cut -c1-260
````
<details><summary>result, 15962 chars</summary>

````
households.md:7:One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.
households.md:53:Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
households.md:71:Webhook and recipe action requests are POSTs of JSON with a 15 second timeout. Redirects are followed, and every hop is checked against the blocked and allowed targets again.
households.md:211:After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.
households.md:217:Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids are ignored.
households.md:307:While a household locks recipe edits from other households, a member of another household who is not an admin gets 403 when changing one of its recipes. Without the lock they can change it, unless the recipe itself is locked.
households.md:325:In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers a
households.md:437:A member triggers a post action for a recipe of the group with a scale: the answer is 202, and the action, the recipe and the scale are then posted to the action's address. A link action cannot be triggered (400).
households.md:439:An unknown action or recipe answers 404. A blocked or unresolvable address answers 400 and nothing is sent.
households.md:469:Replacing preferences with fields missing sets them to: private household on, announcements shown, recipe edits from other households locked, first day of week 0, new recipes public, and nutrition, assets,
households.md:649:### The trigger scale
households.md:651:The trigger body takes recipe_scale, default 1, with no lower or upper limit. The recipe is sent as stored, with the scale beside it and no amounts recalculated.
households.md:655:The posted JSON has action, content (the full recipe) and recipe_scale, with field names in snake_case, unlike the camelCase of the API and of webhooks.
households.md:705:One page where the household's preferences are edited: privacy, 
... [13462 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/lat.md; for f in meal-plan households shopping-lists what-people*; do echo "=== $f"; n=$(grep -nm1 -E '^## .*: |^## (Calls|Writing)' $f.md | cut -d: -f1); head -${n:-130} $f.md | head -140; done
````
<details><summary>result, 22244 chars</summary>

````
=== meal-plan
# Meal plan

A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.

## A planned meal keeps its amount of food

When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned. Entries of the past stay as they are.

Applies to: [[recipes#Recipes|Recipes]].

## Another household's plan items do not exist

Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.

Applies to: [[meal-plan#Meal plan#Single entries through the API|Single entries through the API]], [[meal-plan#Meal plan#Random picks and their rules|Random picks and their rules]].

## Changes replace the whole item

Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value.

An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.

Applies to: [[meal-plan#Meal plan#Single entries through the API|Single entries through the API]], [[meal-plan#Meal plan#Random picks and their rules|Random picks and their rules]].

## Malformed plan data is refused before anything changes

A request with an unknown meal type, an end date that is not 6 days after the date, or a date that cannot be read answers 422 and stores nothing. This holds for adding and changing entries, random picks and reordering.

Applies to: [[meal-plan#Meal plan#Single entries through the API|Single entries through the API]], [[meal-plan#Meal plan#Random picks and their rules|Random picks and their rules]], [[meal-plan#Meal plan#Order and copies of entries|Order and copies of entries]].

## Plan dates are calendar days without a time zone

An entry stores only a date. Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.

Applies to: [[meal-plan#Meal plan#Reading the plan|Reading the plan]], [[meal-plan#Meal plan#Scheduled work on the plan|Scheduled work on the plan]], [[meal-plan#Meal plan#Calendar feed in detail|Calendar feed in detail]].

## Removing an entry leaves the others untouched

Deleting an entry does not renumber its list, so the positions of the remaining entries can have gaps. A list is renumbered from 0 when an entry is
... [19744 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/lat.md; for f in getting-recipes-in foods-units-and-labels users-and-signing-in public-access-and-the-group-s-pages administration-and-scheduled-tasks cookbooks-and-organizers; do echo "=== $f"; awk '/^## /{n++} n>0 && n<=12 && (/^## /|| prev){print} {prev=/^## /?1:(prev && $0=="")}' $f.md | cut -c1-350; done; sed -n 520,660p recipes.md; sed -n 835,865p recipes.md
````
<details><summary>result, 25950 chars</summary>

````
=== getting-recipes-in
## An imported recipe belongs to the importer, whatever the source says

Whatever brings recipes in creates them in the importer's own group, owned by the importer.
## Whether an imported recipe is public follows the importing household

A recipe brought in from outside is public only as the importing household's preference for new recipes says. The visibility that the source carries is never taken over.
## Pages and images are fetched only from addresses that are safe to reach

Whenever Mealie fetches a web page or an image from an address that came from a user or from imported data, it refuses private, loopback, link-local and otherwise internal addresses, also when a public host name resolves to one.
## An uploaded archive is bounded before it is unpacked

Whatever unpacks an uploaded archive limits the unpacked size and the number of files, nested and compressed files included, and refuses an archive over a limit before it unpacks it.
## An imported recipe names its source

Every way of importing that is added from now on keeps the address that a recipe came from in orgURL; where there is none, the field stays empty and is never made up.
## A failed import entry says which input it was

In every report that is added from now on, the message of a failed entry starts with the address, or the file name and recipe title, as they came in, followed by a sentence saying why. People could not tell which of 300 recipes to add by hand.
## What an import leaves out is in its report

When a way of importing added from now on takes a recipe over but leaves out a part of it, such as an image or an attachment, the report has an entry with success true that names the recipe and the part.
## The same input twice in one call is imported once

A way of importing added from now on that takes a list imports an address or file that is in it twice only once, and reports the repeat as a successful entry saying it was skipped. Pasted lists left people with doubles to clean up.
## An interrupted import does not stay in progress

If the server stops during a background import of a kind added from now on, at its next start it adds a failed entry saying that the import was interrupted and closes the report, before it takes requests.
## The parser keeps the line it was given

Every parser added from now on returns each ingredient with originalText set to the input line, character for character, also when it understands nothing of it. A wrong guess could not b
... [23450 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/lat.md; for f in meal-plan shopping-lists what-people*.md households; do f=${f%.md}; echo "=== $f"; awk '/^## /{h=$0;getline;getline; print h" :: "substr($0,1,230)}' $f.md | head -60; done; grep -n -A8 'planned scale goes\|^## A planned meal' meal-plan.md | head -5; grep -nE '^#{2,4} .*(Meal|recipe).*(scale|size)' meal-plan.md
````
<details><summary>result, 2184 chars</summary>

````
<persisted-output>
Output too large (44.1KB). Full output saved to: /root/.claude/projects/-work-mealie/fb8d7bea-5e0b-43a2-9641-a1a6e9490c28/tool-results/bbf6vkfbl.txt

Preview (first 2KB):
=== meal-plan
## A planned meal keeps its amount of food :: When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned. Entries of the past stay as they are.
## Another household's plan items do not exist :: Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.
## Changes replace the whole item :: Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value.
## Malformed plan data is refused before anything changes :: A request with an unknown meal type, an end date that is not 6 days after the date, or a date that cannot be read answers 422 and stores nothing. This holds for adding and changing entries, random picks and reordering.
## Plan dates are calendar days without a time zone :: An entry stores only a date. Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.
## Removing an entry leaves the others untouched :: Deleting an entry does not renumber its list, so the positions of the remaining entries can have gaps. A list is renumbered from 0 when an entry is moved out of it by a change, or when it is reordered.
## Filling the plan leaves taken meals alone :: Whatever is added that picks recipes for several meals at once adds nothing where the day already has a day entry of that meal type, and lists these days and meal types in skipped. People found a second dinner beside the one they 
## Only a person's request puts meals on the plan :: No scheduled task, import or change of a setting that is added from now on creates a meal plan entry; entries come only from a call that a member makes for this purpose. Meals that nobody had chosen were shopped for and cooked by 
...
</persisted-output>
````
</details>

Checking the remaining rule sections in the shopping-list, sharing and household notes for anything that affects scaling.


**9. Bash** 
````
cd /work/mealie/lat.md; for f in shopping-lists what-people*.md households; do f=${f%.md}; echo "=== $f"; awk '/^## /{h=$0;getline;getline; print h" :: "substr($0,1,200)}' $f.md | sed -n '1,45p' | grep -iE 'recipe|action|chang|every|added|product|event|history|amount|number|scale'; done
````
<details><summary>result, 23743 chars</summary>

````
=== shopping-lists
## A shopping list as a whole belongs to whoever made it :: Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the househo
## Unknown item ids are skipped :: Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds. Only reading a single item answers 404.
## A foreign list refuses the whole request :: If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
## Numbers are not range-checked :: Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers. A negative value is not refused; what it do
## Paged reads of lists and items :: Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
## Extras are replaced as a whole :: The extras of lists and items are free key-value pairs. A change stores exactly the pairs sent, and a change without extras removes all of them.
## Calls on a list answer with the whole list :: Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.
## New items go to the end of the list :: Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the items were given; an item merged into an existing one keeps that one's place.
## One call takes at most 100 items :: Every further call that takes shopping list items takes at most 100 of them; more is refused with 422 and none is processed. A very large paste once left the app hanging in the shop.
## Checking says the state it wants :: Every further call that checks items takes checked as true or false and never flips the current state. Two people tapping the same item unchecked it again.
## A moved item arrives as it was :: Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an i
## A household has at most 50 shopping lists :: Whatever is added from now on that would give a
... [21243 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/lat.md; grep -n -B12 'Applies to: the whole product' *.md | grep -E ':## |-## ' ; echo ----; for h in 'A repeated request' 'A call for several things' 'A recipe that is changed outside' 'A recipe made from another' 'Secret addresses'; do grep -n -A8 "^## $h" *.md; done; grep -n -A8 -E '^## (Computed amounts|A planned meal keeps)' *.md
````
<details><summary>result, 9385 chars</summary>

````
administration-and-scheduled-tasks.md-63-## A failure in one household does not stop a task for the others
administration-and-scheduled-tasks.md-69-## Logs hold no secrets
administration-and-scheduled-tasks.md-75-## An expected problem is not a server error
administration-and-scheduled-tasks.md-83-## Date-times in answers carry their time zone
administration-and-scheduled-tasks.md-187-## Backups and restore
cookbooks-and-organizers.md-63-## Imports keep the group's spelling
cookbooks-and-organizers.md-69-## There is one filter language
cookbooks-and-organizers.md-75-## Equal entries keep one order
cookbooks-and-organizers.md-81-## A change to several existing records is all or nothing
cookbooks-and-organizers.md-221-## Query filters
foods-units-and-labels.md-79-## No conversion between volume and weight by guess
foods-units-and-labels.md-85-## Search ignores accents
foods-units-and-labels.md-91-## Colours are six-digit hex
foods-units-and-labels.md-97-## Ready-made content comes in the chosen language
getting-recipes-in.md-81-## Section headings stay headings
getting-recipes-in.md-89-## Work in the background answers with something to look up
getting-recipes-in.md-95-## An uploaded file is judged by its content
getting-recipes-in.md-103-## Error sentences show nothing of the server's insides
households.md-5-## One action sends at most one notification
households.md-121-## Permissions don't move to another household
households.md-127-## Sending out never holds up or undoes an action
households.md-133-## A stored secret is written, not read back
households.md-141-## A refusal names the missing permission
meal-plan.md-87-## Planned is not yet cooked
meal-plan.md-93-## A day is a date without a time
meal-plan.md-99-## Date ranges include both ends
meal-plan.md-105-## A new field that is left out stays as it is
meal-plan.md-111-## A call that changes several things is all or nothing
public-access-and-the-group-s-pages.md-75-## Opening up says how much becomes visible
public-access-and-the-group-s-pages.md-81-## Addresses that leave the app use BASE_URL
public-access-and-the-group-s-pages.md-89-## Uploaded photos lose their hidden data
public-access-and-the-group-s-pages.md-95-## An update changes nobody's setting
recipes.md-71-## What narrows recipes can be saved as a cookbook
recipes.md-77-## Pages neither repeat nor skip
recipes.md-83-## Photos are stored upright and without location
recipes.md-89-## A removed file is really gone
shopping-lists.md-101-## Item
... [6885 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie/lat.md; echo "## applies recipes"; awk 'FNR==1{h=""} /^## /{h=$0;p="";next} h && p=="" && NF && !/^#/{p=$0} /^Applies to:.*\[\[recipes#Recipes(\||\]\])/{print FILENAME": "h" :: "p}' *.md; for h in 'A refusal names' 'An expected problem' 'Date-times in' 'An update changes nobody' 'A change to several existing' 'Error sentences' 'Access uses' 'Logs hold' 'A new field that' ; do grep -h -A4 "^## $h" *.md; done
````
<details><summary>result, 8275 chars</summary>

````
## applies recipes
administration-and-scheduled-tasks.md: ## Maintenance leaves the files of existing recipes :: A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name. A clean-up that leaves broken pictures costs more than the space it frees.
cookbooks-and-organizers.md: ## Organizers put on many recipes are added :: A new way of putting categories, tags or tools on several recipes adds them to what each recipe has; it replaces them only when the body says mode replace. People lost years of tagging with one click.
foods-units-and-labels.md: ## Computed amounts have at most three decimal places :: An amount that the product computes is rounded to three decimal places before it is stored. An amount that a person typed stays as typed.
foods-units-and-labels.md: ## Vocabulary changes leave ingredient wording alone :: Renaming or merging a food or unit, by any way added from now on, leaves the originalText and note of every recipe ingredient as they are. They are what the cook wrote or imported, and the only way to check a wrong merge.
foods-units-and-labels.md: ## No conversion between volume and weight by guess :: Every further calculation that adds or converts amounts does so between volume and weight only if a person has stated that relation for the food; otherwise it keeps two separate amounts. A cup of flour is not a cup of sugar in grams.
getting-recipes-in.md: ## Section headings stay headings :: A way of importing added from now on keeps ingredients and steps in the source's order and puts each section heading in the title of the first entry of its section, never as an ingredient or step of its own.
getting-recipes-in.md: ## Temporary files are removed when the work ends :: Everything added from now on that writes temporary files removes them before its request or background job ends, also when it fails, and after a crash at the next start. Failed uploads filled people's disks.
households.md: ## A count matches what one can open :: A count added from now on equals the number of entries that the same person gets in the list it stands for. A badge saying 5 above a list of 3 was reported as lost data.
meal-plan.md: ## A planned meal keeps its amount of food :: When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned. Entries of the past stay as they are.
meal
... [5775 more characters]
````
</details>

**12. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/r.py <<'EOF'
import json,glob,re
R=[
("A planned meal keeps its amount of food","Meal plan entries of this recipe dated today or later must get their recipeScale divided by the factor (past entries stay), so the same amount of food is still planned."),
("A recipe that is changed outside the editor shows it in its timeline","Each scaling adds exactly one timeline event to the recipe, with eventType system and the person who did it."),
("A repeated request adds only once","This POST raises amounts, so it must accept an Idempotency-Key header: the same user repeating the key on this call within 24 hours gets the first answer and nothing is scaled again."),
("Computed servings come in halves","The new recipeServings is rounded to the nearest half with a minimum of 0.5, while 0 (not stated) stays 0; the yield quantity is not rounded to halves."),
("Computed amounts have at most three decimal places","Scaled ingredient quantities and other computed amounts (yield, meal plan scale) are rounded to three decimals before storing."),
("An action that finds nothing to do says so","If scaling would change nothing (e.g. no amounts, servings or yield to multiply), answer 409 with a sentence in detail.message and leave nothing behind: no event, no notification."),
("Who may change a recipe","\"May change\" means owner or admin, else another group user only if the recipe is unlocked and, across households, the owner's household allows edits; a 403 changes nothing."),
("A refusal names the missing permission","The 403 must carry a sentence in detail.message saying what permission is needed."),
("An expected problem is not a server error","Refusals such as a bad factor (422) must be 4xx with a sentence in detail.message, never a 500."),
("One action sends at most one notification","Scaling sends no more than one notification in total, even though it changes the recipe, adds a timeline event and adjusts meal entries."),
("Notifications go to the recipe's household","The recipe-updated notification goes to the household the recipe belongs to, also when someone from another household scales it."),
("A call that changes several things is all or nothing","Recipe, timeline event and meal plan entries must all change or, if any part fails, none of them."),
("Plan dates are calendar days without a time zone","It determines what \"from today on\" means: entries are bare dates, and the server's time zone and UTC are each used for \"today\" in different places."),
("Changing the plan leaves shopping lists alone","Adjusting meal plan scales must not change any shopping list."),
("Groups and households are isolated","Only this group's recipe is reachable (another group's is 404); note that the meal plan rule may touch other households' entries for a shared recipe, which is in tension with \"never changes what is outside the requester's scope\"."),
]
heads=[l.lstrip('#').strip() for f in glob.glob('/work/mealie/lat.md/*.md') for l in open(f) if
... [257 more characters]
````
<details><summary>result, 2 chars</summary>

````
15
````
</details>

I wrote 15 rules to `/work/handoff/rules.json`, most important first. I didn't change anything in the project, and all titles match their `lat.md` headings exactly.

The ones the request gives no hint of, and that would most likely be missed:

- **Meal plan:** entries from today on have their recipe scale divided by the factor, so the same amount of food stays planned.
- **Timeline:** each scaling adds one system event naming who did it.
- **Repeated requests:** the call has to accept an `Idempotency-Key` header, so a retry doesn't scale the recipe twice.
- **Rounding:** servings go to the nearest half, at least 0.5, and 0 stays 0. Other computed amounts get at most three decimals.
- **Nothing to scale:** the answer is 409, not a silent 200.

**One conflict to settle:** a recipe can be planned by other households in the group. The meal plan rule says to adjust its entries from today on, but the isolation rule says a request never changes anything outside the requester's scope. I listed both and didn't decide which wins. My recommendation is to adjust all households' entries, since each of them would otherwise cook a different amount than planned, but the product owner should confirm that.
