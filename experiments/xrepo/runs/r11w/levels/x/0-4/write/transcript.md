# 0-4 / write


**1. Bash** 
````
cd /work/shelfie/docs/spec; cat README.md; find . -type f | sort; cd product/cooking; wc -c shopping-lists/* meal-plan/* foods-units-labels/*
````
<details><summary>result, 9558 chars</summary>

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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
- Change an entry wher
... [7058 more characters]
````
</details>

**2. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/general.md"
}
````
<details><summary>result, 17649 chars</summary>

````
1	# Rules for the whole product
2	
3	## Goals
4	
5	A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
6	
7	## Rules
8	
9	### In every area
10	
11	#### Groups and households are isolated
12	
13	Groups are completely isolated from each other.
14	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
15	A request never reads or changes what is outside the requester's scope.
16	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
17	
18	#### The product runs on SQLite and on PostgreSQL
19	
20	The product runs on SQLite and on PostgreSQL.
21	
22	#### An action that finds nothing to do says so
23	
24	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
25	People took a silent 200 for done.
26	Saving an entry without a change is not an action.
27	
28	#### Names have at most 100 characters, texts at most 2000
29	
30	Names and titles that people type have at most 100 characters, longer texts at most 2000.
31	More is refused with 422, never cut off.
32	This holds for every field added from now on, also where an older field of the same kind takes more.
33	
34	#### Whoever did something is shown with id and full name
35	
36	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
37	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
38	Comments keep their older field user.
39	
40	#### The product numbers a name that is taken
41	
42	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
43	It is never refused for that and never has the same name twice.
44	A name that a person gave is taken as it is.
45	
46	#### What the product picks for removal, it shows first
47	
48	Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
49	Without it, it answers the same as it would with it, and deletes nothing.
50	A person who names one thing and del
... [15149 more characters]
````
</details>

**3. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/general.md"
}
````
<details><summary>result, 12579 chars</summary>

````
1	# Rules for cooking: recipes, meals and households
2	
3	## Goals
4	
5	As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.
6	
7	## Rules
8	
9	### Members change and remove what they entered themselves
10	
11	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
12	Otherwise the answer is 403.
13	Shopping list items are the exception, there everybody may do everything.
14	
15	### Integration and rule lists are paged, newest first
16	
17	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
18	
19	### A bad list query is refused
20	
21	These paged lists accept a query filter and an order.
22	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
23	
24	### Another household's item does not exist
25	
26	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
27	
28	### A change replaces the whole object
29	
30	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
31	A notifier's address is the exception and is kept.
32	
33	### Some household reads need no permission
34	
35	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
36	
37	### Editors save on a button
38	
39	Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
40	Member permissions are the exception and save on the click.
41	
42	### Most changes are confirmed only by the screen
43	
44	Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
45	Only the household preferences report the result of saving.
46	
47	### Lists follow the server after a change
48	
49	After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.
50	
51	### A change never moves an item to another household
52	
53	Changing a webhook
... [10079 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/shopping-lists/general.md"
}
````
<details><summary>result, 3015 chars</summary>

````
1	# Rules for all of shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
4	The API is under /api/households/shopping.
5	
6	## Goals
7	
8	As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.
9	
10	## Rules
11	
12	### A list belongs to the household of its owner, and its items with it
13	
14	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
15	Creating a list makes the requester its owner.
16	The owner can only be changed to another member of the same household.
17	Every member of the household may use all of its lists and items.
18	Items are only added or moved to lists of the household.
19	
20	### A shopping list as a whole belongs to whoever made it
21	
22	Every member of the household may add, check, change and delete single items of a shopping list.
23	What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
24	The older calls for renaming and deleting a list don't check that yet.
25	
26	### Numbers are not range-checked
27	
28	Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
29	A negative value is not refused; what it does depends on the call.
30	
31	### Calls on a list answer with the whole list
32	
33	Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.
34	
35	### Checked items stay as they are and remember their recipes
36	
37	A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
38	Unchecking it counts it again.
39	
40	Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.
41	
42	### Shopping list: a household's named list of items
43	
44	A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many times each, one position per label, and free-form extras.
45	
46	### Shopping list item: one thing to buy
47	
48	An item is on one list.
49	It has a quantity, option
... [515 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/shopping-lists/lists-and-items.md"
}
````
<details><summary>result, 15752 chars</summary>

````
1	# Lists and items
2	
3	## Rules
4	
5	### Unknown item ids are skipped
6	
7	Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
8	Only reading a single item answers 404.
9	
10	### A foreign list refuses the whole request
11	
12	If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
13	
14	### Paged reads of lists and items
15	
16	Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
17	They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.
18	
19	### Extras are replaced as a whole
20	
21	The extras of lists and items are free key-value pairs.
22	A change stores exactly the pairs sent, and a change without extras removes all of them.
23	
24	### New items go to the end of the list
25	
26	Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the items were given; an item merged into an existing one keeps that one's place.
27	People lost new entries in the middle of a list they had sorted.
28	
29	### One call takes at most 100 items
30	
31	Every further call that takes shopping list items takes at most 100 of them; more is refused with 422 and none is processed.
32	A very large paste once left the app hanging in the shop.
33	
34	### Checking says the state it wants
35	
36	Every further call that checks items takes checked as true or false and never flips the current state.
37	Two people tapping the same item unchecked it again.
38	
39	### A moved item arrives as it was
40	
41	Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there.
42	People had to retype details that got lost on the way.
43	
44	### A household has at most 50 shopping lists
45	
46	Whatever is added from now on that would give a household its 51st shopping list answers 409 with a sentence for people in detail.message; the older call for creating a list doesn't check it yet.
47	Forgotten lists made the right one hard to find.
48	
49	### A label order is sent complete
50	
51	Every further way of setting a list's label order takes the ids of all l
... [13252 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/shopping-lists/recipes-on-lists.md"
}
````
<details><summary>result, 6059 chars</summary>

````
1	# Shopping for recipes
2	
3	## Rules
4	
5	### Recipes on lists
6	
7	Putting the ingredients of recipes on a list and taking them off again.
8	
9	#### Adding recipes puts their ingredients on the list
10	
11	Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
12	The request may name the ingredients to add.
13	Any recipe of the group can be added; one of another group is refused with 404.
14	The list records the recipe and adds up the times.
15	
16	#### Foods on hand are left off when a whole recipe is added
17	
18	When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
19	Named ingredients are added regardless.
20	
21	#### A recipe used as an ingredient contributes its own ingredients
22	
23	An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
24	The items record the inner recipe; the list records only the recipe that was added.
25	
26	#### Removing a recipe takes its share off the items
27	
28	Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
29	An item left at 0 with no other recipe, or below 0, is deleted.
30	Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.
31	
32	#### A list shows a recipe while unchecked items draw on it
33	
34	After items change, a recipe that no unchecked item records leaves the list.
35	Unchecking an item brings its recipes back.
36	Deleting a recipe removes its records from lists and items; the items stay.
37	
38	### Adding recipes in detail
39	
40	POST /lists/{id}/recipe turns the ingredients of one or more recipes into items and records the recipes on the list.
41	
42	#### On hand is judged by the list's household
43	
44	Whether a food is on hand is decided by the household of the list, also when the recipe belongs to another household of the group, and for ingredients of recipes used inside it.
45	
46	#### All recipes are checked before adding
47	
48	If one recipe in the request is unknown or of another group, the whole request answers 404 and none of the recipes is added.
49	
50	#### Adding a recipe answers with the list
51	
52	The add call answers
... [3559 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/shopping-lists/web-app-pages.md"
}
````
<details><summary>result, 13337 chars</summary>

````
1	# Shopping pages
2	
3	## Rules
4	
5	### Lists are offered by name, all at once
6	
7	The overview and the Add to List dialog show lists sorted by name ascending, without paging.
8	
9	### Only your own lists unless Show All is ticked
10	
11	Wherever the web app offers lists to choose from on the overview or in the Add to List dialog, it shows only those you own until Show All is ticked.
12	The setting is off by default, shared by both places and remembered in the browser.
13	
14	### Actions on many items or a whole list ask first
15	
16	Checking all, unchecking all, deleting checked items and deleting a list each need confirmation.
17	Deleting a single item does not.
18	
19	### Dragging on touch screens needs a short hold
20	
21	Items and labels are dragged by a handle, and on touch screens it must be held for 250 ms before the drag starts.
22	
23	### Item changes show before they are saved
24	
25	Adding, editing, checking, reordering and deleting items change the page at once; the change is queued in the browser, per list, and sent afterwards.
26	
27	### Shopping lists overview page
28	
29	Signed-in users get a Shopping Lists page, reached from the sidebar, where they open, create, delete and reassign lists.
30	
31	#### Message when there is no list
32	
33	If there is no list to show, the overview says “No Shopping Lists Found”; the Show All checkbox and the create button remain.
34	
35	#### A single list opens directly
36	
37	When exactly one list would be shown, the overview goes straight to it.
38	It stays on the overview if reached through the list page's All Lists button or after Show All has been toggled.
39	
40	#### Creating a list from the overview
41	
42	The create button opens a dialog asking for a name.
43	Surrounding spaces are removed and Create stays disabled while the name is empty; after a successful creation the cards are reloaded.
44	
45	#### Deleting a list asks first
46	
47	The bin button on a list card asks “Are you sure you want to delete this item?” and deletes the list only on confirmation.
48	
49	#### Changing a list's owner
50	
51	The person button on a card opens an Edit User dialog with a choice of the household's members, sorted by full name, with the current owner preselected.
52	Confirming the same owner changes nothing.
53	
54	#### Owner and delete buttons are on every card
55	
56	With Show All ticked, the overview shows the owner and delete buttons on other members' lists too; the page does not hide or disable them by perm
... [10837 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/meal-plan/general.md"
}
````
<details><summary>result, 5047 chars</summary>

````
1	# Rules for the whole meal plan
2	
3	A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.
4	
5	## Goals
6	
7	As a household we want to plan what we cook on which day or week, so that everybody knows what is coming and we can shop for it.
8	
9	## Rules
10	
11	### Another household's plan items do not exist
12	
13	Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.
14	
15	### Changes replace the whole item
16	
17	Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value.
18	An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.
19	
20	### Malformed plan data is refused before anything changes
21	
22	A request with an unknown meal type, an end date that is not 6 days after the date, or a date that cannot be read answers 422 and stores nothing.
23	This holds for adding and changing entries, random picks and reordering.
24	
25	### Plan dates are calendar days without a time zone
26	
27	An entry stores only a date.
28	Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.
29	
30	### Only a person's request puts meals on the plan
31	
32	No scheduled task, import or change of a setting that is added from now on creates a meal plan entry; entries come only from a call that a member makes for this purpose.
33	Meals that nobody had chosen were shopped for and cooked by mistake.
34	
35	### A week entry is shown once
36	
37	Any new view or export of the plan that is laid out by days shows a week entry once, before the first day of its week, and never once on each of its seven days.
38	Seven copies looked like seven meals to cook.
39	
40	### An overview of the plan covers at most 92 days
41	
42	A new call that sums up or exports the plan between two dates covers at most 92 days, both included; a longer stretch is refused with 422.
43	Requests over years of entries stalled small home servers.
44	
45	### Removing and switching off happen at once
46	
47	Removing a meal from either planner page, deleting a plan rule and turning off or resetting the calendar link take effect on the first click, with no confirmation and no undo.
48	
49	### The planned scale goes where the meal go
... [2547 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/meal-plan/entries-and-copies.md"
}
````
<details><summary>result, 10191 chars</summary>

````
1	# Meal plan entries
2	
3	## Rules
4	
5	### Removing an entry leaves the others untouched
6	
7	Deleting an entry does not renumber its list, so the positions of the remaining entries can have gaps.
8	A list is renumbered from 0 when an entry is moved out of it by a change, or when it is reordered.
9	
10	### A person named on an entry is of the household
11	
12	Any new field of an entry that names a person, such as who cooks, takes only the id of a member of the household; any other id answers 404 and nothing is saved.
13	Somebody who never sees the plan would be counted on to cook.
14	
15	### A copied entry starts without marks
16	
17	Whatever is added to an entry that tells what happened to it, such as cooked or confirmed, is not taken over by a copy: the copy starts without it.
18	Otherwise next week's meals looked already done.
19	
20	### A moved user takes their entries along
21	
22	A user moved to another household takes all their entries, past ones included, into that household's plan.
23	
24	### Week entries are opt-in for API clients
25	
26	A client of the entry list gets only day entries unless it asks for week entries, even when its own query filter would match them.
27	
28	Why: Existing API clients expect every entry to be on a specific day.
29	
30	### Planning checks only the recipe's group
31	
32	Adding or changing an entry accepts any recipe of the requester's group, including one of a private household; an unknown recipe or one of another group answers 404.
33	
34	Why: Entries may reference recipes from any household in the group.
35	
36	### Planned entries
37	
38	Add, read, change, order and remove the entries of the plan.
39	
40	#### Adding an entry places it by meal type
41	
42	POST /api/households/mealplans adds an entry of the requester and answers 201.
43	Without a meal type it is a breakfast.
44	It goes into its list after the last entry of the same meal type; if there is none, before the first entry of a later type, else at the end.
45	A recipe of another group answers 404.
46	Subscribers to new meal plan entries are notified.
47	
48	#### Changing an entry; moving it places it anew
49	
50	PUT /api/households/mealplans/{id} changes an entry.
51	If its date changes, or it turns from a day entry into a week entry or back, it is placed in the new list by meal type like a new entry.
52	Otherwise it keeps its position, also when its meal type changes.
53	A recipe of another group answers 404.
54	Subscribers to changed entries are notified
... [7691 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md"
}
````
<details><summary>result, 9045 chars</summary>

````
1	# Plan feed and history
2	
3	## Rules
4	
5	### What acts on the plan
6	
7	#### The calendar feed shows the plan
8	
9	GET /api/households/mealplans/ical/{token} needs no login and returns the household's plan as an iCal calendar: day and week entries dated within the last 90 days or later.
10	Query parameters choose meal types, whether entries without a recipe appear, time zone, language, start time per meal type, duration, and templates for title and description.
11	A day entry whose type has a start time is timed; every other entry is an all-day event.
12	
13	#### The feed is off until a household manager enables it
14	
15	The feed address holds a secret token of the household.
16	There is none until someone with the permission to manage the household creates one; creating again replaces it, deleting disables the feed, and an unknown or old token answers 404.
17	Members can read the token.
18	The household preferences neither show it nor clear it.
19	
20	#### Webhooks send the planned meals
21	
22	An enabled webhook of a household receives, at its scheduled time of day, the household's day entries for the dates since the previous run up to now.
23	Without entries nothing is sent.
24	
25	#### Planned recipes enter the recipe history
26	
27	A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a later date back.
28	A recipe already made today gets nothing more.
29	
30	#### Deleting a recipe or a user removes their entries
31	
32	When a recipe is deleted, the entries that plan it are removed with it.
33	When a user is deleted, the entries they made are removed with them.
34	
35	### Calendar feed in detail
36	
37	The secret feed address returns an iCalendar file whose content and look are set by query parameters.
38	
39	#### The feed is a calendar named after the household
40	
41	The feed is served as text/calendar with the file name mealplan.ics and no-cache, named "Mealie - <household>".
42	It suggests that calendar apps refresh it every hour.
43	
44	#### The feed has no upper date limit
45	
46	The feed holds every entry dated from 90 days before today (UTC) onwards, however far ahead.
47	A week entry counts by its start date.
48	
49	#### The feed can be narrowed by type and recipe
50	
51	types, which may be repeated, limits the feed to those meal types; by default all appear. includeNotes=false leaves out entries without 
... [6545 more characters]
````
</details>

**11. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/meal-plan/planner-pages.md"
}
````
<details><summary>result, 13254 chars</summary>

````
1	# Planner pages
2	
3	## Rules
4	
5	### The planner shows what the server holds
6	
7	After adding, changing, moving, randomizing or removing a meal, the planner reads the shown range again, week meals included, instead of assuming the result.
8	
9	### Failed changes are reported with the server's message
10	
11	When the server refuses a change to the plan, its message is shown as an error, such as "No recipes match your meal plan rules" for a random meal with no candidate.
12	A failed write without a message shows a generic failure notice.
13	
14	### Planner page: the plan over a range of dates
15	
16	Signed-in users open "Meal Planner" in the menu and see their household's plan for a range of dates, with a view page and an edit page, under the page title "Dinner This Week".
17	
18	#### Planner view choices are remembered in the browser
19	
20	The Weeks or Days mode and the default numbers of days and weeks are kept in the browser's local storage.
21	They are not saved on the server, so another browser or device starts from the defaults.
22	
23	#### Weeks and calendars start on the household's first day
24	
25	Week boundaries and calendar columns follow the household's first day of the week, Sunday if none is set.
26	Opening the planner reads the household preference again, so a change made elsewhere takes effect.
27	
28	#### Weeks stand apart from days
29	
30	A week's section spans the full width above its days, with a tinted background and a heading giving its first and last date, and its meals sit side by side.
31	
32	Why: A week spans the full row, so its meals are laid out side by side instead of in one long column, and the tint makes the week read as one block apart from the days.
33	
34	#### Pages show the saved order as it is
35	
36	The planner never re-sorts meals by meal type: what is shown is the order stored for the day or week.
37	
38	Why: Headings must never change the saved meal order.
39	
40	#### Weeks and Days modes
41	
42	A toggle switches between Weeks, the default, and Days.
43	Weeks mode shows whole weeks with a section for each week's meals; Days mode shows any range of days and leaves out meals planned for a week.
44	
45	#### Default range on opening
46	
47	Without dates in the address, Weeks mode shows the current week and Days mode shows today and the 6 days after, with nothing in the past.
48	Switching the mode throws away the chosen range and returns to that mode's default.
49	
50	#### Changing the default range
51	
52	The date 
... [10754 more characters]
````
</details>

**12. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/meal-plan/random-meals-and-rules.md"
}
````
<details><summary>result, 5012 chars</summary>

````
1	# Meal plan rules
2	
3	## Rules
4	
5	### Filling the plan leaves taken meals alone
6	
7	Whatever is added that picks recipes for several meals at once adds nothing where the day already has a day entry of that meal type, and lists these days and meal types in skipped.
8	People found a second dinner beside the one they had agreed on.
9	
10	### Random meals and plan rules
11	
12	The product picks a recipe for the plan, limited by the household's rules.
13	
14	#### A household keeps plan rules
15	
16	Under /api/households/mealplans/rules household members keep rules.
17	A rule limits recipes by a query filter, for one weekday or all days and for one meal type or all types.
18	An invalid query filter is refused.
19	
20	#### A random meal obeys the matching rules
21	
22	POST /api/households/mealplans/random (date, optional endDate, meal type, dinner by default) adds one random recipe that satisfies all of the household's rules for that weekday or all days and that meal type or all types.
23	A week entry matches only rules for all days.
24	Recipes of every household of the group qualify unless a rule limits households.
25	It is added and announced like any new entry.
26	If no recipe matches, the answer is 404 and nothing is added.
27	
28	### Random picks and their rules
29	
30	Plan rules are stored per household and narrow the recipes a random pick may choose from.
31	
32	#### Without rules any recipe can be picked
33	
34	When no rule matches the day and meal type, a random pick chooses among all recipes of the group.
35	
36	#### Random picks may repeat
37	
38	A random pick does not leave out recipes that are already planned or were made recently, unless a rule's filter does.
39	
40	#### A random pick answers 200 with a plain entry
41	
42	The call answers 200, not 201.
43	The entry has the recipe, a scale of 1 and no title or text.
44	
45	#### Rating filters are judged for the requester
46	
47	A rule that filters on user-specific recipe data, such as ratings, is evaluated for the member asking for the pick, so members can get different candidates from the same rules.
48	
49	#### The empty pick says the rules matched nothing
50	
51	The 404 of a random pick without candidates carries the message "No recipes match your rules" in the request's language.
52	
53	#### A rule without limits applies everywhere
54	
55	A new rule defaults to all days, all meal types and an empty filter, which restricts nothing.
56	Creating it answers 201.
57	
58	#### Rules are listed new
... [2512 more characters]
````
</details>

**13. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/foods-units-labels/general.md"
}
````
<details><summary>result, 1263 chars</summary>

````
1	# Rules for all of foods, units and labels
2	
3	The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.
4	
5	## Goals
6	
7	As a cook I want ingredients to be known as foods and units, so that scaled recipes and shopping lists add up amounts sensibly.
8	
9	## Rules
10	
11	### Changing foods, units and labels needs the organize permission
12	
13	Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data.
14	Reading them needs no such permission.
15	This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.
16	
17	### Labels made by the product get the neutral colour
18	
19	A label that the product creates by itself from now on has the colour #959595.
20	Only people choose colours.
21	
22	### Plurals are never guessed
23	
24	The product never makes up a plural name or plural abbreviation by adding letters; it takes it from a person or a language file, and else leaves it empty.
25	Guesses like 'tomatos' showed up on shopping lists.
26	
````
</details>

**14. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md"
}
````
<details><summary>result, 14832 chars</summary>

````
1	# Data pages and pickers
2	
3	## Rules
4	
5	### Data management is only offered to organizers
6	
7	The Data Management menu entry is shown only to users with the organize permission, and anyone else who opens one of its pages is sent to the home page.
8	
9	### Create buttons in pickers are not hidden by permission
10	
11	The pickers in the recipe editor and on shopping lists offer to create a food or unit without checking the organize permission first; for a member without it the server refuses the creation.
12	
13	### Picker search ranks matches the same way
14	
15	The food, unit and label fields of the shopping list item editor and the food and unit fields of the recipe ingredient editor ignore case and accents and match names, plurals, abbreviations and aliases.
16	Exact matches come first, then names starting with the text, then word starts, then other contains-matches, then typo-tolerant ones.
17	
18	### Destructive actions on the data pages ask first
19	
20	Deleting one entry, deleting a selection and deleting unused entries each open a red Confirm dialog, and nothing is removed until it is confirmed.
21	
22	Why: Deletion removes data that recipes and shopping lists may point to.
23	
24	### Aliases and substitutions are saved with the edit
25	
26	The alias and substitution windows only hand their result to the open edit dialog; it is stored when that dialog is confirmed and dropped when it is cancelled.
27	
28	Why: Cancelling an edit should leave the food or unit as it was, including what was changed in its sub-windows.
29	
30	### Data pages for foods, units and labels
31	
32	The Data Management area has a page each for foods, units and labels, chosen from a drop-down at the top, with a table and buttons to create, edit, delete and combine entries.
33	
34	#### The tables sort, search and page
35	
36	The foods, units and labels tables are sorted by name at first, show 15 rows per page and have a search box above them.
37	Every row has Edit and Delete buttons.
38	
39	#### A name is required to save
40	
41	The create and edit dialogs of foods, units and labels cannot be confirmed while the name is empty.
42	
43	#### Columns can be shown or hidden
44	
45	A gear button chooses the columns of each table.
46	The id and date added start hidden, as do a unit's description, standard quantity and standard unit.
47	
48	#### A table can be downloaded as JSON
49	
50	The Download button under the foods, units and labels tables saves the page's entries to a file n
... [12332 more characters]
````
</details>

**15. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/foods-units-labels/matching-and-measures.md"
}
````
<details><summary>result, 3698 chars</summary>

````
1	# Matching and measures
2	
3	## Rules
4	
5	### Matching ignores case and extra spaces
6	
7	Every lookup of a food, unit or alias by written name that is added from now on ignores upper and lower case, leading and trailing spaces and repeated spaces.
8	A stray space used to create a second food.
9	
10	### Free text becomes a food only on an exact match
11	
12	Text typed into the shopping list's add field is taken as an existing food only if it equals that food's name, plural name or an alias, ignoring case, accents and surrounding spaces; close matches are never substituted silently.
13	
14	Why: Typed text must not be turned into a different food without the person choosing it.
15	
16	### Matching written names
17	
18	The product finds the group's food or unit behind a piece of text, for parsing, imports and shopping items.
19	
20	#### Names are matched in a normalized form
21	
22	Matching text to a food or unit ignores accents (letters are transliterated), case, surrounding spaces and punctuation other than quote marks, and compares at most 255 characters.
23	
24	#### How close is close enough depends on the use
25	
26	An exact normalized match wins; otherwise the most similar name is taken only above a similarity threshold, which each use sets for itself.
27	
28	Why: Uses differ in risk: a zip import demands exact matches so that distinct foods or units from another server are not merged.
29	
30	#### Thresholds when parsing ingredients
31	
32	Parsing an ingredient line accepts a food from a similarity of 85 out of 100 and a unit from 70.
33	
34	#### Threshold when labelling shopping items
35	
36	A shopping item's text takes a food's label from a similarity of 80 out of 100 to one of the food's names.
37	
38	#### Zip imports match exactly
39	
40	When a zip import brings a food or unit unknown by id, only an exact normalized name, plural, alias or abbreviation reuses an existing one.
41	
42	#### The oldest entry wins a shared name
43	
44	When several foods, or several units, answer to the same normalized name, plural, abbreviation or alias, matching picks the one created first.
45	
46	#### Rejoining a split name
47	
48	If a parsed unit is unknown and the food is already matched, 'unit food' replaces both only when it matches a known food exactly; if the food is unmatched, an approximate match of the joined name is enough.
49	
50	### Standard measures of units
51	
52	A unit can carry a standard quantity of a standard unit, which the product uses to convert
... [1198 more characters]
````
</details>

**16. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md"
}
````
<details><summary>result, 8114 chars</summary>

````
1	# Merging and seeding
2	
3	## Rules
4	
5	### A merge keeps the old names as aliases
6	
7	Every way of merging foods or units that is added from now on gives the target the name, plural name and aliases of the merged-away entry as aliases, leaving out, ignoring case, those the target already has.
8	Otherwise the next import creates the duplicate again.
9	
10	### A merge fills gaps and overwrites nothing
11	
12	Every further way of merging foods or units takes the description, plural name, label, abbreviation and standard measure from the merged-away entry where the target's field is empty, and never replaces a filled one.
13	People lost what only the duplicate knew.
14	
15	### Volume and weight units are not merged
16	
17	Every further way of merging units answers 422 if one unit's standard measure is a volume and the other's a weight.
18	Otherwise amounts silently come to mean something else.
19	
20	### Seeding only adds
21	
22	Whatever seeding is added from now on creates missing entries and changes no field of an existing food, unit or label, even if the seed file says otherwise.
23	People's own corrections were worth more than the list.
24	
25	### Merging duplicates
26	
27	Turning two foods, two units or two labels into one without losing what pointed at the one that goes.
28	
29	#### Merging foods moves recipes and shopping items to the target
30	
31	Merging one food into another of the same group makes every recipe ingredient and shopping list item of the first one of the second, then deletes the first.
32	
33	- The target keeps its own name, aliases, label, description and other data; the merged-away food's are gone with it, its name does not become an alias, and households that had only it on hand lose the mark.
34	
35	#### Merging foods carries substitutions over to the target
36	
37	Substitutions of the merged-away food, and substitutions of other foods and recipe ingredients that name it, move to the target.
38	One that would make the target replace itself, or list a substitute food twice, is dropped; where the target already has that substitute its own entry stays.
39	Notes without a food are kept.
40	
41	#### Merging units moves recipes and shopping items to the target
42	
43	Merging one unit into another of the same group makes every recipe ingredient and shopping list item of the first use the second, then deletes the first.
44	
45	- The target keeps its own name, aliases and standard measure; the merged-away unit's are gone with it, and it
... [5614 more characters]
````
</details>

**17. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/foods-units-labels/stored-data-and-api.md"
}
````
<details><summary>result, 11339 chars</summary>

````
1	# Foods, units and labels
2	
3	## Rules
4	
5	### When a food counts as used
6	
7	A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
8	The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.
9	
10	### Foods and units
11	
12	Keeping the foods and units of a group and what is known about each: names and aliases, substitutions, what a household has on hand, standard measures.
13	
14	#### Food: an ingredient a group knows by name
15	
16	A food belongs to one group and is shared by its households.
17	It has a name, unique within the group, and may have a plural name, a description, one label, aliases, substitutions, free key-value extras, and the households that have it on hand.
18	
19	#### Unit: a measure a group knows by name
20	
21	A unit belongs to one group and is shared by its households.
22	It has a name, unique within the group, and may have a plural name, an abbreviation and plural abbreviation, a description, aliases, a choice to show the abbreviation and to show quantities as fractions, and a standard measure (a standard quantity of a standard unit).
23	
24	#### Foods and units can be created, read, changed and deleted
25	
26	A member with the organize permission creates, changes and deletes the foods and units of their group, and every member reads them.
27	A food's extras are kept across changes.
28	A deleted food or unit is answered with 404.
29	
30	#### A food says in how many recipes it is used
31	
32	Every food read carries the number of distinct recipes that have an ingredient of that food.
33	
34	#### Deleting a food removes the substitutions that involve it
35	
36	When a food is deleted, its own substitutions go with it, and so does every substitution of another food or of a recipe ingredient that names it as the substitute.
37	
38	#### A food can name what may replace it
39	
40	A food has a list of substitutions, each another food of the group, a free-text note, or both.
41	A substitution holds in one direction only.
42	Empty entries are dropped and a substitute food named twice is kept once, the first time; several notes without a food are all kept.
43	A food cannot substitute itself (422).
44	A substitution naming a food outside the group is dropped whole, note included, and no food is created for it.
45	
46	#### A household marks the foods it has on h
... [8839 more characters]
````
</details>

**18. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/stories.json <<'EOF'
{
  "cooking/shopping-lists/general.md": [
    "As a flatmate I want everybody at home to add to and tick off the same lists, so that whoever passes a shop can bring what we all need.",
    "As somebody new to the household I want to see what is still to be bought and what it is for, so that I can take over an errand without asking around."
  ],
  "cooking/shopping-lists/lists-and-items.md": [
    "As a parent I want the same thing asked for by different people to add up in one place, so that I buy enough of it in one go.",
    "As a shopper I want each shop's list to follow the way I walk through that shop, so that I don't have to go back for something I passed.",
    "As a cook I want to keep separate lists for separate errands, so that the party shopping doesn't get mixed into the everyday shopping.",
    "As a teenager I want to add what has just run out, however I'd describe it, so that it gets bought without my having to remind anybody.",
    "As the one who started a list I want others to fill it but not to throw it away, so that what I set up is still there when I need it.",
    "As somebody who connects a home display I want to hear when a list changes, so that the screen in our kitchen shows what is really still needed."
  ],
  "cooking/shopping-lists/recipes-on-lists.md": [
    "As a cook I want to put everything a dish needs on the list in one step, so that I don't copy ingredients over and forget one.",
    "As a shopper I want what we already have at home to be left off, so that I don't pay for a second jar of something.",
    "As a host I want to shop for a dish several times over, so that there is enough for all my guests.",
    "As a parent whose plans have changed I want to take a dish back off the list without losing what else is needed, so that I don't buy for a meal we won't cook.",
    "As somebody standing in the shop I want to see which dish an item is for, so that I can decide whether something else will do.",
    "As a home baker I want the parts made from their own recipes to be shopped for too, so that I don't find out halfway through that the filling is missing."
  ],
  "cooking/shopping-lists/web-app-pages.md": [
    "As a shopper in a shop with bad reception I want to carry on ticking things off, so that my shopping doesn't stall and nothing I did is lost.",
    "As a parent with a child on one arm I want to tick things off with one quick movement and take back a slip, so that I can shop with a hand full.",
    "As a partner at home I want what I add to reach the person already out shopping, so that they don't have to make a second trip.",
    "As somebody with a very long list I want to find out quickly whether something is already on it, so that I don't add it again or hunt for it by eye.",
    "As a grandparent who prefers paper or a message I want to take the list out of the app, so that I can shop from it in the way I'm used to.",
    "As a cook
... [8293 more characters]
````
<details><summary>result, 706 chars</summary>

````
cooking/shopping-lists/general.md 2 False
cooking/shopping-lists/lists-and-items.md 6 False
cooking/shopping-lists/recipes-on-lists.md 6 False
cooking/shopping-lists/web-app-pages.md 6 False
cooking/meal-plan/general.md 2 True
cooking/meal-plan/entries-and-copies.md 6 False
cooking/meal-plan/feed-webhooks-and-history.md 6 False
cooking/meal-plan/planner-pages.md 6 False
cooking/meal-plan/random-meals-and-rules.md 6 False
cooking/foods-units-labels/general.md 2 False
cooking/foods-units-labels/data-pages-and-pickers.md 6 True
cooking/foods-units-labels/matching-and-measures.md 6 False
cooking/foods-units-labels/merging-and-seeding.md 6 False
cooking/foods-units-labels/stored-data-and-api.md 6 False
````
</details>

**19. Bash** 
````
python3 -I -c "
import json,re
for k,v in json.load(open('/work/handoff/stories.json')).items():
    for s in v:
        if not re.match(r'As an? .+ I want .+, so that .+\.$',s): print(k,'|',s)
"
````
<details><summary>result, 2644 chars</summary>

````
cooking/shopping-lists/general.md | As somebody new to the household I want to see what is still to be bought and what it is for, so that I can take over an errand without asking around.
cooking/shopping-lists/lists-and-items.md | As the one who started a list I want others to fill it but not to throw it away, so that what I set up is still there when I need it.
cooking/shopping-lists/lists-and-items.md | As somebody who connects a home display I want to hear when a list changes, so that the screen in our kitchen shows what is really still needed.
cooking/shopping-lists/recipes-on-lists.md | As somebody standing in the shop I want to see which dish an item is for, so that I can decide whether something else will do.
cooking/shopping-lists/web-app-pages.md | As somebody with a very long list I want to find out quickly whether something is already on it, so that I don't add it again or hunt for it by eye.
cooking/meal-plan/entries-and-copies.md | As somebody who connects a meal assistant I want to read and add to our household's plan, so that meals suggested elsewhere end up where everybody looks.
cooking/meal-plan/feed-webhooks-and-history.md | As somebody who connects a home automation system I want it to be told the day's meals at a time we choose, so that it can remind us before it is too late to start.
cooking/meal-plan/planner-pages.md | As somebody cooking tonight I want to open the planned recipe in the amount we meant to make, so that I don't have to work it out at the stove.
cooking/meal-plan/random-meals-and-rules.md | As somebody setting up our rules I want to know when they leave nothing to choose from, so that I can loosen them.
cooking/foods-units-labels/general.md | As somebody who cooks in another language I want the names of ingredients and measures to be the ones we use, so that the whole family understands recipes and lists.
cooking/foods-units-labels/matching-and-measures.md | As somebody who calls a thing by another name I want my word for it to be understood, so that I can write the way I speak.
cooking/foods-units-labels/matching-and-measures.md | As somebody moving recipes over from another server I want only true equivalents to be joined, so that different ingredients aren't blurred into one.
cooking/foods-units-labels/merging-and-seeding.md | As somebody who has fine-tuned our ingredients I want adding more ready-made ones to leave my work alone, so that I can do it without worry.
cooking/foods-units-labels/stored-data-and-api.md |
... [144 more characters]
````
</details>

I wrote the stories to `/work/handoff/stories.json`. No files in the repository changed.

It has 72 stories:

- **Files other than `general.md`:** six for each of the 11.
- **`general.md` files:** two new ones for each of the three. I read "two more than it has" as two in addition to the existing story, which I didn't repeat in the file. If you meant three per `general.md` including that one, the existing sentence only needs adding.

The `/work/handoff` folder is outside the repository, so you may not be able to open the file from the app.
