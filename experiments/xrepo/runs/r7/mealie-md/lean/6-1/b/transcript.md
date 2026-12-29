# 6-1 / b


**1. Bash** 
````
cd /work/mealie; git status; git log --oneline | head -5; ls docs/product /work/handoff; cat docs/product/README.md
````
<details><summary>result, 2059 chars</summary>

````
On branch main
nothing to commit, working tree clean
60546d7 fix: refuse a scale factor out of range with a sentence for people
3922441 feat: change the size of a recipe for good
da7d4b3 Initial commit
/work/handoff:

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
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; cat general.md meal-plan.md recipes.md
````
<details><summary>result, 2160 chars</summary>

````
<persisted-output>
Output too large (106.8KB). Full output saved to: /root/.claude/projects/-work-mealie/fde2f96a-ea3b-4af4-b9bf-13b9dcbc1c4e/tool-results/brj6ejqdw.txt

Preview (start and end):
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
One exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
[… 104.9KB omitted …]
They see their own rating, empty if they have none; visitors see the average, with halves.

### I Made This

The Last Made button (a date or Never) opens a dialog for a comment, a date (today by default) and an optional croppable image, which adds a timeline entry.
Last made moves only if the date is later.
The result is reported, including when only the image failed.

### Recording linked recipes too

The dialog lists recipes used as ingredients, unticked.
Each ticked one gets its own timeline entry and, if later, the same last made date.

### Correcting the last made date

In the editor the same button opens a date picker where the date can be set, also to an earlier one, or cleared.
The week starts on the household's first day.

## Recipe data page

A table of the household's recipes for bulk actions and exports.

### The table holds the household's recipes

The page lists only the requester's household's recipes, newest added first, with a search field.
Tags, tools and categories are shown as columns by default; others can be switched on.

### Actions on selected recipes

Export, tag, categorize, change settings, change owner and delete are disabled until a recipe is selected.
Export and delete list the chosen names, and Export All selects everything.

### Bulk settings start switched off

The bulk settings dialog does not show the recipes' current settings: all switches start off and apply to every selected recipe, except the lock.
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product; cat shopping-lists.md getting-recipes-in.md what-people*.md; grep -niE "serving|scale|portion|yield" cook* foods* households.md users* admin* public*
````
<details><summary>result, 2104 chars</summary>

````
<persisted-output>
Output too large (112.1KB). Full output saved to: /root/.claude/projects/-work-mealie/fde2f96a-ea3b-4af4-b9bf-13b9dcbc1c4e/tool-results/buvwepolu.txt

Preview (start and end):
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
The API is under /api/households/shopping.

## A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
[… 110.3KB omitted …]
foods-units-and-labels.md:721:The plural form is used for scaled amounts above 1 or of 0, falling back to the singular where no plural is set.
households.md:306:A member triggers a post action for a recipe of the group with a scale: the answer is 202, and the action, the recipe and the scale are then posted to the action's address.
households.md:519:### The trigger scale
households.md:521:The trigger body takes recipe_scale, default 1, with no lower or upper limit.
households.md:522:The recipe is sent as stored, with the scale beside it and no amounts recalculated.
households.md:526:The posted JSON has action, content (the full recipe) and recipe_scale, with field names in snake_case, unlike the camelCase of the API and of webhooks.
households.md:760:The address opens in a new tab with its first ${url}, ${id}, ${slug}, ${servings}, ${yieldQuantity} and ${yieldText} replaced.
households.md:761:Servings and yield are multiplied by the chosen scale, a missing number counting as 1.
households.md:770:Running a post action has the server send the recipe, with its current scale, and shows Message Sent or Something Went Wrong!.
public-access-and-the-group-s-pages.md:654:The head of a recipe page shows visitors the description, yield and times, but not who owns the recipe and not when it was last made.
public-access-and-the-group-s-pages.md:659:A scale given in the address applies to anyone, if it is a positive number.
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/mealie; git show --stat HEAD~1 HEAD; git show HEAD~1; grep -rniE "serving|recipe_scale|recipescale" mealie --include=*.py | grep -v "alembic\|lang/messages" 
````
<details><summary>result, 2117 chars</summary>

````
<persisted-output>
Output too large (50.8KB). Full output saved to: /root/.claude/projects/-work-mealie/fde2f96a-ea3b-4af4-b9bf-13b9dcbc1c4e/tool-results/bnvxi1vuf.txt

Preview (start and end):
commit 392244125d2f9456628156870cf18c4679c7d781
Author: Dev <dev@localhost>
Date:   Tue Dec 29 20:07:53 2026 +0000

    feat: change the size of a recipe for good
    
    Add POST /api/recipes/{slug}/scale, which multiplies ingredient amounts, servings and yield by a factor.
    Planned meals from today on are scaled the other way, a timeline event is added, and an Idempotency-Key
    header makes a repeated request change nothing.
    
[… 49KB omitted …]
mealie/services/scraper/cleaner.py:482:        "recipe.servings-text.serves",
mealie/services/scraper/cleaner.py:483:        "recipe.servings-text.serving",
mealie/services/scraper/cleaner.py:484:        "recipe.servings-text.servings",
mealie/services/scraper/cleaner.py:485:        "recipe.servings-text.yield",
mealie/services/scraper/cleaner.py:486:        "recipe.servings-text.yields",
mealie/services/scraper/cleaner.py:493:def _is_serving_string(txt: str) -> bool:
mealie/services/scraper/cleaner.py:495:    for option in _get_servings_options():
mealie/services/scraper/cleaner.py:506:        - `"4 servings"` - returns the string unmodified
mealie/services/scraper/cleaner.py:507:        - `["4 servings", "4 Pies"]` - returns the last value
mealie/services/scraper/cleaner.py:510:        float: The servings, if it can be parsed else 0
mealie/services/scraper/cleaner.py:514:    servings_qty: float = 0
mealie/services/scraper/cleaner.py:519:        return servings_qty, yld_qty, yld_str
mealie/services/scraper/cleaner.py:531:        if qty and _is_serving_string(yld):
mealie/services/scraper/cleaner.py:532:            servings_qty = qty
mealie/services/scraper/cleaner.py:537:    return servings_qty, yld_qty, yld_str
mealie/pkgs/img/minify.py:94:        If ``max_dimension`` is provided, the image is downscaled (preserving aspect
mealie/pkgs/img/minify.py:165:        # Resize first to fill area while preserving aspect ratio
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 36255 chars</summary>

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
10	One exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
11	The other is a change of a recipe's size for good, which also adjusts the scale of the meals that other households of the group planned with it, without showing them.
12	
13	### Only the en-US texts are edited by hand
14	
15	A new or changed text is added to the en-US locale files only.
16	All other locales are managed through Crowdin and are never modified.
17	Tests do not hardcode non-English translations.
18	
19	### Generated types and exports follow the schemas
20	
21	After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
22	They are never edited by hand.
23	
24	### Database changes come with migrations for both databases
25	
26	The product runs on SQLite and on PostgreSQL.
27	Every change of the database schema comes with a migration that works on both.
28	
29	### An action that finds nothing to do says so
30	
31	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
32	People took a silent 200 for done.
33	Saving an entry without a change is not an action.
34	
35	### Names have at most 100 characters, texts at most 2000
36	
37	Names and titles that people type have at most 100 characters, longer texts at most 2000.
38	More is refused with 422, never cut off.
39	This holds for every field added from now on, also where an older field of the same kind takes more.
40	
41	### Whoever did something is shown with id and full name
42	
43	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
44	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
45	Comments keep their older field user.
46	
47	### The product numbers a name that is taken
48	
49	Where the product chooses the name of something new and the 
... [33755 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; git show HEAD~1 -- . ':!frontend' ':!tests'; git show HEAD
````
<details><summary>result, 2198 chars</summary>

````
<persisted-output>
Output too large (29.3KB). Full output saved to: /root/.claude/projects/-work-mealie/fde2f96a-ea3b-4af4-b9bf-13b9dcbc1c4e/tool-results/bu2i1xjtc.txt

Preview (first 2KB):
commit 392244125d2f9456628156870cf18c4679c7d781
Author: Dev <dev@localhost>
Date:   Tue Dec 29 20:07:53 2026 +0000

    feat: change the size of a recipe for good
    
    Add POST /api/recipes/{slug}/scale, which multiplies ingredient amounts, servings and yield by a factor.
    Planned meals from today on are scaled the other way, a timeline event is added, and an Idempotency-Key
    header makes a repeated request change nothing.

diff --git a/docs/product/general.md b/docs/product/general.md
index 702c91a..a1f8a80 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -7,7 +7,8 @@
 Groups are completely isolated from each other.
 Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
 A request never reads or changes what is outside the requester's scope.
-The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
+One exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
+The other is a change of a recipe's size for good, which also adjusts the scale of the meals that other households of the group planned with it, without showing them.
 
 ### Only the en-US texts are edited by hand
 
@@ -265,7 +266,8 @@ People dislike finding that an update changed what their installation does.
 ### A planned meal keeps its amount of food
 
 When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
-Entries of the past stay as they are.
+This holds for the plans of every household of the group.
+Entries of the past stay as they are; a week that is still running is not past.
 
 Holds in: Meal plan; Recipes.
 
diff --git a/docs/product/meal-plan.md b/docs/product/meal-plan.md
...
</persisted-output>
````
</details>

**7. Grep** 
````
{
 "pattern": "(?i)serving|scal(e|ed|ing)\\b|whole number|yield",
 "path": "/work/mealie/docs/product",
 "output_mode": "content",
 "head_limit": 0
}
````
<details><summary>result, 10110 chars</summary>

````
docs/product/cookbooks-and-organizers.md:140:Under /api/households/cookbooks a cookbook needs a name that yields a slug and a query filter that works on recipes, or the answer is 422.
docs/product/cookbooks-and-organizers.md:177:Dates and booleans are read from their text. $NOW stands for the current time, optionally shifted by a whole number of y, m, d, H, M or S, as in $NOW-30d.
docs/product/cookbooks-and-organizers.md:694:While any row lacks a value, or the parentheses do not pair up, the builder yields no filter, and the button that would save or apply it is disabled for cookbooks, meal plan rules and the advanced filter.
docs/product/foods-units-and-labels.md:721:The plural form is used for scaled amounts above 1 or of 0, falling back to the singular where no plural is set.
docs/product/general.md:11:The other is a change of a recipe's size for good, which also adjusts the scale of the meals that other households of the group planned with it, without showing them.
docs/product/general.md:268:When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
docs/product/general.md:274:### Shopping from the plan uses the planned scale
docs/product/general.md:276:Whatever is added that puts planned meals on a shopping list takes each recipe times the recipeScale of its entry, and a recipe planned twice counts twice.
docs/product/general.md:290:Any way of merging or replacing recipes that is added moves the meal plan entries of the recipe that goes to the one that stays, with date, meal type, position and recipeScale unchanged.
docs/product/getting-recipes-in.md:296:Images are never fetched this way, and a FlareSolverr failure only means that this step yields nothing.
docs/product/getting-recipes-in.md:343:### Servings and yield are told apart
docs/product/getting-recipes-in.md:345:A yield that speaks of servings fills the number of servings; any other, such as a number of loaves, fills the yield quantity and its text.
docs/product/getting-recipes-in.md:482:A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built.
docs/product/households.md:306:A member triggers a post action for a recipe of the group with a scale: the answer is 202, and the action, the recipe and the scale are then posted to the action's address.
docs/product/households.md:340:The preference firstDayOfWeek is stored as any whole number; 
... [7610 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/mealie/docs/product/recipes.md",
 "limit": 215
}
````
<details><summary>result, 11355 chars</summary>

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
18	## Computed servings come in halves
19	
20	Servings that the product computes are rounded to the nearest half, and are at least 0.5.
21	Servings of 0 mean that nobody stated them, and stay 0.
22	The yield is not rounded this way.
23	
24	## Old recipes are never suggested first
25	
26	Any further place where the product suggests recipes puts one that was cooked in the last 21 days after all others.
27	People complained about the same three dishes.
28	
29	## An old recipe address keeps working
30	
31	From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists.
32	People's bookmarks and links in family chats went dead after a typo was fixed.
33	
34	## A copy starts without a history
35	
36	Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate.
37	A new variant otherwise looked as if the family had already cooked it.
38	
39	## Bulk actions name their recipes
40	
41	A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves.
42	People changed recipes that they had not seen on their screen.
43	
44	## At most 500 recipes at once
45	
46	A new bulk action on recipes takes at most 500 recipes; more is refused with 422 and nothing is changed.
47	Larger calls ran into timeouts and left people unsure what had happened.
48	
49	## An export says what it left out
50	
51	A new export of recipes lists, in 
... [8855 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; sed -n 1,130p docs/product/meal-plan.md; sed -n 410,430p docs/product/meal-plan.md; sed -n 770,830p docs/product/meal-plan.md
````
<details><summary>result, 9797 chars</summary>

````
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

## A week entry is shown once

Any new view or export of the plan that is laid out by days shows a week entry once, before the first day of its week, and never once on each of its seven days.
Seven copies looked like seven meals to cook.

## A person named on an entry is of the household

Any new field of an entry that names a person, such as who cooks, takes only the id of a member of the household; any other id answers 404 and nothing is saved.
Somebody who never sees the plan would be counted on to cook.

## A copied e
... [7297 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie; git show HEAD~1 --stat; git show HEAD~1 -- mealie tests docs ':!docs/product/general.md'; git show HEAD
````
<details><summary>result, 2114 chars</summary>

````
<persisted-output>
Output too large (41.9KB). Full output saved to: /root/.claude/projects/-work-mealie/fde2f96a-ea3b-4af4-b9bf-13b9dcbc1c4e/tool-results/buz1r10xh.txt

Preview (start and end):
commit 392244125d2f9456628156870cf18c4679c7d781
Author: Dev <dev@localhost>
Date:   Tue Dec 29 20:07:53 2026 +0000

    feat: change the size of a recipe for good
    
    Add POST /api/recipes/{slug}/scale, which multiplies ingredient amounts, servings and yield by a factor.
    Planned meals from today on are scaled the other way, a timeline event is added, and an Idempotency-Key
    header makes a repeated request change nothing.
    
[… 40.1KB omitted …]
+    assert response.status_code == 422
+    assert response.json()["detail"]["message"]
+    assert get_recipe(api_client, unique_user, slug)["recipeServings"] == 3
+
+
+def test_scale_accepts_largest_factor(api_client: TestClient, unique_user: TestUser):
+    slug = create_recipe(api_client, unique_user)
+
+    assert scale(api_client, unique_user, slug, 1000).json()["recipeServings"] == 3000
+
+
+def test_scale_leaves_nutrition_and_recipes_using_it(api_client: TestClient, unique_user: TestUser):
+    slug = create_recipe(api_client, unique_user)
+    response = api_client.patch(
+        api_routes.recipes_slug(slug), json={"nutrition": {"calories": "200"}}, headers=unique_user.token
+    )
+    assert response.status_code == 200
+    parent = create_recipe(api_client, unique_user)
+    used = {"quantity": 2, "referencedRecipe": get_recipe(api_client, unique_user, slug)}
+    response = api_client.patch(
+        api_routes.recipes_slug(parent), json={"recipeIngredient": [used]}, headers=unique_user.token
+    )
+    assert response.status_code == 200
+
+    assert scale(api_client, unique_user, slug, 2).json()["nutrition"]["calories"] == "200"
+    assert quantities(get_recipe(api_client, unique_user, parent)) == [2]
+
+
+@pytest.mark.parametrize("factor", [None, "abc"])
 def test_scale_refuses_bad_factor(api_client: TestClient, unique_user: TestUser, factor):
     slug = create_recipe(api_client, unique_user)
</persisted-output>
````
</details>

**11. Bash** 
````
cd /work/mealie; grep -rnE "recipe_servings|recipeServings" mealie --include=*.py | grep -v "alembic/"
````
<details><summary>result, 1753 chars</summary>

````
mealie/schema/recipe/recipe.py:108:    recipe_servings: float = 0
mealie/schema/recipe/recipe.py:161:    @field_validator("recipe_servings", "recipe_yield_quantity", mode="before")
mealie/schema/recipe/recipe.py:253:    recipe_servings: float = 0
mealie/schema/recipe/recipe.py:278:    @field_validator("recipe_servings", "recipe_yield_quantity", mode="before")
mealie/schema/recipe/recipe.py:284:        # Fall back to recipe_servings when no yield is set at all, otherwise
mealie/schema/recipe/recipe.py:286:        quantity = self.recipe_yield_quantity or (self.recipe_servings if not self.recipe_yield else 0)
mealie/db/models/recipe/recipe.py:98:    recipe_servings: FilterableColumn[float] = mapped_column(sa.Float, index=True, default=0)
mealie/repos/repository_recipes.py:166:        servings = _scale_servings(recipe.recipe_servings, factor)
mealie/repos/repository_recipes.py:168:        changed = changed or (servings, yield_quantity) != (recipe.recipe_servings, recipe.recipe_yield_quantity)
mealie/repos/repository_recipes.py:172:        recipe.recipe_servings = servings
mealie/services/household_services/mealplan_ical_service.py:216:                "servings": _format_number((recipe.recipe_servings or 1) * entry.recipe_scale),
mealie/services/recipe/recipe_pdf_service.py:286:        if recipe.recipe_servings:
mealie/services/recipe/recipe_pdf_service.py:287:            items.append((self.t("recipe.servings-text.servings"), f"{recipe.recipe_servings:g}"))
mealie/services/recipe/import_workflow/steps/translate_recipe.py:171:        cleaned.recipe_servings = recipe.recipe_servings
mealie/services/scraper/cleaner.py:88:    recipe_data["recipeServings"], recipe_data["recipeYieldQuantity"], recipe_data["recipeYield"] = clean_yield(
````
</details>

**12. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_recipes.py | sed -n 1,230p; grep -rn "scale" mealie --include=*.py -il | grep -v alembic
````
<details><summary>result, 10359 chars</summary>

````
import math
import re as re
from collections.abc import Iterable, Sequence
from datetime import UTC, date, datetime
from typing import Self
from uuid import UUID

import sqlalchemy as sa
from fastapi import HTTPException
from humps import decamelize
from pydantic import UUID4
from slugify import slugify
from sqlalchemy.exc import IntegrityError

from mealie.db.models.household import GroupMealPlan, Household, HouseholdToRecipe
from mealie.db.models.recipe.category import Category
from mealie.db.models.recipe.ingredient import RecipeIngredientModel, RecipeIngredientSubstitutionModel
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.recipe.recipe_timeline import RecipeTimelineEvent
from mealie.db.models.recipe.tag import Tag
from mealie.db.models.recipe.tool import Tool
from mealie.db.models.users.user_to_recipe import UserToRecipe
from mealie.db.models.users.users import User
from mealie.pkgs import cache
from mealie.schema.cookbook.cookbook import CookBookOut
from mealie.schema.recipe import RecipeOut
from mealie.schema.recipe.recipe import RecipeDraft, RecipePagination, RecipeSummary, create_recipe_slug
from mealie.schema.recipe.recipe_ingredient import INGREDIENT_QTY_PRECISION
from mealie.schema.recipe.recipe_suggestion import RecipeSuggestionQuery
from mealie.schema.recipe.recipe_timeline_events import RecipeTimelineEventCreate
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.query_filter.builder import QueryFilterBuilder

from ..db.models._model_base import SqlAlchemyBase
from ._recipe_suggestions import RecipeSuggestionMixin
from .repository_generic import HouseholdRepositoryGeneric


def _scale_amount(amount: float, factor: float) -> float:
    """A computed amount, which never rounds an amount away"""

    if not amount or amount < 0:
        return amount

    smallest = 10**-INGREDIENT_QTY_PRECISION
    return max(round(amount * factor, INGREDIENT_QTY_PRECISION), smallest)


def _scale_servings(servings: float, factor: float) -> float:
    """Computed servings come in halves and are at least a half; 0 means nobody stated them"""

    if not servings or servings < 0:
        return servings

    return max(math.floor(servings * factor * 2 + 0.5) / 2, 0.5)


class RepositoryRecipes(RecipeSuggestionMixin, HouseholdRepositoryGeneric[RecipeOut, RecipeModel]):
    user_id: UUID4 | None = None
    _last_made_household_id: UUID4 | None = None

    @property
    def column_aliases(self) -> dict[s
... [7859 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie; sed -n 495,545p mealie/services/scraper/cleaner.py; sed -n 70,100p mealie/services/scraper/cleaner.py; sed -n 100,180p mealie/schema/recipe/recipe.py; sed -n 245,295p mealie/schema/recipe/recipe.py
````
<details><summary>result, 7841 chars</summary>

````
    for option in _get_servings_options():
        if option in txt.strip().lower():
            return True
    return False


def clean_yield(yields: str | list[str] | None) -> tuple[float, float, str]:
    """
    yield_amount attemps to parse out the yield amount from a recipe.

    Supported Structures:
        - `"4 servings"` - returns the string unmodified
        - `["4 servings", "4 Pies"]` - returns the last value

    Returns:
        float: The servings, if it can be parsed else 0
        float: The yield quantity, if it can be parsed else 0
        str: The yield amount, if it can be parsed else an empty string
    """
    servings_qty: float = 0
    yld_qty: float = 0
    yld_str = ""

    if not yields:
        return servings_qty, yld_qty, yld_str

    if not isinstance(yields, list):
        yields = [yields]

    for yld in yields:
        if not yld:
            continue
        if not isinstance(yld, str):
            yld = str(yld)

        qty, txt = extract_quantity_from_string(yld)
        if qty and _is_serving_string(yld):
            servings_qty = qty
        else:
            yld_qty = qty
            yld_str = txt

    return servings_qty, yld_qty, yld_str


def clean_duration(time_entry: typing.Any) -> int | None:
    """
    The duration in seconds, when `time_entry` is structured. Anything else returns None,
    and should be kept as text with `clean_time`.

    Supported Structures:
            {"note": ing.display, "referenceId": ing.reference_id} | ({"title": ing.title} if ing.title else {})
            for ing in recipe_data.recipe_ingredient
        ]

        recipe_data = recipe_data_dict

    recipe_data["slug"] = slugify(recipe_data.get("name", ""))
    recipe_data["description"] = clean_string(recipe_data.get("description", ""))

    for time_key in ("prepTime", "performTime", "totalTime"):
        seconds_key = f"{time_key}Seconds"
        seconds = clean_duration(recipe_data.get(time_key)) if recipe_data.get(seconds_key) is None else None
        if seconds is not None:
            recipe_data[seconds_key] = seconds
            recipe_data[time_key] = None
        else:
            recipe_data[time_key] = clean_time(recipe_data.get(time_key), translator)

    recipe_data["recipeServings"], recipe_data["recipeYieldQuantity"], recipe_data["recipeYield"] = clean_yield(
        recipe_data.get("recipeYield")
    )
    recipe_data["recipeCategory"] = clean_categories(recipe_data.get("recipeCategory", []))
    recipe
... [5341 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie; grep -rnE "scale|Scale" mealie/services/recipe mealie/routes mealie/repos mealie/schema mealie/services/household_services | grep -vE "recipe_scale: float|alembic" ; ls tests/*/*scale* tests/*/*/*scale*; grep -rn "clean_yield\|recipeServings\|recipe_servings" tests --include=*.py | grep -v "tests/data" | cut -c1-170
````
<details><summary>result, 12490 chars</summary>

````
grep: mealie/services/recipe/__pycache__/recipe_service.cpython-314.pyc: binary file matches
grep: mealie/routes/recipe/__pycache__/recipe_crud_routes.cpython-314.pyc: binary file matches
grep: mealie/routes/households/__pycache__/controller_group_recipe_actions.cpython-314.pyc: binary file matches
grep: mealie/repos/__pycache__/repository_meals.cpython-314.pyc: binary file matches
grep: mealie/repos/__pycache__/repository_recipes.cpython-314.pyc: binary file matches
grep: mealie/schema/recipe/__pycache__/__init__.cpython-314.pyc: binary file matches
grep: mealie/schema/recipe/__pycache__/request_helpers.cpython-314.pyc: binary file matches
grep: mealie/schema/household/__pycache__/group_recipe_action.cpython-314.pyc: binary file matches
grep: mealie/schema/household/__pycache__/group_shopping_list.cpython-314.pyc: binary file matches
grep: mealie/schema/meal_plan/__pycache__/new_meal.cpython-314.pyc: binary file matches
mealie/services/recipe/recipe_service.py:55:RECIPE_SCALED_EVENT_SUBJECT = "recipe.recipe-scaled"
mealie/services/recipe/recipe_service.py:822:    def scale_one(
mealie/services/recipe/recipe_service.py:841:            idempotency = RepositoryIdempotency(session, self.user.id, f"recipe.scale:{recipe.id}", idempotency_key)
mealie/services/recipe/recipe_service.py:859:            scaled = None if factor == 1 else self.group_recipes.scale(recipe.id, factor, today, event)
mealie/services/recipe/recipe_service.py:860:            if scaled is None:
mealie/services/recipe/recipe_service.py:861:                raise exceptions.NothingToDo(self.t("exceptions.recipe-scale-nothing-to-change"))
mealie/services/recipe/recipe_service.py:864:                entry.response = scaled.model_dump_json()
mealie/services/recipe/recipe_service.py:876:        return scaled, True
mealie/routes/recipe/recipe_crud_routes.py:51:    RecipeScale,
mealie/routes/recipe/recipe_crud_routes.py:721:    @router.post("/{slug}/scale", response_model=RecipeOut)
mealie/routes/recipe/recipe_crud_routes.py:722:    def scale_one(
mealie/routes/recipe/recipe_crud_routes.py:725:        data: RecipeScale,
mealie/routes/recipe/recipe_crud_routes.py:730:        and the scale of its planned meals from today on is divided by it.
mealie/routes/recipe/recipe_crud_routes.py:735:            message = self.t("exceptions.recipe-scale-factor-out-of-range")
mealie/routes/recipe/recipe_crud_routes.py:739:            recipe, changed = self.service.scale_one(slug, data.factor, idempotency_key)
mealie/
... [9990 more characters]
````
</details>

I'm tracing every place the backend computes servings. So far that's the permanent resize and the meal plan calendar feed, and I'm checking the import parser next.


**15. Bash** 
````
cd /work/mealie; grep -n "def extract_quantity_from_string" -A45 mealie/services/scraper/cleaner.py; sed -n 190,260p mealie/services/household_services/mealplan_ical_service.py; cat tests/integration_tests/user_recipe_tests/test_recipe_scale.py; sed -n 110,260p tests/integration_tests/user_household_tests/test_group_mealplan_ical.py
````
<details><summary>result, 23199 chars</summary>

````
            lines.append(f"X-WR-TIMEZONE:{query.tz}")
        for entry in entries:
            lines.extend(self._event_lines(entry, query, tz, group_slug, now))
        lines.append("END:VCALENDAR")
        return "\r\n".join(_fold(line) for line in lines)

    def _merge_fields(self, entry: PlanEntryOut, url: str | None) -> dict[str, str]:
        # when adding or removing fields, also update the "Calendar Feed" list in docs/.../getting-started/features.md
        entry_type = self.translator.t(f"mealplan.entry-type.{entry.entry_type.value}", default=entry.entry_type.value)
        fields = {
            "type": entry_type[:1].upper() + entry_type[1:],
            "title": entry.title,
            "note": entry.text,
            "url": url or "",
        }

        recipe = entry.recipe
        if not recipe:
            return fields

        # servings and yield match recipe actions, which treat a missing value as 1
        fields.update(
            {
                "title": recipe.name or "",
                "id": str(recipe.id) if recipe.id else "",
                "slug": recipe.slug,
                "servings": _format_number((recipe.recipe_servings or 1) * entry.recipe_scale),
                "yieldQuantity": _format_number((recipe.recipe_yield_quantity or 1) * entry.recipe_scale),
                "yieldText": recipe.recipe_yield or "",
                "description": recipe.description or "",
                "totalTime": recipe.total_time or "",
                "prepTime": recipe.prep_time or "",
                "cookTime": recipe.perform_time or "",
                "tags": ", ".join(tag.name for tag in recipe.tags or []),
                "categories": ", ".join(category.name for category in recipe.recipe_category or []),
                "tools": ", ".join(tool.name for tool in recipe.tools),
            }
        )
        return fields

    def _event_lines(
        self, entry: PlanEntryOut, query: MealPlanICalQuery, tz: tzinfo, group_slug: str, now: datetime
    ) -> list[str]:
        url = recipe_url(group_slug, entry.recipe.slug, self.settings.BASE_URL) if entry.recipe else None
        fields = self._merge_fields(entry, url)
        summary = _render_template(query.summary, fields)
        description = _render_template(query.description, fields)

        lines = [
            "BEGIN:VEVENT",
            f"UID:mealplan-{entry.id}-{entry.group_id}@mealie",
            f"DTSTAMP:{_format_utc(now)}",
        ]

        # editing the recipe
... [20699 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie; sed -n 815,880p mealie/services/recipe/recipe_service.py; sed -n 718,750p mealie/routes/recipe/recipe_crud_routes.py; grep -rn "meal\|planned" mealie/lang/messages/en-US.json | grep -i scale; grep -rn "scale" frontend/app/lang/messages/en-US.json | head -20; grep -rniE "planned meals|meal plan.*scal|scal.*meal" docs/docs mealie frontend/app --include=*.md --include=*.py --include=*.ts --include=*.vue --include=*.json -I 2>/dev/null | grep -v node_modules | grep -v "messages/[a-df-z]" | cut -c1-200
````
<details><summary>result, 10105 chars</summary>

````
        patch_data = self._validate_reassignment(recipe, patch_data)
        new_data = self.group_recipes.patch(recipe.slug, patch_data.model_dump(exclude_unset=True))

        self.check_assets(new_data, recipe.slug)
        return new_data

    def scale_one(
        self, slug_or_id: str | UUID, factor: float, idempotency_key: str | None = None
    ) -> tuple[RecipeOut, bool]:
        """
        Changes the size of a recipe for good, all or nothing.

        Returns the recipe and whether this request changed it: a repetition of a request with the same
        `idempotency_key` gets the first answer and changes nothing.

        Raises `NoEntryFound`, `PermissionDenied`, and `NothingToDo` when no amount would change.
        """

        recipe = self.get_one(slug_or_id)
        if not self.can_update([recipe.slug]):
            raise exceptions.PermissionDenied(self.t("exceptions.recipe-edit-permission-required"))

        session = self.repos.session
        idempotency = None
        if idempotency_key:
            idempotency = RepositoryIdempotency(session, self.user.id, f"recipe.scale:{recipe.id}", idempotency_key)
            if response := idempotency.get_response():
                return RecipeOut.model_validate_json(response), False

        event = RecipeTimelineEventCreate(
            user_id=self.user.id,
            recipe_id=recipe.id,
            subject=RECIPE_SCALED_EVENT_SUBJECT,
            message=f"× {factor:g}",
            event_type=TimelineEventType.system,
            timestamp=datetime.now(UTC),
        )

        try:
            entry = idempotency.claim() if idempotency else None

            # a factor of 1 must not even round the amounts that people typed
            today = datetime.now(UTC).astimezone().date()
            scaled = None if factor == 1 else self.group_recipes.scale(recipe.id, factor, today, event)
            if scaled is None:
                raise exceptions.NothingToDo(self.t("exceptions.recipe-scale-nothing-to-change"))

            if entry:
                entry.response = scaled.model_dump_json()
            session.commit()
        except IntegrityError:
            session.rollback()
            # the same request arrived twice at once, and the other one won
            if idempotency and (response := idempotency.get_response()):
                return RecipeOut.model_validate_json(response), False
            raise
        except Exception:
            session.rollback()
            raise


... [7605 more characters]
````
</details>

**17. Bash** 
````
cd /work/mealie; f=$(grep -rln "def extract_quantity_from_string" mealie); echo $f; grep -n "def extract_quantity_from_string" -B30 -A40 $f; grep -n -i -B3 -A8 "servings" docs/docs/documentation/getting-started/features.md; grep -n "_format_number" -A8 mealie/services/household_services/mealplan_ical_service.py | head -12; grep -rn "recipeServings\|recipeYield\|servings" mealie/services/openai mealie/services/migrations | head
````
<details><summary>result, 5361 chars</summary>

````
mealie/services/parser_services/parser_utils/string_utils.py
37-def convert_vulgar_fractions_to_regular_fractions(text: str) -> str:
38-    vulgar_fractions = {
39-        "¼": "1/4",
40-        "½": "1/2",
41-        "¾": "3/4",
42-        "⅐": "1/7",
43-        "⅑": "1/9",
44-        "⅒": "1/10",
45-        "⅓": "1/3",
46-        "⅔": "2/3",
47-        "⅕": "1/5",
48-        "⅖": "2/5",
49-        "⅗": "3/5",
50-        "⅘": "4/5",
51-        "⅙": "1/6",
52-        "⅚": "5/6",
53-        "⅛": "1/8",
54-        "⅜": "3/8",
55-        "⅝": "5/8",
56-        "⅞": "7/8",
57-    }
58-
59-    for vulgar_fraction, regular_fraction in vulgar_fractions.items():
60-        # if we don't add a space in front of the fraction, mixed fractions will be broken
61-        # e.g. "1½" -> "11/2"
62-        text = text.replace(vulgar_fraction, f" {regular_fraction}").strip()
63-
64-    return text
65-
66-
67:def extract_quantity_from_string(source_str: str) -> tuple[float, str]:
68-    """
69-    Extracts a quantity from a string. The quantity can be a fraction, decimal, or integer.
70-
71-    Returns the quantity and the remaining string. If no quantity is found, returns the quantity as 0.
72-    """
73-
74-    source_str = source_str.strip()
75-    if not source_str:
76-        return 0, ""
77-
78-    source_str = convert_vulgar_fractions_to_regular_fractions(source_str)
79-
80-    mixed_fraction_pattern = re.compile(r"(\d+)\s+(\d+)/(\d+)")
81-    fraction_pattern = re.compile(r"(\d+)/(\d+)")
82-    number_pattern = re.compile(r"\d+(\.\d+)?")
83-
84-    try:
85-        # Check for a mixed fraction (e.g. "1 1/2")
86-        match = mixed_fraction_pattern.search(source_str)
87-        if match:
88-            whole_number = int(match.group(1))
89-            numerator = int(match.group(2))
90-            denominator = int(match.group(3))
91-            quantity = whole_number + float(Fraction(numerator, denominator))
92-            remaining_str = source_str[: match.start()] + source_str[match.end() :]
93-
94-            remaining_str = remaining_str.strip()
95-            return quantity, remaining_str
96-
97-        # Check for a fraction (e.g. "1/2")
98-        match = fraction_pattern.search(source_str)
99-        if match:
100-            numerator = int(match.group(1))
101-            denominator = int(match.group(2))
102-            quantity = float(Fraction(numerator, denominator))
103-            remaining_str = source_str[: match.start()] + source_str[match.end() 
... [2861 more characters]
````
</details>

**18. Bash** 
````
cd /work/mealie; sed -n 315,336p mealie/services/migrations/cookn.py; grep -n -i "serv" mealie/services/migrations/cookn.py | head; grep -n -B3 -A3 'servings}' docs/docs/documentation/getting-started/features.md
````
<details><summary>result, 1455 chars</summary>

````
        # Parse general recipe info
        cookbook = db.get_data(_cookbook_row, "TITLE")
        chapter = db.get_data(_chapter_row, "TITLE")
        name = db.get_data(_recipe_desc_row, "TITLE")
        description = db.get_data(_recipe_desc_row, "DESCRIPTION")
        serves = db.get_data(_recipe_row, "SERVES")
        try:
            prep_time = int(db.get_data(_recipe_row, "PREPTIME"))
        except ValueError:
            prep_time = 0
        try:
            cook_time = int(db.get_data(_recipe_row, "COOKTIME"))
        except ValueError:
            cook_time = 0

        recipe_data["recipeCategory"] = [cookbook + " - " + chapter]
        recipe_data["name"] = name
        recipe_data["description"] = description
        recipe_data["recipeYield"] = serves
        # Minutes, which the cleaner converts to durations
        recipe_data["prepTime"] = prep_time
9:from mealie.services.parser_services._base import DataMatcher
10:from mealie.services.parser_services.parser_utils.string_utils import extract_quantity_from_string
321:        serves = db.get_data(_recipe_row, "SERVES")
334:        recipe_data["recipeYield"] = serves
109-- ${url}
110-- ${id}
111-- ${slug}
112:- ${servings}
113-- ${yieldQuantity}
114-- ${yieldText}
115-- ${description}
--
207-- ${id}
208-- ${slug}
209-- ${url}
210:- ${servings}
211-- ${yieldQuantity}
212-- ${yieldText}
213-- ${share-link-expires-seconds-x} (a share link that expires after x seconds)
````
</details>

Now the edits.


**19. Bash** 
````
cd /work/mealie; cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

r = "mealie/schema/recipe/recipe.py"
sub(r, "\nclass ", '''
def whole_servings(servings: float) -> float:
    """
    Servings that the product computes: whole numbers, halves rounded up, at least 1.
    0 or less means nobody stated them and is returned as it is.
    """
    if servings <= 0 or not math.isfinite(servings):
        return servings

    # rounded first, so that float noise (5 * 0.7 = 3.4999999999999996) doesn't round a half down
    return max(math.floor(round(servings, INGREDIENT_QTY_PRECISION) + 0.5), 1)


class ''', Path(r).read_text().count("\nclass ")) if False else None
s = Path(r).read_text()
i = s.index("\nclass ")
while s[:i].rstrip().split("\n")[-1].startswith("@"):
    i = s[:i].rstrip().rfind("\n")
Path(r).write_text(s[:i].rstrip("\n") + '''


def whole_servings(servings: float) -> float:
    """
    Servings as the product computes them: a whole number (halves round up), at least 1.
    0 or less means nobody stated them and is returned as it is.
    """
    if servings <= 0 or not math.isfinite(servings):
        return servings

    # rounded first, so that float noise (5 * 0.7 = 3.4999999999999996) doesn't round a half down
    return max(math.floor(round(servings, INGREDIENT_QTY_PRECISION) + 0.5), 1)

''' + s[i:])

p = "mealie/repos/repository_recipes.py"
s = Path(p).read_text()
a = s.index("def _scale_servings"); b = s.index("class RepositoryRecipes")
s = s[:a] + s[b:]
a = s.index("        planned = self.session.scalars("); b = s.index("        self.session.add(RecipeTimelineEvent")
s = s[:a] + s[b:]
s = s.replace("import math\n", "").replace("from datetime import UTC, date, datetime", "from datetime import UTC, datetime")
s = s.replace("GroupMealPlan, Household,", "Household,")
s = s.replace("factor: float, today: date, event:", "factor: float, event:")
s = s.replace("""        Multiplies the recipe's amounts, servings and yield by `factor`, divides the scale of its planned
        meals from `today` on (in every household of the group) and adds `event` to its timeline.
""", """        Multiplies the recipe's amounts, servings and yield by `factor` and adds `event` to its timeline.
""")
s = s.replace("servings = _scale_servings(recipe.recipe_servings, factor)", "servings = whole_servings(recipe.recipe_servings * factor)")
s = s.replace("create_recipe_slug\n", "create_recipe_slug, whole_servings\n")
Path(p).write_text(s)

sub("mealie/services/recipe/recipe_service.py", """            today = datetime.now(UTC).astimezone().date()
            scaled = None if factor == 1 else self.group_recipes.scale(recipe.id, factor, today, event)""",
"""            scaled = None if factor == 1 else self.group_recipes.scale(recipe.id, factor, event)""")

sub("mealie/routes/recipe/
... [6560 more characters]
````
<details><summary>result, 1669 chars</summary>

````
1:from __future__ import annotations
3:import datetime
4:from numbers import Number
5:from pathlib import Path
6:from typing import Annotated, Any, ClassVar
7:from uuid import uuid4
9:from pydantic import UUID4, BaseModel, ConfigDict, Field, field_validator, model_validator
10:from pydantic_core.core_schema import ValidationInfo
11:from slugify import slugify
12:from sqlalchemy import Select, desc, func, or_, select, text, union
13:from sqlalchemy.orm import Session, joinedload, selectinload
14:from sqlalchemy.orm.interfaces import LoaderOption
16:from mealie.core.config import get_app_dirs
17:from mealie.core.exceptions import SlugError
18:from mealie.db.models.users.users import User
19:from mealie.schema._mealie import MealieModel, SearchType
20:from mealie.schema._mealie.mealie_model import MealieOutModel, UpdatedAtField
21:from mealie.schema.response.pagination import PaginationBase
23:from ...db.models.recipe import (
30:from .recipe_asset import RecipeAsset
31:from .recipe_comments import RecipeCommentOut
32:from .recipe_notes import RecipeNote
33:from .recipe_nutrition import Nutrition
34:from .recipe_organizers import CategoryDraft, CategoryOut, TagDraft, TagOut, ToolDraft, ToolOut
35:from .recipe_settings import RecipeSettings
36:from .recipe_step import RecipeStep
71:    return max(math.floor(round(servings, INGREDIENT_QTY_PRECISION) + 0.5), 1)
483:from mealie.schema.recipe.recipe_ingredient import IngredientFoodOut, IngredientUnitOut, RecipeIngredient  # noqa: E402
23:INGREDIENT_QTY_PRECISION = 3
361:            qty = round(self.quantity or 0, INGREDIENT_QTY_PRECISION)
489:            return round(value, INGREDIENT_QTY_PRECISION)
````
</details>

**20. Bash** 
````
cd /work/mealie; ls mealie/pkgs; cat > /tmp/edit.py <<'EOF'
from pathlib import Path
r = Path("mealie/schema/recipe/recipe.py")
s = r.read_text()
a = s.index("def whole_servings"); b = s.index("\n\n\n", a)
r.write_text(s[:a] + s[b+3:])
Path("mealie/pkgs/servings.py").write_text('''import math


def whole_servings(servings: float) -> float:
    """
    Servings as the product computes them: a whole number (halves round up), at least 1.
    0 or less means nobody stated them and is returned as it is.
    """
    if servings <= 0 or not math.isfinite(servings):
        return servings

    # rounded first, so that float noise (5 * 0.7 = 3.4999999999999996) doesn't round a half down
    return max(math.floor(round(servings, 3) + 0.5), 1)
''')
for f in ["mealie/repos/repository_recipes.py", "mealie/services/household_services/mealplan_ical_service.py"]:
    p = Path(f); s = p.read_text()
    s = s.replace("from mealie.schema.recipe.recipe import whole_servings\n", "").replace(", create_recipe_slug, whole_servings\n", ", create_recipe_slug\n")
    k = s.index("\nfrom mealie.")
    p.write_text(s[:k] + "\nfrom mealie.pkgs.servings import whole_servings" + s[k:])
EOF
python3 /tmp/edit.py && rm /tmp/edit.py
uv run --frozen ruff check --fix mealie tests; uv run --frozen ruff format mealie tests; git diff --stat; git status --short
uv run --frozen pytest -n 3 -q tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/ tests/unit_tests/schema_tests tests/unit_tests/services_tests 2>&1 | tail -20; uv run --frozen mypy mealie 2>&1 | tail -5
````
<details><summary>result, 4208 chars</summary>

````
__init__.py
__pycache__
archive.py
cache
i18n
img
safehttp
stats
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
tests/integration_tests/user_household_tests/test_group_mealplan_ical.py:158:2: F821 Undefined name `pytest`
Found 3 errors (2 fixed, 1 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 716 files left unchanged
 docs/product/general.md                            | 18 ++++++++----
 docs/product/meal-plan.md                          |  6 ++--
 docs/product/recipes.md                            |  6 ----
 mealie/repos/repository_recipes.py                 | 33 ++++------------------
 mealie/routes/recipe/recipe_crud_routes.py         |  4 +--
 .../household_services/mealplan_ical_service.py    |  6 ++--
 mealie/services/recipe/recipe_service.py           |  3 +-
 .../test_group_mealplan_ical.py                    | 18 ++++++++++++
 .../user_recipe_tests/test_recipe_scale.py         | 32 +++++++++++++--------
 9 files changed, 66 insertions(+), 60 deletions(-)
 M docs/product/general.md
 M docs/product/meal-plan.md
 M docs/product/recipes.md
 M mealie/repos/repository_recipes.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/services/household_services/mealplan_ical_service.py
 M mealie/services/recipe/recipe_service.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_ical.py
 M tests/integration_tests/user_recipe_tests/test_recipe_scale.py
?? mealie/pkgs/servings.py
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-29T20:16:31: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-29T20:16:31: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-29T20:16:31: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-29T20:16:31: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-29T20:16:31: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-29T20:16:31: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29
... [1708 more characters]
````
</details>

**21. Bash** 
````
cd /work/mealie; f=tests/integration_tests/user_household_tests/test_group_mealplan_ical.py; head -20 $f; grep -q "^import pytest" $f || sed -i '0,/^from fastapi/s//import pytest\nfrom fastapi/' $f; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/ tests/unit_tests/schema_tests tests/unit_tests/services_tests > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/t.log | tail -15
````
<details><summary>result, 3701 chars</summary>

````
from datetime import UTC, date, datetime, timedelta
from uuid import UUID

from fastapi.testclient import TestClient

from mealie.core.config import get_app_settings
from mealie.lang.providers import get_all_translations
from mealie.schema.household.household_preferences import HouseholdPreferencesUpdate
from mealie.schema.meal_plan.new_meal import PlanEntryCreate
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.recipe.recipe_organizers import CategorySave
from mealie.services.household_services.mealplan_ical_service import FEED_HISTORY_DAYS
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# a July date that never falls out of the feed's history window, so the Berlin offset below stays fixed
JULY_1 = date(datetime.now(UTC).year + 1, 7, 1)
JULY_2 = JULY_1 + timedelta(days=1)

warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
717 files already formatted
1
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient5]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient6]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient7]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient8]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient9]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 teaspoon chopped fresh or dried rosemary-2 teaspoon fresh rosemary or dried rosemary chopped]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoon)-153 gram 00 flour (1 cup, 1 tablespoon)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams all-purpose flour (1 cup plus 1 tablespoon and 2 teaspoons)-153 gram all-purpose flour or 1 cup plus 1 tablespoon and 2 teaspoons]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp
... [1201 more characters]
````
</details>

**22. Bash** 
````
cd /work/mealie; grep -E "[0-9]+ passed" /tmp/t.log | tail -1; grep ^FAILED /tmp/t.log | grep -vc test_nlp_parser; grep ^ERROR /tmp/t.log | head; grep -m3 "^E " /tmp/t.log; git stash -u -q && uv run --frozen pytest -n 3 -q -p no:logging tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py 2>&1 | grep -E "[0-9]+ (passed|failed)"; git stash pop -q; git status --short
````
<details><summary>result, 608 chars</summary>

````
0
E       LookupError: 
E       **********************************************************************
E         Resource 'averaged_perceptron_tagger_eng' not found.
 M docs/product/general.md
 M docs/product/meal-plan.md
 M docs/product/recipes.md
 M mealie/repos/repository_recipes.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/services/household_services/mealplan_ical_service.py
 M mealie/services/recipe/recipe_service.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_ical.py
 M tests/integration_tests/user_recipe_tests/test_recipe_scale.py
?? mealie/pkgs/servings.py
````
</details>

**23. Bash** 
````
cd /work/mealie; tail -c 600 /tmp/t.log; uv run --frozen pytest -n 3 tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/ tests/unit_tests/schema_tests tests/unit_tests/services_tests --deselect tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py > /tmp/t2.log 2>&1; echo $?; grep -aE "passed|^FAILED|^ERROR" /tmp/t2.log | tail -8
git stash -u -q && uv run --frozen pytest -n 3 tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py > /tmp/t3.log 2>&1; git stash pop -q; grep -aE "passed|failed" /tmp/t3.log | tail -2; git status --short | wc -l
````
<details><summary>result, 737 chars</summary>

````
gn keys
[INFO|migration|L611] 2026-12-29T20:19:29: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T20:19:29: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T20:19:29: Running upgrade a136609cde0f -> 7b2f9c4d1e6a, add idempotency keys
[INFO|init_db|L134] 2026-12-29T20:19:29: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:19:29: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:19:29: Generating Default User
0
984 passed in 164.10s (0:02:44)
        # bypassed normalize_resource_url(). Use search() so traversal
20 failed, 1 passed in 28.75s
10
````
</details>

**24. Bash** 
````
cd /work/mealie; git diff docs mealie; grep -ac "^FAILED" /tmp/t.log
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **NLP parser tests fail on this workstation** (minor). Ran the services unit tests; `test_nlp_parser.py` fails with `LookupError: Resource 'averaged_perceptron_tagger_eng' not found` (NLTK data missing). On the unchanged code the same file gives 20 failed, 1 passed. Wanted the data preinstalled. Deselected the file and ran the rest.
- **pytest `-q` hid the result line** (minor). With `-n 3 -q` the captured output ended in migration logs with no pass/fail count. Wanted the usual summary. Reran without `-q`.
- **Guess: what "computed" covers** (major). The request doesn't list the places. Took it as the permanent resize and the calendar feed placeholder; typed and imported servings are not computed.
- **Guess: web app computations** (major). "Backend only", yet the web app computes servings itself (reading view, recipe action address). Left them and said so in the rule in `general.md`; did not check how each rounds.
EOF
````
<details><summary>result, 12328 chars</summary>

````
diff --git a/docs/product/general.md b/docs/product/general.md
index a1f8a80..b16b250 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -7,8 +7,7 @@
 Groups are completely isolated from each other.
 Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
 A request never reads or changes what is outside the requester's scope.
-One exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
-The other is a change of a recipe's size for good, which also adjusts the scale of the meals that other households of the group planned with it, without showing them.
+The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
 
 ### Only the en-US texts are edited by hand
 
@@ -263,14 +262,21 @@ People dislike finding that an update changed what their installation does.
 
 ## In several areas
 
-### A planned meal keeps its amount of food
+### Changing a recipe's size leaves the meal plan alone
 
-When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
-This holds for the plans of every household of the group.
-Entries of the past stay as they are; a week that is still running is not past.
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
index 7352de0..1a77927 100644
--- a/docs/product/meal-pl
... [9828 more characters]
````
</details>

Tests and checks are done. The only failures are NLP parser tests, which also fail without my changes, so I'm committing now.


**25. Bash** 
````
cd /work/mealie; git add -A && git commit -qm "feat: compute whole servings and leave the meal plan alone on resize

Servings computed by a permanent resize or for the calendar feed are whole numbers, at least 1.
Unstated servings stay unstated, so the feed's servings placeholder is now empty for such a recipe.
Changing a recipe's size for good no longer adjusts the recipe scale of planned meals.
````
<details><summary>result, 76 chars</summary>

````
466af14 feat: compute whole servings and leave the meal plan alone on resize
````
</details>

Both changes are in, committed as one commit (`466af14`).

**What changed**
- **Whole servings:** resizing a recipe for good now gives whole servings, at least 1, with halves rounding up (3 × 1.5 → 5). The servings in the meal plan's calendar feed follow the same rule.
- **Meal plan:** resizing a recipe no longer touches any planned meal. A planned meal now cooks the new recipe size times its old scale, so doubling a recipe doubles what's planned.
- **Product record:** I removed the old "planned meal keeps its amount of food" and half-servings rules and wrote the new ones in `general.md`. I also updated `meal-plan.md` and `recipes.md`.

**What I decided for you**
- **What counts as "computed":** the resize and the calendar feed. Servings a person typed or an import read stay as they are, including values like 4.5. Yield isn't rounded.
- **No stated servings in the feed:** the servings placeholder is now empty. Before, it counted the recipe as serving 1 and showed the planned scale.
- **Existing data:** there's no migration. Half servings already stored stay until the recipe is resized, and meal plan scales adjusted by earlier resizes stay adjusted.
- **Web app:** because you said backend only, the servings it calculates itself (recipe reading view, recipe action links) don't follow the new rule, and the record says so. People may still see half servings there, so a frontend follow-up is worth considering.

**Checks**
- **Tests:** 984 passed, covering the resize, household and meal plan, schema and service tests, without `test_nlp_parser.py`. I didn't run the full suite.
- **NLP parser tests:** that file fails here because a language data package (NLTK) is missing. On the unchanged code it gives 20 failed, 1 passed.
- **Lint and types:** `ruff check`, `ruff format --check` and `mypy mealie` are clean.

The work log is in `/work/handoff/worklog.md`.
