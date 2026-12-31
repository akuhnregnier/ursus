# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -8 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7019 chars</summary>

````
On branch change
nothing to commit, working tree clean
825c156 Start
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
ls -R docs/spec && ls docs/spec/product docs/spec/technical && find docs/spec -name '*.md' | xargs grep -nE '^#|shopping|check' -i | head -150; git branch -a
````
<details><summary>result, 20260 chars</summary>

````
docs/spec:
README.md
product
technical

docs/spec/product:
accounts
cooking
general.md

docs/spec/product/accounts:
administration
general.md
users

docs/spec/product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

docs/spec/product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

docs/spec/product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

docs/spec/product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

docs/spec/product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

docs/spec/product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

docs/spec/product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

docs/spec/product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

docs/spec/product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

docs/spec/product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

docs/spec/product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

docs/spec/product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

docs/spec/product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

docs/spec/technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
docs/spec/product:
accounts
cooking
general.md

docs/spec/technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:1:# Organizers: categories, tags and tools
docs/spec/product/cooking/recipes/cookbooks-organizers/categor
... [17760 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && cd product && cat general.md cooking/general.md cooking/shopping-lists/general.md; ls cooking/shopping-lists; wc -c cooking/shopping-lists/*; cat ../glossary.md 2>/dev/null | head -60
````
<details><summary>result, 2096 chars</summary>

````
<persisted-output>
Output too large (31.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/bbb86904-744f-41cd-96a8-11f255b722e1/tool-results/bmkoe8xq1.txt

Preview (start and end):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

[… 29.9KB omitted …]
A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
Unchecking it counts it again.

Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.

### Shopping list: a household's named list of items

A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many times each, one position per label, and free-form extras.

### Shopping list item: one thing to buy

An item is on one list.
It has a quantity, optionally a unit, a food, a note, a label, free-form extras, a checked state and a position.
For each recipe it came from it records the quantity the recipe needs once and how many times it was added.

### Changes to lists and items are announced

Creating, changing (including its label order) and deleting a list send a shopping list event to the household's event notifiers.
Changes of items send a list-updated event per list and kind of change (created, updated, deleted) that names the items.
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md
 3145 cooking/shopping-lists/general.md
15487 cooking/shopping-lists/lists-and-items.md
 6457 cooking/shopping-lists/recipes-on-lists.md
13340 cooking/shopping-lists/web-app-pages.md
38429 total
</persisted-output>
````
</details>

**4. Bash** 
````
cat general.md cooking/general.md cooking/shopping-lists/general.md
````
<details><summary>result, 2098 chars</summary>

````
<persisted-output>
Output too large (31.4KB). Full output saved to: /root/.claude/projects/-work-shelfie/bbb86904-744f-41cd-96a8-11f255b722e1/tool-results/bsgrqhw21.txt

Preview (start and end):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

[… 29.6KB omitted …]
### Calls on a list answer with the whole list

Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.

### Checked items stay as they are and remember their recipes

A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
Unchecking it counts it again.

Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.

### Shopping list: a household's named list of items

A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many times each, one position per label, and free-form extras.

### Shopping list item: one thing to buy

An item is on one list.
It has a quantity, optionally a unit, a food, a note, a label, free-form extras, a checked state and a position.
For each recipe it came from it records the quantity the recipe needs once and how many times it was added.

### Changes to lists and items are announced

Creating, changing (including its label order) and deleting a list send a shopping list event to the household's event notifiers.
Changes of items send a list-updated event per list and kind of change (created, updated, deleted) that names the items.
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/shopping-lists/lists-and-items.md"
}
````
<details><summary>result, 16786 chars</summary>

````
1	# Lists and items
2	
3	## Goals
4	
5	As a parent I want the same thing asked for by different people to add up in one place, so that I buy enough of it in one go.
6	
7	As a shopper I want each shop's list to follow the way I walk through that shop, so that I don't have to go back for something I passed.
8	
9	As a cook I want to keep separate lists for separate errands, so that the party shopping doesn't get mixed into the everyday shopping.
10	
11	As a shopper I want to compare the receipt at home in the evening with what I ticked off, so that I notice when I was charged for too much.
12	
13	As a teenager I want to add what has just run out, however I'd describe it, so that it gets bought without my having to remind anybody.
14	
15	As the one who started a list I want others to fill it but not to throw it away, so that what I set up is still there when I need it.
16	
17	As somebody who connects a home display I want to hear when a list changes, so that the screen in our kitchen shows what is really still needed.
18	
19	## Rules
20	
21	### Unknown item ids are skipped
22	
23	Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
24	Only reading a single item answers 404.
25	
26	### A foreign list refuses the whole request
27	
28	If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
29	
30	### Paged reads of lists and items
31	
32	Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
33	They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.
34	
35	### Extras are replaced as a whole
36	
37	The extras of lists and items are free key-value pairs.
38	A change stores exactly the pairs sent, and a change without extras removes all of them.
39	
40	### New items go to the end of the list
41	
42	Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the items were given; an item merged into an existing one keeps that one's place.
43	People lost new entries in the middle of a list they had sorted.
44	
45	### One call takes at most 100 items
46	
47	Every further call that takes shopping list items takes at most 100 of them; more is refused with 422 and none is processed.
48	A ver
... [14286 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/shopping-lists/web-app-pages.md"
}
````
<details><summary>result, 14408 chars</summary>

````
1	# Shopping pages
2	
3	## Goals
4	
5	As a parent I want nothing to be bought before one of us has looked over the list, so that we don't pay for what a neighbour has given us meanwhile.
6	
7	As a shopper in a shop with bad reception I want to carry on ticking things off, so that my shopping doesn't stall and nothing I did is lost.
8	
9	As a parent with a child on one arm I want to tick things off with one quick movement and take back a slip, so that I can shop with a hand full.
10	
11	As a partner at home I want what I add to reach the person already out shopping, so that they don't have to make a second trip.
12	
13	As somebody with a very long list I want to find out quickly whether something is already on it, so that I don't add it again or hunt for it by eye.
14	
15	As a grandparent who prefers paper or a message I want to take the list out of the app, so that I can shop from it in the way I'm used to.
16	
17	As a cook ticking off ingredients at the counter I want the screen to stay on, so that I don't have to unlock my phone with floury hands.
18	
19	## Rules
20	
21	### Lists are offered by name, all at once
22	
23	The overview and the Add to List dialog show lists sorted by name ascending, without paging.
24	
25	### Only your own lists unless Show All is ticked
26	
27	Wherever the web app offers lists to choose from on the overview or in the Add to List dialog, it shows only those you own until Show All is ticked.
28	The setting is off by default, shared by both places and remembered in the browser.
29	
30	### Actions on many items or a whole list ask first
31	
32	Checking all, unchecking all, deleting checked items and deleting a list each need confirmation.
33	Deleting a single item does not.
34	
35	### Dragging on touch screens needs a short hold
36	
37	Items and labels are dragged by a handle, and on touch screens it must be held for 250 ms before the drag starts.
38	
39	### Item changes show before they are saved
40	
41	Adding, editing, checking, reordering and deleting items change the page at once; the change is queued in the browser, per list, and sent afterwards.
42	
43	### Shopping lists overview page
44	
45	Signed-in users get a Shopping Lists page, reached from the sidebar, where they open, create, delete and reassign lists.
46	
47	#### Message when there is no list
48	
49	If there is no list to show, the overview says “No Shopping Lists Found”; the Show All checkbox and the create button remain.
50	
51	#### A single list opens directly

... [11908 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/shopping-lists/recipes-on-lists.md"
}
````
<details><summary>result, 6913 chars</summary>

````
1	# Shopping for recipes
2	
3	## Goals
4	
5	As a cook I want to put everything a dish needs on the list in one step, so that I don't copy ingredients over and forget one.
6	
7	As a shopper I want what we already have at home to be left off, so that I don't pay for a second jar of something.
8	
9	As a host I want to shop for a dish several times over, so that there is enough for all my guests.
10	
11	As a parent whose plans have changed I want to take a dish back off the list without losing what else is needed, so that I don't buy for a meal we won't cook.
12	
13	As somebody standing in the shop I want to see which dish an item is for, so that I can decide whether something else will do.
14	
15	As a home baker I want the parts made from their own recipes to be shopped for too, so that I don't find out halfway through that the filling is missing.
16	
17	## Rules
18	
19	### Recipes on lists
20	
21	Putting the ingredients of recipes on a list and taking them off again.
22	
23	#### Adding recipes puts their ingredients on the list
24	
25	Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
26	The request may name the ingredients to add.
27	Any recipe of the group can be added; one of another group is refused with 404.
28	The list records the recipe and adds up the times.
29	
30	#### Foods on hand are left off when a whole recipe is added
31	
32	When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
33	Named ingredients are added regardless.
34	
35	#### A recipe used as an ingredient contributes its own ingredients
36	
37	An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
38	The items record the inner recipe; the list records only the recipe that was added.
39	
40	#### Removing a recipe takes its share off the items
41	
42	Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
43	An item left at 0 with no other recipe, or below 0, is deleted.
44	Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.
45	
46	#### A list shows a recipe while unchecked items draw on it
47	
48	After items change, a
... [4413 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec; cat technical/database.md technical/web-app.md technical/stored-data.md; ls; grep -rniE 'checked|shopping' --include=*.md . | grep -v 'product/cooking/shopping-lists'
````
<details><summary>result, 18039 chars</summary>

````
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.
# Web app

## Decisions

### Household preferences are fetched again on entry

The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.

Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.

### The tab opens before share links are made

For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.

Why: A browser can block a window that is opened after waiting.

### Randomize adds the new meal before it removes the old one

The new random entry is created first, so a failure does not lose the current entry.

### Recipe filtering has one list of fields

Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
Why: A field added once shows up everywhere.
# Stored data

## Decisions

### A day of cooking counts as its end

Dates picked for cooking are stored as 23:59:59 local time of that day.

Why: So that the entry comes after the recipe's creation on the same day.

### The household of an entry is not stored on it

An entry stores its group and its user, and counts for whatever household that user is in now.

Why: The plan's household comes from the entry's user.

### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
README.md
product
technical
./product/cooking/recipes/cookbooks-organizers/cookbooks.md:95:The position is not checked, negative numbers included.
./product/cooking/recipes/cookbooks-organizers/cookbooks.md:130:#### Stored filters are not rechecked on reading
./product/cooking/recipes/cookbooks-organizers/cookbooks.md:132:A stored filter is checked when a cookbook is saved, not when the cookbook is listed or opened.
./product/cooking/recipes/comments-ratings-sharing/share-links.md:138:#### The group in a shared page address is not checked
./product/cooking/recipes/recipe-basics/recipe-page.md:177:The menu on a recipe page and on recipe cards offers sharing, downloading, duplicating
... [15539 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie; grep -rniE '\bchecked\b|checked_at|update_at' mealie/db/models/household/shopping_list.py mealie/schema/household/group_shopping_list.py mealie/services/household_services/shopping_lists.py | head -50; ls mealie/services/scheduler/tasks; grep -rn 'checked' frontend/app/composables/shopping-list-page frontend/app/pages/shopping-lists | head -60
````
<details><summary>result, 11027 chars</summary>

````
mealie/db/models/household/shopping_list.py:64:    checked: FilterableColumn[bool | None] = mapped_column(Boolean, default=False)
mealie/schema/household/group_shopping_list.py:59:    checked: bool = False
mealie/services/household_services/shopping_lists.py:61:                item1.checked,
mealie/services/household_services/shopping_lists.py:62:                item2.checked,
mealie/services/household_services/shopping_lists.py:167:            # checked items keep their recipe references so they can be restored if the item is unchecked,
mealie/services/household_services/shopping_lists.py:169:            if item.checked:
mealie/services/household_services/shopping_lists.py:208:                if item.checked or ref.recipe_id not in recipe_ids:
mealie/services/household_services/shopping_lists.py:253:        unchecked_items = [item for item in update_items if not item.checked and item.recipe_references]
mealie/services/household_services/shopping_lists.py:258:        query = PaginationQuery(per_page=-1, query_filter=f"id IN [{item_ids}] AND checked=true")
mealie/services/household_services/shopping_lists.py:322:                    per_page=-1, query_filter=f"shopping_list_id={create_item.shopping_list_id} AND checked=false"
mealie/services/household_services/shopping_lists.py:359:        # Items are household-scoped, but the target list in the body is not, so it is checked separately.
mealie/services/household_services/shopping_lists.py:399:                    per_page=-1, query_filter=f"shopping_list_id={update_item.shopping_list_id} AND checked=false"
mealie/services/household_services/shopping_lists.py:631:            # checked items are left as they are, even if they still reference the recipe
mealie/services/household_services/shopping_lists.py:632:            if item.checked:
__init__.py
create_timeline_events.py
delete_old_checked_shopping_list_items.py
post_webhooks.py
purge_expired_share_tokens.py
purge_group_exports.py
purge_password_reset.py
purge_registration.py
reset_locked_users.py
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-sorting.ts:35:    const checkedItemKey = "__checkedItem";
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-sorting.ts:37:    listItemGroupsMap.set(checkedItemKey, { position: Number.MAX_SAFE_INTEGER, createdAt: "", items: [] });
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-sorting.ts:39:    // group items by checked status, foo
... [8527 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/docs/spec; cat product/general.md
````
<details><summary>result, 16906 chars</summary>

````
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.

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

####
... [14406 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie/docs/spec; cat product/cooking/general.md; cat product/cooking/shopping-lists/general.md
````
<details><summary>result, 15270 chars</summary>

````
# Rules for cooking: recipes, meals and households

## Goals

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.

As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.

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

### Lists follow the
... [12770 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie/docs/spec/product; sed -n 1,75p accounts/administration/scheduled-tasks.md
````
<details><summary>result, 2991 chars</summary>

````
# Recurring work

## Goals

As a shopper I want long-ticked-off things to disappear on their own, so that the list I read in the shop doesn't drag old purchases along.

As a parent who once passed a recipe to somebody outside the family I want that opening to close by itself when its time is up, so that I don't have to remember to shut it.

As somebody who locked themselves out by mistyping I want to be let back in after a while without asking anybody, so that I can cook even when our administrator is away.

As a cook I want what we planned to eat to reach the other services we rely on without anybody sending it, so that reminders at home happen on their own.

As an administrator with little time I want routine tidying to happen at an hour that suits our home, so that it doesn't get in the way of cooking.

As an administrator I want one chore going wrong not to stop the others, so that the installation keeps looking after itself until I get to it.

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

The local daily time is turned into UTC once, at startup, an
... [491 more characters]
````
</details>

**13. Bash** 
````
cd /work/shelfie; cat mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py; sed -n 40,90p mealie/db/models/household/shopping_list.py; grep -n 'update_at\|updated_at' mealie/db/models/_model_base.py; sed -n 85,140p frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-crud.ts
````
<details><summary>result, 7538 chars</summary>

````
from collections.abc import Callable

from pydantic import UUID4

from mealie.db.db_setup import session_context
from mealie.repos.all_repositories import get_repositories
from mealie.routes.households.controller_shopping_lists import publish_list_item_events
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.schema.user.user import DEFAULT_INTEGRATION_ID
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventDocumentDataBase, EventTypes
from mealie.services.household_services.shopping_lists import ShoppingListService

MAX_CHECKED_ITEMS = 100


def _create_publish_event(event_bus_service: EventBusService):
    def publish_event(
        event_type: EventTypes,
        document_data: EventDocumentDataBase,
        group_id: UUID4,
        household_id: UUID4 | None,
        message: str = "",
    ):
        event_bus_service.dispatch(
            integration_id=DEFAULT_INTEGRATION_ID,
            group_id=group_id,
            household_id=household_id,
            event_type=event_type,
            document_data=document_data,
            message=message,
        )

    return publish_event


def _trim_list_items(shopping_list_service: ShoppingListService, shopping_list_id: UUID4, event_publisher: Callable):
    pagination = PaginationQuery(
        page=1,
        per_page=-1,
        query_filter=f'shopping_list_id="{shopping_list_id}" AND checked=true',
        order_by="updated_at",
        order_direction=OrderDirection.desc,
    )
    query = shopping_list_service.list_items.page_all(pagination)
    if len(query.items) <= MAX_CHECKED_ITEMS:
        return

    items_to_delete = query.items[MAX_CHECKED_ITEMS:]
    items_response = shopping_list_service.bulk_delete_items([item.id for item in items_to_delete])
    publish_list_item_events(event_publisher, items_response)


def delete_old_checked_list_items():
    with session_context() as session:
        repos = get_repositories(session)
        groups = repos.groups.page_all(PaginationQuery(page=1, per_page=-1)).items

        for group in groups:
            group_repos = get_repositories(session, group_id=group.id)
            households = group_repos.households.page_all(PaginationQuery(page=1, per_page=-1)).items
            event_bus_service = EventBusService(session=session)
            event_publisher = _create_publish_event(event_bus_service)

            for household 
... [5038 more characters]
````
</details>

I've read the spec. Deleting items after an hour would break the rule that the product only removes things at least 14 days old, so I'll write it as leaving the list page, with the item kept.


**14. Bash** 
````
python3 - <<'EOF'
p='docs/spec/product/cooking/shopping-lists/web-app-pages.md'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep("""## Rules
""","""As a shopper I want what is already ticked off to get out of the way, so that my list isn't cluttered with it.

## Rules
""")
rep("""headed by their count and listed""","""headed by the count of those shown and listed""")
rep("""#### A checked item can only""","""#### A checked item leaves the page after an hour

An hour after an item was checked it disappears from the list's page by itself, also while the page stays open or is offline.
The hour counts from the latest time it was checked, and other changes to the item don't restart it.
The item is not deleted: it stays on the list as a checked item.
In the checked section, Show Older brings these items back until you leave the page, and the section stays as long as there are any.
While they are hidden, the page's counts and search leave them out.

#### A checked item can only""")
rep("""unchecks every checked item, numbering""","""unchecks every checked item shown there, numbering""")
rep("""and removes every checked item on confirmation.""","""and removes every checked item shown there on confirmation.""")
rep("""checked ones included, and stays""","""checked ones included unless [hidden for their age](#a-checked-item-leaves-the-page-after-an-hour), and stays""")
open(p,'w').write(s)
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

## A checked item leaves the page after an hour: hidden or deleted?

The request says such an item disappears from the list. The entry says it is only hidden from the page and can be shown again.
The product today keeps checked items, folded away, and daily deletes those beyond the latest 100 of a list.

- **Hidden** (as written): no other rule has to give way, and the receipt can still be compared in the evening.
- **Deleted:** it can't be shown or unchecked any more, and "What the product picks for removal is at least 14 days old" needs an exception for it.
EOF
grep -n -A25 'Writing Style' CONTRIBUTING.md; git diff --stat; grep -rn -iE 'checked (item|section|ones)' docs/spec/product
````
<details><summary>result, 9789 chars</summary>

````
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
 .../product/cooking/shopping-lists/web-app-pages.md    | 18 ++++++++++++++----
 1 file changed, 14 insertions(+), 4 deletions(-)
docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md:291:Unchecked items appear in collapsible sections headed by label name in the label's colour, items without a label first under No Label and t
... [7289 more characters]
````
</details>

**15. Bash** 
````
sed -i 's/^The hour counts from the latest time it was checked, and other changes to the item don.t restart it\.$/&\nAn item with no recorded time of checking counts from its last change./' docs/spec/product/cooking/shopping-lists/web-app-pages.md && git diff && git add docs/spec && git commit -q -F - <<'EOF'
docs: specify that checked shopping items leave the list page

The list page hides an item one hour after a person checks it.
The product does not delete the item.
docs/spec/open.md asks the owner to choose between hide and delete.

Code: none (follows)
EOF
git status --short; git log --stat -1 | cat
````
<details><summary>result, 4073 chars</summary>

````
diff --git a/docs/spec/product/cooking/shopping-lists/web-app-pages.md b/docs/spec/product/cooking/shopping-lists/web-app-pages.md
index 4e8aec4..3542a9f 100644
--- a/docs/spec/product/cooking/shopping-lists/web-app-pages.md
+++ b/docs/spec/product/cooking/shopping-lists/web-app-pages.md
@@ -16,6 +16,8 @@ As a grandparent who prefers paper or a message I want to take the list out of t
 
 As a cook ticking off ingredients at the counter I want the screen to stay on, so that I don't have to unlock my phone with floury hands.
 
+As a shopper I want what is already ticked off to get out of the way, so that my list isn't cluttered with it.
+
 ## Rules
 
 ### Lists are offered by name, all at once
@@ -100,9 +102,18 @@ The new positions of the unchecked items are saved.
 
 #### Checked items are folded away
 
-Checked items sit in a section below, closed by default, headed by their count and listed with the most recently changed first.
+Checked items sit in a section below, closed by default, headed by the count of those shown and listed with the most recently changed first.
 Each is struck through and shows “Completed on” with the date.
 
+#### A checked item leaves the page after an hour
+
+An hour after an item was checked it disappears from the list's page by itself, also while the page stays open or is offline.
+The hour counts from the latest time it was checked, and other changes to the item don't restart it.
+An item with no recorded time of checking counts from its last change.
+The item is not deleted: it stays on the list as a checked item.
+In the checked section, Show Older brings these items back until you leave the page, and the section stays as long as there are any.
+While they are hidden, the page's counts and search leave them out.
+
 #### A checked item can only be unchecked on its row
 
 A checked item's row has its checkbox but no edit button, drag handle or menu.
@@ -129,11 +140,11 @@ With nothing left to check, the button opens no dialog.
 
 #### Unchecking all items
 
-The checked section's Uncheck All Items button asks for confirmation and then unchecks every checked item, numbering them after the already unchecked ones.
+The checked section's Uncheck All Items button asks for confirmation and then unchecks every checked item shown there, numbering them after the already unchecked ones.
 
 #### Deleting checked items
 
-The checked section's Delete Checked button asks “Are you sure you want to delete all checked items?” and removes every
... [1573 more characters]
````
</details>

I wrote the rule into the spec and committed it on this branch with `Code: none (follows)`. It's in `docs/spec/product/cooking/shopping-lists/web-app-pages.md`, and no code or tests changed.

**One question for you, in `docs/spec/open.md`: should these items be hidden or deleted?** I wrote "hidden". Deleting after an hour would break the rule that the product only picks things at least 14 days old for removal. CI stays red until you answer in that file.

Your request also pulls against an existing goal: comparing the receipt in the evening with what was ticked off. Show Older (below) is there to keep that possible.

What the spec now says that you didn't ask for:

1. **A checked item leaves the page after an hour:** it is only hidden from the web page, stays on the list, and other apps still receive it.
2. **Same entry:** Show Older in the checked section brings hidden items back until you leave the page.
3. **Unchecking all items / Deleting checked items:** both act only on the items shown, so old purchases aren't changed unseen.
4. **Same new entry, and Search only for lists over 20 items:** hidden items are left out of counts and search.
5. **Same new entry:** the hour restarts if you check an item again, but not after other changes; it also runs out offline or with the page open.
6. **Same new entry:** an item with no recorded check time counts from its last change, so older ticks disappear too.
7. **Goals of the shopping pages:** I added one for keeping ticked-off items out of the way.

No decisions changed. The existing daily trim to 100 checked items per list stays as it is.
