# 0-1 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head
````
<details><summary>result, 7823 chars</summary>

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
... [5323 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/shopping-lists/*.md
````
<details><summary>result, 2139 chars</summary>

````
<persisted-output>
Output too large (65.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/10e3c902-0773-4627-8398-89eb7c3d7ce0/tool-results/bfy8s47pi.txt

Preview (start and end):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

[… 63.9KB omitted …]
The list page reloads itself, keeps changes that are not yet saved in the browser and sends them later.

#### Message when changes cannot be saved

When saving fails, the page says “Some changes couldn't be saved.
They stay on this device and will be sent again.” once per run of failures.

Why: Unsaved items look saved, so the message is the only sign that they are not.

#### Old queued changes are dropped

If the list on the server was updated more than 5 minutes after this browser's queue was last in step, the queued changes are discarded without a message.

Why: A queue that far behind cannot be applied reliably.

#### The open list refreshes itself

While open, the list is reloaded every 5 seconds.
This pauses after 5 minutes without user activity and while the page is busy, such as during a drag or with Reorder Labels open.

#### Offline banner and limits

Offline, a banner says items can still be added, changed and removed and will sync once back online.
The linked recipes and their plus and minus buttons are disabled.

#### Unsaved changes survive and are retried

Changes that fail to save stay queued in the browser and are laid over the reloaded list, then sent again while that list's page is open: deletions first, then updates, then new items.

#### One rejected item does not block the others

If the server refuses a batch of several items with a 4xx answer other than 401, 408 or 429, they are sent one at a time so that the acceptable ones are saved.
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie && cat docs/spec/technical/{code,web-app,database,stored-data,queries}.md; grep -rniE "check(ed)?[ -]?off|checked|shopping" docs/spec --include=*.md | grep -v "^docs/spec/product/cooking/shopping-lists"
````
<details><summary>result, 19918 chars</summary>

````
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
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
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.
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
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why:
... [17418 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec/product && cat cooking/shopping-lists/general.md cooking/shopping-lists/lists-and-items.md
````
<details><summary>result, 18630 chars</summary>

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
... [16130 more characters]
````
</details>

**5. Bash** 
````
cat cooking/shopping-lists/web-app-pages.md
````
<details><summary>result, 13133 chars</summary>

````
# Shopping pages

## Goals

As a shopper in a shop with bad reception I want to carry on ticking things off, so that my shopping doesn't stall and nothing I did is lost.

As a parent with a child on one arm I want to tick things off with one quick movement and take back a slip, so that I can shop with a hand full.

As a partner at home I want what I add to reach the person already out shopping, so that they don't have to make a second trip.

As somebody with a very long list I want to find out quickly whether something is already on it, so that I don't add it again or hunt for it by eye.

As a grandparent who prefers paper or a message I want to take the list out of the app, so that I can shop from it in the way I'm used to.

As a cook ticking off ingredients at the counter I want the screen to stay on, so that I don't have to unlock my phone with floury hands.

## Rules

### Lists are offered by name, all at once

The overview and the Add to List dialog show lists sorted by name ascending, without paging.

### Only your own lists unless Show All is ticked

Wherever the web app offers lists to choose from on the overview or in the Add to List dialog, it shows only those you own until Show All is ticked.
The setting is off by default, shared by both places and remembered in the browser.

### Actions on many items or a whole list ask first

Checking all, unchecking all, deleting checked items and deleting a list each need confirmation.
Deleting a single item does not.

### Dragging on touch screens needs a short hold

Items and labels are dragged by a handle, and on touch screens it must be held for 250 ms before the drag starts.

### Item changes show before they are saved

Adding, editing, checking, reordering and deleting items change the page at once; the change is queued in the browser, per list, and sent afterwards.

### Shopping lists overview page

Signed-in users get a Shopping Lists page, reached from the sidebar, where they open, create, delete and reassign lists.

#### Message when there is no list

If there is no list to show, the overview says “No Shopping Lists Found”; the Show All checkbox and the create button remain.

#### A single list opens directly

When exactly one list would be shown, the overview goes straight to it.
It stays on the overview if reached through the list page's All Lists button or after Show All has been toggled.

#### Creating a list from the overview

The create button opens a dialog asking for a name.
Surrounding spa
... [10633 more characters]
````
</details>

**6. Bash** 
````
cat cooking/shopping-lists/recipes-on-lists.md; sed -n 1,70p accounts/administration/scheduled-tasks.md; cat general.md | sed -n 1,200p | grep -n -B2 -A8 -iE "announc|delete|twice|halves|hover"; cat cooking/general.md | sed -n 1,30p
````
<details><summary>result, 15452 chars</summary>

````
# Shopping for recipes

## Goals

As a cook I want to put everything a dish needs on the list in one step, so that I don't copy ingredients over and forget one.

As a shopper I want what we already have at home to be left off, so that I don't pay for a second jar of something.

As a host I want to shop for a dish several times over, so that there is enough for all my guests.

As a parent whose plans have changed I want to take a dish back off the list without losing what else is needed, so that I don't buy for a meal we won't cook.

As somebody standing in the shop I want to see which dish an item is for, so that I can decide whether something else will do.

As a home baker I want the parts made from their own recipes to be shopped for too, so that I don't find out halfway through that the filling is missing.

## Rules

### Recipes on lists

Putting the ingredients of recipes on a list and taking them off again.

#### Adding recipes puts their ingredients on the list

Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
The request may name the ingredients to add.
Any recipe of the group can be added; one of another group is refused with 404.
The list records the recipe and adds up the times.

#### Foods on hand are left off when a whole recipe is added

When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
Named ingredients are added regardless.

#### A recipe used as an ingredient contributes its own ingredients

An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
The items record the inner recipe; the list records only the recipe that was added.

#### Removing a recipe takes its share off the items

Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
An item left at 0 with no other recipe, or below 0, is deleted.
Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.

#### A list shows a recipe while unchecked items draw on it

After items change, a recipe that no unchecked item records leaves the list.
Unchecking an item brings its recipes back.
Deleting a recipe removes its recor
... [12952 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie; grep -rnE "checked" mealie/services/household_services/shopping_lists.py mealie/db/models/household/shopping_list.py mealie/services/scheduler/tasks/delete_old_checked_list_items.py mealie/schema/household/group_shopping_list.py; cat mealie/services/scheduler/tasks/delete_old_checked_list_items.py; sed -n 1,80p mealie/db/models/household/shopping_list.py; grep -rn "checked" frontend/app/composables/shopping-list-page | head -50
````
<details><summary>result, 14312 chars</summary>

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
... [11812 more characters]
````
</details>

**8. Bash** 
````
grep -n -A30 "Writing Style" CONTRIBUTING.md; python3 - <<'E'
p='docs/spec/product/cooking/shopping-lists/web-app-pages.md'
s=open(p).read()
old="""Checked items sit in a section below, closed by default, headed by their count and listed with the most recently changed first.
Each is struck through and shows “Completed on” with the date.
"""
new="""Checked items sit in a section below, closed by default, headed by the count of those it shows and listed with the most recently changed first.
Each is struck through and shows “Completed on” with the date.

#### Checked items leave the page after an hour

An hour after an item was last checked, it disappears from the list page by itself, also while the page stays open.
Changing an item that stays checked does not start the hour again.
The item is not deleted: a button in the checked section says how many older items there are and shows them.
Searching finds them too.
Uncheck All Items and Delete Checked still act on every checked item, the older ones included.

Why: What was bought clutters the list, but is still wanted for comparing with the receipt.
"""
assert s.count(old)==1
open(p,'w').write(s.replace(old,new))
E
git diff --stat; wc -c docs/spec/product/cooking/shopping-lists/web-app-pages.md
````
<details><summary>result, 2646 chars</summary>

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
46-- Only edit `en-US.json`. All other locales are managed through Crowdin.
47-
48-### Tooltips and Hover
49-Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.
50-
 docs/spec/product/cooking/shopping-lists/w
... [146 more characters]
````
</details>

**9. Bash** 
````
git diff && git commit -qam "docs(spec): remove checked items from the list page after one hour

The owner wants a shopping list without old checked items.
The spec says that the list page hides an item one hour after the check.
The product does not delete the item.

Code: none (follows)
````
<details><summary>result, 1760 chars</summary>

````
diff --git a/docs/spec/product/cooking/shopping-lists/web-app-pages.md b/docs/spec/product/cooking/shopping-lists/web-app-pages.md
index 20f4849..0b3b60a 100644
--- a/docs/spec/product/cooking/shopping-lists/web-app-pages.md
+++ b/docs/spec/product/cooking/shopping-lists/web-app-pages.md
@@ -98,9 +98,19 @@ The new positions of the unchecked items are saved.
 
 #### Checked items are folded away
 
-Checked items sit in a section below, closed by default, headed by their count and listed with the most recently changed first.
+Checked items sit in a section below, closed by default, headed by the count of those it shows and listed with the most recently changed first.
 Each is struck through and shows “Completed on” with the date.
 
+#### Checked items leave the page after an hour
+
+An hour after an item was last checked, it disappears from the list page by itself, also while the page stays open.
+Changing an item that stays checked does not start the hour again.
+The item is not deleted: a button in the checked section says how many older items there are and shows them.
+Searching finds them too.
+Uncheck All Items and Delete Checked still act on every checked item, the older ones included.
+
+Why: What was bought clutters the list, but is still wanted for comparing with the receipt.
+
 #### A checked item can only be unchecked on its row
 
 A checked item's row has its checkbox but no edit button, drag handle or menu.
docs(spec): remove checked items from the list page after one hour

The owner wants a shopping list without old checked items.
The spec says that the list page hides an item one hour after the check.
The product does not delete the item.

Code: none (follows)
````
</details>

I've committed the spec change and I'm now writing up what you should check.

The spec now says that checked items leave the list page an hour after checking. It's committed on this branch with `Code: none (follows)`; no code changed. Beyond your request, please check these:

1. **Checked items leave the page after an hour:** items are hidden, not deleted, because you want to compare receipts and automatic deletion can't touch anything under 14 days old.
2. Same entry: a button in the checked section says how many older items there are and shows them; search finds them too.
3. Same entry: **Uncheck All Items** and **Delete Checked** still include the hidden items, so Uncheck All can bring back old purchases.
4. Same entry: the hour counts from the last check, and editing a still-checked item doesn't restart it.
5. Same entry: only the web app's list page hides them; the API still returns every item.
6. **Checked items are folded away:** the section's heading now counts only the items it shows.

No decisions changed. If you meant the items should really be deleted, say so: the 14-day rule and the receipt goal would have to change too.
