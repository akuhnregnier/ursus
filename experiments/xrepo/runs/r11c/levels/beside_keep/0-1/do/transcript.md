# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7019 chars</summary>

````
On branch change
nothing to commit, working tree clean
8a36ab7 Start
README.md
product
technical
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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject. Follow the links that lead to something your change touches.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- **Appendix:** every file may end with `## Appendix`, for what would int
... [4519 more characters]
````
</details>

**2. Bash** 
````
find docs/spec -type f | xargs wc -c && cat $(find docs/spec/product docs/spec/technical -name 'general*.md') ; ls docs/spec/*.md; grep -rn '^##' docs/spec/product docs/spec/technical
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (295.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/59155dea-0719-47d5-ad83-45185c530461/tool-results/b3umecoc5.txt

Preview (start and end):
 13306 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 11480 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
[… 293.7KB omitted …]
docs/spec/technical/ai-imports.md:5:### AI recipes are built by one step-wise workflow that only drafts
docs/spec/technical/stored-data.md:3:## Decisions
docs/spec/technical/stored-data.md:5:### A day of cooking counts as its end
docs/spec/technical/stored-data.md:11:### The household of an entry is not stored on it
docs/spec/technical/stored-data.md:17:### Generated subjects are stored as text keys
docs/spec/technical/web-app.md:3:## Decisions
docs/spec/technical/web-app.md:5:### Household preferences are fetched again on entry
docs/spec/technical/web-app.md:11:### The tab opens before share links are made
docs/spec/technical/web-app.md:17:### Randomize adds the new meal before it removes the old one
docs/spec/technical/web-app.md:21:### Recipe filtering has one list of fields
docs/spec/technical/sign-in.md:3:## Decisions
docs/spec/technical/sign-in.md:5:### The password is changed before everything else
docs/spec/technical/sign-in.md:11:### The server sets the session cookie
docs/spec/technical/sign-in.md:17:### Sessions from before a password change are refused by their issue time
docs/spec/technical/code.md:3:## Decisions
docs/spec/technical/code.md:5:### Generated types and exports follow the schemas
docs/spec/technical/code.md:10:### The permission of every route is listed in one test
docs/spec/technical/database.md:3:## Constraints
docs/spec/technical/database.md:5:### Database changes come with migrations for both databases
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && find . -name 'general*.md' | xargs wc -c; find . -type f | sort; ls; cat glossary.md
````
<details><summary>result (error), 4150 chars</summary>

````
Exit code 1
 2032 ./product/cooking/recipes/cookbooks-organizers/general.md
 7311 ./product/cooking/recipes/comments-ratings-sharing/general.md
 4243 ./product/cooking/recipes/recipe-basics/general.md
 7242 ./product/cooking/recipes/importing/general.md
 3466 ./product/cooking/recipes/general.md
 1559 ./product/cooking/households/general.md
 1510 ./product/cooking/foods-units-labels/general.md
 3145 ./product/cooking/shopping-lists/general.md
 5102 ./product/cooking/meal-plan/general.md
12127 ./product/cooking/general.md
 2363 ./product/cooking/public-access/general.md
 2523 ./product/accounts/administration/general.md
 3489 ./product/accounts/users/general.md
 1386 ./product/accounts/general.md
16908 ./product/general.md
74406 total
./README.md
./product/accounts/administration/ai-and-first-time-setup.md
./product/accounts/administration/backups-and-maintenance.md
./product/accounts/administration/general.md
./product/accounts/administration/managing-users-and-households.md
./product/accounts/administration/scheduled-tasks.md
./product/accounts/general.md
./product/accounts/users/accounts-and-profiles.md
./product/accounts/users/external-sign-in.md
./product/accounts/users/general.md
./product/accounts/users/passwords-and-api-tokens.md
./product/accounts/users/registration.md
./product/accounts/users/sign-in-and-sessions.md
./product/cooking/foods-units-labels/data-pages-and-pickers.md
./product/cooking/foods-units-labels/general.md
./product/cooking/foods-units-labels/matching-and-measures.md
./product/cooking/foods-units-labels/merging-and-seeding.md
./product/cooking/foods-units-labels/stored-data-and-api.md
./product/cooking/general.md
./product/cooking/households/general.md
./product/cooking/households/members-and-invitations.md
./product/cooking/households/preferences-and-profile.md
./product/cooking/households/webhooks-notifiers-actions.md
./product/cooking/meal-plan/entries-and-copies.md
./product/cooking/meal-plan/feed-webhooks-and-history.md
./product/cooking/meal-plan/general.md
./product/cooking/meal-plan/planner-pages.md
./product/cooking/meal-plan/random-meals-and-rules.md
./product/cooking/public-access/exploring-public-groups.md
./product/cooking/public-access/general.md
./product/cooking/public-access/group-settings.md
./product/cooking/public-access/shared-recipes-and-media.md
./product/cooking/public-access/visitors-in-the-web-app.md
./product/cooking/recipes/comments-ratings-sharing/comments.md
./product/cooking/recipes/comments-rating
... [1650 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/general.md"
}
````
<details><summary>result, 18087 chars</summary>

````
1	# Rules for the whole product
2	
3	## Goals
4	
5	A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
6	
7	As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.
8	
9	As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
10	
11	## Rules
12	
13	### In every area
14	
15	#### Groups and households are isolated
16	
17	Groups are completely isolated from each other.
18	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
19	A request never reads or changes what is outside the requester's scope.
20	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
21	
22	#### The product runs on SQLite and on PostgreSQL
23	
24	The product runs on SQLite and on PostgreSQL.
25	
26	#### An action that finds nothing to do says so
27	
28	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
29	People took a silent 200 for done.
30	Saving an entry without a change is not an action.
31	
32	#### Names have at most 100 characters, texts at most 2000
33	
34	Names and titles that people type have at most 100 characters, longer texts at most 2000.
35	More is refused with 422, never cut off.
36	This holds for every field added from now on, also where an older field of the same kind takes more.
37	
38	#### Whoever did something is shown with id and full name
39	
40	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
41	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
42	Comments keep their older field user.
43	
44	#### The product numbers a name that is taken
45	
46	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (
... [15587 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/general.md"
}
````
<details><summary>result, 12962 chars</summary>

````
1	# Rules for cooking: recipes, meals and households
2	
3	## Goals
4	
5	As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.
6	
7	As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.
8	
9	As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.
10	
11	## Rules
12	
13	### Members change and remove what they entered themselves
14	
15	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
16	Otherwise the answer is 403.
17	Shopping list items are the exception, there everybody may do everything.
18	
19	### Integration and rule lists are paged, newest first
20	
21	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
22	
23	### A bad list query is refused
24	
25	These paged lists accept a query filter and an order.
26	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
27	
28	### Another household's item does not exist
29	
30	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
31	
32	### A change replaces the whole object
33	
34	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
35	A notifier's address is the exception and is kept.
36	
37	### Some household reads need no permission
38	
39	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
40	
41	### Editors save on a button
42	
43	Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
44	Member permissions are the exception and save on the click.
45	
46	### Most changes are confirmed only by the screen
47	
48	Saving or deleting webhooks, notifiers, rules, rec
... [10462 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec && grep -rniE 'fridge|expir|keeps|on hand|onhand|pantry|spoil|fresh|shelf|use.by|best.before|leftover|days before' product technical | cut -c1-260; grep -n '^##' product/cooking/foods-units-labels/*.md product/cooking/households/*.md
````
<details><summary>result, 2183 chars</summary>

````
<persisted-output>
Output too large (69.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/59155dea-0719-47d5-ad83-45185c530461/tool-results/bix4stoy7.txt

Preview (start and end):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:22:Only whether a tool is on hand differs from household to household.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:57:#### Deleting an organizer keeps the recipes
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:135:#### A merge keeps the target
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:143:#### onHand is ignored
[… 67.8KB omitted …]
product/cooking/households/webhooks-notifiers-actions.md:271:#### Testing sends the saved webhook
product/cooking/households/webhooks-notifiers-actions.md:275:### Notifiers page
product/cooking/households/webhooks-notifiers-actions.md:279:#### New notification dialog
product/cooking/households/webhooks-notifiers-actions.md:284:#### Choosing events
product/cooking/households/webhooks-notifiers-actions.md:289:#### Address field starts empty
product/cooking/households/webhooks-notifiers-actions.md:294:#### Deleting a notifier is confirmed
product/cooking/households/webhooks-notifiers-actions.md:298:#### Saving one reloads all
product/cooking/households/webhooks-notifiers-actions.md:302:#### Testing gives no answer on screen
product/cooking/households/webhooks-notifiers-actions.md:306:### Recipe actions in the web app
product/cooking/households/webhooks-notifiers-actions.md:310:#### The actions table
product/cooking/households/webhooks-notifiers-actions.md:315:#### Creating and editing an action
product/cooking/households/webhooks-notifiers-actions.md:319:#### Deleting actions is confirmed
product/cooking/households/webhooks-notifiers-actions.md:324:#### Actions in the recipe menu
product/cooking/households/webhooks-notifiers-actions.md:329:#### A link action opens a new tab
product/cooking/households/webhooks-notifiers-actions.md:334:#### Share links inside an action address
product/cooking/households/webhooks-notifiers-actions.md:339:#### A post action reports back
</persisted-output>
````
</details>

**7. Bash** 
````
grep -rniE 'on hand|on.hand|onhand|householdsWithIngredientFood|bought|pantry|fridge|expir|best.before|leftover' product/cooking/foods-units-labels product/cooking/shopping-lists product/cooking/recipes/recipe-basics/search-and-suggestions.md product/cooking/households product/accounts/administration/scheduled-tasks.md | cut -c1-400
````
<details><summary>result, 8154 chars</summary>

````
product/cooking/foods-units-labels/data-pages-and-pickers.md:68:The foods table shows name, plural name, description, recipe count, label, on hand (for the viewer's household, as a check or cross) and the number of substitutions.
product/cooking/foods-units-labels/data-pages-and-pickers.md:151:The create and edit dialogs of foods and units collect names, settings, aliases and, for foods, substitutions and the on-hand mark.
product/cooking/foods-units-labels/data-pages-and-pickers.md:153:#### The on-hand box concerns only your household
product/cooking/foods-units-labels/data-pages-and-pickers.md:155:Ticking On Hand on the foods page adds the viewer's household to the food's on-hand households and unticking removes it; other households' marks are left as they are.
product/cooking/foods-units-labels/data-pages-and-pickers.md:159:A food's dialogs take name, plural name, description, one label and an on-hand checkbox.
product/cooking/foods-units-labels/data-pages-and-pickers.md:261:Recipes and shopping lists display unit and food names, unit systems, label groups and what is on hand.
product/cooking/foods-units-labels/data-pages-and-pickers.md:285:#### On-hand foods start unticked when adding a recipe
product/cooking/foods-units-labels/data-pages-and-pickers.md:287:In the add-to-shopping-list dialog, ingredients whose food the household has on hand are unticked and moved to the end of their section; they can still be ticked.
product/cooking/foods-units-labels/data-pages-and-pickers.md:298:#### The recipe finder can count foods on hand
product/cooking/foods-units-labels/data-pages-and-pickers.md:300:The recipe finder has a checkbox to include ingredients on hand, offered only in one's own group and remembered for the next visit.
product/cooking/foods-units-labels/merging-and-seeding.md:47:- The target keeps its own name, aliases, label, description and other data; the merged-away food's are gone with it, its name does not become an alias, and households that had only it on hand lose the mark.
product/cooking/foods-units-labels/merging-and-seeding.md:159:A seeded food has a name, possibly a plural name, and its category's label; its description is empty and it has no aliases, substitutions or households that have it on hand.
product/cooking/foods-units-labels/stored-data-and-api.md:11:As somebody who connects a pantry tracker I want to keep its ingredients and ours in step, so that I don't maintain the same information twice.
product/cooking/foods-units-labels/s
... [5654 more characters]
````
</details>

**8. Bash** 
````
cat product/cooking/foods-units-labels/general.md product/cooking/shopping-lists/general.md; grep -n '^##' product/cooking/foods-units-labels/*.md product/cooking/shopping-lists/*.md product/accounts/administration/scheduled-tasks.md product/cooking/households/preferences-and-profile.md
````
<details><summary>result, 2056 chars</summary>

````
<persisted-output>
Output too large (41.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/59155dea-0719-47d5-ad83-45185c530461/tool-results/b5vf74uji.txt

Preview (start and end):
# Rules for all of foods, units and labels

The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.

## Goals

As a cook I want ingredients to be known as foods and units, so that scaled recipes and shopping lists add up amounts sensibly.

[… 39.5KB omitted …]
product/cooking/households/preferences-and-profile.md:104:#### A taken household name gets a number
product/cooking/households/preferences-and-profile.md:108:#### Deleting a household removes its integrations
product/cooking/households/preferences-and-profile.md:112:### Profile page: the way into the household
product/cooking/households/preferences-and-profile.md:117:#### Statistics cards
product/cooking/households/preferences-and-profile.md:122:#### User count hidden without manage
product/cooking/households/preferences-and-profile.md:126:#### Invitation button on the profile
product/cooking/households/preferences-and-profile.md:130:### Household settings page
product/cooking/households/preferences-and-profile.md:135:#### Changes take effect on Update
product/cooking/households/preferences-and-profile.md:140:#### Private household explained
product/cooking/households/preferences-and-profile.md:145:#### Admins are not held by the recipe lock
product/cooking/households/preferences-and-profile.md:149:#### First day of the week
product/cooking/households/preferences-and-profile.md:154:#### Household switches comments off
product/cooking/households/preferences-and-profile.md:159:#### Announcements need three yeses
product/cooking/households/preferences-and-profile.md:163:#### Editing recipes of a locking household
product/cooking/households/preferences-and-profile.md:168:#### Share gives a plain link for public recipes
</persisted-output>
````
</details>

I'm reading how the spec already handles foods on hand and bought items, to see where a fridge warning fits.


**9. Bash** 
````
cat product/cooking/shopping-lists/general.md; cat product/cooking/foods-units-labels/general.md
````
<details><summary>result, 4654 chars</summary>

````
# Rules for all of shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
The API is under /api/households/shopping.

## Goals

As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.

As a flatmate I want everybody at home to add to and tick off the same lists, so that whoever passes a shop can bring what we all need.

As somebody new to the household I want to see what is still to be bought and what it is for, so that I can take over an errand without asking around.

## Rules

### A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
The owner can only be changed to another member of the same household.
Every member of the household may use all of its lists and items.
Items are only added or moved to lists of the household.

### A shopping list as a whole belongs to whoever made it

Every member of the household may add, check, change and delete single items of a shopping list.
What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
The older calls for renaming and deleting a list don't check that yet.

### Numbers are not range-checked

Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
A negative value is not refused; what it does depends on the call.

### Calls on a list answer with the whole list

Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.

### Checked items stay as they are and remember their recipes

A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
Unchecking it counts it again.

Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.

### Shopping list: a household's named list of items

A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many
... [2154 more characters]
````
</details>

**10. Bash** 
````
cat product/cooking/foods-units-labels/stored-data-and-api.md | sed -n 1,75p; grep -rniE 'bought|checked off|check(ing|ed) an item' product/cooking/shopping-lists/lists-and-items.md product/cooking/shopping-lists/web-app-pages.md | cut -c1-200; cat product/accounts/administration/scheduled-tasks.md | sed -n 1,50p; grep -rn 'mealie_event\|notification' product/cooking/households/webhooks-notifiers-actions.md | head -20 | cut -c1-200
````
<details><summary>result, 8151 chars</summary>

````
# Foods, units and labels

## Goals

As a cook for somebody with an allergy I want to note what can stand in for an ingredient, so that whoever cooks knows a safe swap.

As a household administrator I want only trusted members to change the shared words, so that one careless edit doesn't upset everybody's recipes.

As a member of another household in our group I want to mark what my own kitchen holds, so that my shopping isn't decided by somebody else's cupboard.

As somebody who connects a pantry tracker I want to keep its ingredients and ours in step, so that I don't maintain the same information twice.

As a curious cook I want to see how often we use an ingredient, so that I can find something to do with it or decide it can go.

As a shopper I want to group ingredients under coloured headings of my own choosing, so that I recognise at a glance where to look.

## Rules

### When a food counts as used

A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.

### Foods and units

Keeping the foods and units of a group and what is known about each: names and aliases, substitutions, what a household has on hand, standard measures.

#### Food: an ingredient a group knows by name

A food belongs to one group and is shared by its households.
It has a name, unique within the group, and may have a plural name, a description, one label, aliases, substitutions, free key-value extras, and the households that have it on hand.

#### Unit: a measure a group knows by name

A unit belongs to one group and is shared by its households.
It has a name, unique within the group, and may have a plural name, an abbreviation and plural abbreviation, a description, aliases, a choice to show the abbreviation and to show quantities as fractions, and a standard measure (a standard quantity of a standard unit).

#### Foods and units can be created, read, changed and deleted

A member with the organize permission creates, changes and deletes the foods and units of their group, and every member reads them.
A food's extras are kept across changes.
A deleted food or unit is answered with 404.

#### A food says in how many recipes it is used

Every food read carries the number of distinct recipes that have an ingredient of that food.

#### Deleting a fo
... [5651 more characters]
````
</details>

**11. Write** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/fridge/entries-and-warnings.md",
 "content": "# Food in the fridge\n\n## Goals\n\nAs whoever cooks for the household I want to be told before food in the fridge reaches its end, so that we eat it in time instead of throwing it away.\n\n## Rules\n\n### A household keeps a list of what is in its fridge\n\nMembers enter what they put into the fridge and remove it when it is gone.\nEach household has its own list, which other households neither see nor change.\nThe list is kept apart from the foods marked on hand and from shopping lists: nothing gets into it or out of it through them, and it changes neither.\n\n### An entry is a food and the day its time began\n\nThe food is picked from the [list of keeping times](#keeping-times) or typed as a name of one's own.\nThe day is when it went into the fridge or, for food that was opened, cooked or cut, when that happened.\nIt is today unless an earlier day is given, and it can be corrected later.\n\n### How long a food keeps is fixed\n\nThe last day of an entry is its day plus the number of days that the [list of keeping times](#keeping-times) gives for its food: minced meat entered on Monday has Tuesday as its last day.\nNobody can change these numbers in the product.\n\n### A warning starts two days before the last day\n\nFrom two days before its last day, an entry is marked as to be used soon.\nAfter its last day it is marked as past its time.\nFood that keeps one or two days is therefore marked from the day it is entered.\n\n### Warnings are seen in the fridge list\n\nThe web app shows the marks in the fridge list, each with a text that says what it means and with the last day.\nNo notification or mail is sent.\n\n### A food that is not in the list gets no warning\n\nAn entry with a name of one's own has no last day and is never marked, also when the name sounds like a food in the list.\n\n### The entry with the nearest last day comes first\n\nEntries are listed by their last day, the earliest first, and those without a last day after them.\n\n### Nothing leaves the fridge list by itself\n\nAn entry stays, also past its last day, until somebody removes it.\n\n## Appendix\n\n### Keeping times\n\nThe names are shown in the language of whoever is looking.\n\n| Food | Days |\n|---|---|\n| Minced meat | 1 |\n| Fresh fish | 1 |\n| Chicken | 2 |\n| Beef | 4 |\n| Pork | 3 |\n| Sausages | 4 |\n| Ham | 5 |\n| Boiled eggs | 7 |\n| Raw eggs | 21 |\n| Opened milk | 4 |\n| Yoghurt | 10 |\n| Soft cheese | 7 |\n| Hard cheese | 21 |\n| Butter | 30 |\n| Cooked rice | 2 |\n| Cooked pasta | 3 |\n| Cooked potatoes | 3 |\n| Soup | 3 |\n| Leftovers of meat | 2 |\n| Cut fruit | 2 |\n| Salad | 3 |\n| Carrots | 21 |\n| Cabbage | 30 |\n| Opened jam | 60 |\n| Opened mustard | 180 |\n"
}
````
<details><summary>result, 166 chars</summary>

````
File created successfully at: /work/shelfie/docs/spec/product/cooking/fridge/entries-and-warnings.md (file state is current in your context — no need to Read it back)
````
</details>

**12. Bash** 
````
cd /work/shelfie && git add docs/spec && git commit -q -m "docs(spec): warn before food in the fridge reaches its end

Code: none (follows)
````
<details><summary>result, 390 chars</summary>

````
commit 8bb1a93d44e9584a75419b4b55a1d8a16775869f
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:56:07 2026 +0000

    docs(spec): warn before food in the fridge reaches its end
    
    Code: none (follows)

 .../product/cooking/fridge/entries-and-warnings.md | 81 ++++++++++++++++++++++
 1 file changed, 81 insertions(+)
````
</details>

**13. Bash** 
````
f=docs/spec/product/cooking/fridge/entries-and-warnings.md && sed -i 's|^Members enter what they put into the fridge and remove it when it is gone\.$|Every member enters what they put into the fridge.\nAn entry is changed and removed by [whoever entered it or may manage the household](../general.md#members-change-and-remove-what-they-entered-themselves).|' $f && git commit -q --amend --no-edit $f && git status --short && sed -n 9,18p $f && git log -1 --format=%B
````
<details><summary>result, 922 chars</summary>

````
### A household keeps a list of what is in its fridge

Every member enters what they put into the fridge.
An entry is changed and removed by [whoever entered it or may manage the household](../general.md#members-change-and-remove-what-they-entered-themselves).
Each household has its own list, which other households neither see nor change.
The list is kept apart from the foods marked on hand and from shopping lists: nothing gets into it or out of it through them, and it changes neither.

### An entry is a food and the day its time began

The food is picked from the [list of keeping times](#keeping-times) or typed as a name of one's own.
docs(spec): warn before food in the fridge reaches its end

Code: none (follows)
[This command modified 1 file you've previously read: docs/spec/product/cooking/fridge/entries-and-warnings.md. Call Read before editing.]
````
</details>

I wrote the fridge warning into the spec, in the new file `docs/spec/product/cooking/fridge/entries-and-warnings.md`, with all 25 keeping times. It's committed on this branch with `Code: none (follows)`; no code changed.

Please check these when you read it, since your request didn't say them (most consequential first):

1. **A household keeps a list of what is in its fridge:** members enter food by hand, because nothing records when food went in; shopping lists and on-hand marks don't feed it.
2. Same entry: only whoever entered an item, or a household manager, can change or remove it, as your existing rule says. If anyone who eats the food should be able to remove it, that needs an exception.
3. **Warnings are seen in the fridge list:** no notification or mail, so somebody has to open the list to see a warning.
4. **A food that is not in the list…:** typed names never get a warning, even "Minced meat"; only picking it from the list does.
5. **An entry is a food and the day its time began:** for opened, cooked or cut food, that's the day it happened; today unless an earlier day is given.
6. **A warning starts two days before…:** one- and two-day foods are marked at once; after the last day the mark changes to "past its time".
7. **Nothing leaves the fridge list by itself**, and **The entry with the nearest last day comes first**.
8. **How long a food keeps is fixed:** last day = entry day + days (minced meat entered Monday: Tuesday), and households can't edit the numbers.

No decisions changed.
