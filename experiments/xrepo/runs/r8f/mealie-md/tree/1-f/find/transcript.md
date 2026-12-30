# 1-f / find


**1. Bash** 
````
cd /work/mealie/docs/product; cat README.md; ls -R .; wc -c $(find . -type f); grep -rn '^#' . 
````
<details><summary>result, 2181 chars</summary>

````
<persisted-output>
Output too large (189.7KB). Full output saved to: /root/.claude/projects/-work-mealie/67c78400-a445-4148-b926-c5e8f6b0f015/tool-results/b2i8acfb7.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; cat README.md; find . -type f -exec wc -c {} + 
````
<details><summary>result, 6565 chars</summary>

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
... [4065 more characters]
````
</details>

**3. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 20757 chars</summary>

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
... [18257 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/general.md"
}
````
<details><summary>result, 18591 chars</summary>

````
1	# Rules for cooking: recipes, meals and households
2	
3	## Members change and remove what they entered themselves
4	
5	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
6	Otherwise the answer is 403.
7	Shopping list items are the exception, there everybody may do everything.
8	
9	## Integration and rule lists are paged, newest first
10	
11	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
12	
13	## A bad list query is refused
14	
15	These paged lists accept a query filter and an order.
16	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
17	
18	## Another household's item does not exist
19	
20	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
21	
22	## A change replaces the whole object
23	
24	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
25	A notifier's address is the exception and is kept.
26	
27	## Some household reads need no permission
28	
29	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
30	
31	## Editors save on a button
32	
33	Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
34	Member permissions are the exception and save on the click.
35	
36	## Most changes are confirmed only by the screen
37	
38	Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
39	Only the household preferences report the result of saving.
40	
41	## Lists follow the server after a change
42	
43	After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.
44	
45	## A change never moves an item to another household
46	
47	Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids are ignored.
48	
49	Why: A
... [16091 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product/cooking/shopping-lists; cat general.md lists-and-items.md
````
<details><summary>result, 17136 chars</summary>

````
# Rules for all of shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
The API is under /api/households/shopping.

## A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
The owner can only be changed to another member of the same household.
Every member of the household may use all of its lists and items.
Items are only added or moved to lists of the household.

## A shopping list as a whole belongs to whoever made it

Every member of the household may add, check, change and delete single items of a shopping list.
What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
The older calls for renaming and deleting a list don't check that yet.

## Numbers are not range-checked

Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
A negative value is not refused; what it does depends on the call.

## Calls on a list answer with the whole list

Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.

## Checked items stay as they are and remember their recipes

A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
Unchecking it counts it again.

Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.

## Shopping list: a household's named list of items

A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many times each, one position per label, and free-form extras.

## Shopping list item: one thing to buy

An item is on one list.
It has a quantity, optionally a unit, a food, a note, a label, free-form extras, a checked state and a position.
For each recipe it came from it records the quantity the recipe needs once and how many times it was added.

## Changes to lists and items are announced

Creating, changing (including its label order) and 
... [14636 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product/cooking/shopping-lists; cat recipes-on-lists.md web-app-pages.md
````
<details><summary>result, 17818 chars</summary>

````
# Shopping for recipes

## Recipes on lists

Putting the ingredients of recipes on a list and taking them off again.

### Adding recipes puts their ingredients on the list

Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
The request may name the ingredients to add.
Any recipe of the group can be added; one of another group is refused with 404.
The list records the recipe and adds up the times.

### Foods on hand are left off when a whole recipe is added

When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
Named ingredients are added regardless.

### A recipe used as an ingredient contributes its own ingredients

An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
The items record the inner recipe; the list records only the recipe that was added.

### Removing a recipe takes its share off the items

Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
An item left at 0 with no other recipe, or below 0, is deleted.
Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.

### A list shows a recipe while unchecked items draw on it

After items change, a recipe that no unchecked item records leaves the list.
Unchecking an item brings its recipes back.
Deleting a recipe removes its records from lists and items; the items stay.

## Adding recipes in detail

POST /lists/{id}/recipe turns the ingredients of one or more recipes into items and records the recipes on the list.

### On hand is judged by the list's household

Whether a food is on hand is decided by the household of the list, also when the recipe belongs to another household of the group, and for ingredients of recipes used inside it.

### All recipes are checked before adding

If one recipe in the request is unknown or of another group, the whole request answers 404 and none of the recipes is added.

### Adding a recipe answers with the list

The add call answers 200 with the updated list, not with the created and updated items; those are only announced to the household's notifiers.

### Named ingredients are taken as sent

In
... [15318 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/docs/product; cat general.md >/dev/null; cat cooking/households/general.md cooking/foods-units-labels/general.md accounts/general.md accounts/administration/general.md cooking/public-access/general.md; grep -rniE 'on hand|bought|checked item|shopping|delet\w+ (a |the )?(household|group|user)|backup.*restor|household.*delet' --include=*.md . | grep -vE '^./cooking/(shopping-lists)/' | cut -c1-300
````
<details><summary>result, 29701 chars</summary>

````
# Rules for all of households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Pages for managing the household redirect

The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.

## The profile offers only what one may do

The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage, and the invitation button without invite.

## Household data is forgotten on sign-out

The web app remembers the household and its recipe actions while the tab stays open and drops them when the user signs out.

## Household: a part of a group with its own members and preferences

A household belongs to one group and has a name, preferences and members; every user belongs to one household.
A household that still has users cannot be deleted.
# Rules for all of foods, units and labels

The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.

## Changing foods, units and labels needs the organize permission

Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data.
Reading them needs no such permission.
This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.

## Labels made by the product get the neutral colour

A label that the product creates by itself from now on has the colour #959595.
Only people choose colours.

## Plurals are never guessed

The product never makes up a plural name or plural abbreviation by adding letters; it takes it from a person or a language file, and else leaves it empty.
Guesses like 'tomatos' showed up on shopping lists.
# Rules for accounts and administration

## At most one mail of a kind per hour

Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.

Holds in: [Passwords and API tokens](users/passwords-and-api-tokens.md), [Backups and maintenance](administration/backups-and-maintenance.md).

## A refused sign-in can be traced in the 
... [27201 more characters]
````
</details>

**8. Bash** 
````
mkdir -p /work/handoff; cd /work/mealie/docs/product; cat > /tmp/r.py <<'EOF'
import json,re,glob
r=[
("What was bought is on hand","Finishing is when the product knows the food was bought, so each removed item's food must be marked on hand for the list's household, keeping other households' marks."),
("A shopping list as a whole belongs to whoever made it","Finishing ends a trip for the whole list, so only the list's owner or someone who may manage the household may do it and other members get 403, although they may delete single items."),
("Whoever did something is shown with id and full name","A trip records something a person did, so besides the requested fields it needs createdBy with exactly id and fullName, in the finish answer and in the trip list."),
("An action that finds nothing to do says so","Finishing a list with no checked items answers 409 with a sentence in detail.message and leaves no empty trip and no notification."),
("A repeated request adds only once","Finish is a new POST that adds a trip, so it must accept an Idempotency-Key header and give the same user's repeat within 24 hours the first answer."),
("A list belongs to the household of its owner, and its items with it","A list's household follows its owner, who can move, so a trip must keep its own household rather than derive it from the list or user, or history would move with them."),
("Deleting never takes along what somebody else wrote","Deleting a list, or the user who owns it, must leave the household's trips and their items readable."),
("One action sends at most one notification","Finishing removes many items but may send at most one notification, which names the action rather than each item."),
("Changes to lists and items are announced","The removal of the checked items still has to reach the household's event notifiers as a list-updated event for deleted items."),
("A call that changes several things is all or nothing","Saving the trip, removing the items and marking foods on hand must all happen or none of them."),
("A list shows a recipe while unchecked items draw on it","Removing the checked items must go through the usual cleanup so that recipes no unchecked item records leave the list."),
("A change of items counts as a change of the list","Finishing has to move the list's last-updated time forward."),
("Items come with a display text","An item's text in the trip is this display text (quantity, unit, food and note), stored as it was at finishing rather than rebuilt later."),
("Equal entries keep one order","Trips with the same finishedAt must be ordered by ascending id even though the list is latest first."),
("Pages neither repeat nor skip","If the trip list is paged, id has to be the last sort key."),
("Only fields declared filterable can be filtered or sorted on","If the trip list accepts queryFilter or orderBy, only declared fields may be reachable, never user secrets through the creator relation, and others get 400."),
("Times are sent with their time
... [1186 more characters]
````
<details><summary>result, 5 chars</summary>

````
[] 22
````
</details>

I've written 22 rules to `/work/handoff/rules.json` and checked that every title matches a heading in `docs/product/`. Next I'll report the judgement calls.

The rules are listed by importance. I read the product-wide rules, the cooking rules and the shopping-list files in full, and searched the other areas by keyword. I changed nothing in the project.

The ones most likely to be missed:

- **On hand:** the foods on the checked items must be marked as on hand for the household.
- **Who may finish:** I treated finishing as an action on the whole list, so only the list's owner or someone who may manage the household can do it. The record also lets every member delete single items, so the product owner may want to confirm this.
- **Extra field:** each trip needs `createdBy` (`id` and `fullName`), although the request doesn't list it.
- **Nothing checked:** finishing then answers 409 and creates no trip.
- **Repeated requests:** finishing must accept an `Idempotency-Key` header.
