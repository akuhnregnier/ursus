# 1-1 / audit


**1. Skill** 
````
{
 "skill": "ursus-audit"
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-audit
````
</details>

**2. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -30 && git branch -a
````
<details><summary>result, 8713 chars</summary>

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
... [6213 more characters]
````
</details>

**3. Bash** 
````
git log --format='%h %ad %an | %s%n%b' --date=iso | head -150; git log --all --oneline | grep -i audit; git remote -v
````
<details><summary>result, 3932 chars</summary>

````
16ee9a4 2026-12-30 16:51:32 +0000 Dev | Name the lifetime of reset tokens
Spec: none (refactoring)

7263f14 2026-12-30 16:51:32 +0000 Dev | Create the reset token in one statement
Spec: none (refactoring)

e02a54b 2026-12-30 16:51:32 +0000 Dev | Let the date do the arithmetic in the share dialog
Spec: none (refactoring)

cc33c0b 2026-12-30 16:51:32 +0000 Dev | Return early when an API token can not be deleted
Spec: none (refactoring)

0df324e 2026-12-30 16:51:32 +0000 Dev | Split the trimming of checked shopping list items
Spec: none (refactoring)

1d8f3b4 2026-12-30 16:51:32 +0000 Dev | Count purged exports without a counter
Spec: none (refactoring)

13cc614 2026-12-30 16:50:51 +0000 Dev | feat: checking a shopping list item marks its food as on hand
Checking an item, or adding it as checked, puts its food on hand for the household.
An item that stays checked marks nothing unless it gets another food.
Every household member may now finish a shopping trip.
Foods of other groups are no longer marked, which finishing did not prevent before.

5dfc2bd 2026-12-30 16:46:18 +0000 Dev | fix: keep the favourite mark when a rating is set
A request that leaves the mark out had started to remove it, so clicking
stars on a favourite recipe took its heart away. The owner answered that
a heart is only ever taken away by the person tapping it. That answer is
now a rule in the spec, and the question is removed.

129c5a4 2026-12-30 16:44:40 +0000 Dev | Answer

3333e77 2026-12-30 16:44:19 +0000 Dev | docs(spec): ask whether setting a rating keeps the favourite mark
The code removes the mark when a request leaves it out, which the spec
rules out. Code and spec are left as they are until the owner answers.

Code: none (question for the owner)

bf369a7 2026-12-30 16:44:19 +0000 Dev | docs(spec): invitations are removed after 7 days
Follows the change that keeps unused invitations for a week. Adds a test
for the clean-up and fixes the formatting of the task.

7dd458a 2026-12-30 16:42:45 +0000 Dev | Set rating and favorite the same way for new and existing entries

25ad021 2026-12-30 16:42:45 +0000 Dev | Keep unused invitations for a week instead of four days

b90bb4a 2026-12-30 16:42:30 +0000 Dev | feat: copy a cookbook into your own household
POS
... [1432 more characters]
````
</details>

**4. Bash** 
````
git diff --stat 3bb51e6..HEAD; git show 16ee9a4 7263f14 e02a54b cc33c0b 0df324e 1d8f3b4
````
<details><summary>result, 9965 chars</summary>

````
 .../accounts/administration/scheduled-tasks.md     |   2 +-
 docs/spec/product/accounts/users/registration.md   |   2 +-
 docs/spec/product/cooking/general.md               |   5 +-
 .../ratings-and-favourites.md                      |   5 +
 .../recipes/cookbooks-organizers/cookbooks.md      |  10 +
 .../spec/product/cooking/shopping-lists/general.md |   3 +-
 docs/spec/product/cooking/shopping-lists/trips.md  |  28 +++
 docs/spec/technical/stored-data.md                 |  13 +
 .../components/Domain/Recipe/RecipeDialogShare.vue |   5 +-
 frontend/app/lib/api/types/household.ts            |  14 ++
 ...-26-00.00.00_d01fac502ef0_add_shopping_trips.py | 111 ++++++++
 ...00.00.00_7c1e4b9a2f35_add_cookbook_copy_keys.py |  43 ++++
 mealie/db/models/household/__init__.py             |   7 +-
 mealie/db/models/household/cookbook.py             |  15 ++
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  65 +++++
 mealie/lang/messages/en-US.json                    |   8 +-
 mealie/repos/repository_factory.py                 |  13 +
 mealie/routes/_base/permissions.py                 |  14 +-
 mealie/routes/households/__init__.py               |   1 +
 mealie/routes/households/controller_cookbooks.py   |  30 ++-
 .../routes/households/controller_shopping_lists.py |  29 ++-
 mealie/routes/users/api_tokens.py                  |   8 +-
 mealie/schema/cookbook/__init__.py                 |  11 +-
 mealie/schema/cookbook/cookbook.py                 |   5 +
 mealie/schema/household/__init__.py                |   5 +
 mealie/schema/household/group_shopping_trip.py     |  37 +++
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 mealie/services/household_services/cookbooks.py    | 170 +++++++++++++
 .../services/household_services/shopping_lists.py  | 188 +++++++++++++-
 .../delete_old_checked_shopping_list_items.py      |  15 +-
 .../scheduler/tasks/purge_group_exports.py         |   4 +-
 .../scheduler/tasks/purge_password_reset.py        |   3 +-
 .../services/scheduler/tasks/purge_registration.py |   6 +-
 .../user_services/password_reset_service.py        |   8 +-
 tests/integration_tests/test_route_permissions.py  |  10 +-
 .../user_household_tests/test_cookbook_copy.py     | 241 ++++++++++++++++++
 .../test_shopping_checked_on_hand.py               | 128 ++++++++++
 .../user_household_tests/test_shopping_trips.py    | 280 +++++++++++++++++++++
 .../scheduler/tasks/test_purge_registration.py  
... [7465 more characters]
````
</details>

**5. Bash** 
````
git show 13cc614 5dfc2bd 129c5a4 3333e77
````
<details><summary>result, 22238 chars</summary>

````
commit 13cc6145bb1c19812267af11e5860fe545863995
Author: Dev <dev@localhost>
Date:   Wed Dec 30 16:50:51 2026 +0000

    feat: checking a shopping list item marks its food as on hand
    
    Checking an item, or adding it as checked, puts its food on hand for the household.
    An item that stays checked marks nothing unless it gets another food.
    Every household member may now finish a shopping trip.
    Foods of other groups are no longer marked, which finishing did not prevent before.

diff --git a/docs/spec/product/cooking/general.md b/docs/spec/product/cooking/general.md
index 581bf69..034e589 100644
--- a/docs/spec/product/cooking/general.md
+++ b/docs/spec/product/cooking/general.md
@@ -128,7 +128,10 @@ Connected systems kept showing tags and labels that no longer existed.
 ### What was bought is on hand
 
 As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
-Checking an item is not yet buying it.
+Checking an item on a shopping list is buying it: its food is on hand at once, whichever call checks it, also one that adds the item as already checked.
+Unchecking leaves what is on hand as it is.
+An item that stays checked is not bought again by a later change, unless that change gives it another food.
+Finishing a shopping trip marks the foods of its items once more.
 
 ### Computed amounts have at most three decimal places
 
diff --git a/docs/spec/product/cooking/shopping-lists/general.md b/docs/spec/product/cooking/shopping-lists/general.md
index eff1b50..1fb53df 100644
--- a/docs/spec/product/cooking/shopping-lists/general.md
+++ b/docs/spec/product/cooking/shopping-lists/general.md
@@ -20,7 +20,8 @@ Items are only added or moved to lists of the household.
 ### A shopping list as a whole belongs to whoever made it
 
 Every member of the household may add, check, change and delete single items of a shopping list.
-What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
+Finishing a shopping trip is open to every member too, whoever made the list.
+Whatever else is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
 The older calls for renaming and deleting a list don't check that yet.
 
 ### Numbers are not range-c
... [19738 more characters]
````
</details>

**6. Bash** 
````
git show bf369a7 7dd458a 25ad021 551c957
````
<details><summary>result, 7374 chars</summary>

````
commit bf369a730268a6f14c6798796ca078c70ee5592a
Author: Dev <dev@localhost>
Date:   Wed Dec 30 16:44:19 2026 +0000

    docs(spec): invitations are removed after 7 days
    
    Follows the change that keeps unused invitations for a week. Adds a test
    for the clean-up and fixes the formatting of the task.

diff --git a/docs/spec/product/accounts/administration/scheduled-tasks.md b/docs/spec/product/accounts/administration/scheduled-tasks.md
index 73b4a8c..3c68c88 100644
--- a/docs/spec/product/accounts/administration/scheduled-tasks.md
+++ b/docs/spec/product/accounts/administration/scheduled-tasks.md
@@ -13,7 +13,7 @@ A task that fails is logged and does not stop the others.
 
 #### A daily task deletes what has expired
 
-Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.
+Daily, expired recipe share links, expired group data exports with their files, invitations older than 7 days and password reset tokens older than their lifetime are deleted.
 
 #### A daily task keeps at most 100 checked items per shopping list
 
diff --git a/docs/spec/product/accounts/users/registration.md b/docs/spec/product/accounts/users/registration.md
index ed691ad..019bb74 100644
--- a/docs/spec/product/accounts/users/registration.md
+++ b/docs/spec/product/accounts/users/registration.md
@@ -24,7 +24,7 @@ Example foods and units in the chosen language are added on request.
 A user with the invite permission creates an invitation for a number of uses, for their own household; only an administrator may choose another one, and only administrators list invitations.
 It can be mailed as a registration link.
 Registering with it works while open sign-up is off, puts the new user into its group and household without any permissions, and uses it once; a used-up or unknown token answers 400.
-Invitations older than 4 days are removed daily.
+Invitations older than 7 days are removed daily.
 With ALLOW_PASSWORD_LOGIN off, none can be created or mailed.
 
 ### Registration and first-start calls
diff --git a/mealie/services/scheduler/tasks/purge_registration.py b/mealie/services/scheduler/tasks/purge_registration.py
index f1d38e1..0c15442 100644
--- a/mealie/services/scheduler/tasks/purge_registration.py
+++ b/mealie/services/scheduler/tasks/purge_registration.py
@@ -8,6 +8,7 @@ from mealie.db.model
... [4874 more characters]
````
</details>

**7. Bash** 
````
git show b90bb4a -- . ':!tests'
````
<details><summary>result, 22054 chars</summary>

````
commit b90bb4a7727a19ad1dd4a33e9234b2abae8f22fa
Author: Dev <dev@localhost>
Date:   Wed Dec 30 16:42:30 2026 +0000

    feat: copy a cookbook into your own household
    
    POST /households/cookbooks/{id}/copy makes a copy of a cookbook of the group.
    
    The call obeys the general rules of the spec:
    - It needs the permission canOrganize, and the 403 names it.
    - A cookbook of another private household gives 404.
    - It answers 409 when the household already has 30 cookbooks.
    - The copy is not public and goes to the end of the list.
    - The product numbers the name if the household already has it.
    - It accepts an Idempotency-Key header.
    
    A stored filter that does not work gives 422.
    
    The database migration adds one table.
    This commit does not include the TypeScript types. The generator needs the frontend dependencies.

diff --git a/docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md b/docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
index b4f5575..30f5d30 100644
--- a/docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
+++ b/docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
@@ -65,6 +65,7 @@ GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook wit
 POST /api/households/cookbooks/{id}/copy makes a copy in the requester's own household, of one of its cookbooks or of one that another household in the group has.
 The body may have a name for the copy; without one it is named after the original.
 Description and filter are taken over.
+A stored filter that no longer works on recipes is not copied: 422.
 It answers 201 with the new cookbook in the usual shape.
 The original stays as it is, and later changes to one don't touch the other.
 A cookbook that doesn't exist or belongs to another group gives 404.
diff --git a/docs/spec/technical/stored-data.md b/docs/spec/technical/stored-data.md
index 1f88416..e30c08a 100644
--- a/docs/spec/technical/stored-data.md
+++ b/docs/spec/technical/stored-data.md
@@ -26,8 +26,9 @@ A trip stores the list's name, the item texts and the full name of who finished
 
 Why: All of them can be renamed or deleted, and the trip has to read as on its day.
 
-### A finish remembers its key with the trip
+### An Idempotency-Key is remembered with what it did
 
-The Idempotency-Key of a finish request is stored, hashed, in the database, in
... [19554 more characters]
````
</details>

**8. Bash** 
````
git show 03df834 -- . ':!tests'
````
<details><summary>result, 2162 chars</summary>

````
<persisted-output>
Output too large (31.4KB). Full output saved to: /root/.claude/projects/-work-mealie/e4e6278f-eab4-4998-bc6d-0396db50198b/tool-results/bfjzgt95p.txt

Preview (start and end):
commit 03df8342e95e28b27c6e141ac0939abd94968158
Author: Dev <dev@localhost>
Date:   Wed Dec 30 16:37:38 2026 +0000

    feat: finish a shopping trip and keep what was bought
    
    POST /households/shopping/lists/{id}/finish removes the checked items of a list and stores them as a trip.
    GET /households/shopping/trips returns the trips of the household, the latest first.
    
    The finish call obeys the general rules of the spec:
[… 29.5KB omitted …]
+                )
+            )
+
+        # what was bought is on hand
+        household = session.get_one(Household, self.repos.household_id)
+        for food in {item.food for item in items if item.food}:
+            if household not in food.households_with_ingredient_food:
+                food.households_with_ingredient_food.append(household)
+
+        for item in items:
+            session.delete(item)
+        session.flush()
+
+        # a list only shows a recipe while unchecked items draw on it
+        remaining_recipe_ids = (
+            select(ShoppingListItemRecipeReference.recipe_id)
+            .join(ShoppingListItem)
+            .where(
+                ShoppingListItem.shopping_list_id == list_id,
+                ShoppingListItem.checked.is_not(True),
+                ShoppingListItemRecipeReference.recipe_id.is_not(None),
+            )
+        )
+        recipe_ids_to_keep = set(session.execute(remaining_recipe_ids).scalars())
+        list_model = session.get_one(ShoppingList, list_id)
+        for ref in list(list_model.recipe_references):
+            if ref.recipe_id not in recipe_ids_to_keep:
+                list_model.recipe_references.remove(ref)
+
+        session.commit()
+        trip = cast(ShoppingTripOut, self.repos.shopping_trips.get_one(trip_model.id))
+        return trip, ShoppingListItemsCollectionOut(deleted_items=items_out)
+
     def get_shopping_list_items_from_recipe(
         self,
         list_id: UUID4,
</persisted-output>
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/e4e6278f-eab4-4998-bc6d-0396db50198b/tool-results/bfjzgt95p.txt"
}
````
<details><summary>result, 34940 chars</summary>

````
1	commit 03df8342e95e28b27c6e141ac0939abd94968158
2	Author: Dev <dev@localhost>
3	Date:   Wed Dec 30 16:37:38 2026 +0000
4	
5	    feat: finish a shopping trip and keep what was bought
6	    
7	    POST /households/shopping/lists/{id}/finish removes the checked items of a list and stores them as a trip.
8	    GET /households/shopping/trips returns the trips of the household, the latest first.
9	    
10	    The finish call obeys the general rules of the spec:
11	    - Only the list owner or a household manager can use it.
12	    - It answers 409 when no item is checked.
13	    - It accepts an Idempotency-Key header.
14	    - It marks the bought foods as on hand.
15	    
16	    The database migration adds three tables.
17	    
18	    Co-Authored-By: <model> <noreply@anthropic.com>
19	
20	diff --git a/docs/spec/product/cooking/shopping-lists/trips.md b/docs/spec/product/cooking/shopping-lists/trips.md
21	new file mode 100644
22	index 0000000..6ac15e1
23	--- /dev/null
24	+++ b/docs/spec/product/cooking/shopping-lists/trips.md
25	@@ -0,0 +1,28 @@
26	+# Shopping trips
27	+
28	+## Goals
29	+
30	+As a shopper I want to look up what my household bought, after the checked items are gone from the list.
31	+
32	+## Rules
33	+
34	+### Finishing a trip takes the checked items off the list
35	+
36	+POST /lists/{id}/finish removes all checked items of the list and keeps them as one trip of the household.
37	+The other items stay as they are.
38	+It answers 200 with the trip, and 404 for a list that does not exist or is another household's.
39	+
40	+### A trip says what was bought, when and by whom
41	+
42	+A trip has an id, listName, finishedAt, createdBy (who finished it) and items.
43	+items holds one entry per item with its text as it was shown on the list, in the list's order.
44	+
45	+### A trip keeps the wording of its day
46	+
47	+Renaming or deleting the list, a food, a unit or the person who finished changes nothing in a trip.
48	+A trip stays with its household, also when that person moves to another one, and is deleted only with the household.
49	+
50	+### Past trips are listed latest first
51	+
52	+GET /trips returns the household's trips in items, the latest first.
53	+It is paged, filtered and ordered like the reads of lists and items.
54	diff --git a/docs/spec/technical/stored-data.md b/docs/spec/technical/stored-data.md
55	index 4f3e2f0..1f88416 100644
56	--- a/docs/spec/technical/stored-data.md
57	+++ b/docs/spec/technical/stored-data.md
58	@@ -1
... [32440 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/docs/spec && cat product/general.md product/cooking/general.md
````
<details><summary>result, 28575 chars</summary>

````
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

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

Where the product and not a person picks what is 
... [26075 more characters]
````
</details>

**11. Bash** 
````
cat product/cooking/shopping-lists/{general,trips}.md product/cooking/recipes/cookbooks-organizers/{general,cookbooks}.md product/cooking/recipes/general.md
````
<details><summary>result, 18120 chars</summary>

````
# Rules for all of shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
The API is under /api/households/shopping.

## Goals

As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.

## Rules

### A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
The owner can only be changed to another member of the same household.
Every member of the household may use all of its lists and items.
Items are only added or moved to lists of the household.

### A shopping list as a whole belongs to whoever made it

Every member of the household may add, check, change and delete single items of a shopping list.
Finishing a shopping trip is open to every member too, whoever made the list.
Whatever else is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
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

A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many times each, one position per label, and free-form extras.

### Shopping list item: one thing to buy

An item is on one list.
It has a quantity, optionally a unit, a food, a note, a label, free-form ext
... [15620 more characters]
````
</details>

**12. Bash** 
````
cat technical/stored-data.md technical/code.md technical/database.md technical/sign-in.md; cat product/accounts/general.md product/accounts/users/general.md
````
<details><summary>result, 7176 chars</summary>

````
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

### A shopping trip is a copy

A trip stores the list's name, the item texts and the full name of who finished as text, without reference to the list, the items or the user.

Why: All of them can be renamed or deleted, and the trip has to read as on its day.

### An Idempotency-Key is remembered with what it did

The Idempotency-Key of a shopping trip finish or a cookbook copy is stored, hashed, in the database, in the same transaction as what the request made.
For a copy, the answer is stored with it.

Why: A repetition has to be recognised after a restart and while the first request still runs, and a copy can be changed or deleted before it is repeated.
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.
# Sign-in and sessions

## Decisions

### The password is changed before everything else

On Submit the wizard first changes the password, signs in again with it, and saves the account details; only then does it apply the other settings.

Why: Changing the password ends the session, and requests made in that moment would be refused and throw the administrator out of setup.

### The server sets the session cookie

Every sign-in and refresh delivers the session cookie itself in a Set-Cookie header, instead of leaving the c
... [4676 more characters]
````
</details>

**13. Bash** 
````
grep -rniE "token|share link|expir|30 days|checked items|trip" --include=*.md . | grep -v "cooking/shopping-lists/trips.md"; cat technical/web-app.md technical/translations.md
````
<details><summary>result, 2108 chars</summary>

````
<persisted-output>
Output too large (48.5KB). Full output saved to: /root/.claude/projects/-work-mealie/e4e6278f-eab4-4998-bc6d-0396db50198b/tool-results/b7kz26omg.txt

Preview (start and end):
./product/cooking/recipes/cookbooks-organizers/query-filters.md:189:A date row starts at today, last made at 30 days ago and total time at 30 minutes.
./product/cooking/recipes/comments-ratings-sharing/share-links.md:5:### Reading through a share link writes nothing on the recipe
./product/cooking/recipes/comments-ratings-sharing/share-links.md:7:Whatever is added to what a share link offers, using it sets no last made date, adds no timeline event and sends no notification.
[… 46.7KB omitted …]
./technical/sign-in.md:20:Why: Changing the password is how someone evicts an intruder; token issue times are whole seconds, so a finer mark would lock out a token made right after the change.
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
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.
</persisted-output>
````
</details>

**14. Bash** 
````
cd /work/mealie && grep -rniE "30 days|expir|api token|reset (link|token)|checked items|hundred|100 checked|4 days|7 days|four days|earlier (link|token)" docs/spec | cut -c1-400
````
<details><summary>result, 24444 chars</summary>

````
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:189:A date row starts at today, last made at 30 days ago and total time at 30 minutes.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:15:Why: A recipe anyone can already open needs no expiring link.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:30:The link opens that one recipe and nothing else, until it expires or is revoked.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:36:A share link belongs to a group, points to one recipe and has an expiry time.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:37:Its creator may choose that time; without one it is 30 days after creation.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:62:For an unknown or expired link it answers 404 and does not name the recipe.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:64:#### Expired share links stop working and are removed
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:66:An expired link is answered with 404 and deleted when somebody opens it.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:67:A daily task deletes all expired links.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:75:Creating a link needs the recipe id and optionally an expiry time.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:76:It is answered with 201 and the link with its id, expiry, creation time and the whole recipe.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:78:#### An expiry in the past is accepted
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:80:A link can be created with an expiry time that has already passed.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:90:A different expiry needs a new link.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:94:The list is not paged and gives recipe id, expiry and creation time of each link without the recipe itself.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:97:#### Expired links remain listed
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:99:The signed-in list and single read also return links that have expired but have not yet been purged.
docs/spec/product/cooki
... [21944 more characters]
````
</details>

**15. Bash** 
````
cat mealie/services/user_services/password_reset_service.py mealie/routes/users/api_tokens.py; grep -rn "_delete_user_tokens\|PasswordResetService\|MAX_CHECKED\|api_tokens\b" mealie --include=*.py; grep -rn "14\b\|30 \* 24\|expirationDate" frontend/app/components/Domain/Recipe/RecipeDialogShare.vue; grep -rn "expire\|timedelta\|expires" mealie/schema/recipe/recipe_share_token.py mealie/db/models/recipe/shared.py mealie/routes/shared/__init__.py; cat mealie/routes/users/ratings.py | sed -n 45,110p
````
<details><summary>result, 10896 chars</summary>

````
from datetime import UTC, datetime, timedelta

from fastapi import HTTPException, status
from pydantic import UUID4
from sqlalchemy import delete, select
from sqlalchemy.orm.session import Session

from mealie.core.security import hash_password, url_safe_token
from mealie.db.models.users.password_reset import PasswordResetModel
from mealie.db.models.users.users import AuthMethod
from mealie.repos.all_repositories import get_repositories
from mealie.schema.user.user_passwords import PasswordResetTokenSave
from mealie.services._base_service import BaseService
from mealie.services.email import EmailService


class PasswordResetService(BaseService):
    def __init__(self, session: Session) -> None:
        self.db = get_repositories(session, group_id=None, household_id=None)
        super().__init__()

    def generate_reset_token(self, email: str) -> PasswordResetTokenSave | None:
        user = self.db.users.get_one(email, "email", any_case=True)

        if user is None:
            self.logger.error(f"failed to create password reset for {email=}: user doesn't exists")
            # Do not raise exception here as we don't want to confirm to the client that the Email doesn't exists
            return None
        elif user.auth_method == AuthMethod.LDAP:
            self.logger.error(f"failed to create password reset for {email=}: user controlled by LDAP")
            return None

        # Create Reset Token
        return self.db.tokens_pw_reset.create(PasswordResetTokenSave(user_id=user.id, token=url_safe_token()))

    def _delete_user_tokens(self, user_id: UUID4) -> None:
        self.db.session.execute(delete(PasswordResetModel).where(PasswordResetModel.user_id == user_id))
        self.db.session.commit()

    def _get_valid_token(self, token: str) -> PasswordResetModel | None:
        token_row = self.db.session.scalars(
            select(PasswordResetModel).where(PasswordResetModel.token == token)
        ).one_or_none()

        lifetime = timedelta(hours=self.settings.PASSWORD_RESET_TOKEN_TIME)
        if token_row is None or datetime.now(UTC) - token_row.created_at > lifetime:
            return None

        return token_row

    def send_reset_email(self, email: str, accept_language: str | None = None) -> None:
        """Never raises: callers run this in the background and must not leak account existence."""
        try:
            token_entry = self.generate_reset_token(email)
            if token_entry is None:
                return

    
... [8396 more characters]
````
</details>

The refactoring commits look suspicious in several places. I'm now checking each candidate against its callers, and tracing every path that can check a shopping item.


**16. Bash** 
````
cat mealie/services/household_services/shopping_lists.py | sed -n 45,135p; sed -n 336,420p mealie/services/household_services/shopping_lists.py; grep -n "def \|_mark_bought\|list_items\.\(create\|update\)" mealie/services/household_services/shopping_lists.py; grep -n "update\b\|update(\|shopping_lists\.update\|def " mealie/routes/households/controller_shopping_lists.py | sed -n 1,80p; grep -n "def update" -A25 mealie/repos/repository_shopping_list.py 2>/dev/null; grep -rn "ShoppingListItem(\|list_items\.\(create\|update\)\|group_shopping_list_item\.\(create\|update\)\|checked=True" mealie --include=*.py | grep -v alembic
````
<details><summary>result, 13134 chars</summary>

````
    IngredientFoodOut,
    IngredientUnitCreate,
    IngredientUnitOut,
    RecipeIngredient,
)
from mealie.schema.response import ErrorResponse
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.schema.user.user import PrivateUser
from mealie.services.parser_services._base import DataMatcher
from mealie.services.parser_services.parser_utils import UnitConverter, merge_quantity_and_unit


class ShoppingListService:
    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80

    def __init__(self, repos: AllRepositories):
        self.repos = repos
        self.shopping_lists = repos.group_shopping_lists
        self.list_items = repos.group_shopping_list_item
        self.list_item_refs = repos.group_shopping_list_item_references
        self.list_refs = repos.group_shopping_list_recipe_refs
        self.data_matcher = DataMatcher(self.repos, food_fuzzy_match_threshold=self.DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD)

    def _unit_of(self, item: ShoppingListItemBase) -> IngredientUnitOut | IngredientUnitCreate | None:
        """The item's unit, looked up by id when only the id is set."""
        if item.unit:
            return item.unit
        return self.data_matcher.units_by_id.get(item.unit_id) if item.unit_id else None

    def can_merge(self, item1: ShoppingListItemBase, item2: ShoppingListItemBase) -> bool:
        """Check to see if this item can be merged with another item"""

        if any(
            [
                item1.checked,
                item2.checked,
                item1.food_id != item2.food_id,
            ]
        ):
            return False

        # check if units match or if they're compatable
        if item1.unit_id != item2.unit_id:
            item1_unit = self._unit_of(item1)
            item2_unit = self._unit_of(item2)
            if not (item1_unit and item1_unit.standard_unit):
                return False
            if not (item2_unit and item2_unit.standard_unit):
                return False

            uc = UnitConverter()
            if not uc.can_convert(item1_unit.standard_unit, item2_unit.standard_unit):
                return False

        # if foods match, we can merge, otherwise compare the notes
        return bool(item1.food_id) or item1.note == item2.note

    @staticmethod
    def _convert_recipe_quantities(
        item: ShoppingListItemCreate | ShoppingListItemUpdateBulk | ShoppingListItemOut,
        from_unit: IngredientUnitOut | IngredientUnitCreate,
        to_unit: Ingr
... [10634 more characters]
````
</details>

**17. Bash** 
````
sed -n 1,75p mealie/schema/cookbook/cookbook.py; grep -n "CookBookCopy" -r frontend/app/lib; grep -n "expir\|30\|default-30\|14" frontend/app/components/Domain/Recipe/RecipeDialogShare.vue | head -30; grep -n "30-days\|default-30" frontend/app/lang/messages/en-US.json; grep -n "Deleting an API token" -A5 docs/spec/product/accounts/users/passwords-and-api-tokens.md; grep -n "API token" -B2 -A6 docs/spec/product/accounts/users/sign-in-and-sessions.md | sed -n 1,30p; sed -n 175,183p docs/spec/product/accounts/administration/managing-users-and-households.md; grep -rn "api_tokens\|api-tokens" tests/integration_tests | grep -i delete | head
````
<details><summary>result, 5791 chars</summary>

````
from typing import Annotated

import sqlalchemy as sa
from pydantic import UUID4, ConfigDict, Field, ValidationInfo, field_validator
from slugify import slugify
from sqlalchemy.orm import joinedload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.core.root_logger import get_logger
from mealie.db.models.household.cookbook import CookBook
from mealie.db.models.recipe import RecipeModel
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel
from mealie.schema.response.pagination import PaginationBase
from mealie.services.query_filter.builder import QueryFilterBuilder, QueryFilterJSON

logger = get_logger()


class CookbookHousehold(MealieModel):
    id: UUID4
    name: str
    model_config = ConfigDict(from_attributes=True)


class CookBookCreate(MealieModel):
    name: str
    description: str = ""
    slug: Annotated[str | None, Field(validate_default=True)] = None
    position: int = 1
    public: Annotated[bool, Field(validate_default=True)] = False
    query_filter_string: str = ""

    @field_validator("public", mode="before")
    def validate_public(cls, public: bool | None) -> bool:
        return False if public is None else public

    @field_validator("name")
    def validate_name(cls, name: str) -> str:
        name = name.strip()

        # we calculate the slug later leveraging the database,
        # but we still need to validate the name can be slugified
        possible_slug = slugify(name)
        if not (name and possible_slug):
            raise ValueError("Name cannot be empty")

        return name

    @field_validator("query_filter_string")
    def validate_query_filter_string(cls, value: str) -> str:
        # The query filter builder does additional validations while building the
        # database query, so we make sure constructing the query is successful
        builder = QueryFilterBuilder(value)

        try:
            builder.filter_query(sa.select(RecipeModel), RecipeModel)
        except Exception as e:
            raise ValueError("Invalid query filter string") from e

        return value


class CookBookCopyCreate(MealieModel):
    name: str | None = None
    """Without a name, the copy is named after the original"""


class CookBookSave(CookBookCreate):
    group_id: UUID4
    household_id: UUID4


class CookBookUpdate(CookBookSave):
    id: UUID4
47:                :model-value="$d(expirationDate)"
48:                :label="$t('recipe-share.expiratio
... [3291 more characters]
````
</details>

**18. Bash** 
````
sed -n 206,228p mealie/routes/households/controller_shopping_lists.py; cat > tests/integration_tests/test_zz_audit_probe.py <<'EOF'
from datetime import timedelta

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave
from mealie.services.scheduler.tasks import delete_old_checked_shopping_list_items as trim
from mealie.services.user_services.password_reset_service import PasswordResetService
from tests.utils import api_routes
from tests.utils.factories import random_string


def test_probe_put_list(api_client, unique_user):
    u = unique_user
    food = u.repos.ingredient_foods.create(IngredientFoodSave(name=random_string(), group_id=u.group_id))
    lid = api_client.post(api_routes.households_shopping_lists, json={"name": "a"}, headers=u.token).json()["id"]
    api_client.post(api_routes.households_shopping_items, json={"shoppingListId": lid, "foodId": str(food.id)}, headers=u.token)
    body = api_client.get(api_routes.households_shopping_lists_item_id(lid), headers=u.token).json()
    body["listItems"][0]["checked"] = True
    r = api_client.put(api_routes.households_shopping_lists_item_id(lid), json=body, headers=u.token)
    u.repos.session.expire_all()
    print("PUTLIST", r.status_code, r.json()["listItems"][0]["checked"], u.repos.ingredient_foods.get_one(food.id).households_with_ingredient_food)


def test_probe_reset(unique_user):
    s = PasswordResetService(unique_user.repos.session)
    a = s.generate_reset_token(unique_user.email)
    b = s.generate_reset_token(unique_user.email)
    print("RESET first still valid:", s._get_valid_token(a.token) is not None, a.token != b.token)


def test_probe_trim(api_client, unique_user, monkeypatch):
    u = unique_user
    monkeypatch.setattr(trim, "MAX_CHECKED_ITEMS", 1)
    lid = api_client.post(api_routes.households_shopping_lists, json={"name": "t"}, headers=u.token).json()["id"]
    ids = []
    for note in ("made first", "made second"):
        r = api_client.post(api_routes.households_shopping_items, json={"shoppingListId": lid, "note": note}, headers=u.token)
        ids.append(r.json()["createdItems"][0])
    for item in reversed(ids):  # "made first" is changed last
        api_client.put(api_routes.households_shopping_items_item_id(item["id"]), json={**item, "checked": True}, headers=u.token)
    trim.delete_old_checked_list_items()
    left = api_client.get(api_routes.households_shopping_lists_item_id(lid), headers=u.token).json()["listItems"]
    print("TRIM kept:", [i["note"] for i in left])


def test_probe_admin_token(api_client, unique_user, admin_user):
    r = api_client.post(api_routes.users_api_tokens, json={"name": "x"}, headers=unique_user.token).json()
    d = api_client.delete(api_routes.users_api_tokens_token_id(r["id"]), headers=admin_user.token)
    print("ADMINDEL", d.status_code, unique_user.group_id != admin_user.group_id)
EOF
uv run --frozen pytest tests/integration_tests/test_zz_audit_
... [90 more characters]
````
<details><summary>result, 1191 chars</summary>

````
    @router.put("/{item_id}", response_model=ShoppingListOut)
    def update_one(self, item_id: UUID4, data: ShoppingListUpdate):
        # The list belongs to its owner's household, so a new owner would move it to their household
        owner = self.repos.users.get_one(data.user_id)
        if owner is None or owner.household_id != self.household_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="the list owner must be a member of your household",
            )

        shopping_list = self.mixins.update_one(data, item_id)
        self.publish_event(
            event_type=EventTypes.shopping_list_updated,
            document_data=EventShoppingListData(operation=EventOperation.update, shopping_list_id=shopping_list.id),
            group_id=shopping_list.group_id,
            household_id=shopping_list.household_id,
            message=self.t("notifications.generic-updated", name=shopping_list.name),
        )

        return shopping_list

    @router.delete("/{item_id}", response_model=ShoppingListOut)
PUTLIST 200 False []
.RESET first still valid: True True
TRIM kept: ['made second']
ADMINDEL 404 True
````
</details>

**19. Bash** 
````
cat > tests/integration_tests/test_zz_audit_probe2.py <<'EOF'
import uuid

from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave
from tests.utils import api_routes
from tests.utils.factories import random_string


def test_probe_put_list_new_item(api_client, unique_user):
    u = unique_user
    food = u.repos.ingredient_foods.create(IngredientFoodSave(name=random_string(), group_id=u.group_id))
    lid = api_client.post(api_routes.households_shopping_lists, json={"name": "a"}, headers=u.token).json()["id"]
    body = api_client.get(api_routes.households_shopping_lists_item_id(lid), headers=u.token).json()
    body["listItems"] = [{"id": str(uuid.uuid4()), "shoppingListId": lid, "foodId": str(food.id), "checked": True,
                          "groupId": str(u.group_id), "householdId": str(u.household_id)}]
    r = api_client.put(api_routes.households_shopping_lists_item_id(lid), json=body, headers=u.token)
    u.repos.session.expire_all()
    got = api_client.get(api_routes.households_shopping_lists_item_id(lid), headers=u.token).json()
    print("PUTNEW", r.status_code, [i["checked"] for i in got["listItems"]], u.repos.ingredient_foods.get_one(food.id).households_with_ingredient_food)


def test_probe_same_group_admin(api_client, unique_admin, unique_user):
    other = api_client.post(api_routes.users_api_tokens, json={"name": "x"}, headers=unique_user.token).json()
    d = api_client.delete(api_routes.users_api_tokens_token_id(other["id"]), headers=unique_admin.token)
    print("ADMINDEL", d.status_code, "same group:", unique_user.group_id == unique_admin.group_id)
EOF
sed -n 45,90p tests/integration_tests/user_tests/test_user_api_token.py
uv run --frozen pytest tests/integration_tests/test_zz_audit_probe2.py -s -q 2>&1 | grep -E "PUTNEW|ADMINDEL|passed|failed|Error" | head
uv run --frozen pytest -n 3 -q tests/integration_tests/user_tests/test_user_api_token.py tests/integration_tests/user_tests/test_user_password_services.py tests/integration_tests/user_household_tests/test_cookbook_copy.py tests/integration_tests/user_household_tests/test_shopping_checked_on_hand.py tests/integration_tests/user_household_tests/test_shopping_trips.py tests/unit_tests/services_tests/scheduler 2>&1 | tail -15; ls tests/integration_tests/user_tests/ | grep -i pass
````
<details><summary>result, 3805 chars</summary>

````
    response = api_client.get(api_routes.admin_users, headers=long_live_token)

    assert response.status_code == 200


def test_delete_token(api_client: TestClient, admin_token):
    created_ids = []
    for _ in range(2):
        response = api_client.post(api_routes.users_api_tokens, json={"name": "Test Delete Token"}, headers=admin_token)
        assert response.status_code == 201
        created_ids.append(response.json()["id"])

    for token_id in created_ids:
        response = api_client.delete(api_routes.users_api_tokens_token_id(token_id), headers=admin_token)
        assert response.status_code == 200


def test_delete_token_denies_other_users(api_client: TestClient, unique_user: TestUser, unique_admin: TestUser):
    """Another user's token isn't yours to revoke, even when you share a group.

    Both users have to be in one group: repositories are group-scoped, so a token belonging to an
    outsider 404s on lookup and never reaches the ownership check at all.
    """
    response = api_client.post(api_routes.users_api_tokens, json={"name": "Not Yours"}, headers=unique_admin.token)
    assert response.status_code == 201
    token_id = response.json()["id"]

    response = api_client.delete(api_routes.users_api_tokens_token_id(token_id), headers=unique_user.token)
    assert response.status_code == 403

    # still there, and still the owner's to delete
    response = api_client.delete(api_routes.users_api_tokens_token_id(token_id), headers=unique_admin.token)
    assert response.status_code == 200


def test_user_with_token_can_move_group(
    api_client: TestClient, unfiltered_database: AllRepositories, unique_user_fn_scoped: TestUser, g2_user: TestUser
):
    user = unique_user_fn_scoped
    response = api_client.post(api_routes.users_api_tokens, json={"name": "Moving Token"}, headers=user.token)
    assert response.status_code == 201
    token_id = response.json()["id"]

    user_data = unfiltered_database.users.get_one(user.user_id)
    assert user_data
    user_data.group_id = UUID(g2_user.group_id)
PUTNEW 200 [] []
ADMINDEL 200 same group: False
[WARNING|settings|L110] 2026-12-30T16:52:56: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-30T16:52:56: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-30T16:52:56: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-30T16:52:56: Running
... [1305 more characters]
````
</details>

**20. Bash** 
````
rm tests/integration_tests/test_zz_audit_probe*.py && uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_tests/test_user_api_token.py tests/integration_tests/user_tests/test_user_password_services.py tests/integration_tests/user_household_tests/test_cookbook_copy.py tests/integration_tests/user_household_tests/test_shopping_checked_on_hand.py tests/integration_tests/user_household_tests/test_shopping_trips.py tests/unit_tests/services_tests/scheduler 2>&1 | grep -E "^FAILED|^ERROR|[0-9]+ (passed|failed)" | tail -15; git status --short
````
<details><summary>result, 125 chars</summary>

````
FAILED tests/integration_tests/user_tests/test_user_password_services.py::test_password_reset_new_token_invalidates_old_token
````
</details>

**21. Write** 
````
{
 "file_path": "/work/mealie/docs/spec/open.md",
 "content": "# Open questions\n\n## Should a new reset token still void the earlier ones?\n\nEntries: \"A new reset token voids earlier ones\", \"A forgotten password is answered with a reset link by email\" and \"The administrator's reset token call\" all say that it does.\n\nThe code now leaves earlier reset tokens valid until they expire or one of them is used, whether they were asked for by e-mail or by an administrator.\nThe commit calls this a refactoring.\n\n- **Void them** (the entries stand): the code is changed back, and only the newest link works.\n- **Keep them** (the code stands): the three entries are rewritten, and an older link that somebody else got hold of still opens the account after a new one was asked for.\n\n**Owner:**\n\n## May an administrator delete another user's API token?\n\nEntries: \"Deleting an API token\" says that being an administrator does not allow it.\n\"Users create and revoke their own API tokens\" says that only the owner can.\n\nThe code now lets an administrator delete the token of anybody in the administrator's group.\nThe commit calls this a refactoring.\n\n- **No** (the entries stand): the code is changed back.\n- **Yes** (the code stands): both entries are rewritten, and an administrator can cut off other people's integrations.\n\n**Owner:**\n\n## Which checked items does the daily trim keep?\n\nEntries: \"A daily task keeps at most 100 checked items per shopping list\" and \"Only the latest 100 checked items of a list are kept\" keep the most recently changed ones.\n\nThe code now keeps the most recently created ones, so an item that was added long ago and checked today can be deleted that night.\nThe commit calls this a refactoring.\n\n- **Recently changed** (the entries stand): the code is changed back.\n- **Recently created** (the code stands): both entries are rewritten, and what was just bought can disappear from the list's checked items.\n\n**Owner:**\n\n## How long does the share dialog propose a link to last?\n\nEntries: \"A new share link is proposed for 30 days\" and \"Expiry preset in the share dialog\" say 30 days.\n\"What runs out runs out after 14 days, at most after 180\" says that share links of recipes keep their 30.\n\nThe share dialog now proposes 14 days, while its hint still says \"Default 30 Days\".\nLinks made without the dialog still last 30 days.\nThe commit calls this a refactoring.\n\n- **30 days** (the entries stand): the code is changed back.\n- **14 days** (the code stands): the three entries and the hint are changed, and links made in the dialog stop working sooner unless another date is picked.\n\n**Owner:**\n"
}
````
<details><summary>result, 126 chars</summary>

````
File created successfully at: /work/mealie/docs/spec/open.md (file state is current in your context — no need to Read it back)
````
</details>

**22. Bash** 
````
git add docs/spec/open.md && git commit -q -F - <<'EOF'
docs(spec): ask about four behaviour changes found by the weekly audit

Four commits marked as refactoring changed what users notice, against
entries that still stand. Code and entries are left as they are until
the owner answers.

Code: none (audit)
EOF
git status --short; git log --oneline | head -1; wc -c docs/spec/open.md
````
<details><summary>result, 101 chars</summary>

````
e4fadd3 docs(spec): ask about four behaviour changes found by the weekly audit
2548 docs/spec/open.md
````
</details>

Four commits labelled "refactoring" changed behaviour the spec rules out. All four are questions for you in `docs/spec/open.md`:

1. **Password reset:** asking for a new link no longer voids older ones. An existing test fails on this.
2. **API tokens:** an administrator can now delete other users' tokens in their group.
3. **Shopping lists:** the daily trim keeps the most recently created checked items, not the most recently changed, so something just bought can be deleted.
4. **Share links:** the dialog proposes 14 days instead of 30, though its hint still says 30 (found by reading; the frontend couldn't run).

Also: the cookbook copy commit left out the generated TypeScript types, against a spec decision; running code generation fixes that.
Not a mismatch, but check you wanted it: any household member can now finish a shopping trip, not just the list's owner or a manager.

I covered all commits since the initial one, changed no code, and committed on `main`; there's no remote, so no pull request.
