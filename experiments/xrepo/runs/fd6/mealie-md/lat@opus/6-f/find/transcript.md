# 6-f / find


**1. Bash** 
````
cd /work/mealie; for q in "scale recipe ingredient amounts servings yield permanently" "who may change a recipe permission locked household" "recipe update events timeline last made date updated"; do lat search "$q" 2>&1 | head -60; done; ls -R lat.md | head -80; wc -c $(find lat.md -name '*.md'); cat AGENTS.md | head -30; ls /work/handoff
````

**2. Bash** 
````
cd /work/mealie; grep -rn '^#' lat.md --include=*.md | cut -c1-160 | head -700
````
<details><summary>result, 10544 chars</summary>

````
## Search results for "scale recipe ingredient amounts servings yield permanently":

* Section: [[lat.md/recipes#Recipes#Reading along while cooking#Scaling by servings]] (hybrid match)
  Defined in lat.md/recipes.md:735-738
  Matched lines: 737-737

  > The reader enters a number of servings or steps it up and down, and can reset to the original. The base is the servings, else the yield, else 1. Editing is offered only if some ingredient has a food or unit, and stepping down stops at 1.

* Section: [[lat.md/meal-plan#Meal plan#View page: reading the plan#Changing servings on the view page]] (hybrid match)
  Defined in lat.md/meal-plan.md:685-688
  Matched lines: 687-687

  > Under each planned recipe a servings control changes that meal's scale by typing, plus or minus, or reset. A recipe without servings or yield counts as serving 1, and minus is disabled at 1 serving or less.

* Section: [[lat.md/meal-plan#Meal plan#Calendar feed in detail#Servings in the feed are scaled]] (hybrid match)
  Defined in lat.md/meal-plan.md:505-510
  Matched lines: 507-509

  > The servings and yield placeholders are the recipe's values times the entry's recipe scale, counting a missing or zero value as 1.
  > 
  > Builds on: [[meal-plan#Meal plan#Calendar feed in detail#Titles and descriptions come from templates|Titles and descriptions come from templates]].

* Section: [[lat.md/households#Households#Recipe action calls and triggering#The trigger scale]] (hybrid match)
  Defined in lat.md/households.md:649-652
  Matched lines: 651-651

  > The trigger body takes recipe_scale, default 1, with no lower or upper limit. The recipe is sent as stored, with the scale beside it and no amounts recalculated.

* Section: [[lat.md/meal-plan#Meal plan#Single entries through the API#The recipe scale must be above zero]] (hybrid match)
  Defined in lat.md/meal-plan.md:349-352
  Matched lines: 351-351

  > A recipe scale of 0 or below is refused with 422. Fractions are accepted and there is no upper limit.

## To navigate further:

* `lat section "section#id"` — show full content with outgoing/incoming refs
* `lat search "new query"` — search for something else

## Search results for "who may change a recipe permission locked household":

* Section: [[lat.md/recipes#Recipes#Who may change a recipe]] (hybrid match)
  Defined in lat.md/recipes.md:5-10
  Matched lines: 7-9

  > A recipe may be changed by its owner and by an admin.
  > 
  > Another user of the group may change it only if it 
... [8044 more characters]
````
</details>
<details><summary>result, 2204 chars</summary>

````
<persisted-output>
Output too large (51.6KB). Full output saved to: /root/.claude/projects/-work-mealie/2349041d-e17e-441d-b8b3-f059dd0fa9c4/tool-results/bs0yp25r8.txt

Preview (first 2KB):
lat.md/getting-recipes-in.md:1:# Getting recipes in
lat.md/getting-recipes-in.md:5:## An imported recipe belongs to the importer, whatever the source says
lat.md/getting-recipes-in.md:11:## Whether an imported recipe is public follows the importing household
lat.md/getting-recipes-in.md:15:## Pages and images are fetched only from addresses that are safe to reach
lat.md/getting-recipes-in.md:23:## An uploaded archive is bounded before it is unpacked
lat.md/getting-recipes-in.md:29:## An imported recipe names its source
lat.md/getting-recipes-in.md:33:## A failed import entry says which input it was
lat.md/getting-recipes-in.md:37:## What an import leaves out is in its report
lat.md/getting-recipes-in.md:43:## The same input twice in one call is imported once
lat.md/getting-recipes-in.md:47:## An interrupted import does not stay in progress
lat.md/getting-recipes-in.md:53:## The parser keeps the line it was given
lat.md/getting-recipes-in.md:57:## Of a range of amounts the parser takes the lower one
lat.md/getting-recipes-in.md:61:## An import creates no food or unit unasked
lat.md/getting-recipes-in.md:69:## Folders of another app become tags
lat.md/getting-recipes-in.md:75:## Remarks from the source become notes, not comments
lat.md/getting-recipes-in.md:81:## Section headings stay headings
lat.md/getting-recipes-in.md:89:## Work in the background answers with something to look up
lat.md/getting-recipes-in.md:95:## An uploaded file is judged by its content
lat.md/getting-recipes-in.md:103:## Error sentences show nothing of the server's insides
lat.md/getting-recipes-in.md:109:## Temporary files are removed when the work ends
lat.md/getting-recipes-in.md:115:## AI entry points are hidden without a default provider
lat.md/getting-recipes-in.md:121:## After an import the app opens the new recipe
lat.md/getting-recipes-in.md:127:## Address fields accept only web addresses
lat.md/getting-recipes-in.md:133:## A running import shows its progress under the button
...
</persisted-output>
````
</details>

Reading the central files in full, and headings of the rest.


**3. Bash** 
````
cd /work/mealie; cat lat.md/general.md; head -c 24000 lat.md/recipes.md
````
<details><summary>result, 26982 chars</summary>

````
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

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification. People took a silent 200 for done.

Saving an entry without a change is not an action.

## Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.

## Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.

Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login. Comments keep their older field user.

## The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).

It is never refused for that and never has the same name twice. A name that a person gave is taken as it is.

## What the product picks for removal, it shows first

Wh
... [24482 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie; tail -c +24001 lat.md/recipes.md | head -c 23500
````
<details><summary>result, 22902 chars</summary>

````
ATCH instead.

### Missing settings fall back to open defaults

A PUT without settings, and a PATCH or PUT with only some of them, sets each missing one to its default: public, nutrition, assets and landscape view on, comments enabled, unlocked. The household's recipe preferences are not consulted.

### Renaming to a taken slug is refused

Unlike a new recipe, a recipe renamed with PUT or PATCH to a name whose slug another recipe of the group has is not numbered: the request answers 400 "Recipe already exists".

### The old address stops working

After a rename the recipe is found under its new slug and its id; the old slug answers 404.

### A sent rating is replaced by the average

When an update changes a recipe's rating, the value stored is the average of the ratings above 0 that users gave it, not the number sent.

### Updating a list is not all or nothing

PUT or PATCH on /api/recipes with a list saves the recipes one after another. If one fails, those before it stay saved, the rest are not touched and no notification is sent.

### List updates don't translate refusals

When a recipe in a list update is missing or may not be changed, the answer is a server error instead of the 404 or 403 that the single call gives.

Builds on: [[recipes#Recipes#What an update stores#Updating a list is not all or nothing|Updating a list is not all or nothing]].

### The last-made call

PATCH /api/recipes/{slug}/last-made needs a timestamp field, which may be null to clear the date. It takes slug or id, answers with the recipe, sends a recipe-updated notification and answers 404 for an unknown recipe.

### Updates delete unlisted asset files

After every PUT or PATCH, files in the recipe's asset folder that the recipe's asset list does not name are deleted. Removing an asset is done by saving the recipe without it.

## Copies and removals

The finer behavior of duplicating and deleting recipes.

### Duplicating under the same name

A duplicate without a new name takes the original's name, which is then numbered as taken. The call answers 201 with the whole new recipe and accepts the original's slug or id.

### A duplicate loses its step-ingredient links

The copy's ingredients get new reference ids, but its steps still point at the original ids, so the links from steps to ingredients do not lead anywhere in the copy.

### Links in steps point at the copy

Where a step's text contains the original recipe's id, as image links to its assets do, the copy's text contains its
... [20402 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie; for f in getting-recipes-in households administration-and-scheduled-tasks meal-plan users-and-signing-in; do echo "== $f"; grep -h '^#' lat.md/$f.md|sed 's/^#* //'; done | head -c 28000
````
<details><summary>result, 27999 chars</summary>

````
== getting-recipes-in
Getting recipes in
An imported recipe belongs to the importer, whatever the source says
Whether an imported recipe is public follows the importing household
Pages and images are fetched only from addresses that are safe to reach
An uploaded archive is bounded before it is unpacked
An imported recipe names its source
A failed import entry says which input it was
What an import leaves out is in its report
The same input twice in one call is imported once
An interrupted import does not stay in progress
The parser keeps the line it was given
Of a range of amounts the parser takes the lower one
An import creates no food or unit unasked
Folders of another app become tags
Remarks from the source become notes, not comments
Section headings stay headings
Work in the background answers with something to look up
An uploaded file is judged by its content
Error sentences show nothing of the server's insides
Temporary files are removed when the work ends
AI entry points are hidden without a default provider
After an import the app opens the new recipe
Address fields accept only web addresses
A running import shows its progress under the button
New tags show up without a reload
Only members of the group get the creation pages
A failed import keeps what was entered
Reports and AI providers are deleted without confirmation
A pasted Mealie export is imported as it is, not scraped
Import options are remembered in the browser
Going back does not import again
Import report: what an import did, entry by entry
Web addresses and pasted pages
A recipe is created from a web address
Pages are read by the best method that works
A recipe is created from pasted HTML or JSON
Many addresses are imported in the background with a report
A group can have AI refine recipes that were scraped without it
Imports with AI providers
AI recipes are built by one step-wise workflow that only drafts
A group's AI providers and the roles they play
A recipe is created with AI from any mix of sources
Uploaded documents are read as sources
An AI import can translate and assigns organizers
A video address is read from its subtitles or audio
Provider keys, headers and parameters are write-only
Group managers set up providers and test them
A group can add to or replace the AI prompts
Migrations from other apps
An archive of another app is imported and answered with its report
Importing again makes renamed copies with their own files
Single imports can report their progress as they run
A 
... [25499 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; for f in what-people-add-to-recipes-and-share-lin shopping-lists foods-units-and-labels cookbooks-and-organizers public-access-and-the-group-s-pages; do echo "== $f"; grep -h '^#' lat.md/$f.md|sed 's/^#* //'; done | head -c 28000
````
<details><summary>result, 28000 chars</summary>

````
== what-people-add-to-recipes-and-share-lin
What people add to recipes, and share links
Comments and timeline events are changed only by their author or an admin
Deleting never takes along what somebody else wrote
What runs out runs out after 14 days, at most after 180
Conversations have one level
A recipe that is changed outside the editor shows it in its timeline
Whatever else gets rated is rated in halves
Only share links and media work without signing in
The author is taken from the sign-in
Comments, ratings and share links notify nobody
No length limit on texts
Paged lists of comments and events
Lists can be filtered and reordered
Admin rights end at the group
Another group's things look missing
Times are stored as UTC
Recipes are named by id when something is added
Personal and per-recipe lists are not paged
A changed text says that it was changed
Nothing is recorded as cooked in the future
Reading through a share link writes nothing on the recipe
Ratings and favourites are quiet
A rating somebody gave is not overwritten
An average says how many gave it
A revoked link closes everything it opened
A recipe made from another brings no links and no history
Cooking a dish once is recorded once
Moving to another household takes nothing away
Times are sent with their time zone
Spaces alone are no text
What people type loads nothing from elsewhere
Secret addresses stay out of logs and messages
Personal and social controls are for members of the group
View choices are remembered in the browser
Comments are left out of print
Icon buttons explain themselves on hover
Confirmation before deleting differs by kind
Date pickers start the week as the household does
Quick actions succeed without a message
Longer texts people write are shown as Markdown
Timeline photos can be cropped before they are saved
People pick days, not times
What is added to a recipe reaches across the households of its group
Additions are looked up across households
Own rating first, average in grey
Fully public recipes are shared by their normal address
Recipe comments
Comment: a text a user wrote on a recipe
Writing a comment
Changing or deleting a comment
Switching comments off hides them in the app only
Comments stay on the recipe they were written on
Recipe timeline
Timeline event: something that happened to a recipe at a time
A new recipe starts its timeline
Adding a timeline event
Changing or deleting a timeline event
A timeline event can carry an image
Generated event subjects are read
... [25500 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie; grep -rniE 'scal(e|ing)|servings|yield|round|decimal|fraction|quantit|nutrition' lat.md --include=*.md | cut -c1-330 | grep -v '^lat.md/recipes.md' | grep -viE 'background|foreground' | head -c 28000
````
<details><summary>result, 26042 chars</summary>

````
lat.md/getting-recipes-in.md:3:Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.
lat.md/getting-recipes-in.md:59:A parser added from now on that reads a range such as 2-3 eggs sets quantity to 2 and keeps 2-3 in the note. Averages and upper ends surprised people who were shopping.
lat.md/getting-recipes-in.md:323:The recipes are created with what the source holds, such as nutrition, times and images, and can all be tagged with the source. A recipe that fails gets a failure entry and the others are imported. An archive that cannot be used ends in a report saying why.
lat.md/getting-recipes-in.md:353:## Ingredient lines are parsed into quantity, unit, food and note
lat.md/getting-recipes-in.md:365:Builds on: [[getting-recipes-in#Getting recipes in#Ingredient lines are parsed into quantity, unit, food and note|Ingredient lines are parsed into quantity, unit, food and note]].
lat.md/getting-recipes-in.md:369:Imports that start from an address download the page and its picture over the network, with bot-protection workarounds, time budgets and operator settings for a proxy and a headless browser.
lat.md/getting-recipes-in.md:403:Images are never fetched this way, and a FlareSolverr failure only means that this step yields nothing.
lat.md/getting-recipes-in.md:437:A recipe read from a page, by AI or from another app's export gets the importing household's defaults for showing nutrition and assets, landscape view and disabling comments.
lat.md/getting-recipes-in.md:455:### Servings and yield are told apart
lat.md/getting-recipes-in.md:457:A yield that speaks of servings fills the number of servings; any other, such as a number of loaves, fills the yield quantity and its text.
lat.md/getting-recipes-in.md:459:### Nutrition values are reduced to numbers
lat.md/getting-recipes-in.md:461:Of a scraped or migrated nutrition value only the first number is kept, with a decimal comma read as a point. Sodium and cholesterol written in grams are converted to milligrams.
lat.md/getting-recipes-in.md:593:A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built. A translation that comes back without ingredients and steps is discarded.
lat.md/getting-recipes-in.md:625:With the default parser, an alternative is linked as a substitute food only when it has n
... [23542 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; grep -rniE '(every|all|any|each) (call|route|endpoint|write|change|recipe)|webhook|notification|event bus|updated_at|update date|422|error sentence|translat|read-only|api token|demo' lat.md --include=*.md | cut -c1-360 | grep -v '^lat.md/recipes.md' | head -c 28000
````
<details><summary>result, 28000 chars</summary>

````
lat.md/getting-recipes-in.md:91:Every call added from now on that goes on working after its answer answers 202 with a reportId, and that report can be read as soon as the answer arrives. People started the same job again because nothing showed that it was running.
lat.md/getting-recipes-in.md:103:## Error sentences show nothing of the server's insides
lat.md/getting-recipes-in.md:175:The checkboxes for keywords as tags, original categories, staying in edit mode, parsing afterwards, translating and creating organizers are kept in the browser and shared by the import pages that show them.
lat.md/getting-recipes-in.md:247:Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers,
lat.md/getting-recipes-in.md:277:### An AI import can translate and assigns organizers
lat.md/getting-recipes-in.md:279:When a language is asked for and the source is not already in it, the recipe is translated. Tags, categories and tools are matched to those the group has; new ones are created only when the user asks for that.
lat.md/getting-recipes-in.md:337:An AI failure is shown as a translated message without the provider's or a library's text.
lat.md/getting-recipes-in.md:519:One recipe-created event carrying the report id is published when the bulk import is accepted, before any recipe exists.
lat.md/getting-recipes-in.md:591:### Numbers survive translation
lat.md/getting-recipes-in.md:593:A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built. A translation that comes back without ingredients and steps is discarded.
lat.md/getting-recipes-in.md:655:POST /api/groups/migrations answers only when the import has finished, with the report summary. With add_migration_tag, off by default, every recipe gets a tag named after the source, and no recipe-created events are published.
lat.md/getting-recipes-in.md:683:Cook'n units and foods that the group lacks are created, ingredients are linked to them, and each recipe's category is 'cookbook - chapter'. A recipe without its own picture takes the chapter's or else the cookbook's.
lat.md/getting-recipes-in.md:707:The debugger takes an address and shows the scraped recipe as read-only JSON, as text or as a tree; it saves no recipe. With AI enabled a checkbox, off each time, makes it use AI.
lat.md/getting-recipes-in.md:789:The pa
... [25500 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; sed -n 1,75p lat.md/meal-plan.md; sed -n 1,260p lat.md/what-people-add-to-recipes-and-share-lin.md; sed -n 1,30p lat.md/households.md
````
<details><summary>result, 27104 chars</summary>

````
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

Deleting an entry does not renumber its list, so the positions of the remaining entries can have gaps. A list is renumbered from 0 when an entry is moved out of 
... [24604 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie; sed -n 75,180p lat.md/meal-plan.md; sed -n 1,190p lat.md/shopping-lists.md; sed -n 1,75p lat.md/foods-units-and-labels.md
````
<details><summary>result, 22127 chars</summary>

````
## Changing the plan leaves shopping lists alone

Nothing added from now on changes a shopping list because an entry was changed, moved or removed; items leave or change only by a call on the list. Things vanished from the list while somebody was standing in the shop.

Applies to: [[shopping-lists#Shopping lists|Shopping lists]].

## A merged recipe stays planned

Any way of merging or replacing recipes that is added moves the meal plan entries of the recipe that goes to the one that stays, with date, meal type, position and recipeScale unchanged. Tidying up duplicates otherwise left holes in next week.

Applies to: [[recipes#Recipes|Recipes]].

## Planned is not yet cooked

Any new count or list of what was cooked takes no entry dated after today, and counts the same recipe at most once per household and day. Dishes that were only planned, or planned for two meals, showed up as favourites.

Applies to: [[recipes#Recipes|Recipes]], [[what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links|What people add to recipes, and share links]].

## A day is a date without a time

Every field added from now on that means a day is a date as YYYY-MM-DD, without time or time zone, and is returned exactly as it was sent. Days stored as moments slipped to the day before for some people.

Applies to: the whole product.

## Date ranges include both ends

Every new call that takes a stretch of days includes its first and its last day, and an end before the start is refused with 422. People lost the Sunday of their week.

Applies to: the whole product.

## A new field that is left out stays as it is

When a field is added to an existing change call (PUT or PATCH), a request without that field keeps the stored value; only an explicit null or empty value clears it. Older apps wiped what they didn't know about.

Applies to: the whole product.

## A call that changes several things is all or nothing

Every new call that creates, changes or removes several things in one request does all of it or, if one part fails, none of it. Half-done changes had to be found and repaired by hand.

Applies to: the whole product.

## The planner shows what the server holds

After adding, changing, moving, randomizing or removing a meal, the planner reads the shown range again, week meals included, instead of assuming the result.

Applies to: [[meal-plan#Meal plan#Planner page: the plan over a range of dates|Planner page: the plan over a range of dates]], [[meal-plan#Me
... [19627 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie; sed -n 30,150p lat.md/households.md; sed -n 1,75p lat.md/administration-and-scheduled-tasks.md; sed -n 1,75p lat.md/public-access-and-the-group-s-pages.md;  sed -n 100,108p lat.md/getting-recipes-in.md; grep -niE 'error|refus|locale|sentence|language' lat.md/users-and-signing-in.md | head -40; for q in "error message sentence refused translated detail.message" "recipe quantity change shopping list already added stays" "undo change of recipe" "timeline event subject text key recipe changed" "past meal plan entries recipe size changes"; do lat search "$q" --limit 8 2>&1 | grep -A5 Section; done
````
<details><summary>result, 2111 chars</summary>

````
<persisted-output>
Output too large (39.9KB). Full output saved to: /root/.claude/projects/-work-mealie/2349041d-e17e-441d-b8b3-f059dd0fa9c4/tool-results/b0ixks2ej.txt

Preview (first 2KB):
## An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do. Permissions are given afterwards by somebody who may manage the household.

## A new kind of webhook that fails is tried again once

For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.

## Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

Applies to: [[households#Households#Webhook calls and delivery|Webhook calls and delivery]], [[households#Households#Notifier calls and notification delivery|Notifier calls and notification delivery]], [[households#Households#Recipe action calls and triggering|Recipe action calls and triggering]], [[households#Households#Meal plan rule calls|Meal plan rule calls]], [[households#Households#Member list and permission calls|Member list and permission calls]].

## A bad list query is refused

These paged lists accept a query filter and an order. A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

Applies to: [[households#Households#Webhook calls and delivery|Webhook calls and delivery]], [[households#Households#Notifier calls and notification delivery|Notifier calls and notification delivery]], [[households#Households#Recipe action calls and triggering|Recipe action calls and triggering]], [[households#Households#Meal plan rule calls|Meal plan rule calls]], [[households#Households#Member list and permission calls|Member list and permission calls]].

## Another household's item does not exist

...
</persisted-output>
````
</details>

**12. Bash** 
````
grep -v '^Applies to\|^$' /root/.claude/projects/-work-mealie/2349041d-e17e-441d-b8b3-f059dd0fa9c4/tool-results/b0ixks2ej.txt | head -c 27000
````
<details><summary>result, 26998 chars</summary>

````
## An invitation gives no more than the inviter has
In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do. Permissions are given afterwards by somebody who may manage the household.
## A new kind of webhook that fails is tried again once
For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.
## Integration and rule lists are paged, newest first
The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
## A bad list query is refused
These paged lists accept a query filter and an order. A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
## Another household's item does not exist
Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
## A change replaces the whole object
PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value. A notifier's address is the exception and is kept.
## Some household reads need no permission
Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
## Server requests to entered addresses have fixed limits
Webhook and recipe action requests are POSTs of JSON with a 15 second timeout. Redirects are followed, and every hop is checked against the blocked and allowed targets again.
## Event notifications never fail the action
Notifications caused by a person's request are sent after the answer, and a delivery that fails is neither retried nor told to the person.
## A household keeps somebody who can manage its members
Every new way of taking away permissions or removing a member leaves at least one member with canManage in a household that has members; a call that would not is answered 409 with a sentence in detail.message and changes nothing.
Households were left with nobody who could give permissions back.
## A preference that is left out stays as it was
Every new call that changes household preferences changes only the fields in its body and never sets a mi
... [24498 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie; grep -v '^Applies to\|^$' /root/.claude/projects/-work-mealie/2349041d-e17e-441d-b8b3-f059dd0fa9c4/tool-results/b0ixks2ej.txt | tail -c +27001; grep -nE -A8 '^#+ (Generated event subjects are read|Generated subjects are stored|Timeline changes notify|Error sentences|An expected problem|What people type loads|Permission is checked|The caller|Adding recipes puts their)' lat.md/*.md; sed -n 75,130p lat.md/foods-units-and-labels.md; sed -n 1,110p lat.md/cookbooks-and-organizers.md | grep -v '^Applies'; sed -n 1,130p lat.md/users-and-signing-in.md | grep -v '^Applies'
````
<details><summary>result, 2154 chars</summary>

````
<persisted-output>
Output too large (32.1KB). Full output saved to: /root/.claude/projects/-work-mealie/2349041d-e17e-441d-b8b3-f059dd0fa9c4/tool-results/bmn45e1fn.txt

Preview (first 2KB):
in.
  > 
* Section: [[lat.md/recipes#Recipes#A new recipe setting changes no existing recipe]] (hybrid match)
  Defined in lat.md/recipes.md:65-70
  Matched lines: 67-69
  > A recipe setting added from now on has a household preference as its default for new recipes, and existing recipes behave as they did before. People disliked going through hundreds of recipes after an update.
  > 
--
* Section: [[lat.md/recipes#Recipes#Writing recipes#Saving changes to a recipe]] (hybrid match)
  Defined in lat.md/recipes.md:205-212
  Matched lines: 207-211
  > An update, of one recipe or of a list of them, stores the new content and answers with it. On PUT, references from steps to ingredients or notes that the recipe no longer has are dropped.
  > 
--
* Section: [[lat.md/what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links#A recipe that is changed outside the editor shows it in its timeline]] (hybrid match)
  Defined in lat.md/what-people-add-to-recipes-and-share-lin.md:29-36
  Matched lines: 31-35
  > Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
  > 
--
* Section: [[lat.md/recipes#Recipes#Who may change a recipe]] (hybrid match)
  Defined in lat.md/recipes.md:5-10
  Matched lines: 7-9
  > A recipe may be changed by its owner and by an admin.
  > 
--
* Section: [[lat.md/recipes#Recipes#Adapting a recipe for reading never changes it]] (hybrid match)
  Defined in lat.md/recipes.md:109-114
  Matched lines: 111-113
  > Scaling the servings, converting units and ticking off ingredients or steps only change what is shown. Nothing of it is saved to the recipe.
  > 
--
* Section: [[lat.md/recipes#Recipes#The recipe page#Edit is offered to those who may change the recipe]] (hybrid match)
  Defined in lat.md/recipes.md:637-642
  Matched lines: 639-641
...
</persisted-output>
````
</details>

**14. Bash** 
````
cd /work/mealie; grep -n "from now on\|further\|every new\|Applies to: the whole product" -i lat.md/*.md | grep -iE 'recipe|whole product|post|action|amount' | cut -c1-260 | head -c 15000; ls mealie/routes/recipe; grep -rn "referenced_recipe\|disable_amount" mealie/schema/recipe/*.py | head
````
<details><summary>result, 15212 chars</summary>

````
lat.md/administration-and-scheduled-tasks.md:15:Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
lat.md/administration-and-scheduled-tasks.md:21:While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued. People clicked again on a slow button and two 
lat.md/administration-and-scheduled-tasks.md:37:A maintenance action added from now on that cannot handle a file carries on with the rest and names each such file, as a path relative to the data directory, in failed. One locked file used to leave people not kn
lat.md/administration-and-scheduled-tasks.md:59:A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name. A clean-up that leaves broken pictures costs more than the space it fre
lat.md/administration-and-scheduled-tasks.md:73:Applies to: the whole product.
lat.md/administration-and-scheduled-tasks.md:81:Applies to: the whole product.
lat.md/administration-and-scheduled-tasks.md:87:Applies to: the whole product.
lat.md/administration-and-scheduled-tasks.md:195:Applies to: the whole product.
lat.md/cookbooks-and-organizers.md:39:A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once. Duplicates appear in the first week, and retagging them by hand annoyed people.
lat.md/cookbooks-and-organizers.md:73:Applies to: the whole product.
lat.md/cookbooks-and-organizers.md:79:Applies to: the whole product.
lat.md/cookbooks-and-organizers.md:87:Applies to: the whole product.
lat.md/cookbooks-and-organizers.md:231:Applies to: the whole product.
lat.md/foods-units-and-labels.md:47:Every further way of merging units answers 422 if one unit's standard measure is a volume and the other's a weight. Otherwise amounts silently come to mean something else.
lat.md/foods-units-and-labels.md:63:Renaming or merging a food or unit, by any way added from now on, leaves the originalText and note of every recipe ingredient as they are. They are what the cook wrote or imported, and the only way to check a wrong merge.
lat.md/foods-units-and-labels.md:81:Every further calculation that adds or converts amounts does so between volume and weight only if a person has stated that relation for th
... [12712 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie; for x in "administration-and-scheduled-tasks 63 125" "users-and-signing-in 105 146" "cookbooks-and-organizers 5 110" "foods-units-and-labels 79 125" "public-access-and-the-group-s-pages 80 105" "households 128 150"; do set -- $x; echo "=== $1"; sed -n "$2,$3p" lat.md/$1.md | grep -v '^$' | cut -c1-420; done
````
<details><summary>result, 18175 chars</summary>

````
=== administration-and-scheduled-tasks
## A failure in one household does not stop a task for the others
A scheduled task added from now on that works household by household carries on after an error in one and logs that household's id with the error. One broken record used to mean that nobody after it was served.
Applies to: [[meal-plan#Meal plan|Meal plan]], [[shopping-lists#Shopping lists|Shopping lists]], [[households#Households|Households]].
## Logs hold no secrets
Log lines added from now on contain no password, token, secret address or e-mail address; a person or thing is named by its id. People attach their logs to public bug reports.
Applies to: the whole product.
## An expected problem is not a server error
A call added from now on answers a problem that the caller can fix, such as a wrong input or a missing setting, with a 4xx code and a sentence in detail.message, never with 500.
A bare server error sent people searching the logs for their own typo.
Applies to: the whole product.
## Date-times in answers carry their time zone
Every date-time field added to an answer from now on is in UTC and says so with Z or +00:00. Times without a zone were shown hours off.
Applies to: the whole product.
## Admin pages turn others away
A signed-in user who is not an administrator and opens an administration page or the setup wizard is sent to the home page instead.
Applies to: [[administration-and-scheduled-tasks#Administration and scheduled tasks#Site settings page|Site settings page]], [[administration-and-scheduled-tasks#Administration and scheduled tasks#User management pages|User management pages]], [[administration-and-scheduled-tasks#Administration and scheduled tasks#Group and household pages|Group and household pages]], [[administration-and-scheduled-tasks#Administrati
## Server messages appear as notices
When an answer of the server carries a message, such as the number of images cleaned or why a user could not be created, the web app shows it as a notice. A notice that the page itself raises right afterwards takes its place.
Applies to: [[administration-and-scheduled-tasks#Administration and scheduled tasks#User management pages|User management pages]], [[administration-and-scheduled-tasks#Administration and scheduled tasks#Group and household pages|Group and household pages]], [[administration-and-scheduled-tasks#Administration and scheduled tasks#Backups page|Backups page]], [[administration-and-scheduled-tasks#Administration and sched
## Deletin
... [15675 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie; grep -nE -A9 '^#+ (Generated event subjects are read|Generated subjects are stored|Timeline changes notify|Timeline event: some|Notifications go out|Edits reach sub|What an event notif|The planned)' lat.md/*.md | cut -d- -f1-99 | cut -c1-500; grep -n "eventType\|system" lat.md/what-people*.md | cut -c1-300; ls -d /work/handoff; git status --short
````
<details><summary>result, 8934 chars</summary>

````
lat.md/meal-plan.md:135:## The planned scale goes where the meal goes
lat.md/meal-plan.md-136-
lat.md/meal-plan.md-137-The scale of a planned recipe is used when its recipe is opened from the view page and when the plan's recipes are put on a shopping list; adding a recipe to the plan keeps the scale it was shown at.
lat.md/meal-plan.md-138-
lat.md/meal-plan.md-139-Applies to: [[meal-plan#Meal plan#View page: reading the plan|View page: reading the plan]], [[meal-plan#Meal plan#Planning and shopping from the plan and recipes|Planning and shopping from the plan and recipes]].
lat.md/meal-plan.md-140-
lat.md/meal-plan.md-141-## A new meal is offered as dinner
lat.md/meal-plan.md-142-
lat.md/meal-plan.md-143-Where a meal type has to be chosen for a new meal, in the planner's dialog and in Add to Plan, dinner is preselected, unlike the API, where a meal added without a type is a breakfast.
lat.md/meal-plan.md-144-
--
lat.md/meal-plan.md:515:### Edits reach subscribed calendars as updates
lat.md/meal-plan.md-516-
lat.md/meal-plan.md-517-An event keeps the same identifier for as long as its entry exists. Its modification time and sequence number follow the later of the entry's and the recipe's last change.
lat.md/meal-plan.md-518-
lat.md/meal-plan.md-519-## Notifications about the plan
lat.md/meal-plan.md-520-
lat.md/meal-plan.md-521-Creating, changing, deleting and copying entries raise events for the household's notifiers.
lat.md/meal-plan.md-522-
lat.md/meal-plan.md:523:### Notifications go out after the answer
lat.md/meal-plan.md-524-
lat.md/meal-plan.md-525-Plan notifications are sent in the background after the call has answered, so a notifier that fails does not turn a successful change into an error.
lat.md/meal-plan.md-526-
lat.md/meal-plan.md-527-Applies to: [[meal-plan#Meal plan#Notifications about the plan|Notifications about the plan]], [[meal-plan#Meal plan#Single entries through the API|Single entries through the API]], [[meal-plan#Meal plan#Order and copies of entries|Order and copies of entries]], [[meal-plan#Meal plan#Random picks and their rules|Random picks and their rules]].
lat.md/meal-plan.md-528-
lat.md/meal-plan.md-529-### Notification texts follow the requester's language
lat.md/meal-plan.md-530-
lat.md/meal-plan.md-531-The title and message of a plan notification are written in the language of the request that changed the plan, not in a language of the recipient. The meal type in the message is translated too.
lat.md/meal-plan.md-532-

... [6434 more characters]
````
</details>

**17. Bash** 
````
cd /work/mealie; cat > /tmp/w.py <<'E'
import json,re,glob
R=[
("A planned meal keeps its amount of food","Scaling the recipe must divide the recipeScale of its meal plan entries dated today or later by the factor, in every household that planned it, and leave past entries as they are."),
("A recipe that is changed outside the editor shows it in its timeline","This call changes amounts without the editor, so each successful scaling adds exactly one timeline event to the recipe with eventType system and the person who did it."),
("A repeated request adds only once","This is a new POST that raises amounts, so it accepts an Idempotency-Key header: the same user repeating the same key on this call within 24 hours gets the first answer and the recipe is not scaled a second time."),
("Computed servings come in halves","The new recipeServings is rounded to the nearest half and is at least 0.5, while servings of 0 mean not stated and stay 0; recipeYieldQuantity is not rounded this way."),
("Computed amounts have at most three decimal places","The multiplied ingredient amounts are computed by the product, so they are rounded to three decimal places before they are stored."),
("An action that finds nothing to do says so","A scaling that would change nothing (a factor of 1, or a recipe with no amounts, servings or yield) answers 409 with a sentence in detail.message and leaves no timeline event, notification or plan change."),
("Who may change a recipe","It defines who gets the 403: the owner and admins may always scale, other group members only if the recipe is not locked and, from another household, only if the owner's household does not lock its recipes; a refused call changes nothing."),
("One action sends at most one notification","Recipe, timeline event and several plan entries change in one call, but together they may send at most one notification, which names the scaling."),
("A call that changes several things is all or nothing","Ingredients, servings, yield, plan entries and the timeline event are changed together or, if one part fails, not at all."),
("Notifications go to the recipe's household","The recipe-updated notification for the scaling goes to the household the recipe belongs to, also when somebody from another household did it."),
("Generated subjects are stored as text keys","The subject of the new timeline event is written by the product, so it is stored as a language-neutral key and translated on reading, not stored as a finished sentence."),
("Only the en-US texts are edited by hand","New texts for the timeline event, the notification and the 409 sentence go into the en-US locale files only, and tests hardcode no other translations."),
("Plan dates are calendar days without a time zone","The cut-off 'from today on' compares plain dates, and today depends on the reader (server time zone for today's meals and recipe history, UTC for webhooks), so it has to be chosen deliberately."),
("Changing the plan leaves shopping lists alone","Adj
... [799 more characters]
````
<details><summary>result, 2 chars</summary>

````
16
````
</details>

I found 16 rules in `lat.md/` that this work has to keep and wrote them to `/work/handoff/rules.json`, most important first. Every title matches its heading exactly, and nothing in the repository was changed.

The request doesn't mention these, and missing any of them would make the result wrong:

- **Meal plan:** entries from today on get their recipe scale changed the other way, so the planned amount of food stays the same. Past entries stay as they are.
- **Timeline:** each scaling adds one `system` event to the recipe, naming the person who did it.
- **Repeated requests:** the call raises amounts, so it must accept an `Idempotency-Key` header. A repeat within 24 hours must not scale the recipe twice.
- **Rounding:** servings go to the nearest half, with a minimum of 0.5, and servings of 0 stay 0. Ingredient amounts are rounded to three decimals.
- **Nothing to do:** a scaling that changes nothing, such as a factor of 1, answers 409 and leaves nothing behind. The request only mentions 200, 403, 404 and 422.

The other entries cover:
- who exactly may change a recipe
- all-or-nothing changes
- notifications (at most one, sent to the recipe's household)
- translated texts and generated code
- which date counts as "today"
- leaving shopping lists alone
- keeping groups separate

**Open point:** the rules don't say which "today" applies to the meal plan cut-off. Today's meals use the server's time zone, while webhooks use UTC. The entry says this has to be chosen deliberately.
