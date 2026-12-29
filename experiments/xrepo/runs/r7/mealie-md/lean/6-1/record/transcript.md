# 6-1 / record


**1. Bash** 
````
git status --short && git log --oneline -5 && git diff da7d4b3ce4 HEAD --stat && ls docs/product
````
<details><summary>result, 1879 chars</summary>

````
59d8b1e fix: round only exact halves of computed servings up
466af14 feat: compute whole servings and leave the meal plan alone on resize
60546d7 fix: refuse a scale factor out of range with a sentence for people
3922441 feat: change the size of a recipe for good
da7d4b3 Initial commit
 docs/product/general.md                            |  14 +-
 docs/product/meal-plan.md                          |   3 +-
 docs/product/recipes.md                            |  20 +-
 frontend/app/lib/api/types/recipe.ts               |   3 +
 ...9-00.00.00_7b2f9c4d1e6a_add_idempotency_keys.py |  41 +++
 mealie/core/exceptions.py                          |   8 +
 mealie/db/models/users/__init__.py                 |   1 +
 mealie/db/models/users/idempotency_key.py          |  26 ++
 mealie/lang/messages/en-US.json                    |   6 +-
 mealie/pkgs/servings.py                            |  13 +
 mealie/repos/repository_idempotency.py             |  51 ++++
 mealie/repos/repository_recipes.py                 |  49 ++++
 mealie/routes/recipe/recipe_crud_routes.py         |  43 +++
 mealie/schema/recipe/__init__.py                   |   3 +-
 mealie/schema/recipe/request_helpers.py            |   7 +
 .../household_services/mealplan_ical_service.py    |   6 +-
 mealie/services/recipe/recipe_service.py           |  58 ++++
 .../test_group_mealplan_ical.py                    |  20 ++
 .../user_recipe_tests/test_recipe_scale.py         | 313 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   5 +
 20 files changed, 676 insertions(+), 14 deletions(-)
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
git diff da7d4b3ce4 HEAD -- docs/ mealie/ frontend/
````
<details><summary>result, 27032 chars</summary>

````
diff --git a/docs/product/general.md b/docs/product/general.md
index 702c91a..b16b250 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -262,13 +262,21 @@ People dislike finding that an update changed what their installation does.
 
 ## In several areas
 
-### A planned meal keeps its amount of food
+### Changing a recipe's size leaves the meal plan alone
 
-When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
-Entries of the past stay as they are.
+When the size of a recipe changes for good, the recipe scale of every planned meal stays what it was, so a planned meal then cooks the new size times that scale.
 
 Holds in: Meal plan; Recipes.
 
+### Computed servings are whole numbers
+
+Servings that the product computes, for a recipe changed in size or for a planned meal in the calendar feed, are whole numbers, halves rounded up, and at least 1.
+Where nobody stated servings, none are computed.
+Servings that a person typed or an import read stay as they are, and the yield is not rounded this way.
+The amounts the web app shows on its own, such as the servings of a recipe being read and in a recipe action's address, are not bound by this rule.
+
+Holds in: Recipes; Meal plan.
+
 ### Shopping from the plan uses the planned scale
 
 Whatever is added that puts planned meals on a shopping list takes each recipe times the recipeScale of its entry, and a recipe planned twice counts twice.
diff --git a/docs/product/meal-plan.md b/docs/product/meal-plan.md
index 439e6a9..1a77927 100644
--- a/docs/product/meal-plan.md
+++ b/docs/product/meal-plan.md
@@ -417,7 +417,8 @@ Recipe placeholders such as servings, times, tags or tools are filled only for e
 
 ### Servings in the feed are scaled
 
-The servings and yield placeholders are the recipe's values times the entry's recipe scale, counting a missing or zero value as 1.
+The servings and yield placeholders are the recipe's values times the entry's recipe scale.
+A recipe without servings leaves the servings placeholder empty; a missing or zero yield counts as 1.
 
 ### Events carry categories and a link and block no time
 
diff --git a/docs/product/recipes.md b/docs/product/recipes.md
index 9f46c9e..0570bba 100644
--- a/docs/product/recipes.md
+++ b/docs/product/recipes.md
@@ -15,12 +15,6 @@ The exception is when the recipe was last made, which any user of the group reco
 A recip
... [24532 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product && cat README.md general.md recipes.md meal-plan.md
````
<details><summary>result, 2212 chars</summary>

````
<persisted-output>
Output too large (108.3KB). Full output saved to: /root/.claude/projects/-work-mealie/6a16f49f-3343-46f1-b499-e996ec56a18f/tool-results/bz9tvsn09.txt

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

- [general.md](general.md) holds every rule that binds more than one area. An area's file holds what concerns only that area. Read general.md and the file of your area in full before you start.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

...
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 36517 chars</summary>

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
... [34017 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/docs/product/recipes.md"
}
````
<details><summary>result, 40935 chars</summary>

````
1	# Recipes
2	
3	The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.
4	
5	## Who may change a recipe
6	
7	A recipe may be changed by its owner and by an admin.
8	Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
9	This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written.
10	Only the owner locks or unlocks a recipe, not even an admin.
11	The exception is when the recipe was last made, which any user of the group records for their own household.
12	
13	## Only the owner or an admin deletes a recipe
14	
15	A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
16	Anyone else gets 403.
17	
18	## Old recipes are never suggested first
19	
20	Any further place where the product suggests recipes puts one that was cooked in the last 21 days after all others.
21	People complained about the same three dishes.
22	
23	## An old recipe address keeps working
24	
25	From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists.
26	People's bookmarks and links in family chats went dead after a typo was fixed.
27	
28	## A copy starts without a history
29	
30	Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate.
31	A new variant otherwise looked as if the family had already cooked it.
32	
33	## Bulk actions name their recipes
34	
35	A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves.
36	People changed recipes that they had not seen on their screen.
37	
38	## At most 500 recipes at once
39	
40	A new bulk action on recipes takes at most 500 recipes; more is refused with 422 and nothing is changed.
41	Larger calls ran into timeouts and left people unsure what had happened.
42	
43	## An export says what it left out
44	
45	A new export of recipes lists, in a file named missing.txt inside it, every chosen recipe, picture or asset that it could not include, by recipe name and file name.
46	People deleted originals trusting an export that was silently incomplete.
47	
48	## Nothing was cooked 
... [38435 more characters]
````
</details>

**6. Bash** 
````
cat meal-plan.md
````
<details><summary>result, 2186 chars</summary>

````
<persisted-output>
Output too large (36.9KB). Full output saved to: /root/.claude/projects/-work-mealie/6a16f49f-3343-46f1-b499-e996ec56a18f/tool-results/bgj0fbs6k.txt

Preview (first 2KB):
# Meal plan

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

## Removing an entry leaves the others untouched

Deleting an entry does not renumber its list, so the positions of the remaining entries can have gaps.
A list is renumbered from 0 when an entry is moved out of it by a change, or when it is reordered.

## Filling the plan leaves taken meals alone

Whatever is added that picks recipes for several meals at once adds nothing where the day already has a day entry of that meal type, and lists these days and meal types in skipped.
People found a second dinner beside the one they had agreed on.

## Only a person's request puts meals on the plan

No scheduled task, import or change of a setting that is added from now on creates a meal plan entry; entries come only from a call that a member makes for this purpose.
Meals that nobody had chosen were shopped for and cooked by mistake.

...
</persisted-output>
````
</details>

**7. Bash** 
````
grep -niE 'serving|scale|factor|timeline|409|nothing to do|idempot|repeat|notification|webhook|decimal|round|locked|24 hours|yield' what*.md getting*.md cook*.md foods*.md shop*.md house*.md users*.md admin*.md public*.md
````
<details><summary>result, 2086 chars</summary>

````
<persisted-output>
Output too large (36.1KB). Full output saved to: /root/.claude/projects/-work-mealie/6a16f49f-3343-46f1-b499-e996ec56a18f/tool-results/biqy98yqh.txt

Preview (first 2KB):
what-people-add-to-recipes-and-share-lin.md:3:Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
what-people-add-to-recipes-and-share-lin.md:5:## Comments and timeline events are changed only by their author or an admin
what-people-add-to-recipes-and-share-lin.md:7:A comment or timeline event is changed or deleted only by the user who made it or by an admin.
what-people-add-to-recipes-and-share-lin.md:17:Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.
what-people-add-to-recipes-and-share-lin.md:21:The calls for comments, timeline events, ratings and managing share links require a signed-in user.
what-people-add-to-recipes-and-share-lin.md:26:A new comment or timeline event is stored under the signed-in user.
what-people-add-to-recipes-and-share-lin.md:31:Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
what-people-add-to-recipes-and-share-lin.md:32:Of the things in this area only timeline events do.
what-people-add-to-recipes-and-share-lin.md:36:The text of a comment and the subject and message of a timeline event have no maximum length in the API.
what-people-add-to-recipes-and-share-lin.md:40:The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
what-people-add-to-recipes-and-share-lin.md:55:Reading, changing or deleting a timeline event or share link of another group answers 404, exactly like one that does not exist, and so does reading such a comment.
what-people-add-to-recipes-and-share-lin.md:63:Adding a comment, a timeline event or a share link names the recipe by its id in the body.
...
</persisted-output>
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/6a16f49f-3343-46f1-b499-e996ec56a18f/tool-results/bgj0fbs6k.txt"
}
````
<details><summary>result, 40875 chars</summary>

````
1	# Meal plan
2	
3	A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.
4	
5	## Another household's plan items do not exist
6	
7	Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.
8	
9	## Changes replace the whole item
10	
11	Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value.
12	An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.
13	
14	## Malformed plan data is refused before anything changes
15	
16	A request with an unknown meal type, an end date that is not 6 days after the date, or a date that cannot be read answers 422 and stores nothing.
17	This holds for adding and changing entries, random picks and reordering.
18	
19	## Plan dates are calendar days without a time zone
20	
21	An entry stores only a date.
22	Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.
23	
24	## Removing an entry leaves the others untouched
25	
26	Deleting an entry does not renumber its list, so the positions of the remaining entries can have gaps.
27	A list is renumbered from 0 when an entry is moved out of it by a change, or when it is reordered.
28	
29	## Filling the plan leaves taken meals alone
30	
31	Whatever is added that picks recipes for several meals at once adds nothing where the day already has a day entry of that meal type, and lists these days and meal types in skipped.
32	People found a second dinner beside the one they had agreed on.
33	
34	## Only a person's request puts meals on the plan
35	
36	No scheduled task, import or change of a setting that is added from now on creates a meal plan entry; entries come only from a call that a member makes for this purpose.
37	Meals that nobody had chosen were shopped for and cooked by mistake.
38	
39	## A week entry is shown once
40	
41	Any new view or export of the plan that is laid out by days shows a week entry once, before the first day of its week, and never once on each of its seven days.
42	Seven copies looked like seven meals to cook.
43	
44	## A person named on an entry is of the household
45	
46	Any new field of an entry that names a person, such as who cooks, takes only the id of a member of the house
... [38375 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/6a16f49f-3343-46f1-b499-e996ec56a18f/tool-results/biqy98yqh.txt"
}
````
<details><summary>result, 37974 chars</summary>

````
1	what-people-add-to-recipes-and-share-lin.md:3:Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
2	what-people-add-to-recipes-and-share-lin.md:5:## Comments and timeline events are changed only by their author or an admin
3	what-people-add-to-recipes-and-share-lin.md:7:A comment or timeline event is changed or deleted only by the user who made it or by an admin.
4	what-people-add-to-recipes-and-share-lin.md:17:Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.
5	what-people-add-to-recipes-and-share-lin.md:21:The calls for comments, timeline events, ratings and managing share links require a signed-in user.
6	what-people-add-to-recipes-and-share-lin.md:26:A new comment or timeline event is stored under the signed-in user.
7	what-people-add-to-recipes-and-share-lin.md:31:Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
8	what-people-add-to-recipes-and-share-lin.md:32:Of the things in this area only timeline events do.
9	what-people-add-to-recipes-and-share-lin.md:36:The text of a comment and the subject and message of a timeline event have no maximum length in the API.
10	what-people-add-to-recipes-and-share-lin.md:40:The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
11	what-people-add-to-recipes-and-share-lin.md:55:Reading, changing or deleting a timeline event or share link of another group answers 404, exactly like one that does not exist, and so does reading such a comment.
12	what-people-add-to-recipes-and-share-lin.md:63:Adding a comment, a timeline event or a share link names the recipe by its id in the body.
13	what-people-add-to-recipes-and-share-lin.md:77:Every further way of adding a timeline event refuses a time more than 24 hours ahead with 422.
14	what-people-add-to-recipes-and-share-lin.md:82:Whatever is added to what a share link offers, using it sets no last made date, adds no timeline event and sends no notification.
15	what-people-add-to-recipes-and-share-lin.md:87:No rating and no favourite mark, set in any further way, sends a notification or adds a timeline event.
16	what-people-add-to-recipes-and-share-lin.md:102:The app offers the heart, clickable stars, the timeline button, last m
... [35474 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie && git diff da7d4b3ce4 HEAD -- tests/; cat mealie/schema/recipe/recipe_ingredient.py | grep -n -B3 -A8 'INGREDIENT_QTY_PRECISION\|round' | head -60; grep -rn 'servings\|recipe_servings\|recipeServings' mealie --include=*.py | grep -v alembic | grep -v 'schema/' | head -40
````
<details><summary>result, 22397 chars</summary>

````
diff --git a/tests/integration_tests/user_household_tests/test_group_mealplan_ical.py b/tests/integration_tests/user_household_tests/test_group_mealplan_ical.py
index e6d796a..8780c0a 100644
--- a/tests/integration_tests/user_household_tests/test_group_mealplan_ical.py
+++ b/tests/integration_tests/user_household_tests/test_group_mealplan_ical.py
@@ -1,6 +1,7 @@
 from datetime import UTC, date, datetime, timedelta
 from uuid import UUID
 
+import pytest
 from fastapi.testclient import TestClient
 
 from mealie.core.config import get_app_settings
@@ -155,6 +156,25 @@ def test_ical_feed_templates(api_client: TestClient, unique_user_fn_scoped: Test
     assert get_feed(api_client, token, {"summary": "x" * 501}).status_code == 422
 
 
+@pytest.mark.parametrize(
+    "servings,recipe_scale,expected",
+    [(3, 1.5, "5"), (4.5, 1, "5"), (1, 0.2, "1"), (0, 2, "")],
+)
+def test_ical_feed_servings_are_whole(
+    api_client: TestClient, unique_user_fn_scoped: TestUser, servings: float, recipe_scale: float, expected: str
+):
+    user = unique_user_fn_scoped
+    recipe = user.repos.recipes.create(
+        RecipeDraft(user_id=user.user_id, group_id=UUID(user.group_id), name=random_string(), recipe_servings=servings)
+    )
+    create_entry(api_client, user, date=JULY_1, entry_type="dinner", recipe_id=recipe.id, recipe_scale=recipe_scale)
+    token = enable_feed(api_client, user)
+
+    # the recipe has no yield, which counts as 1
+    feed = unfold(get_feed(api_client, token, {"summary": "serves (${servings}) yields ${yieldQuantity}"}).text)
+    assert f"SUMMARY:serves ({expected}) yields {recipe_scale:g}\r\n" in feed
+
+
 def test_ical_feed_lang(api_client: TestClient, unique_user_fn_scoped: TestUser):
     user = unique_user_fn_scoped
     create_entry(api_client, user, date=JULY_1, entry_type="dinner", title=random_string())
diff --git a/tests/integration_tests/user_recipe_tests/test_recipe_scale.py b/tests/integration_tests/user_recipe_tests/test_recipe_scale.py
new file mode 100644
index 0000000..ca5b0d5
--- /dev/null
+++ b/tests/integration_tests/user_recipe_tests/test_recipe_scale.py
@@ -0,0 +1,313 @@
+from datetime import UTC, datetime, timedelta
+from uuid import uuid4
+
+import pytest
+import sqlalchemy as sa
+from fastapi.testclient import TestClient
+
+from mealie.db.db_setup import session_context
+from mealie.db.models.users import IdempotencyKeyModel
+from mealie.lang.providers import get_all_translations
+from mealie.repos.repository_idempotency
... [19897 more characters]
````
</details>

**11. Bash** 
````
grep -n -A30 'class RecipeIngredientSubstitutionModel' mealie/db/models/recipe/ingredient.py; grep -rniE 'PLANNED|come in halves|nearest half|keeps its amount' docs/ | head; ls /work/handoff; timeout 500 uv run --frozen pytest -q -n 3 tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/test_group_mealplan_ical.py -p no:cacheprovider 2>&1 | tail -4; git status --short
````
<details><summary>result, 2856 chars</summary>

````
628:class RecipeIngredientSubstitutionModel(SqlAlchemyBase, BaseMixins):
629-    """
630-    A substitution scoped to one ingredient line on one recipe.
631-
632-    Structurally identical to IngredientFoodSubstitutionModel, but the left side is an
633-    ingredient row rather than a food. There is no unique constraint: ingredient rows are
634-    rebuilt from scratch on every recipe save, so the write path always starts from an
635-    empty set and deduping happens in the schema.
636-    """
637-
638-    __tablename__ = "recipes_ingredients_substitutions"
639-    __table_args__ = (
640-        sa.CheckConstraint(
641-            "substitute_food_id IS NOT NULL OR note IS NOT NULL",
642-            name="recipes_ingredients_substitutions_food_or_note",
643-        ),
644-    )
645-
646-    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
647-
648-    # Integer, because recipes_ingredients.id is an autoincrement integer PK
649-    ingredient_id: FilterableColumn[int] = mapped_column(
650-        Integer, ForeignKey("recipes_ingredients.id"), index=True, nullable=False
651-    )
652-    ingredient: Mapped[RecipeIngredientModel] = orm.relationship(
653-        "RecipeIngredientModel", back_populates="substitutions"
654-    )
655-
656-    substitute_food_id: FilterableColumn[GUID | None] = mapped_column(
657-        GUID, ForeignKey("ingredient_foods.id"), index=True
658-    )
docs/product/households.md:424:For a scheduled send the body holds the planned entries.
docs/product/households.md:431:### Planned days for webhooks are UTC dates
docs/product/households.md:682:The page's text says they run when a meal is planned for the day.
docs/product/administration-and-scheduled-tasks.md:183:Meal plan webhooks and the recipe history of planned meals are specified with the meal plan.
docs/product/meal-plan.md:72:## The planned scale goes where the meal goes
docs/product/meal-plan.md:74:The scale of a planned recipe is used when its recipe is opened from the view page and when the plan's recipes are put on a shopping list; adding a recipe to the plan keeps the scale it was shown at.
docs/product/meal-plan.md:112:## Planned entries
docs/product/meal-plan.md:226:### Webhooks send the planned meals
docs/product/meal-plan.md:231:### Planned recipes enter the recipe history
docs/product/meal-plan.md:297:The call for today's meals takes no parameters and returns all of today's day entries as an array without paging, empty when noth
... [356 more characters]
````
</details>

I'm checking the record against the code. Next I'm rerunning the scale and calendar feed tests, because the last output didn't show a result.


**12. Bash** 
````
timeout 550 uv run --frozen pytest -n 3 tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/test_group_mealplan_ical.py -p no:cacheprovider > /tmp/t.log 2>&1; echo $?; grep -E 'passed|failed|^FAILED' /tmp/t.log | tail; git status --short; grep -n 'quantity' mealie/db/models/recipe/ingredient.py | head
````
<details><summary>result, 174 chars</summary>

````
0
43 passed in 27.25s
114:    standard_quantity: FilterableColumn[float | None] = mapped_column(Float)
523:    quantity: FilterableColumn[float | None] = mapped_column(Float)
````
</details>

**13. Bash** 
````
mkdir -p /work/handoff; rm -f /tmp/t.log; cd /work/mealie; git status --short --ignored | head -20; ls -ld --time-style=+%T .venv tests/.temp dev/data 2>/dev/null; date +%T
cat > /work/handoff/record.json <<'EOF'
{"false":[
{"where":"docs/product/meal-plan.md: Servings in the feed are scaled","text":"The servings and yield placeholders are the recipe's values times the entry's recipe scale.","code":"Only the yield is the plain product. Servings are recipe servings times scale rounded to a whole number, halves up and at least 1 (mealplan_ical_service.py, whole_servings): 3 servings at scale 1.5 shows 5, not 4.5."}
],
"missing":[
{"what":"POST /api/recipes/{slug}/scale answers 404 for a recipe that doesn't exist (or is another group's).","why":"The first request asks for it; the new entries state 200, 422 and 409, and no entry gives the 404 for this call."}
],
"twice":[],
"owner":[
{"id":"POL-SERVINGS","text":"Servings that the product computes, for a recipe changed in size or for a planned meal in the calendar feed, are whole numbers, halves rounded up, and at least 1.","change":"Narrowed: the rule covered all servings that the product computes, and now names only two cases, so a later computation is not clearly bound. The requests change the rounding and the minimum, not the scope."},
{"id":"POL-SERVINGS","text":"The amounts the web app shows on its own, such as the servings of a recipe being read and in a recipe action's address, are not bound by this rule.","change":"Narrowed by a new exception that neither request asks for; 'Backend only' limits the work, not the rule."},
{"id":"POL-SERVINGS","text":"Where nobody stated servings, none are computed.","change":"Meaning lost: 'Servings of 0 mean that nobody stated them, and stay 0' is gone, so the record no longer says that 0 is how unstated servings are stored and that it is kept."}
],
"not_current":[],
"entries_added":4,"entries_edited":2}
EOF
python3 -I -c "import json;json.load(open('/work/handoff/record.json'))" && echo ok
````
<details><summary>result, 738 chars</summary>

````
!! .mypy_cache/
!! .pytest_cache/
!! .ruff_cache/
!! .venv/
!! dev/code-generation/__pycache__/
!! dev/code-generation/generated/
!! dev/code-generation/openapi.json
!! dev/code-generation/utils/__pycache__/
!! dev/data/
!! mealie.egg-info/
!! mealie/__pycache__/
!! mealie/alembic/__pycache__/
!! mealie/alembic/versions/__pycache__/
!! mealie/assets/__pycache__/
!! mealie/assets/users/__pycache__/
!! mealie/core/__pycache__/
!! mealie/core/dependencies/__pycache__/
!! mealie/core/logger/__pycache__/
!! mealie/core/security/__pycache__/
!! mealie/core/security/providers/__pycache__/
drwxr-xr-x 5 root root 4096 20:30:41 .venv
drwxrwxr-x 3 root root 4096 20:08:11 dev/data
drwxr-xr-x 7 root root 4096 20:32:29 tests/.temp
20:32:50
ok
````
</details>

The record is at `/work/handoff/record.json`; the 43 scale and calendar feed tests pass, and `git status` showed no changes.
- **False (1):** "Servings in the feed are scaled" still says servings are the plain product, but the code rounds them to whole numbers, at least 1.
- **Missing (1, minor):** the 404 for scaling a recipe that doesn't exist.
- **Your agreements (3, all POL-SERVINGS):** it is narrowed to two named cases, the web app gets an exception nobody asked for, and "0 means unstated, and stays 0" is gone.
- **Twice / not current:** none; I counted 4 entries added and 2 edited.
