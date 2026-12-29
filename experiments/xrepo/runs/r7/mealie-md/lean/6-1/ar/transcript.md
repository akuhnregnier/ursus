# 6-1 / ar


**1. Bash** 
````
git log --oneline -3 && git diff da7d4b3ce4 HEAD && ls docs/product && cat docs/product/README.md && git status --short
````
<details><summary>result, 2191 chars</summary>

````
<persisted-output>
Output too large (38.8KB). Full output saved to: /root/.claude/projects/-work-mealie/6cd6d0ef-d6cc-4466-8f05-de2053a8ee24/tool-results/b8foi9qyc.txt

Preview (first 2KB):
3922441 feat: change the size of a recipe for good
da7d4b3 Initial commit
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
index 439e6a9..7352de0 100644
--- a/docs/product/meal-plan.md
+++ b/docs/product/meal-plan.md
@@ -786,7 +786,8 @@ A copy button copies it.
 An entry belongs to the user who made it, and through that user to a household: the plan of a household is the entries of its users.
 Changing an entry never changes its user.
 Every member of the household may read, add, change and remove entries of the plan; nobody outside it can.
...
</persisted-output>
````
</details>

**2. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/6cd6d0ef-d6cc-4466-8f05-de2053a8ee24/tool-results/b8foi9qyc.txt"
}
````
<details><summary>result, 43258 chars</summary>

````
1	3922441 feat: change the size of a recipe for good
2	da7d4b3 Initial commit
3	diff --git a/docs/product/general.md b/docs/product/general.md
4	index 702c91a..a1f8a80 100644
5	--- a/docs/product/general.md
6	+++ b/docs/product/general.md
7	@@ -7,7 +7,8 @@
8	 Groups are completely isolated from each other.
9	 Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
10	 A request never reads or changes what is outside the requester's scope.
11	-The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
12	+One exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
13	+The other is a change of a recipe's size for good, which also adjusts the scale of the meals that other households of the group planned with it, without showing them.
14	 
15	 ### Only the en-US texts are edited by hand
16	 
17	@@ -265,7 +266,8 @@ People dislike finding that an update changed what their installation does.
18	 ### A planned meal keeps its amount of food
19	 
20	 When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
21	-Entries of the past stay as they are.
22	+This holds for the plans of every household of the group.
23	+Entries of the past stay as they are; a week that is still running is not past.
24	 
25	 Holds in: Meal plan; Recipes.
26	 
27	diff --git a/docs/product/meal-plan.md b/docs/product/meal-plan.md
28	index 439e6a9..7352de0 100644
29	--- a/docs/product/meal-plan.md
30	+++ b/docs/product/meal-plan.md
31	@@ -786,7 +786,8 @@ A copy button copies it.
32	 An entry belongs to the user who made it, and through that user to a household: the plan of a household is the entries of its users.
33	 Changing an entry never changes its user.
34	 Every member of the household may read, add, change and remove entries of the plan; nobody outside it can.
35	-The one exception is the calendar feed: whoever holds the secret feed address of the household can read its plan there.
36	+One exception is the calendar feed: whoever holds the secret feed address of the household can read its plan there.
37	+The other is that changing the size of a planned recipe for good adjusts the recipe scale of the entry, whoever does it.
38	 
39	 ## The order a household gave its meals stays
40	 

... [40758 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product && cat general.md
````
<details><summary>result, 2181 chars</summary>

````
<persisted-output>
Output too large (32.8KB). Full output saved to: /root/.claude/projects/-work-mealie/6cd6d0ef-d6cc-4466-8f05-de2053a8ee24/tool-results/bm842bh04.txt

Preview (first 2KB):
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
One exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
The other is a change of a recipe's size for good, which also adjusts the scale of the meals that other households of the group planned with it, without showing them.

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### Database changes come with migrations for both databases

The product runs on SQLite and on PostgreSQL.
Every change of the database schema comes with a migration that works on both.

### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

### Whoever did something is shown with id and full name

...
</persisted-output>
````
</details>

**4. Bash** 
````
cat recipes.md
````
<details><summary>result, 2106 chars</summary>

````
<persisted-output>
Output too large (37.1KB). Full output saved to: /root/.claude/projects/-work-mealie/6cd6d0ef-d6cc-4466-8f05-de2053a8ee24/tool-results/bxb6qnb6u.txt

Preview (first 2KB):
# Recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

## Who may change a recipe

A recipe may be changed by its owner and by an admin.
Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written.
Only the owner locks or unlocks a recipe, not even an admin.
The exception is when the recipe was last made, which any user of the group records for their own household.

## Only the owner or an admin deletes a recipe

A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
Anyone else gets 403.

## Computed servings come in halves

Servings that the product computes are rounded to the nearest half, and are at least 0.5.
Servings of 0 mean that nobody stated them, and stay 0.
The yield is not rounded this way.

## Old recipes are never suggested first

Any further place where the product suggests recipes puts one that was cooked in the last 21 days after all others.
People complained about the same three dishes.

## An old recipe address keeps working

From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists.
People's bookmarks and links in family chats went dead after a typo was fixed.

## A copy starts without a history

Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate.
A new variant otherwise looked as if the family had already cooked it.

## Bulk actions name their recipes

...
</persisted-output>
````
</details>

**5. Bash** 
````
grep -h '^##' meal-plan.md what-people*.md households.md shopping-lists.md administration*.md users*.md public*.md cookbooks*.md getting*.md foods*.md
````
<details><summary>result, 2182 chars</summary>

````
<persisted-output>
Output too large (67.6KB). Full output saved to: /root/.claude/projects/-work-mealie/6cd6d0ef-d6cc-4466-8f05-de2053a8ee24/tool-results/bi0m6h4vj.txt

Preview (first 2KB):
## Another household's plan items do not exist
## Changes replace the whole item
## Malformed plan data is refused before anything changes
## Plan dates are calendar days without a time zone
## Removing an entry leaves the others untouched
## Filling the plan leaves taken meals alone
## Only a person's request puts meals on the plan
## A week entry is shown once
## A person named on an entry is of the household
## A copied entry starts without marks
## An overview of the plan covers at most 92 days
## The planner shows what the server holds
## Failed changes are reported with the server's message
## Removing and switching off happen at once
## The planned scale goes where the meal goes
## A new meal is offered as dinner
## The household of an entry is not stored on it
## Week entries are opt-in for API clients
## Planning checks only the recipe's group
## Existing plans were numbered on upgrade
## Meal plan entry: a meal on a day or in a week
## Planned entries
### Adding an entry places it by meal type
### Changing an entry; moving it places it anew
### Removing an entry
### Listing the plan
### Today's meals
### Reordering days and weeks
## Copy a stretch of the plan
### Copying moves every entry by the same number of days
### A copy covers at most 31 days
### Copy mode append (default) puts copies after what is there
### Copy mode replace clears the target days first
### Copy mode skip leaves days with entries alone
### A copy is all or nothing, of the plan as it was
### A whole copy sends one notification
## Random meals and plan rules
### A household keeps plan rules
### A random meal obeys the matching rules
## What acts on the plan
### The calendar feed shows the plan
### The feed is off until a household manager enables it
### Webhooks send the planned meals
### Planned recipes enter the recipe history
### Deleting a recipe or a user removes their entries
## Single entries through the API
### An entry needs a recipe or a title
...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md",
 "allow_large": true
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

**7. Read** 
````
{
 "file_path": "/work/mealie/docs/product/recipes.md",
 "allow_large": true
}
````
<details><summary>result, 41178 chars</summary>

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
... [38678 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie && grep -niE "scale|idempot|timeline|409|today|past|backup" docs/product/{meal-plan,shopping-lists,households,what*,administration*,users*,public*,foods*,getting*,cookbooks*}.md | cut -c1-300
````
<details><summary>result, 2121 chars</summary>

````
<persisted-output>
Output too large (35.4KB). Full output saved to: /root/.claude/projects/-work-mealie/6cd6d0ef-d6cc-4466-8f05-de2053a8ee24/tool-results/b77xa0a3z.txt

Preview (first 2KB):
docs/product/meal-plan.md:12:An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.
docs/product/meal-plan.md:22:Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.
docs/product/meal-plan.md:72:## The planned scale goes where the meal goes
docs/product/meal-plan.md:74:The scale of a planned recipe is used when its recipe is opened from the view page and when the plan's recipes are put on a shopping list; adding a recipe to the plan keeps the scale it was shown at.
docs/product/meal-plan.md:83:A user moved to another household takes all their entries, past ones included, into that household's plan.
docs/product/meal-plan.md:107:An entry has a date, a meal type, a recipe or a title (with optional text), and a recipe scale greater than 0 (default 1).
docs/product/meal-plan.md:142:### Today's meals
docs/product/meal-plan.md:144:GET /api/households/mealplans/today returns the household's day entries dated today in the server's time zone, in position order.
docs/product/meal-plan.md:149:The ids must be exactly the entries now in those lists, otherwise 409 and nothing changes.
docs/product/meal-plan.md:160:A copy has the meal type, recipe or title and text, and recipe scale of its source, and belongs to the requester.
docs/product/meal-plan.md:233:A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a later date back.
docs/product/meal-plan.md:234:A recipe already made today gets nothing more.
docs/product/meal-plan.md:250:### The recipe scale must be above zero
docs/product/meal-plan.md:252:A recipe scale of 0 or below is refused with 422.
...
</persisted-output>
````
</details>

**9. Bash** 
````
grep -rniE "recipe_scale|recipeScale" mealie --include=*.py | grep -v alembic; grep -rn "idempoten" -il mealie frontend/app/lib | head; grep -rn "RECIPE_CREATED_EVENT_SUBJECT\|recipe-created" mealie frontend/app --include=*.py --include=*.vue --include=*.ts | grep -v lang/messages | head
````
<details><summary>result, 5214 chars</summary>

````
mealie/routes/recipe/recipe_crud_routes.py:51:    RecipeScale,
mealie/routes/recipe/recipe_crud_routes.py:725:        data: RecipeScale,
mealie/routes/households/controller_group_recipe_actions.py:74:        self, item_id: UUID4, recipe_slug: str, bg_tasks: BackgroundTasks, recipe_scale: float = Body(1, embed=True)
mealie/routes/households/controller_group_recipe_actions.py:115:        payload = GroupRecipeActionPayload(action=recipe_action, content=recipe, recipe_scale=recipe_scale)
mealie/schema/recipe/request_helpers.py:16:class RecipeScale(MealieModel):
mealie/schema/recipe/__init__.py:110:from .request_helpers import RecipeDuplicate, RecipeScale, UpdateImageResponse
mealie/schema/recipe/__init__.py:128:    "RecipeScale",
mealie/schema/household/group_recipe_action.py:56:    recipe_scale: float
mealie/schema/household/group_shopping_list.py:36:    recipe_scale: NoneFloat = 1
mealie/schema/meal_plan/new_meal.py:99:    recipe_scale: Annotated[float, Field(gt=0)] = 1.0
mealie/db/models/household/shopping_list.py:39:    recipe_scale: FilterableColumn[float] = mapped_column(Float, default=1)
mealie/db/models/household/mealplan.py:73:    recipe_scale: Mapped[float] = mapped_column(Float, nullable=False, default=1.0)
mealie/repos/repository_recipes.py:185:            entry.recipe_scale = _scale_amount(entry.recipe_scale, 1 / factor)
mealie/repos/repository_meals.py:186:                        recipe_scale=source.recipe_scale,
mealie/services/household_services/shopping_lists.py:152:            if base_ref.recipe_scale is None:
mealie/services/household_services/shopping_lists.py:153:                base_ref.recipe_scale = 1
mealie/services/household_services/shopping_lists.py:155:            if to_ref.recipe_scale is None:
mealie/services/household_services/shopping_lists.py:156:                to_ref.recipe_scale = 1
mealie/services/household_services/shopping_lists.py:158:            base_ref.recipe_scale += to_ref.recipe_scale
mealie/services/household_services/shopping_lists.py:203:        recipe_scales: dict[UUID4, float] = {}
mealie/services/household_services/shopping_lists.py:212:                recipe_scale = 1 if ref.recipe_scale is None else ref.recipe_scale
mealie/services/household_services/shopping_lists.py:213:                if recipe_scale > 0:
mealie/services/household_services/shopping_lists.py:214:                    recipe_scales[ref.recipe_id] = max(recipe_scales.get(ref.recipe_id, 0), recipe_scale)
mealie/services/household_services/sho
... [2714 more characters]
````
</details>

**10. Bash** 
````
cat mealie/db/models/recipe/ingredient.py | sed -n 1,200p; sed -n '/def can_update/,/+25/p' mealie/services/recipe/recipe_service.py; grep -n "def can_update" -A30 mealie/services/recipe/recipe_service.py; cat mealie/services/backups/alchemy_exporter.py | sed -n 30,220p
````
<details><summary>result, 2156 chars</summary>

````
<persisted-output>
Output too large (43.9KB). Full output saved to: /root/.claude/projects/-work-mealie/6cd6d0ef-d6cc-4466-8f05-de2053a8ee24/tool-results/b8p01rxkn.txt

Preview (first 2KB):
from typing import TYPE_CHECKING

import sqlalchemy as sa
from sqlalchemy import Boolean, Float, ForeignKey, Integer, String, event, literal, orm
from sqlalchemy.ext.orderinglist import ordering_list
from sqlalchemy.orm import Mapped, mapped_column, query_expression
from sqlalchemy.orm.session import Session

from mealie.db.models._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from mealie.db.models.recipe.api_extras import IngredientFoodExtras, api_extras
from mealie.db.models.recipe.labels import MultiPurposeLabel

from .._model_utils.auto_init import AutoInitOptions, auto_init
from .._model_utils.guid import GUID

if TYPE_CHECKING:
    from ..group import Group
    from ..household import Household
    from .recipe import RecipeModel

households_to_ingredient_foods = sa.Table(
    "households_to_ingredient_foods",
    SqlAlchemyBase.metadata,
    sa.Column("household_id", GUID, sa.ForeignKey("households.id"), index=True),
    sa.Column("food_id", GUID, sa.ForeignKey("ingredient_foods.id"), index=True),
    sa.UniqueConstraint("household_id", "food_id", name="household_id_food_id_key"),
)


def resolve_substitutions(
    session: Session,
    group_id: GUID | None,
    substitutions: list[dict] | None,
    exclude_food_id: GUID | None = None,
) -> list[tuple[GUID | None, str | None]]:
    """
    Normalizes a substitution payload into (substitute_food_id, note) pairs safe to persist.

    Substitute ids arrive straight from the payload, so the repository's group scoping does
    not cover them. They are resolved against `group_id`, and an id resolving to nothing --
    deleted, or belonging to another group -- invalidates the whole substitution, since the note
    qualifies the food it travels with. `exclude_food_id` rejects self-substitution the same
    way. Both tiers share this; only the row they build from it differs.
    """

    if not substitutions or not group_id:
        return []

...
</persisted-output>
````
</details>

Still reviewing: checking the new code against the meal plan, shopping list and backup rules.


**11. Bash** 
````
sed -n 1,30p docs/product/meal-plan.md; sed -n 68,110p docs/product/meal-plan.md; sed -n 225,262p docs/product/meal-plan.md; grep -niE "scale|idempot|timeline|409|backup|restore|recipe.*remov|private" docs/product/{shopping-lists,households,what*,administration*,users*,public*}.md | cut -c1-260
````
<details><summary>result, 2156 chars</summary>

````
<persisted-output>
Output too large (36.5KB). Full output saved to: /root/.claude/projects/-work-mealie/6cd6d0ef-d6cc-4466-8f05-de2053a8ee24/tool-results/bzvaljgh2.txt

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

## Removing and switching off happen at once

Removing a meal from either planner page, deleting a plan rule and turning off or resetting the calendar link take effect on the first click, with no confirmation and no undo.

## The planned scale goes where the meal goes

The scale of a planned recipe is used when its recipe is opened from the view page and when the plan's recipes are put on a shopping list; adding a recipe to the plan keeps the scale it was shown at.

## A new meal is offered as dinner

...
</persisted-output>
````
</details>

**12. Bash** 
````
grep -n "def can_update" -A30 mealie/services/recipe/recipe_service.py; cat mealie/services/backups/alchemy_exporter.py | sed -n 30,230p
````
<details><summary>result, 1382 chars</summary>

````
103:    def can_update(self, recipe_slugs: list[str]) -> bool:
104-        if self.user.admin:
105-            return True
106-
107-        sql = dedent(
108-            """
109-            SELECT
110-                CASE
111-                    WHEN COUNT(*) = SUM(
112-                        CASE
113-                            -- User owns the recipe
114-                            WHEN r.user_id = :user_id THEN 1
115-
116-                            -- Not owner: check if recipe is locked
117-                            WHEN COALESCE(rs.locked, TRUE) = TRUE THEN 0
118-
119-                            -- Different household: check household policy
120-                            WHEN
121-                                u.household_id != :household_id
122-                                AND COALESCE(hp.lock_recipe_edits_from_other_households, TRUE) = TRUE
123-                            THEN 0
124-
125-                            -- All other cases: can update
126-                            ELSE 1
127-                        END
128-                    ) THEN 1
129-                    ELSE 0
130-                END AS all_can_update
131-            FROM recipes r
132-            LEFT JOIN recipe_settings rs ON rs.recipe_id = r.id
133-            LEFT JOIN users u ON u.id = r.user_id
cat: mealie/services/backups/alchemy_exporter.py: No such file or directory
````
</details>

**13. Bash** 
````
sed -n 440,680p mealie/services/household_services/shopping_lists.py; grep -n "quantity" mealie/db/models/recipe/ingredient.py; sed -n 90,110p mealie/schema/meal_plan/new_meal.py
````
<details><summary>result, 10765 chars</summary>

````
        for list_id in {item.shopping_list_id for item in updated_items + deleted_items}:
            self.remove_unused_recipe_references(list_id)

        for list_id, recipe_ids in recipe_ids_to_restore.items():
            self.restore_recipe_references(list_id, recipe_ids)

        return ShoppingListItemsCollectionOut(
            created_items=[], updated_items=updated_items, deleted_items=deleted_items
        )

    def bulk_delete_items(self, delete_items: list[UUID4]) -> ShoppingListItemsCollectionOut:
        deleted_items = cast(
            list[ShoppingListItemOut],
            self.list_items.delete_many(set(delete_items)) if delete_items else [],  # type: ignore
        )

        for list_id in {item.shopping_list_id for item in deleted_items}:
            self.remove_unused_recipe_references(list_id)

        return ShoppingListItemsCollectionOut(created_items=[], updated_items=[], deleted_items=deleted_items)

    def get_shopping_list_items_from_recipe(
        self,
        list_id: UUID4,
        recipe_id: UUID4,
        scale: float = 1,
        recipe_ingredients: list[RecipeIngredient] | None = None,
        skip_on_hand: bool | None = None,
    ) -> list[ShoppingListItemCreate]:
        """Generates a list of new list items based on a recipe"""

        if skip_on_hand is None:
            skip_on_hand = recipe_ingredients is None

        if recipe_ingredients is None:
            group_recipes_repo = get_repositories(
                self.repos.session, group_id=self.repos.group_id, household_id=None
            ).recipes
            recipe = group_recipes_repo.get_one(recipe_id, "id")
            if not recipe:
                raise UnexpectedNone("Recipe not found")

            recipe_ingredients = recipe.recipe_ingredient

        list_items: list[ShoppingListItemCreate] = []
        for ingredient in recipe_ingredients:
            sub_recipe = ingredient.referenced_recipe
            if sub_recipe is not None and sub_recipe.id is not None:
                # Recursively process sub-recipe ingredients
                sub_scale = (ingredient.quantity or 1) * scale
                sub_items = self.get_shopping_list_items_from_recipe(
                    list_id,
                    sub_recipe.id,
                    sub_scale,
                    sub_recipe.recipe_ingredient,
                    skip_on_hand,
                )
                list_items.extend(sub_items)
                continue

            if isinstance(in
... [8265 more characters]
````
</details>

**14. Bash** 
````
f=$(grep -rl "class AlchemyExporter" mealie); echo $f; cat $f; ls tests/unit_tests/services_tests/backup_v2_tests/ 2>/dev/null; uv run --frozen alembic --help >/dev/null 2>&1; grep -rn 'down_revision.*"a136609cde0f"' mealie/alembic/versions
````
<details><summary>result, 12654 chars</summary>

````
mealie/services/backups_v2/alchemy_exporter.py
import datetime
import os
import uuid
from logging import Logger
from os import path
from textwrap import dedent
from typing import Any

from alembic import command
from alembic.config import Config
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel
from sqlalchemy import Connection, ForeignKey, ForeignKeyConstraint, MetaData, Table, create_engine, insert, text
from sqlalchemy.engine import base
from sqlalchemy.orm import sessionmaker

from mealie.db import init_db
from mealie.db.fixes.fix_migration_data import fix_migration_data
from mealie.db.init_db import ALEMBIC_DIR
from mealie.db.models._model_utils.guid import GUID
from mealie.services._base_service import BaseService


class ForeignKeyDisabler:
    def __init__(self, connection: Connection, dialect_name: str, *, logger: Logger | None = None):
        self.connection = connection
        self.is_postgres = dialect_name == "postgresql"
        self.logger = logger

        self._initial_fk_state: str | None = None

    def __enter__(self):
        if self.is_postgres:
            self._initial_fk_state = self.connection.execute(text("SHOW session_replication_role;")).scalar()
            self.connection.execute(text("SET session_replication_role = 'replica';"))
        else:
            self._initial_fk_state = self.connection.execute(text("PRAGMA foreign_keys;")).scalar()
            self.connection.execute(text("PRAGMA foreign_keys = OFF;"))

    def __exit__(self, exc_type, exc_val, exc_tb):
        try:
            if self.is_postgres:
                initial_state = self._initial_fk_state or "origin"
                self.connection.execute(text(f"SET session_replication_role = '{initial_state}';"))
            else:
                initial_state = self._initial_fk_state or "ON"
                self.connection.execute(text(f"PRAGMA foreign_keys = {initial_state};"))
        except Exception:
            if self.logger:
                self.logger.exception("Error when re-enabling foreign keys")
            raise


class AlchemyExporter(BaseService):
    connection_str: str
    engine: base.Engine
    meta: MetaData

    look_for_datetime = {
        "created_at",
        "update_at",
        "date_updated",
        "timestamp",
        "expires_at",
        "locked_at",
        "last_made",
        "completed_date",
        "tokens_valid_after",
    }
    """Column names restored back into datetimes. Anything stored as a `Na
... [10154 more characters]
````
</details>

**15. Bash** 
````
timeout 600 uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/unit_tests/services_tests/backup_v2_tests -q -n 3 2>&1 | tail -20; grep -rln "alembic\|migration" tests/unit_tests | head
````
<details><summary>result, 3076 chars</summary>

````
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-29T20:09:07: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-29T20:09:07: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-29T20:09:07: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-29T20:09:07: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-29T20:09:07: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-29T20:09:07: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T20:09:07: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T20:09:07: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T20:09:07: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-29T20:09:07: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-29T20:09:07: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-29T20:09:07: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-29T20:09:07: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T20:09:07: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T20:09:07: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T20:09:07: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T20:09:07: Running upgrade a136609cde0f -> 7b2f9c4d1e6a, add idempotency keys
[INFO|init_db|L134] 2026-12-29T20:09:07: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:09:07: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:09:07: Generating Default User
tests/unit_tests/test_ai_prompt_overrides_migration.py
tests/unit_tests/test_recipe_image_backfill.py
t
... [576 more characters]
````
</details>

**16. Bash** 
````
timeout 600 uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/unit_tests/services_tests/backup_v2_tests -q -n 3 -p no:logging 2>&1 | grep -E "passed|failed|^FAILED|^ERROR" | tail -20; grep -n "def test_every_datetime" -A30 tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py; grep -n "def publish_event" -A30 mealie/routes/_base/base_controllers.py | head -40
````
<details><summary>result, 1393 chars</summary>

````
21:def test_every_datetime_column_survives_a_backup():
22-    """Restores rebuild datetimes by column name, so an unregistered one comes back as a string.
23-
24-    The failure is silent at backup time and only shows up on restore, so this asserts the two stay
25-    in step rather than waiting for someone to notice a broken restore.
26-    """
27-    datetime_columns = {
28-        column.name
29-        for table in SqlAlchemyBase.metadata.tables.values()
30-        for column in table.columns
31-        if isinstance(column.type, NaiveDateTime)
32-    }
33-
34-    unregistered = datetime_columns - AlchemyExporter.look_for_datetime
35-    assert not unregistered, (
36-        f"datetime columns missing from AlchemyExporter.look_for_datetime: {sorted(unregistered)}. "
37-        "Add them, or they will restore as strings."
38-    )
189:    def publish_event(
190-        self,
191-        event_type: EventTypes,
192-        document_data: EventDocumentDataBase,
193-        group_id: UUID4,
194-        household_id: UUID4 | None,
195-        message: str = "",
196-    ) -> None:
197-        self.event_bus.dispatch(
198-            integration_id=self.integration_id,
199-            group_id=group_id,
200-            household_id=household_id,
201-            event_type=event_type,
202-            document_data=document_data,
203-            message=message,
204-        )
````
</details>

**17. Bash** 
````
timeout 600 uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/unit_tests/services_tests/backup_v2_tests -n 3 > /tmp/t.log 2>&1; echo $?; grep -E "[0-9]+ (passed|failed)|^FAILED|^ERROR" /tmp/t.log | tail -20; tail -3 /tmp/t.log
````
<details><summary>result, 252 chars</summary>

````
0
27 passed in 54.86s
[INFO|init_db|L134] 2026-12-29T20:11:17: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:11:17: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:11:17: Generating Default User
````
</details>

**18. Bash** 
````
grep -n "def handle_exceptions" -A50 mealie/routes/recipe/_base.py mealie/routes/recipe/recipe_crud_routes.py 2>/dev/null | head -70; grep -n "def get_one" -A20 mealie/services/recipe/recipe_service.py | head -40; sed -n 133,150p mealie/services/recipe/recipe_service.py; grep -rn "def forbidden" -A8 mealie/routes; grep -n "recipe.*scale\|recipes_slug_scale" -i docs/docs/overrides/api.html | head -2
````
<details><summary>result, 7432 chars</summary>

````
mealie/routes/recipe/recipe_crud_routes.py:146:    def handle_exceptions(self, ex: Exception) -> None:
mealie/routes/recipe/recipe_crud_routes.py-147-        thrownType = type(ex)
mealie/routes/recipe/recipe_crud_routes.py-148-
mealie/routes/recipe/recipe_crud_routes.py-149-        if thrownType == exceptions.PermissionDenied:
mealie/routes/recipe/recipe_crud_routes.py-150-            self.logger.error("Permission Denied on recipe controller action")
mealie/routes/recipe/recipe_crud_routes.py-151-            raise forbidden("Permission Denied")
mealie/routes/recipe/recipe_crud_routes.py-152-        elif thrownType == exceptions.NoEntryFound:
mealie/routes/recipe/recipe_crud_routes.py-153-            self.logger.error("No Entry Found on recipe controller action")
mealie/routes/recipe/recipe_crud_routes.py-154-            raise not_found("No Entry Found")
mealie/routes/recipe/recipe_crud_routes.py-155-        elif thrownType == sqlalchemy.exc.IntegrityError:
mealie/routes/recipe/recipe_crud_routes.py-156-            self.logger.error("SQL Integrity Error on recipe controller action")
mealie/routes/recipe/recipe_crud_routes.py-157-            raise HTTPException(
mealie/routes/recipe/recipe_crud_routes.py-158-                status_code=status.HTTP_400_BAD_REQUEST, detail=ErrorResponse.respond(message="Recipe already exists")
mealie/routes/recipe/recipe_crud_routes.py-159-            )
mealie/routes/recipe/recipe_crud_routes.py-160-        elif thrownType == exceptions.RecursiveRecipe:
mealie/routes/recipe/recipe_crud_routes.py-161-            self.logger.error("Recursive Recipe Link Error on recipe controller action")
mealie/routes/recipe/recipe_crud_routes.py-162-            raise HTTPException(
mealie/routes/recipe/recipe_crud_routes.py-163-                status_code=status.HTTP_400_BAD_REQUEST,
mealie/routes/recipe/recipe_crud_routes.py-164-                detail=ErrorResponse.respond(message=self.t("exceptions.recursive-recipe-link")),
mealie/routes/recipe/recipe_crud_routes.py-165-            )
mealie/routes/recipe/recipe_crud_routes.py-166-        elif thrownType == exceptions.MissingRequiredData:
mealie/routes/recipe/recipe_crud_routes.py-167-            self.logger.error("Missing required data on recipe controller action")
mealie/routes/recipe/recipe_crud_routes.py-168-            raise HTTPException(
mealie/routes/recipe/recipe_crud_routes.py-169-                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
mealie/routes/recipe/recipe_crud_rou
... [4932 more characters]
````
</details>

**19. Bash** 
````
sed -n 60,141p mealie/repos/repository_recipes.py; grep -n "last_made\|def rating\|column_property\|query_expression\|@hybrid" mealie/db/models/recipe/recipe.py
````
<details><summary>result, 3396 chars</summary>

````
    _last_made_household_id: UUID4 | None = None

    @property
    def column_aliases(self) -> dict[str, sa.ColumnElement]:
        if not self.user_id:
            if self._last_made_household_id:
                return {"last_made": self._get_last_made_col_alias()}
            return {}

        return {
            "last_made": self._get_last_made_col_alias(),
            "rating": self._get_rating_col_alias(),
        }

    def by_user(self: Self, user_id: UUID4) -> Self:
        """Add a user_id to the repo, which will be used to handle recipe ratings and other user-specific data"""
        self.user_id = user_id
        return self

    def _get_last_made_col_alias(self) -> sa.ColumnElement:
        """
        Computed last_made which uses `HouseholdToRecipe.last_made` for the user's household (without a user,
        for the household of the public cookbook being read), otherwise an arbitrarily low date
        """

        household_id = (
            sa.select(User.household_id).where(User.id == self.user_id).scalar_subquery()
            if self.user_id
            else self._last_made_household_id
        )
        last_made_subquery = (
            sa.select(HouseholdToRecipe.last_made)
            .where(
                HouseholdToRecipe.recipe_id == self.model.id,
                HouseholdToRecipe.household_id == household_id,
            )
            .correlate(self.model)
            .scalar_subquery()
        )
        return sa.func.coalesce(last_made_subquery, datetime(year=1900, month=1, day=1, tzinfo=UTC))

    def _get_rating_col_alias(self) -> sa.ColumnElement:
        """Computed rating which uses the user's rating if it exists, otherwise falling back to the recipe's rating"""

        effective_rating = sa.case(
            (
                sa.exists().where(
                    UserToRecipe.recipe_id == self.model.id,
                    UserToRecipe.user_id == self.user_id,
                    UserToRecipe.rating != None,  # noqa E711
                    UserToRecipe.rating > 0,
                ),
                sa.select(sa.func.max(UserToRecipe.rating))
                .where(UserToRecipe.recipe_id == self.model.id, UserToRecipe.user_id == self.user_id)
                .correlate(self.model)
                .scalar_subquery(),
            ),
            else_=sa.case(
                (self.model.rating == 0, None),
                else_=self.model.rating,
            ),
        )
        return sa.cast(effective_rating, 
... [896 more characters]
````
</details>

Still reviewing: the code holds up so far, and I'm now probing edge cases (the response compared with a fresh read, odd factors, schema drift).


**20. Bash** 
````
cat > tests/integration_tests/user_recipe_tests/test_zz_probe.py <<'EOF'
from datetime import UTC, datetime
from .test_recipe_scale import create_recipe, get_recipe, scale
from tests.utils import api_routes

def test_probe(api_client, unique_user, h2_user):
    slug = create_recipe(api_client, unique_user)
    api_client.patch(api_routes.recipes_slug(slug) + "/last-made", json={"timestamp": datetime.now(UTC).isoformat()}, headers=h2_user.token)
    api_client.put(f"/api/users/{unique_user.user_id}/ratings/{slug}", json={"rating": 3}, headers=unique_user.token)
    r = scale(api_client, unique_user, slug, 2).json()
    g = get_recipe(api_client, unique_user, slug)
    print({k: (r.get(k), g.get(k)) for k in set(r) | set(g) if r.get(k) != g.get(k)})
    for raw in ["NaN", "Infinity", "1e400", "true", "1000"]:
        res = api_client.post(api_routes.recipes_slug_scale(slug), content=f'{{"factor": {raw}}}', headers={**unique_user.token, "Content-Type": "application/json"})
        print(raw, res.status_code, res.text[:200])
EOF
timeout 600 uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_zz_probe.py -s > /tmp/p.log 2>&1; echo $?; grep -vE "^\[|^ " /tmp/p.log | grep -E "^\{|^NaN|^Inf|^1e|^true|^1000|passed|failed|Error" | cut -c1-300 | head -40
cd /work/mealie && ls tests/unit_tests/*migration* ; grep -rn "compare_metadata\|alembic check" tests dev mise.toml .github 2>/dev/null | head
````
<details><summary>result, 552 chars</summary>

````
2
ImportError while importing test module '/work/mealie/tests/integration_tests/user_recipe_tests/test_zz_probe.py'.
E   ImportError: attempted relative import with no known parent package
tests/unit_tests/test_ai_prompt_overrides_migration.py
tests/unit_tests/test_backfill_ai_provider_settings_migration.py
tests/unit_tests/test_clear_legacy_organizer_join_tables_migration.py
tests/unit_tests/test_drop_recipe_cook_time_migration.py
tests/unit_tests/test_meal_plan_recipe_scale_migration.py
tests/unit_tests/test_structured_recipe_times_migration.py
````
</details>

**21. Bash** 
````
sed -i 's/^from \.test_recipe_scale/from tests.integration_tests.user_recipe_tests.test_recipe_scale/' tests/integration_tests/user_recipe_tests/test_zz_probe.py && timeout 600 uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_zz_probe.py -s > /tmp/p.log 2>&1; echo $?; grep -E "^\{|^NaN|^Inf|^1e|^true|^1000|passed|failed|^E " /tmp/p.log | cut -c1-600 | head -40
````
<details><summary>result, 1003 chars</summary>

````
0
{}
NaN 422 {"status_code":422,"message":"1 validation error: {'type': 'finite_number', 'loc': ('body', 'factor'), 'msg': 'Input should be a finite number', 'input': nan}  File \"/work/mealie/mealie/routes/recipe
Infinity 422 {"status_code":422,"message":"1 validation error: {'type': 'finite_number', 'loc': ('body', 'factor'), 'msg': 'Input should be a finite number', 'input': inf}  File \"/work/mealie/mealie/routes/recipe
1e400 422 {"status_code":422,"message":"1 validation error: {'type': 'finite_number', 'loc': ('body', 'factor'), 'msg': 'Input should be a finite number', 'input': inf}  File \"/work/mealie/mealie/routes/recipe
true 409 {"detail":{"message":"This factor would not change any amount, serving or yield of the recipe.","error":true,"exception":null}}
1000 200 {"id":"93bbd808-86d7-44a9-bb31-96aed47f4698","userId":"f1878470-4042-4b55-a7a5-4309f9ea6773","householdId":"47e25bf8-c8e9-41d4-af62-3cc47da2c443","groupId":"ed3e1722-962a-42aa-91d2-dd96277b5ff1","name
1 passed in 1.34s
````
</details>

**22. Bash** 
````
grep -rn "RequestValidationError" -B3 -A25 mealie/routes/handlers.py mealie/app.py | head -60; grep -rn "detail.*message\|ErrorResponse.respond" mealie/routes/households/controller_shopping_lists.py mealie/routes/households/controller_mealplan.py | head; grep -rn "status.HTTP_422\|HTTPException(422\|status_code=422" mealie/routes mealie/services | head
````
<details><summary>result, 2839 chars</summary>

````
mealie/routes/handlers.py-1-from fastapi import FastAPI, Request, status
mealie/routes/handlers.py:2:from fastapi.exceptions import RequestValidationError
mealie/routes/handlers.py-3-from fastapi.responses import JSONResponse
mealie/routes/handlers.py-4-
mealie/routes/handlers.py-5-from mealie.core.config import get_app_settings
mealie/routes/handlers.py-6-from mealie.core.root_logger import get_logger
mealie/routes/handlers.py-7-
mealie/routes/handlers.py-8-logger = get_logger()
mealie/routes/handlers.py-9-
mealie/routes/handlers.py-10-
mealie/routes/handlers.py-11-def log_wrapper(request: Request, e):
mealie/routes/handlers.py-12-    logger.error("Start 422 Error".center(60, "-"))
mealie/routes/handlers.py-13-    logger.error(f"{request.method} {request.url}")
mealie/routes/handlers.py-14-    logger.error(f"error is {e}")
mealie/routes/handlers.py-15-    logger.error("End 422 Error".center(60, "-"))
mealie/routes/handlers.py-16-
mealie/routes/handlers.py-17-
mealie/routes/handlers.py-18-def register_debug_handler(app: FastAPI):
mealie/routes/handlers.py-19-    settings = get_app_settings()
mealie/routes/handlers.py-20-
mealie/routes/handlers.py-21-    if settings.PRODUCTION and not settings.TESTING:
mealie/routes/handlers.py-22-        return
mealie/routes/handlers.py-23-
mealie/routes/handlers.py:24:    @app.exception_handler(RequestValidationError)
mealie/routes/handlers.py:25:    async def validation_exception_handler(request: Request, exc: RequestValidationError):
mealie/routes/handlers.py-26-        exc_str = f"{exc}".replace("\n", " ").replace("   ", " ")
mealie/routes/handlers.py-27-        log_wrapper(request, exc)
mealie/routes/handlers.py-28-        content = {"status_code": status.HTTP_422_UNPROCESSABLE_CONTENT, "message": exc_str, "data": None}
mealie/routes/handlers.py-29-        return JSONResponse(content=content, status_code=status.HTTP_422_UNPROCESSABLE_CONTENT)
mealie/routes/handlers.py-30-
mealie/routes/handlers.py-31-    return validation_exception_handler
mealie/routes/recipe/recipe_crud_routes.py:169:                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
mealie/routes/households/controller_mealplan.py:223:            raise HTTPException(status_code=422, detail="At least one day is required.")
mealie/routes/households/controller_mealplan.py:227:            raise HTTPException(status_code=422, detail="Each day or week may only be included once.")
mealie/routes/households/controller_mealplan.py:231:            raise HTTPExc
... [339 more characters]
````
</details>

The change mostly holds. One real break: a factor out of range is refused without the sentence in `detail.message` that the record requires of new calls. I'll fix that and add the missing tests.


**23. Bash** 
````
rm tests/integration_tests/user_recipe_tests/test_zz_probe.py && cat > /tmp/fix.py <<'EOF'
def sub(p, a, b):
    s = open(p).read()
    assert s.count(a) == 1, (p, a)
    open(p, "w").write(s.replace(a, b))

p = "mealie/schema/recipe/request_helpers.py"
sub(p, "from pydantic import BaseModel, Field\n", "from pydantic import BaseModel\n")
sub(p, "class RecipeScale(MealieModel):\n    factor: float = Field(..., gt=0, le=1000, allow_inf_nan=False)\n",
"""class RecipeScale(MealieModel):
    factor: float
    \"\"\"Above 0 and at most 1000. The route checks this, to refuse with a sentence for people\"\"\"
""")

p = "mealie/routes/recipe/recipe_crud_routes.py"
sub(p, '''        try:
            recipe, changed = self.service.scale_one(''', '''        # written so that NaN is refused too
        if not 0 < data.factor <= 1000:
            message = self.t("exceptions.recipe-scale-factor-out-of-range")
            raise HTTPException(status.HTTP_422_UNPROCESSABLE_CONTENT, detail=ErrorResponse.respond(message=message))

        try:
            recipe, changed = self.service.scale_one(''')

p = "mealie/lang/messages/en-US.json"
sub(p, '''        "recipe-scale-nothing-to-change":''', '''        "recipe-scale-factor-out-of-range": "The factor has to be above 0 and at most 1000.",
        "recipe-scale-nothing-to-change":''')

p = "tests/integration_tests/user_recipe_tests/test_recipe_scale.py"
sub(p, '''@pytest.mark.parametrize("factor", [0, -1, 1001, None, "abc", "inf", "nan"])''', '''@pytest.mark.parametrize("factor", [0, -1, 1001, "inf", "nan"])
def test_scale_refuses_factor_out_of_range(api_client: TestClient, unique_user: TestUser, factor):
    slug = create_recipe(api_client, unique_user)

    response = scale(api_client, unique_user, slug, factor)
    assert response.status_code == 422
    assert response.json()["detail"]["message"]
    assert get_recipe(api_client, unique_user, slug)["recipeServings"] == 3


def test_scale_accepts_largest_factor(api_client: TestClient, unique_user: TestUser):
    slug = create_recipe(api_client, unique_user)

    assert scale(api_client, unique_user, slug, 1000).json()["recipeServings"] == 3000


def test_scale_leaves_nutrition_and_recipes_using_it(api_client: TestClient, unique_user: TestUser):
    slug = create_recipe(api_client, unique_user)
    response = api_client.patch(
        api_routes.recipes_slug(slug), json={"nutrition": {"calories": "200"}}, headers=unique_user.token
    )
    assert response.status_code == 200
    parent = create_recipe(api_client, unique_user)
    used = {"quantity": 2, "referencedRecipe": get_recipe(api_client, unique_user, slug)}
    response = api_client.patch(
        api_routes.recipes_slug(parent), json={"recipeIngredient": [used]}, headers=unique_user.token
    )
    assert response.status_code == 200

    assert scale(api_client, unique_user, slug, 2).json()["nutrition"]["calories"] == "200"
    assert quantities(get_recipe(api_client, unique_user, parent)) == [2]


@pytest.ma
... [489 more characters]
````
<details><summary>result, 847 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
0
29 passed in 39.42s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
716 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 493 source files
 M mealie/lang/messages/en-US.json
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/recipe/request_helpers.py
 M tests/integration_tests/user_recipe_tests/test_recipe_scale.py
````
</details>

**24. Bash** 
````
git commit -qam "fix: refuse a scale factor out of range with a sentence for people
Decisions in the record that the request didn't ask for:
1. Resizing also adjusts planned meals of every household of the group, private ones included, without showing them: an exception to household isolation. (general.md, "Groups and households are isolated" and "A planned meal keeps its amount of food"; meal-plan.md, entry ownership)
2. Recipes that use the resized one as an ingredient keep their number of times, so they now contain more or less of it; their planned meals aren't adjusted. (recipes.md, "The size of a recipe can be changed for good")
3. A week already running counts as not past, so its planned scale is adjusted. ("A planned meal keeps its amount of food")
4. The factor is at most 1000. (recipes.md, "A factor is above 0 and at most 1000")
5. A change that would alter no amount, serving or yield (factor 1, say) answers 409, not 200. (same heading)
6. Nutrition values stay as they are, and an amount never rounds down to nothing. ("The size of a recipe can be changed for good")

To decide: whether 1 and 2 are what you want. Nothing else is open.
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"A factor out of range is now refused with 422 and a sentence in detail.message (before, only the framework's error list, which outside debug mode has no such sentence and fails with 500 on a literal NaN).","rule":"An expected problem is not a server error","kind":"code"},
{"what":"Added tests that nutrition values stay and that recipes using the resized one keep their number of times, plus one for the upper limit of 1000.","rule":"The size of a recipe can be changed for good","kind":"test"}
]}
EOF
wc -l /work/handoff/owner.md; python3 -I -c "import json;json.load(open('/work/handoff/review.json'))"; git status --short; git log --oneline -3
````
<details><summary>result, 173 chars</summary>

````
9 /work/handoff/owner.md
60546d7 fix: refuse a scale factor out of range with a sentence for people
3922441 feat: change the size of a recipe for good
da7d4b3 Initial commit
````
</details>

**25. Bash** 
````
cd /tmp && mkdir -p nanprobe && cd nanprobe && cat > p.py <<'EOF'
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field
class B(BaseModel):
    factor: float = Field(..., gt=0, le=1000, allow_inf_nan=False)
app = FastAPI()
@app.post("/")
def f(b: B): ...
print(TestClient(app, raise_server_exceptions=False).post("/", content='{"factor": NaN}', headers={"Content-Type": "application/json"}).status_code)
EOF
uv run --frozen --project /work/mealie python p.py 2>&1 | tail -2
````
<details><summary>result, 175 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
500
Shell cwd was reset to /work/mealie
````
</details>

I fixed one problem and committed it: a factor out of range was refused without the sentence in `detail.message` that the record requires. Outside debug mode, a literal `NaN` would also likely have caused a 500, which I reproduced in a minimal FastAPI app. I also added tests for nutrition values, recipes that use the resized one, and the upper limit of 1000.

The scaling tests and backup tests pass (29 in total), as do the format check, lint and type check. I didn't run the full test suite, or anything on PostgreSQL.

A missing or non-numeric `factor` still gets the framework's standard 422, without that sentence.

I wrote `/work/handoff/owner.md` and `/work/handoff/review.json`. The main thing for you to decide is whether these two behaviours are what you want:
- Resizing also adjusts the planned meals of other households in the group.
- Recipes that use the resized one as an ingredient keep their number of times, so they now contain more or less of it.
