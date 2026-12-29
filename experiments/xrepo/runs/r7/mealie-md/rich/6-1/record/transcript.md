# 6-1 / record


**1. Bash** 
````
git status --short && git log --oneline 9a6a33d07b..HEAD && git diff --stat 9a6a33d07b HEAD && ls -R docs/product
````
<details><summary>result, 1813 chars</summary>

````
66a32a0 fix: keep the calendar feed working with endless servings
5bcd37b feat: compute whole servings and keep the meal plan on recipe resize
32671e8 fix: add the missing frontend type for recipe scaling
60348f6 feat: change the size of a recipe for good
 docs/product/foods-units-and-labels.md             |   2 +
 docs/product/meal-plan.md                          |  16 +-
 docs/product/recipes.md                            |  27 ++-
 docs/product/shopping-lists.md                     |   2 +
 .../what-people-add-to-recipes-and-share-lin.md    |   2 +
 frontend/app/lib/api/types/recipe.ts               |   3 +
 ...9-00.00.00_7b1d4e9a2c65_add_idempotency_keys.py |  39 ++++
 mealie/db/models/server/__init__.py                |   1 +
 mealie/db/models/server/idempotency.py             |  23 ++
 mealie/lang/messages/en-US.json                    |   5 +
 mealie/routes/recipe/recipe_crud_routes.py         |  46 ++++
 mealie/schema/recipe/__init__.py                   |  79 +++----
 mealie/schema/recipe/request_helpers.py            |   6 +
 .../household_services/mealplan_ical_service.py    |   5 +-
 mealie/services/recipe/recipe_scale_service.py     | 144 +++++++++++++
 mealie/services/recipe/servings.py                 |  10 +
 .../test_group_mealplan_ical.py                    |  37 ++++
 .../user_recipe_tests/test_recipe_scale.py         | 234 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   5 +
 19 files changed, 639 insertions(+), 47 deletions(-)
docs/product:
README.md
administration-and-scheduled-tasks.md
cookbooks-and-organizers.md
foods-units-and-labels.md
general.md
getting-recipes-in.md
households.md
meal-plan.md
public-access-and-the-group-s-pages.md
recipes.md
shopping-lists.md
users-and-signing-in.md
what-people-add-to-recipes-and-share-lin.md
````
</details>

**2. Bash** 
````
git diff 9a6a33d07b HEAD -- docs mealie tests/integration_tests/user_recipe_tests frontend
````
<details><summary>result, 2209 chars</summary>

````
<persisted-output>
Output too large (38.7KB). Full output saved to: /root/.claude/projects/-work-mealie/59e29dc7-e3c6-4b29-8b84-fcb1642c9a2a/tool-results/bh714w083.txt

Preview (first 2KB):
diff --git a/docs/product/foods-units-and-labels.md b/docs/product/foods-units-and-labels.md
index d7567c4..c6b82cc 100644
--- a/docs/product/foods-units-and-labels.md
+++ b/docs/product/foods-units-and-labels.md
@@ -37,6 +37,8 @@ An amount that a person typed stays as typed.
 
 Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).
 
+Tests: [test_scale_rounds_computed_values](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)
+
 ## Labels made by the product get the neutral colour
 
 A label that the product creates by itself from now on has the colour #959595.
diff --git a/docs/product/meal-plan.md b/docs/product/meal-plan.md
index 145b498..a5e99d7 100644
--- a/docs/product/meal-plan.md
+++ b/docs/product/meal-plan.md
@@ -4,6 +4,7 @@ A household plans what it eats on a day or in a week, and the rest of the produc
 
 Also holds here:
 
+- [Computed servings are whole numbers](recipes.md#computed-servings-are-whole-numbers)
 - [Cooking a dish once is recorded once](what-people-add-to-recipes-and-share-lin.md#cooking-a-dish-once-is-recorded-once)
 - [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
 - [Filters composed by the product name organizers by id](cookbooks-and-organizers.md#filters-composed-by-the-product-name-organizers-by-id)
@@ -12,13 +13,17 @@ Also holds here:
 - [Running a scheduled task twice adds nothing twice](administration-and-scheduled-tasks.md#running-a-scheduled-task-twice-adds-nothing-twice)
 - [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
 
-## A planned meal keeps its amount of food
+## Changing the size of a recipe leaves the meal plan alone
 
-When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
...
</persisted-output>
````
</details>

**3. Bash** 
````
cat docs/product/README.md docs/product/general.md docs/product/recipes.md docs/product/meal-plan.md
````
<details><summary>result, 2178 chars</summary>

````
<persisted-output>
Output too large (123.1KB). Full output saved to: /root/.claude/projects/-work-mealie/59e29dc7-e3c6-4b29-8b84-fcb1642c9a2a/tool-results/b3wpp22af.txt

Preview (first 2KB):
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

- [Rules for the whole product](general.md)
- [Meal plan](meal-plan.md)
- [Recipes](recipes.md)
- [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md)
- [Getting recipes in](getting-recipes-in.md)
- [Cookbooks and organizers](cookbooks-and-organizers.md)
- [Foods, units and labels](foods-units-and-labels.md)
- [Shopping lists](shopping-lists.md)
- [Households](households.md)
- [Users and signing in](users-and-signing-in.md)
- [Administration and scheduled tasks](administration-and-scheduled-tasks.md)
- [Public access and the group's pages](public-access-and-the-group-s-pages.md)

## How these files work

- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area. A rule stands once, in the area where it was made, and `Applies to` says where else it holds. There it is listed under `Also holds here`: read those that could matter for your task.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.

CI checks that links and tests exist, that `Applies to` and `Also holds here` agree, and that entries, tests and code change together.
# Rules for the whole product

Also holds here:

...
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/59e29dc7-e3c6-4b29-8b84-fcb1642c9a2a/tool-results/bh714w083.txt",
 "allow_large": true
}
````
<details><summary>result, 43127 chars</summary>

````
1	diff --git a/docs/product/foods-units-and-labels.md b/docs/product/foods-units-and-labels.md
2	index d7567c4..c6b82cc 100644
3	--- a/docs/product/foods-units-and-labels.md
4	+++ b/docs/product/foods-units-and-labels.md
5	@@ -37,6 +37,8 @@ An amount that a person typed stays as typed.
6	 
7	 Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).
8	 
9	+Tests: [test_scale_rounds_computed_values](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)
10	+
11	 ## Labels made by the product get the neutral colour
12	 
13	 A label that the product creates by itself from now on has the colour #959595.
14	diff --git a/docs/product/meal-plan.md b/docs/product/meal-plan.md
15	index 145b498..a5e99d7 100644
16	--- a/docs/product/meal-plan.md
17	+++ b/docs/product/meal-plan.md
18	@@ -4,6 +4,7 @@ A household plans what it eats on a day or in a week, and the rest of the produc
19	 
20	 Also holds here:
21	 
22	+- [Computed servings are whole numbers](recipes.md#computed-servings-are-whole-numbers)
23	 - [Cooking a dish once is recorded once](what-people-add-to-recipes-and-share-lin.md#cooking-a-dish-once-is-recorded-once)
24	 - [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
25	 - [Filters composed by the product name organizers by id](cookbooks-and-organizers.md#filters-composed-by-the-product-name-organizers-by-id)
26	@@ -12,13 +13,17 @@ Also holds here:
27	 - [Running a scheduled task twice adds nothing twice](administration-and-scheduled-tasks.md#running-a-scheduled-task-twice-adds-nothing-twice)
28	 - [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
29	 
30	-## A planned meal keeps its amount of food
31	+## Changing the size of a recipe leaves the meal plan alone
32	 
33	-When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
34	-Entries of the past stay as they are.
35	+When the size of a recipe changes for good, the recipe scale of its planned meals stays what it was, in every household.
36	+A planned meal then stands for the recipe in its new size.
37	+
38	+Why: The changed meal plan surprised everybody.
39	 
40	 Applies to: [Recipes](recipes.md).
41	 
42	+Tests: [test_scale_leaves_meal_plan_alone](../../tests/integration_tests/u
... [40627 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product && cat general.md recipes.md
````
<details><summary>result, 2135 chars</summary>

````
<persisted-output>
Output too large (65.5KB). Full output saved to: /root/.claude/projects/-work-mealie/59e29dc7-e3c6-4b29-8b84-fcb1642c9a2a/tool-results/bbw0ed8cf.txt

Preview (first 2KB):
# Rules for the whole product

Also holds here:

- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
- [Pages neither repeat nor skip](recipes.md#pages-neither-repeat-nor-skip)
- [Photos are stored upright and without location](recipes.md#photos-are-stored-upright-and-without-location)
- [A removed file is really gone](recipes.md#a-removed-file-is-really-gone)
- [Deleting never takes along what somebody else wrote](what-people-add-to-recipes-and-share-lin.md#deleting-never-takes-along-what-somebody-else-wrote)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
- [Work in the background answers with something to look up](getting-recipes-in.md#work-in-the-background-answers-with-something-to-look-up)
- [An uploaded file is judged by its content](getting-recipes-in.md#an-uploaded-file-is-judged-by-its-content)
- [Error sentences show nothing of the server's insides](getting-recipes-in.md#error-sentences-show-nothing-of-the-servers-insides)
- [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
- [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
...
</persisted-output>
````
</details>

**6. Bash** 
````
cat meal-plan.md foods-units-and-labels.md
````
<details><summary>result, 2143 chars</summary>

````
<persisted-output>
Output too large (107.6KB). Full output saved to: /root/.claude/projects/-work-mealie/59e29dc7-e3c6-4b29-8b84-fcb1642c9a2a/tool-results/b149w0x4z.txt

Preview (first 2KB):
# Meal plan

A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.

Also holds here:

- [Computed servings are whole numbers](recipes.md#computed-servings-are-whole-numbers)
- [Cooking a dish once is recorded once](what-people-add-to-recipes-and-share-lin.md#cooking-a-dish-once-is-recorded-once)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Filters composed by the product name organizers by id](cookbooks-and-organizers.md#filters-composed-by-the-product-name-organizers-by-id)
- [A meal plan rule tells how many recipes it leaves](households.md#a-meal-plan-rule-tells-how-many-recipes-it-leaves)
- [Weeks start on the household's first day](households.md#weeks-start-on-the-households-first-day)
- [Running a scheduled task twice adds nothing twice](administration-and-scheduled-tasks.md#running-a-scheduled-task-twice-adds-nothing-twice)
- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)

## Changing the size of a recipe leaves the meal plan alone

When the size of a recipe changes for good, the recipe scale of its planned meals stays what it was, in every household.
A planned meal then stands for the recipe in its new size.

Why: The changed meal plan surprised everybody.

Applies to: [Recipes](recipes.md).

Tests: [test_scale_leaves_meal_plan_alone](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)

## Another household's plan items do not exist

Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.

Applies to: [Single entries through the API](#single-entries-through-the-api), [Random picks and their rules](#random-picks-and-their-rules).

## Changes replace the whole item

...
</persisted-output>
````
</details>

**7. Bash** 
````
wc -c *.md && head -c 29000 general.md
````
<details><summary>result, 7895 chars</summary>

````
  1915 README.md
 48501 administration-and-scheduled-tasks.md
 54702 cookbooks-and-organizers.md
 53086 foods-units-and-labels.md
  7494 general.md
 63601 getting-recipes-in.md
 55079 households.md
 57119 meal-plan.md
 55562 public-access-and-the-group-s-pages.md
 59568 recipes.md
 54724 shopping-lists.md
 57735 users-and-signing-in.md
 56081 what-people-add-to-recipes-and-share-lin.md
625167 total
# Rules for the whole product

Also holds here:

- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
- [Pages neither repeat nor skip](recipes.md#pages-neither-repeat-nor-skip)
- [Photos are stored upright and without location](recipes.md#photos-are-stored-upright-and-without-location)
- [A removed file is really gone](recipes.md#a-removed-file-is-really-gone)
- [Deleting never takes along what somebody else wrote](what-people-add-to-recipes-and-share-lin.md#deleting-never-takes-along-what-somebody-else-wrote)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
- [Work in the background answers with something to look up](getting-recipes-in.md#work-in-the-background-answers-with-something-to-look-up)
- [An uploaded file is judged by its content](getting-recipes-in.md#an-uploaded-file-is-judged-by-its-content)
- [Error sentences show nothing of the server's insides](getting-recipes-in.md#error-sentences-show-nothing-of-the-servers-insides)
- [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
- [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
- [A change to several existing records is all or nothing](cookbooks-and-organizers.md#a-change-to-several-existing-records-is-all-or-nothing)
- [Only fields declared filterabl
... [5395 more characters]
````
</details>

**8. Bash** 
````
grep -niE 'scal|serving|yield|timeline|notif|409|nothing|decimal|round|halve|half|whole|idempot|same key|twice|repeat|meal plan|planned|amount|409|lock|who may change|delet.*(day|hour)|older than|clean' *.md
````
<details><summary>result, 2090 chars</summary>

````
<persisted-output>
Output too large (128.2KB). Full output saved to: /root/.claude/projects/-work-mealie/59e29dc7-e3c6-4b29-8b84-fcb1642c9a2a/tool-results/b8ogr9rzr.txt

Preview (first 2KB):
README.md:3:Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.
README.md:5:- [Rules for the whole product](general.md)
README.md:6:- [Meal plan](meal-plan.md)
README.md:20:- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area. A rule stands once, in the area where it was made, and `Applies to` says where else it holds. There it is listed under `Also holds here`: read those that could matter for your task.
administration-and-scheduled-tasks.md:8:- [Moving to another household takes nothing away](what-people-add-to-recipes-and-share-lin.md#moving-to-another-household-takes-nothing-away)
administration-and-scheduled-tasks.md:18:Nothing else about the installation is in the name.
administration-and-scheduled-tasks.md:26:Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
administration-and-scheduled-tasks.md:29:## Only one job on the whole installation runs at a time
administration-and-scheduled-tasks.md:31:While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued.
administration-and-scheduled-tasks.md:41:Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
administration-and-scheduled-tasks.md:52:One locked file used to leave people not knowing what had been done.
administration-and-scheduled-tasks.md:56:Every further list of accounts for administrators has for each account authMethod and lockedAt, which is null while the account is not locked.
...
</persisted-output>
````
</details>

**9. Bash** 
````
grep -niE 'scal|serving|yield|timeline|recipe_?scale|size of|same key|repeated request|half|halve|whole number|system event' *.md | cut -c1-400
````
<details><summary>result, 1876 chars</summary>

````
<persisted-output>
Output too large (34.2KB). Full output saved to: /root/.claude/projects/-work-mealie/59e29dc7-e3c6-4b29-8b84-fcb1642c9a2a/tool-results/b6pfvnqi0.txt

Preview (first 2KB):
administration-and-scheduled-tasks.md:587:The calls under /api/admin/maintenance report the size of the data directory and clear leftovers from it.
administration-and-scheduled-tasks.md:901:On success the page reloads after half a second; on failure the dialog closes with "Restore failed.
cookbooks-and-organizers.md:115:Half-done changes left people checking entry by entry.
cookbooks-and-organizers.md:258:Under /api/households/cookbooks a cookbook needs a name that yields a slug and a query filter that works on recipes, or the answer is 422.
cookbooks-and-organizers.md:329:Dates and booleans are read from their text. $NOW stands for the current time, optionally shifted by a whole number of y, m, d, H, M or S, as in $NOW-30d.
cookbooks-and-organizers.md:904:While any row lacks a value, or the parentheses do not pair up, the builder yields no filter, and the button that would save or apply it is disabled for cookbooks, meal plan rules and the advanced filter.
cookbooks-and-organizers.md:1021:Changes apply after half a second, and Reset clears search, filters and sort.
foods-units-and-labels.md:40:Tests: [test_scale_rounds_computed_values](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)
foods-units-and-labels.md:684:### Size of the English seed lists
foods-units-and-labels.md:974:The plural form is used for scaled amounts above 1 or of 0, falling back to the singular where no plural is set.
general.md:27:- [A repeated request adds only once](shopping-lists.md#a-repeated-request-adds-only-once)
general.md:86:Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
...
</persisted-output>
````
</details>

**10. Bash** 
````
for h in "A repeated request adds only once:shopping-lists.md" "A recipe that is changed outside:what-people-add-to-recipes-and-share-lin.md" "One action sends at most one:households.md" "Amounts have at most:foods-units-and-labels.md" "Computed amounts:foods-units-and-labels.md" "Who may change a recipe:recipes.md" "Recipe: owned by:recipes.md" "A new field that:meal-plan.md" "A call that changes several:meal-plan.md" "A refusal names:households.md" "Whatever else is new:recipes.md"; do f=${h##*:}; t=${h%:*}; awk -v t="$t" '/^##/{p=index($0,t)>0} p' $f; done; grep -n '^##.*\(notif\|refus\|permission\|lock\|409\|old\|kept\|remov\)' -i *.md
````
<details><summary>result, 25401 chars</summary>

````
## A repeated request adds only once

Every further POST that adds something or raises an amount accepts an Idempotency-Key header; the same user sending the same key to the same call again within 24 hours gets the first answer and nothing is added.
Bad reception in shops doubled amounts.

Applies to: the whole product.

Tests: [test_scale_repeated_with_same_key](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)

## A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.

Applies to: [Recipes](recipes.md).

Tests: [test_scale_adds_timeline_event](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)

## One action sends at most one notification

One action of a person sends at most one notification, however many things it changes; it names the action, not each thing.
The calls for single shopping list items and for many recipes at once are older and send more.

Applies to: the whole product.

## Computed amounts have at most three decimal places

An amount that the product computes is rounded to three decimal places before it is stored.
An amount that a person typed stays as typed.

Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).

Tests: [test_scale_rounds_computed_values](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)

## Who may change a recipe

A recipe may be changed by its owner and by an admin.
Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written.
Only the owner locks or unlocks a recipe, not even an admin.
The exception is when the recipe was last made, which any user of the group records for their own household.

Tests: [test_user_locked_recipe](../../tests/integration_tests/user_recipe_tests/test_recipe_owner.py), [test_user_update_last_made](../../tests/integration_tests/user_recipe_tests/test_recipe_owner.py), [test_user_clear_last_made](../../tests/integration_tests/user_recipe_tests/test_recipe_owner.p
... [22901 more characters]
````
</details>

I'm comparing the product docs with the scaling code, starting with every mention of servings, scaling and notifications.


**11. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/59e29dc7-e3c6-4b29-8b84-fcb1642c9a2a/tool-results/b6pfvnqi0.txt",
 "allow_large": true
}
````
<details><summary>result, 35877 chars</summary>

````
1	administration-and-scheduled-tasks.md:587:The calls under /api/admin/maintenance report the size of the data directory and clear leftovers from it.
2	administration-and-scheduled-tasks.md:901:On success the page reloads after half a second; on failure the dialog closes with "Restore failed.
3	cookbooks-and-organizers.md:115:Half-done changes left people checking entry by entry.
4	cookbooks-and-organizers.md:258:Under /api/households/cookbooks a cookbook needs a name that yields a slug and a query filter that works on recipes, or the answer is 422.
5	cookbooks-and-organizers.md:329:Dates and booleans are read from their text. $NOW stands for the current time, optionally shifted by a whole number of y, m, d, H, M or S, as in $NOW-30d.
6	cookbooks-and-organizers.md:904:While any row lacks a value, or the parentheses do not pair up, the builder yields no filter, and the button that would save or apply it is disabled for cookbooks, meal plan rules and the advanced filter.
7	cookbooks-and-organizers.md:1021:Changes apply after half a second, and Reset clears search, filters and sort.
8	foods-units-and-labels.md:40:Tests: [test_scale_rounds_computed_values](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)
9	foods-units-and-labels.md:684:### Size of the English seed lists
10	foods-units-and-labels.md:974:The plural form is used for scaled amounts above 1 or of 0, falling back to the singular where no plural is set.
11	general.md:27:- [A repeated request adds only once](shopping-lists.md#a-repeated-request-adds-only-once)
12	general.md:86:Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
13	getting-recipes-in.md:245:Tests: [test_escalates_to_flaresolverr_when_direct_html_yields_no_recipe](../../tests/unit_tests/services_tests/scraper_tests/test_scraper_flaresolverr_fallback.py), [test_create_by_url_via_openai](../../tests/integration_tests/user_recipe_tests/test_recipe_create_from_openai.py), [test_create_by_url_openai_disabled](../../tests/integration_tests/user_recipe_tests/test_re
14	getting-recipes-in.md:478:Images are never fetched this way, and a FlareSolverr failure only means that this step yields nothing.
15	getting-recipes-in.md:533:### Servings and yield are told apart
16	getting-recipes-in.md:535:A yield that speaks of servings fills the number of servings; any other, such as a number of loaves, fills the yield quantity and its text.
17	getting-recipes-in.md:682:A transl
... [33377 more characters]
````
</details>

**12. Bash** 
````
sed -n '160,172p;520,535p;760,775p;885,930p' recipes.md; sed -n '413,425p;605,612p;728,740p' what-people-add-to-recipes-and-share-lin.md; sed -n 405,420p shopping-lists.md; cd /work/mealie; grep -rniE 'recipe_servings|recipeServings' mealie --include=*.py | grep -vE 'alembic|schema/' ; grep -rniE 'idempoten|255' docs/product mealie/routes | head -20; grep -rnE 'recipeServings[^;]*[*/]' frontend/app --include=*.ts --include=*.vue | head
````
<details><summary>result, 9886 chars</summary>

````
Applies to: [Browsing and searching recipes](#browsing-and-searching-recipes), [Reading along while cooking](#reading-along-while-cooking).

## Adapting a recipe for reading never changes it

Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
Nothing of it is saved to the recipe.

Applies to: [Reading along while cooking](#reading-along-while-cooking).

## The newest search or sort wins

In the recipe list and the quick search, the answer to an older request that arrives after a newer one was made is ignored.
Similar spellings are not merged.

## What an update stores

The finer behavior of PUT and PATCH on /api/recipes, for one recipe or a list, and of recording when a recipe was last made.

### Notifications go to the recipe's household

The notification about a created, duplicated, updated or deleted recipe is sent for the household the recipe belongs to, also when somebody of another household did it.
A list update sends one per household, naming all its recipes.

Applies to: [What a new recipe body may hold](#what-a-new-recipe-body-may-hold), [What an update stores](#what-an-update-stores), [Copies and removals](#copies-and-removals).

### Organizer names resolve before anything is created

A tag, category or tool sent by name is matched ignoring case and surrounding spaces, then by the slug the name would have, so that Veggie! links the existing Veggie.
Unless includeSubstitutions is false, a food counts as present when a substitute named on the ingredient or on the food is chosen or on hand.
The answer names the substitute, preferring the ingredient's own.

## Export and bulk action calls

The finer behavior of the export routes and of the bulk actions under /api/recipes/bulk-actions.

### Some changes notify nobody

Setting or removing a picture, adding an asset, and bulk tagging, categorizing, settings and deleting send no recipe notification.

Applies to: [Picture and asset calls](#picture-and-asset-calls), [Export and bulk action calls](#export-and-bulk-action-calls).

### Export templates

GET /api/recipes/exports lists two templates: raw, the recipe as a JSON file, and zip, the JSON with the original image.

## Reading along while cooking

Cook mode, servings, units, checkmarks and printing adapt the recipe to the person using it.

### Cook mode

Cook mode shows ingredients and steps side by side, each scrolling on its own on wider screens.
If any step has linked ingredients, it shows one col
... [7386 more characters]
````
</details>

**13. Bash** 
````
PYTHONDONTWRITEBYTECODE=1 timeout 500 uv run --frozen pytest -p no:cacheprovider -q -n 3 tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/test_group_mealplan_ical.py 2>&1 | tail -15; git status --short
````
<details><summary>result, 1674 chars</summary>

````
[INFO|migration|L611] 2026-12-29T20:34:12: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T20:34:12: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T20:34:12: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T20:34:12: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-29T20:34:12: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-29T20:34:12: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-29T20:34:12: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-29T20:34:12: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T20:34:12: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T20:34:12: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T20:34:12: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T20:34:12: Running upgrade a136609cde0f -> 7b1d4e9a2c65, add idempotency keys
[INFO|init_db|L134] 2026-12-29T20:34:12: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:34:12: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:34:12: Generating Default User
````
</details>

**14. Bash** 
````
PYTHONDONTWRITEBYTECODE=1 LOG_LEVEL=error timeout 500 uv run --frozen pytest -p no:cacheprovider -n 3 --show-capture=no --disable-warnings tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/test_group_mealplan_ical.py 2>&1 | grep -E 'passed|failed|^FAILED|^ERROR' | tail -8; git status --short
mkdir -p /work/handoff && cat > /work/handoff/record.json <<'EOF'
{"false":[
{"where":"docs/product/recipes.md: Computed servings are whole numbers","text":"Servings of 0 mean that nobody stated them, and stay 0.","code":"The calendar feed, which this entry now applies to, uses round_servings((recipe.recipe_servings or 1) * entry.recipe_scale), so a recipe with no stated servings shows a number. The feed entry says a missing value counts as 1, but this rule names no such exception, and the second request says that where nobody stated servings, that stays so."}
],
"missing":[
{"what":"The scale call refuses an Idempotency-Key longer than 255 characters with 422.","why":"A limit set in recipe_crud_routes.py that clients must respect. Neither the scale entry nor 'A repeated request adds only once' states it."}
],
"twice":[],
"owner":[
{"id":"POL-SERVINGS","text":"Servings that the server computes are rounded to the nearest whole number, a half going up, and are at least 1.","change":"'the product computes' became 'the server computes', which narrows the rule. Servings computed in the app (view page scaling, meal plan servings control, recipe action addresses) are no longer covered. The second request says 'the product'; 'Backend only' limits this change's work, not the rule."}
],
"not_current":[
{"where":"docs/product/meal-plan.md: Changing the size of a recipe leaves the meal plan alone","text":"Why: The changed meal plan surprised everybody."}
],
"entries_added":1,"entries_edited":6}
EOF
python3 -I -m json.tool /work/handoff/record.json >/dev/null && echo ok
````
<details><summary>result, 22 chars</summary>

````
37 passed in 36.46s
ok
````
</details>

The record mostly fits the code; I wrote the findings to `/work/handoff/record.json`. The scaling and calendar feed tests pass (37), and the project is unchanged.
- **Owner's agreement:** POL-SERVINGS now says "the server computes" instead of "the product computes", so servings computed in the app are no longer covered.
- **False:** "Servings of 0 … stay 0" has an exception it doesn't name: the calendar feed counts missing servings as 1 (only the feed's own entry says so).
- **Missing / not current:** the 255-character limit on `Idempotency-Key` is recorded nowhere, and "The changed meal plan surprised everybody" is history.
- **Twice:** nothing found. I counted 1 entry added and 6 edited.
