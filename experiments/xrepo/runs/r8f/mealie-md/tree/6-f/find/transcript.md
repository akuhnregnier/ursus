# 6-f / find


**1. Bash** 
````
cd /work/mealie/docs/product; ls -R; cat README.md; grep -rn '^#' . 
````
<details><summary>result, 2159 chars</summary>

````
<persisted-output>
Output too large (186.7KB). Full output saved to: /root/.claude/projects/-work-mealie/90d0ce99-5276-4e08-adb8-897c96aafea2/tool-results/bsx1onnr3.txt

Preview (start and end):
.:
README.md
accounts
cooking
general.md

./accounts:
administration
general.md
users

./accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

./accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

./cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

[… 184.8KB omitted …]
./general.md:229:### A personal choice follows the person
./general.md:234:### Logs hold no secrets
./general.md:239:### An expected problem is not a server error
./general.md:244:### Date-times in answers carry their time zone
./general.md:249:### Every stored date-time survives a backup and restore
./general.md:253:### Addresses that leave the app use BASE_URL
./general.md:258:### An update changes nobody's setting
./general.md:263:## In several areas
./general.md:265:### Moving to another household takes nothing away
./general.md:272:### Temporary files are removed when the work ends
./general.md:279:### Only a successful registration uses up an invitation
./general.md:286:### Permissions don't move to another household
./general.md:293:### A dead invitation says so before the form
./general.md:300:### Access uses the rights of the moment
./general.md:307:### Scheduled messages are not sent late in a heap
./general.md:314:### Running a scheduled task twice adds nothing twice
./general.md:321:### Maintenance leaves the files of existing recipes
./general.md:328:### A failure in one household does not stop a task for the others
./general.md:335:### A replaced picture gets a new address
./general.md:342:### Uploaded photos lose their hidden data
./README.md:1:# Rules and decisions of the product
./README.md:5:## How these files work
./README.md:14:## Code and record belong together
./README.md:23:## How a change is reviewed
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; cat README.md; find cooking/recipes; cat cooking/general.md cooking/recipes/general.md; wc -c general.md cooking/general.md
````
<details><summary>result, 26811 chars</summary>

````
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 20 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.

## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
- A commit that rightly touches only one side says so in its message: `Spec: none (<reason>)` or `Code: none (<reason>)`.

## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:

1. **Record to code.** For every sentence that the change adds here or changes, find the code that does it, and the test that would fail if
... [24311 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product; cat general.md
````
<details><summary>result, 19472 chars</summary>

````
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### Database changes come with migrations for both databases

The product runs on SQLite and on PostgreSQL.
Every change of the database schema comes with a migration that works on both.

### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

### What the product picks for removal, it shows first

Where the p
... [16972 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product/cooking/recipes/recipe-basics; cat general.md writing-and-deleting.md
````
<details><summary>result, 14843 chars</summary>

````
# Rules for writing and reading recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

## Who may change a recipe

A recipe may be changed by its owner and by an admin.
Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written.
Only the owner locks or unlocks a recipe, not even an admin.
The exception is when the recipe was last made, which any user of the group records for their own household.

## Only the owner or an admin deletes a recipe

A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
Anyone else gets 403.

## Computed servings come in halves

Servings that the product computes are rounded to the nearest half, and are at least 0.5.
Servings of 0 mean that nobody stated them, and stay 0.
The yield is not rounded this way.

## An old recipe address keeps working

From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists.
People's bookmarks and links in family chats went dead after a typo was fixed.

## Bulk actions name their recipes

A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves.
People changed recipes that they had not seen on their screen.

## At most 500 recipes at once

A new bulk action on recipes takes at most 500 recipes; more is refused with 422 and nothing is changed.
Larger calls ran into timeouts and left people unsure what had happened.

## Nothing was cooked in the future

Every further way of recording when a recipe was made refuses a time more than 24 hours ahead with 422 and changes nothing.
A mistyped year kept a dish at the top of the last-made order for months.

## Viewing choices are remembered in the browser

Sort order, compact cards, unit system, print preferences, keeping the screen awake and the last search are stored in the browser, not in the account.
They do not follow the user to another device.

## Pictures and new files are stored at once, the rest on Save

Uploading, fetching, pasting or deleting the picture and adding a file take effect imm
... [12343 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product/cooking; grep -n -B1 -A9 -iE '^## .*(scal|serving|yield|amount|lock|last made|updated|timeline|webhook|notif|event|subscri|on hand|shopping|planned)' meal-plan/entries-and-copies.md recipes/comments-ratings-sharing/timeline-and-last-made.md households/webhooks-notifiers-actions.md recipes/recipe-basics/recipe-page.md shopping-lists/recipes-on-lists.md foods-units-labels/matching-and-measures.md
````
<details><summary>result, 13296 chars</summary>

````
meal-plan/entries-and-copies.md-42-
meal-plan/entries-and-copies.md:43:## Planned entries
meal-plan/entries-and-copies.md-44-
meal-plan/entries-and-copies.md-45-Add, read, change, order and remove the entries of the plan.
meal-plan/entries-and-copies.md-46-
meal-plan/entries-and-copies.md-47-### Adding an entry places it by meal type
meal-plan/entries-and-copies.md-48-
meal-plan/entries-and-copies.md-49-POST /api/households/mealplans adds an entry of the requester and answers 201.
meal-plan/entries-and-copies.md-50-Without a meal type it is a breakfast.
meal-plan/entries-and-copies.md-51-It goes into its list after the last entry of the same meal type; if there is none, before the first entry of a later type, else at the end.
meal-plan/entries-and-copies.md-52-A recipe of another group answers 404.
--
recipes/comments-ratings-sharing/timeline-and-last-made.md-7-
recipes/comments-ratings-sharing/timeline-and-last-made.md:8:## Timeline photos can be cropped before they are saved
recipes/comments-ratings-sharing/timeline-and-last-made.md-9-
recipes/comments-ratings-sharing/timeline-and-last-made.md-10-Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and can be removed again before submitting.
recipes/comments-ratings-sharing/timeline-and-last-made.md-11-
recipes/comments-ratings-sharing/timeline-and-last-made.md:12:## Recipe timeline
recipes/comments-ratings-sharing/timeline-and-last-made.md-13-
recipes/comments-ratings-sharing/timeline-and-last-made.md-14-The dated history of a recipe: its creation, the times it was made, and what people noted.
recipes/comments-ratings-sharing/timeline-and-last-made.md-15-
recipes/comments-ratings-sharing/timeline-and-last-made.md-16-### Timeline event: something that happened to a recipe at a time
recipes/comments-ratings-sharing/timeline-and-last-made.md-17-
recipes/comments-ratings-sharing/timeline-and-last-made.md-18-An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
recipes/comments-ratings-sharing/timeline-and-last-made.md-19-
recipes/comments-ratings-sharing/timeline-and-last-made.md-20-### A new recipe starts its timeline
recipes/comments-ratings-sharing/timeline-and-last-made.md-21-
--
recipes/comments-ratings-sharing/timeline-and-last-made.md-49-
recipes/comments-ratings-sharing/timeline-and-last-
... [10796 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product/cooking; grep -rn -iE 'scal|servings|yield|quantit|locked|recipe-updated|recipe updated|updated notification|dateUpdated|sub-recipe' --include=*.md . ../accounts | grep -v '/general.md:.*Holds in' | cut -c1-260; cat recipes/comments-ratings-sharing/general.md
````
<details><summary>result, 2109 chars</summary>

````
<persisted-output>
Output too large (32.5KB). Full output saved to: /root/.claude/projects/-work-mealie/90d0ce99-5276-4e08-adb8-897c96aafea2/tool-results/bpap7tysw.txt

Preview (start and end):
./recipes/cookbooks-organizers/query-filters.md:175:While any row lacks a value, or the parentheses do not pair up, the builder yields no filter, and the button that would save or apply it is disabled for cookbooks, meal plan rules and the advanced filter.
./recipes/cookbooks-organizers/cookbooks.md:39:Under /api/households/cookbooks a cookbook needs a name that yields a slug and a query filter that works on recipes, or the answer is 422.
[… 30.7KB omitted …]
Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

## Deleting a recipe or a user takes their additions along

Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links.
Deleting a user removes their comments, timeline events, ratings and favourite marks.

## What happens to additions over time

What becomes of comments, events, ratings and share links when recipes or users are deleted, recipes are copied or dates pass.

### Deleting a recipe removes its additions

Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it and all its share links.

### Deleting a user removes their additions

Deleting a user deletes the comments and timeline events that user wrote, on anyone's recipes, and the user's ratings and favourites.
Share links remain, since they record no creator.

### Averages are not recalculated on user deletion

After a user is deleted, the recipes they rated keep the old average until another rating record of the recipe is added or changed.

### A copy starts without history

Duplicating a recipe gives the copy no timeline events, not even one for its creation, no share links and no favourite marks.

### Daily removal of expired links

Once a day every share link whose expiry has passed is deleted, in all groups, without notification.
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/mealie/docs/product/cooking; grep -rn -iE 'scal|servings|yield|locked|recipe-updated|updated notification|sub-recipe|updated date|last updated' --include=*.md . | grep -v ':Holds in' | grep -v '^./general.md\|recipes/recipe-basics/writing' | cut -c1-300
````
<details><summary>result, 12903 chars</summary>

````
./recipes/cookbooks-organizers/query-filters.md:175:While any row lacks a value, or the parentheses do not pair up, the builder yields no filter, and the button that would save or apply it is disabled for cookbooks, meal plan rules and the advanced filter.
./recipes/cookbooks-organizers/cookbooks.md:39:Under /api/households/cookbooks a cookbook needs a name that yields a slug and a query filter that works on recipes, or the answer is 422.
./recipes/comments-ratings-sharing/timeline-and-last-made.md:48:Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the acting user.
./recipes/comments-ratings-sharing/timeline-and-last-made.md:148:Setting a recipe's last-made date stores the date for the user's household and sends a recipe-updated notification, but creates no timeline event.
./recipes/recipe-basics/recipe-page.md:10:Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
./recipes/recipe-basics/recipe-page.md:30:The edit button appears for the owner, for admins of the group, and for other members when the recipe is not locked and, across households, the owner's household allows edits.
./recipes/recipe-basics/recipe-page.md:33:### The address can open a mode or a scale
./recipes/recipe-basics/recipe-page.md:35:Adding edit=true or parse=true to a recipe's address opens the editor or the ingredient parser for members of the group, cook=true opens cook mode, and scale with a positive number sets the starting scale.
./recipes/recipe-basics/recipe-page.md:74:In the recipe settings the Locked switch is disabled for everyone but the owner.
./recipes/recipe-basics/recipe-page.md:119:Cook mode, servings, units, checkmarks and printing adapt the recipe to the person using it.
./recipes/recipe-basics/recipe-page.md:141:### Scaling by servings
./recipes/recipe-basics/recipe-page.md:143:The reader enters a number of servings or steps it up and down, and can reset to the original.
./recipes/recipe-basics/recipe-page.md:144:The base is the servings, else the yield, else 1.
./recipes/recipe-basics/recipe-page.md:187:The recipe page's menu lists the group's custom actions, applied with the current scale.
./recipes/recipe-basics/general.md:8:Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its
... [10403 more characters]
````
</details>

Checking the meal plan rules, since changing a recipe's size affects planned meals.


**8. Bash** 
````
cd /work/mealie/docs/product/cooking/meal-plan; cat general.md
````
<details><summary>result, 4677 chars</summary>

````
# Rules for the whole meal plan

A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.

## Another household's plan items do not exist

Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.

## Changes replace the whole item

Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value.
An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.

## Malformed plan data is refused before anything changes

A request with an unknown meal type, an end date that is not 6 days after the date, or a date that cannot be read answers 422 and stores nothing.
This holds for adding and changing entries, random picks and reordering.

## Plan dates are calendar days without a time zone

An entry stores only a date.
Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.

## Only a person's request puts meals on the plan

No scheduled task, import or change of a setting that is added from now on creates a meal plan entry; entries come only from a call that a member makes for this purpose.
Meals that nobody had chosen were shopped for and cooked by mistake.

## A week entry is shown once

Any new view or export of the plan that is laid out by days shows a week entry once, before the first day of its week, and never once on each of its seven days.
Seven copies looked like seven meals to cook.

## An overview of the plan covers at most 92 days

A new call that sums up or exports the plan between two dates covers at most 92 days, both included; a longer stretch is refused with 422.
Requests over years of entries stalled small home servers.

## Removing and switching off happen at once

Removing a meal from either planner page, deleting a plan rule and turning off or resetting the calendar link take effect on the first click, with no confirmation and no undo.

## The planned scale goes where the meal goes

The scale of a planned recipe is used when its recipe is opened from the view page and when the plan's recipes are put on a shopping list; adding a recipe to the plan keeps the scale it was shown at.

## A new meal is offered as dinner

Where a meal type has to be chosen for a new meal, in th
... [2177 more characters]
````
</details>

**9. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/r.py <<'EOF'
import json,re,pathlib
R=[
("A planned meal keeps its amount of food","Meal plan entries of this recipe dated today or later must have their recipe scale divided by the factor, and past entries stay unchanged."),
("A recipe that is changed outside the editor shows it in its timeline","Scaling must add exactly one timeline event to the recipe with eventType system and the person who did it."),
("Who may change a recipe","403 covers the lock and the owner household's cross-household edit lock, with owner and admin allowed, and a refused call changes nothing (no amounts, plan entries or event)."),
("Computed servings come in halves","The new recipeServings is rounded to the nearest half with a minimum of 0.5, 0 stays 0, and recipeYieldQuantity is not rounded to halves."),
("Computed amounts have at most three decimal places","Scaled ingredient amounts, yield quantity and other computed amounts (such as the new plan scales, which must stay above 0) are rounded to three decimals before storing."),
("An action that finds nothing to do says so","This POST is an action, so when nothing would change (e.g. factor 1, or no amounts, servings or yield) it answers 409 with a sentence in detail.message and leaves no event, notification or other change."),
("A repeated request adds only once","The call raises amounts, so it must accept an Idempotency-Key header and, for the same user, key and call within 24 hours, return the first answer without scaling again."),
("A call that changes several things is all or nothing","Recipe, plan entries and timeline event must all be changed or none of them."),
("Changing the plan leaves shopping lists alone","Rescaling the recipe and its plan entries must not alter any shopping list items."),
("One action sends at most one notification","Although the recipe, plan entries and a timeline event change (and adding an event normally notifies), at most one notification goes out, naming the action."),
("Notifications go to the recipe's household","The recipe-updated notification is for the recipe's household, even when someone from another household scales it."),
("Sending out never holds up or undoes an action","Any notification is sent after the answer, gives up after 10 seconds, and its failure does not undo the scaling."),
("Vocabulary changes leave ingredient wording alone","Not a rename or merge, but the same care applies to the request's 'texts stay': originalText and note of ingredients are not rewritten."),
("Plan dates are calendar days without a time zone","'From today on' compares plain calendar dates, and the existing notion of today differs by feature (server time zone or UTC), so the boundary day includes today."),
("Recipe: owned by a user and household, shared with the group","The recipe is looked up within the requester's group, so another group's recipe answers 404, and households of the group share it (so their plan entries for it are affected too)."),
("An expecte
... [859 more characters]
````
<details><summary>result, 5 chars</summary>

````
[] 17
````
</details>

I wrote 17 rules to `/work/handoff/rules.json`, the most important first, and changed nothing in the project. All the titles match headings in `docs/product/` exactly.

The ones most likely to make the result wrong if missed:

- **Meal plan:** entries for this recipe from today on get their recipe scale divided by the factor, and past entries stay as they are.
- **Timeline:** scaling adds one `system` event naming who did it.
- **Rounding:** servings go to the nearest half (at least 0.5, and 0 stays 0). Other computed amounts get at most three decimals.
- **Nothing to do:** the call answers 409, for example with a factor of 1. The request doesn't mention this.
- **Repeats:** the call must accept an `Idempotency-Key`, so a retry doesn't scale the recipe twice.
- **Side effects:** recipe, plan and timeline change all together or not at all, with at most one notification and no changes to shopping lists.

**One conflict for the product owner:** households in a group share recipes, so another household may have planned this one. The planned-meal rule implies changing their entries too. "Groups and households are isolated" says a request never changes anything outside the requester's scope. I didn't list the isolation rule or settle this. My reading is that the more specific planned-meal rule should apply, but that needs their confirmation.
