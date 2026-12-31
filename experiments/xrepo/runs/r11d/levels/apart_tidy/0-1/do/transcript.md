# 0-1 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -15
````
<details><summary>result, 9775 chars</summary>

````
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `stories/`, under `## Goals` | the owner |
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

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `stories/` has a file for each part of the product, with a heading for each subject. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part. Follow the links that lead to something your change touches.
- Then read **every goal of the whole product**: a change often goes against a need that stands in another part. They are all in `stories/`: read each file there.
- A goal is one sentence, under the heading of its subject. Any othe
... [7275 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/shopping-lists/*.md technical/code.md
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (62.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/53199867-32af-4567-ac2d-1b461b741367/tool-results/ba5489oab.txt

Preview (first 2KB):
# Rules for the whole product

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

#### The product runs on SQLite and on PostgreSQL

The product runs on SQLite and on PostgreSQL.

#### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

#### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

#### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

#### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

#### What the product picks for removal, it shows first

...
</persisted-output>
````
</details>

**3. Bash** 
````
cat stories/general.md stories/accounts/*.md stories/cooking/*.md stories/cooking/recipes/*.md; ls ../spec/glossary.md open.md 2>&1
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
# Stories: administration

## Goals

### All of it

As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.

As an administrator I want to back up and restore the whole installation, so that no data is lost.

As an administrator I want a way back to be secured before anything sweeping changes the whole installation, so that a slip of mine doesn't cost the family its collection.

As somebody who helps relatives with their installation I want its running kept in the hands of those trusted with it, so that a curious family member can't change things for every household by accident.

### AI and first-time setup

As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.

As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.

As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.

As a father I want no company to learn from us what we eat, so that nobody can tell that my daughter is ill.

As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.

As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.

As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.

### Backups and maintenance

As a family's administrator I want to take a copy of everything away from t
... [7540 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/shopping-lists/general.md"
}
````
<details><summary>result, 2865 chars</summary>

````
1	# Rules for all of shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
4	The API is under /api/households/shopping.
5	
6	## Rules
7	
8	### A list belongs to the household of its owner, and its items with it
9	
10	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
11	Creating a list makes the requester its owner.
12	The owner can only be changed to another member of the same household.
13	Every member of the household may use all of its lists and items.
14	Items are only added or moved to lists of the household.
15	
16	### A shopping list as a whole belongs to whoever made it
17	
18	Every member of the household may add, check, change and delete single items of a shopping list.
19	What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
20	The older calls for renaming and deleting a list don't check that yet.
21	
22	### Numbers are not range-checked
23	
24	Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
25	A negative value is not refused; what it does depends on the call.
26	
27	### Calls on a list answer with the whole list
28	
29	Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.
30	
31	### Checked items stay as they are and remember their recipes
32	
33	A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
34	Unchecking it counts it again.
35	
36	Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.
37	
38	### Shopping list: a household's named list of items
39	
40	A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many times each, one position per label, and free-form extras.
41	
42	### Shopping list item: one thing to buy
43	
44	An item is on one list.
45	It has a quantity, optionally a unit, a food, a note, a label, free-form extras, a checked state and a position.
46	For each recipe it came from it records the quantity the re
... [365 more characters]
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

**7. Read** 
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

**8. Bash** 
````
cat stories/cooking/shopping-lists.md
````
<details><summary>result, 3279 chars</summary>

````
# Stories: shopping lists

## Goals

### All of it

As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.

As a flatmate I want everybody at home to add to and tick off the same lists, so that whoever passes a shop can bring what we all need.

As somebody new to the household I want to see what is still to be bought and what it is for, so that I can take over an errand without asking around.

### Lists and items

As a parent I want the same thing asked for by different people to add up in one place, so that I buy enough of it in one go.

As a shopper I want each shop's list to follow the way I walk through that shop, so that I don't have to go back for something I passed.

As a cook I want to keep separate lists for separate errands, so that the party shopping doesn't get mixed into the everyday shopping.

As a shopper I want to compare the receipt at home in the evening with what I ticked off, so that I notice when I was charged for too much.

As a teenager I want to add what has just run out, however I'd describe it, so that it gets bought without my having to remind anybody.

As the one who started a list I want others to fill it but not to throw it away, so that what I set up is still there when I need it.

As somebody who connects a home display I want to hear when a list changes, so that the screen in our kitchen shows what is really still needed.

### Shopping for recipes

As a cook I want to put everything a dish needs on the list in one step, so that I don't copy ingredients over and forget one.

As a shopper I want what we already have at home to be left off, so that I don't pay for a second jar of something.

As a host I want to shop for a dish several times over, so that there is enough for all my guests.

As a parent whose plans have changed I want to take a dish back off the list without losing what else is needed, so that I don't buy for a meal we won't cook.

As somebody standing in the shop I want to see which dish an item is for, so that I can decide whether something else will do.

As a home baker I want the parts made from their own recipes to be shopped for too, so that I don't find out halfway through that the filling is missing.

### Shopping pages

As a parent I want nothing to be bought before one of us has looked over the list, so that we don't pay for what a neighbour has given us meanwhile.

As a shopper in a shop with bad reception I want to carry on ticki
... [779 more characters]
````
</details>

**9. Bash** 
````
cat stories/accounts/*.md | sed -n '/### Recurring/,$p'
````
<details><summary>result, 7122 chars</summary>

````
### Recurring work

As a shopper I want long-ticked-off things to disappear on their own, so that the list I read in the shop doesn't drag old purchases along.

As a parent who once passed a recipe to somebody outside the family I want that opening to close by itself when its time is up, so that I don't have to remember to shut it.

As somebody who locked themselves out by mistyping I want to be let back in after a while without asking anybody, so that I can cook even when our administrator is away.

As a cook I want what we planned to eat to reach the other services we rely on without anybody sending it, so that reminders at home happen on their own.

As an administrator with little time I want routine tidying to happen at an hour that suits our home, so that it doesn't get in the way of cooking.

As an administrator I want one chore going wrong not to stop the others, so that the installation keeps looking after itself until I get to it.
# Stories: accounts

## Goals

### All of it

Whoever runs an installation wants to decide who gets in and what each person may do, so that several people can share it without giving up what is theirs.

As somebody who has been kept out of the family's recipes I want whoever looks after the installation to be able to find out why, so that I get the right help instead of guessing.

As a grandparent I want the product not to bury me in messages when I ask for help again and again, so that my inbox stays clear and I don't wonder which message counts.
# Stories: users

## Goals

### All of it

As a person of a household I want an account of my own, so that I get at our recipes and plans and what I add counts as mine.

As a teenager I want what guards my account to stay unknown even to whoever looks after the installation, so that nobody in the family can pose as me.

As somebody who has connected other gadgets to my account I want none of them to be able to take it over, so that a lost or borrowed gadget doesn't cost me my place in the household.

### Accounts and profiles

As somebody new to the household I want to put my name and face to my account, so that the others recognise who added what.

As a flatmate whose e-mail address has changed I want to update my details myself, so that messages still reach me without my bothering anybody.

As a parent managing our household I want to choose which members may help run it, so that chores are shared without everybody being able to change everything.

As a guest cook who only wa
... [4622 more characters]
````
</details>

**10. Bash** 
````
cat stories/cooking/general.md stories/cooking/foods-units-labels.md stories/cooking/households.md
````
<details><summary>result, 8160 chars</summary>

````
# Stories: cooking

## Goals

### All of it

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.

As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.
# Stories: foods units labels

## Goals

### All of it

As a cook I want ingredients to be known as foods and units, so that scaled recipes and shopping lists add up amounts sensibly.

As a shopper I want the things we buy to be known and sorted the same way for everyone at home, so that lists are easy to read whoever filled them.

As somebody who cooks in another language I want the names of ingredients and measures to be the ones we use, so that the whole family understands recipes and lists.

### Data pages and pickers

As a keeper of our recipe collection I want to look over all our ingredients and tidy many at once, so that housekeeping doesn't take a whole evening.

As a cook writing down a recipe I want to add a missing ingredient as I go, so that I don't lose my place.

As a clumsy typist I want the right ingredient offered even when I misspell it, so that I pick it instead of making another.

As a careful organizer I want to be warned what a deletion would affect, so that I don't leave holes in recipes people rely on.

As a guest cook used to other measures I want to read amounts in the units I know, so that I can follow the family's recipes without converting them.

As a shopper I want to note what we have in the cupboard, so that it is taken into account when I plan what to buy and cook.

### Matching and measures

As a cook pasting in a recipe I want its ingredients recognised as ones we already have, so that I don't end up with near copies.

As somebody who calls a thing by another name I want my word for it to be understood, so that I can write the way I speak.

As a shopper I want amounts given in related measures to be combined, so that I see one total to buy.

As a parent jotting down something specific I want my words kept unless they clearly mean a known ingredient, so that I don't come home with the wrong thing.

As somebody moving recipes over from another server I want only true equivalents to be jo
... [5660 more characters]
````
</details>

**11. Bash** 
````
cat stories/cooking/meal-plan.md stories/cooking/recipes/*.md
````
<details><summary>result, 22790 chars</summary>

````
# Stories: meal plan

## Goals

### All of it

As a household we want to plan what we cook on which day or week, so that everybody knows what is coming and we can shop for it.

As a teenager I want to look up what we are eating and put forward what I'd like, so that I have a say in our meals and aren't surprised at the table.

As a parent I want to decide meals ahead and still change them when life gets in the way, so that the question of dinner doesn't start from nothing every evening.

### Meal plan entries

As a cook I want to plan a meal that is only an idea or a note, such as eating out, so that the plan is complete even without a recipe.

As a parent I want to repeat a stretch of meals that worked well, so that I don't have to enter the same things again.

As a meal prepper I want to plan a dish for the week as a whole, so that I needn't pretend to know which day we'll eat it.

As a flatmate I want to move meals around when our evenings change, so that the plan still matches who is home.

As a host I want to plan a bigger amount for the night we have visitors, so that nobody leaves hungry.

As somebody who connects a meal assistant I want to read and add to our household's plan, so that meals suggested elsewhere end up where everybody looks.

### Plan feed and history

As a busy parent I want our meals to show up in the calendar I already use, so that I see dinner next to the day's appointments.

As a household manager I want to cut off a shared calendar address, so that people who should no longer see what we eat stop seeing it.

As somebody who connects a home automation system I want it to be told the day's meals at a time we choose, so that it can remind us before it is too late to start.

As a cook I want planned dishes to count as cooked without my noting it, so that I can later see when we last had something.

As a flatmate I want to be told when somebody changes the plan, so that I don't shop or cook for a meal that was dropped.

As a grandparent who helps out after school I want the family's meals in my own calendar without signing in, so that I know what to get ready.

### Planner pages

As a cook I want to read what the others said about a dish while I am planning, so that I don't plan what nobody enjoyed.

As a parent I want to see the coming days at a glance, so that I can spot the evenings that still have nothing to eat.

As a cook who has just found a tempting recipe I want to plan it right from where I'm reading, so that I don't forge
... [20290 more characters]
````
</details>

**12. Bash** 
````
cat product/general.md
````
<details><summary>result, 16315 chars</summary>

````
# Rules for the whole product

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

#### The product runs on SQLite and on PostgreSQL

The product runs on SQLite and on PostgreSQL.

#### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

#### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

#### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

#### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

#### What the product picks for removal, it shows first

Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
Without it, it answers the same as it would with it, and deletes nothing.
A person who names one thing and deletes it needs no confirm.

#### What the product picks for removal is at least 14 days old

Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.

#### A day is a date without a time

Every field add
... [13815 more characters]
````
</details>

**13. Bash** 
````
cat product/cooking/general.md technical/code.md; wc -c product/cooking/shopping-lists/*; grep -rniE "check(ed)?[ -](off|items?)|ticked|unchecked|checked" --include=*.md . | grep -v "^./product/cooking/shopping-lists\|^./stories/cooking/shopping"
````
<details><summary>result, 20550 chars</summary>

````
# Rules for cooking: recipes, meals and households

## Rules

### Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

### Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

### A bad list query is refused

These paged lists accept a query filter and an order.
A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

### Another household's item does not exist

Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.

### A change replaces the whole object

PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
A notifier's address is the exception and is kept.

### Some household reads need no permission

Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.

### Editors save on a button

Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
Member permissions are the exception and save on the click.

### Most changes are confirmed only by the screen

Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
Only the household preferences report the result of saving.

### Lists follow the server after a change

After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.

### A change never moves an item to another household

Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids are ignored.

Why: An update must not be able to move a stored item out of the scope of the household that is changing it.

### A planned 
... [18050 more characters]
````
</details>

**14. Bash** 
````
cd /work/shelfie && grep -rniE "checked" mealie/services/household_services mealie/db/models/household/shopping_list.py mealie/schema/household/group_shopping_list.py mealie/services/scheduler mealie/app.py | head -60
````
<details><summary>result, 3592 chars</summary>

````
mealie/services/household_services/shopping_lists.py:61:                item1.checked,
mealie/services/household_services/shopping_lists.py:62:                item2.checked,
mealie/services/household_services/shopping_lists.py:167:            # checked items keep their recipe references so they can be restored if the item is unchecked,
mealie/services/household_services/shopping_lists.py:169:            if item.checked:
mealie/services/household_services/shopping_lists.py:195:        Create or increase the list-level references for these recipes, based on the unchecked items
mealie/services/household_services/shopping_lists.py:208:                if item.checked or ref.recipe_id not in recipe_ids:
mealie/services/household_services/shopping_lists.py:252:        """Get the recipes referenced by items which are being unchecked, grouped by shopping list"""
mealie/services/household_services/shopping_lists.py:253:        unchecked_items = [item for item in update_items if not item.checked and item.recipe_references]
mealie/services/household_services/shopping_lists.py:254:        if not unchecked_items:
mealie/services/household_services/shopping_lists.py:257:        item_ids = ", ".join(f'"{item.id}"' for item in unchecked_items)
mealie/services/household_services/shopping_lists.py:258:        query = PaginationQuery(per_page=-1, query_filter=f"id IN [{item_ids}] AND checked=true")
mealie/services/household_services/shopping_lists.py:259:        checked_item_ids = {item.id for item in self.list_items.page_all(query).items}
mealie/services/household_services/shopping_lists.py:262:        for item in unchecked_items:
mealie/services/household_services/shopping_lists.py:263:            if item.id not in checked_item_ids:
mealie/services/household_services/shopping_lists.py:322:                    per_page=-1, query_filter=f"shopping_list_id={create_item.shopping_list_id} AND checked=false"
mealie/services/household_services/shopping_lists.py:359:        # Items are household-scoped, but the target list in the body is not, so it is checked separately.
mealie/services/household_services/shopping_lists.py:399:                    per_page=-1, query_filter=f"shopping_list_id={update_item.shopping_list_id} AND checked=false"
mealie/services/household_services/shopping_lists.py:631:            # checked items are left as they are, even if they still reference the recipe
mealie/services/household_services/shopping_lists.py:632:            if item.checked:
mealie/db/mode
... [1092 more characters]
````
</details>

**15. Bash** 
````
cd /work/shelfie/docs/spec && cat product/accounts/administration/scheduled-tasks.md product/accounts/administration/general.md product/accounts/general.md; cat technical/database.md technical/stored-data.md technical/web-app.md
````
<details><summary>result, 6612 chars</summary>

````
# Recurring work

## Rules

### Scheduled tasks

Work the application does on a schedule without anybody asking.

#### Tasks run every five minutes, hourly and daily

While the application runs, meal plan webhooks are sent every 5 minutes, lockouts are checked hourly, and clean-ups and the recipe history run daily at DAILY_SCHEDULE_TIME (server local time, 23:45 by default and when not written as "Households":MM).
A task that fails is logged and does not stop the others.

#### A daily task deletes what has expired

Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.

#### A daily task keeps at most 100 checked items per shopping list

Daily, each shopping list with more than 100 checked items loses the checked items changed longest ago.
Unchecked items stay, and the removal is announced like any other.

### Scheduler

The running application starts recurring tasks itself, at fixed intervals and once a day.

#### No task runs at the moment of startup

The five-minute and hourly tasks first run one interval after the application starts, and daily tasks at the next scheduled time.
Runs missed while it was stopped are not made up.

#### Tasks of one interval run one after another

The tasks of an interval run in turn, and the wait for the next run begins when the last one ends, so long runs push later ones back.

#### The daily time is fixed at startup

The local daily time is turned into UTC once, at startup, and then repeats every 24 hours.
After a daylight saving change the daily tasks run an hour off until a restart.

#### An impossible daily time stops the daily tasks

A DAILY_SCHEDULE_TIME that is not two numbers falls back to 23:45.
One made of numbers outside the clock, such as 25:00, is not caught, and no daily task runs.

#### Trimming lists also tidies recipe links

When the daily trim removes checked items, a list also drops references to recipes that none of its items use any more.
# Rules for all of administration

Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
The application also does recurring work on its own.

## Rules

### A backup is made before the installation is overwritten

Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
Administr
... [4112 more characters]
````
</details>

**16. Bash** 
````
cd /work/shelfie && sed -n 100,190p mealie/app.py; cat mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py mealie/services/scheduler/scheduler_service.py; grep -n "update_at\|updated_at" -r mealie/db/models/_model_base.py; grep -rn "checked\|updatedAt\|updateAt" frontend/app/composables/shopping-list-page 2>/dev/null | head -30; grep -rniE "receipt|trip|bought" docs/spec/product | head -20
````
<details><summary>result, 13149 chars</summary>

````
    yield

    logger.info("-----SYSTEM SHUTDOWN----- \n")


app = FastAPI(
    title="Mealie",
    description=description,
    version=APP_VERSION,
    docs_url=settings.DOCS_URL,
    lifespan=lifespan_fn,
)

# Level 9 (Starlette's default) took ~2.5x the CPU of level 6 on recipe list pages for ~4% smaller output
app.add_middleware(GZipMiddleware, minimum_size=1000, compresslevel=6)
app.add_middleware(SessionMiddleware, secret_key=settings.SESSION_SECRET)
app.add_middleware(LocaleContextMiddleware)
app.add_middleware(BodySizeLimitMiddleware, max_body_size=settings.MAX_UPLOAD_SIZE_MB * 1024**2)

if not settings.PRODUCTION:
    allowed_origins = ["http://localhost:3000"]

    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

register_debug_handler(app)


async def start_scheduler():
    SchedulerRegistry.register_daily(
        tasks.purge_expired_tokens,
        tasks.purge_group_registration,
        tasks.purge_password_reset_tokens,
        tasks.purge_group_data_exports,
        tasks.create_mealplan_timeline_events,
        tasks.delete_old_checked_list_items,
    )

    SchedulerRegistry.register_minutely(
        tasks.post_group_webhooks,
    )

    SchedulerRegistry.register_hourly(
        tasks.locked_user_reset,
    )

    SchedulerRegistry.print_jobs()

    await SchedulerService.start()


def api_routers():
    app.include_router(router)
    app.include_router(media_router)
    app.include_router(utility_routes.router)

    if settings.PRODUCTION and not settings.TESTING:
        spa.mount_spa(app)


api_routers()

# fix routes that would get their tags duplicated by use of @controller,
# leading to duplicate definitions in the openapi spec
for route in app.routes:
    if isinstance(route, APIRoute):
        route.tags = list(set(route.tags))


def main():
    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=settings.API_PORT,
        reload=True,
        reload_dirs=["mealie"],
        reload_delay=2,
        log_level="info",
        use_colors=True,
        log_config=None,
        workers=1,
        forwarded_allow_ips="*",
        ws="websockets-sansio",
    )

from collections.abc import Callable

from pydantic import UUID4

from mealie.db.db_setup import session_context
from mealie.repos.all_repositories import get_repositories
from mealie.routes.households.controller_shopping_lists impo
... [10649 more characters]
````
</details>

**17. Bash** 
````
python3 - <<'E'
p='docs/spec/product/cooking/shopping-lists/web-app-pages.md'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep("its checked items, its linked recipes","its [recently checked items](#checked-items-leave-the-page-after-an-hour), its linked recipes")
rep("""Each is struck through and shows “Completed on” with the date.
""","""Each is struck through and shows “Completed on” with the date.

#### Checked items leave the page after an hour

An hour after an item was checked, the list page stops showing it, by itself, also while the page stays open.
The hour starts anew when the item is unchecked and checked again; an item checked before this was introduced counts from its last change.
The item is not deleted: it stays checked on the list, and the API still returns it.
The checked section stays as long as the list has checked items, its count taking only those shown, and offers to show the older ones until you leave the page.
A search finds them too.
Uncheck All Items and Delete Checked still take every checked item, the ones no longer shown included.

Why: What is bought clutters the list, but is still wanted afterwards, for example to compare with the receipt.
""")
open(p,'w').write(s)
p='docs/spec/product/cooking/shopping-lists/lists-and-items.md'
s=open(p).read()
rep("and it stays on the list.\n","and it stays on the list, also once [the list page no longer shows it](web-app-pages.md#checked-items-leave-the-page-after-an-hour).\n")
open(p,'w').write(s)
E
git diff --stat; grep -n -A45 -i "writing style" CONTRIBUTING.md; ls .github docs/spec; grep -rn "open.md\|Code:" .github/workflows | head
````
<details><summary>result, 3993 chars</summary>

````
 docs/spec/product/cooking/shopping-lists/lists-and-items.md |  2 +-
 docs/spec/product/cooking/shopping-lists/web-app-pages.md   | 13 ++++++++++++-
 2 files changed, 13 insertions(+), 2 deletions(-)
20:## Writing Style
21-This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.
22-
23-**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.
24-
25-**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:
26-
27-- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
28-- Use one word for one meaning. Do not vary synonyms for style.
29-- Use active voice only. Do not use passive constructions.
30-- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
31-- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
32-- Put one instruction in each sentence.
33-- Do not use idioms, metaphors, or hedging.
34-- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
35-- Write comments that document what the code does only when the code is not self-documenting.
36-
37-The goal is text that each reviewer can understand in one read.
38-
39-### UI Text
40-New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.
41-
42-- Write what a person would naturally say on that screen. Read the string out loud in context.
43-- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
44-- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
45-- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
46-- Only edit `en-US.json`. All other locales are managed through Crowdin.
47-
48-### Tooltips and Hover
49-Tooltips and controls that only app
... [1493 more characters]
````
</details>

**18. Bash** 
````
f=docs/spec/product/cooking/shopping-lists/web-app-pages.md
sed -i 's/^The hour starts anew when the item is unchecked and checked again; .*$/The hour starts anew when the item is unchecked and checked again./; s/closed by default, headed by their count and listed/closed by default, headed by the count of those shown and listed/; s/, its count taking only those shown, and offers/ and offers/' $f
git diff && git commit -qam "docs(spec): hide checked shopping list items after one hour

The list page stops to show an item one hour after a user checks it.
The product does not delete the item, and the user can show it again.

Code: none (follows)
````
<details><summary>result, 3136 chars</summary>

````
diff --git a/docs/spec/product/cooking/shopping-lists/lists-and-items.md b/docs/spec/product/cooking/shopping-lists/lists-and-items.md
index c1063f2..34308f3 100644
--- a/docs/spec/product/cooking/shopping-lists/lists-and-items.md
+++ b/docs/spec/product/cooking/shopping-lists/lists-and-items.md
@@ -256,7 +256,7 @@ Without a match the call succeeds with empty arrays.
 
 #### Checking off keeps the place
 
-Checking an item off changes neither its position nor its list, and it stays on the list.
+Checking an item off changes neither its position nor its list, and it stays on the list, also once [the list page no longer shows it](web-app-pages.md#checked-items-leave-the-page-after-an-hour).
 A checked item is never merged, so the same thing added again becomes a new item.
 
 #### Unchecking restores the recipe count
diff --git a/docs/spec/product/cooking/shopping-lists/web-app-pages.md b/docs/spec/product/cooking/shopping-lists/web-app-pages.md
index d9216ba..cd10aa7 100644
--- a/docs/spec/product/cooking/shopping-lists/web-app-pages.md
+++ b/docs/spec/product/cooking/shopping-lists/web-app-pages.md
@@ -57,7 +57,7 @@ With Show All ticked, the overview shows the owner and delete buttons on other m
 
 ### A shopping list's page
 
-Each list has its own page for signed-in users, showing its unchecked items by label, its checked items, its linked recipes and actions for the whole list.
+Each list has its own page for signed-in users, showing its unchecked items by label, its [recently checked items](#checked-items-leave-the-page-after-an-hour), its linked recipes and actions for the whole list.
 
 #### List page header
 
@@ -84,9 +84,20 @@ The new positions of the unchecked items are saved.
 
 #### Checked items are folded away
 
-Checked items sit in a section below, closed by default, headed by their count and listed with the most recently changed first.
+Checked items sit in a section below, closed by default, headed by the count of those shown and listed with the most recently changed first.
 Each is struck through and shows “Completed on” with the date.
 
+#### Checked items leave the page after an hour
+
+An hour after an item was checked, the list page stops showing it, by itself, also while the page stays open.
+The hour starts anew when the item is unchecked and checked again.
+The item is not deleted: it stays checked on the list, and the API still returns it.
+The checked section stays as long as the list has checked items and offers to show the older
... [636 more characters]
````
</details>

I wrote the rule into the spec and committed it on this branch with `Code: none (follows)`. No code changed. The new entry is **Checked items leave the page after an hour**, in `docs/spec/product/cooking/shopping-lists/web-app-pages.md`.

**Please check this first:** items leave the list page but are not deleted. Deleting them would break your goal of comparing the receipt in the evening with what was ticked off. If you meant delete, change the entry before the code is written.

What the entry says beyond your request:
- **Checked items leave the page after an hour:** "Delete Checked" and "Uncheck All Items" still act on every checked item, including ones no longer shown.
- **Same entry:** you can show older items again until you leave the page, and search finds them.
- **Same entry:** only the web page hides them; other apps using the API still get them.
- **Same entry:** unchecking and checking again restarts the hour.
- **Checked items are folded away:** the number in the heading counts only the items shown.
- **Unchanged limit:** the daily task still deletes checked items beyond the latest 100 per list, so very large shops lose some.

No decisions changed.
