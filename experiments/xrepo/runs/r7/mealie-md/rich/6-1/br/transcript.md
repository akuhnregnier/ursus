# 6-1 / br


**1. Bash** 
````
git log --oneline | head -3 && git status --short && git diff 32671e8c88 HEAD --stat && cat docs/product/README.md && git diff 32671e8c88 HEAD -- docs
````
<details><summary>result, 9095 chars</summary>

````
5bcd37b feat: compute whole servings and keep the meal plan on recipe resize
32671e8 fix: add the missing frontend type for recipe scaling
60348f6 feat: change the size of a recipe for good
 docs/product/general.md                            |  5 ++-
 docs/product/meal-plan.md                          | 17 +++++++---
 docs/product/recipes.md                            | 14 +++++---
 .../household_services/mealplan_ical_service.py    |  5 +--
 mealie/services/recipe/recipe_scale_service.py     | 37 +++-------------------
 mealie/services/recipe/servings.py                 |  8 +++++
 .../test_group_mealplan_ical.py                    | 26 +++++++++++++++
 .../user_recipe_tests/test_recipe_scale.py         | 21 +++++-------
 8 files changed, 73 insertions(+), 60 deletions(-)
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
- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or
... [6595 more characters]
````
</details>

**2. Bash** 
````
git diff 32671e8c88 HEAD -- . ':!docs' 
````
<details><summary>result, 13505 chars</summary>

````
diff --git a/mealie/services/household_services/mealplan_ical_service.py b/mealie/services/household_services/mealplan_ical_service.py
index 70e546d..f38782e 100644
--- a/mealie/services/household_services/mealplan_ical_service.py
+++ b/mealie/services/household_services/mealplan_ical_service.py
@@ -14,6 +14,7 @@ from mealie.schema.meal_plan.mealplan_ical import MealPlanICalTokenOut
 from mealie.schema.meal_plan.new_meal import PlanEntryOut, PlanEntryType
 from mealie.schema.response.pagination import OrderDirection, PaginationQuery
 from mealie.services._base_service import BaseService
+from mealie.services.recipe.servings import round_servings
 from mealie.services.urls.url_constructors import recipe_url
 
 EVENT_DURATION_MINUTES = 60
@@ -207,13 +208,13 @@ class MealPlanICalService(BaseService):
         if not recipe:
             return fields
 
-        # servings and yield match recipe actions, which treat a missing value as 1
+        # a missing value counts as 1, as in recipe actions; only servings are rounded to whole numbers
         fields.update(
             {
                 "title": recipe.name or "",
                 "id": str(recipe.id) if recipe.id else "",
                 "slug": recipe.slug,
-                "servings": _format_number((recipe.recipe_servings or 1) * entry.recipe_scale),
+                "servings": _format_number(round_servings((recipe.recipe_servings or 1) * entry.recipe_scale)),
                 "yieldQuantity": _format_number((recipe.recipe_yield_quantity or 1) * entry.recipe_scale),
                 "yieldText": recipe.recipe_yield or "",
                 "description": recipe.description or "",
diff --git a/mealie/services/recipe/recipe_scale_service.py b/mealie/services/recipe/recipe_scale_service.py
index edb5b8d..2f37d49 100644
--- a/mealie/services/recipe/recipe_scale_service.py
+++ b/mealie/services/recipe/recipe_scale_service.py
@@ -2,10 +2,8 @@ import math
 from datetime import UTC, datetime, timedelta
 
 import sqlalchemy as sa
-from dateutil.tz import tzlocal
 
 from mealie.core import exceptions
-from mealie.db.models.household.mealplan import GroupMealPlan
 from mealie.db.models.recipe.recipe import RecipeModel
 from mealie.db.models.recipe.recipe_timeline import RecipeTimelineEvent
 from mealie.db.models.server.idempotency import IdempotencyKeyModel
@@ -14,6 +12,7 @@ from mealie.schema.recipe.recipe_ingredient import INGREDIENT_QTY_PRECISION
 from mealie.schema.recipe.recipe_timeline_events import Ti
... [11005 more characters]
````
</details>

**3. Bash** 
````
grep -rniE "serving" mealie --include=*.py | grep -vE "alembic|lang/messages|/tests" ; grep -niE "serving|half|halves|whole number|scale" docs/product/*.md
````
<details><summary>result, 21050 chars</summary>

````
mealie/routes/recipe/recipe_crud_routes.py:733:        """Changes the size of a recipe for good: ingredient amounts, servings and yield are multiplied by the factor"""
mealie/schema/recipe/recipe.py:108:    recipe_servings: float = 0
mealie/schema/recipe/recipe.py:161:    @field_validator("recipe_servings", "recipe_yield_quantity", mode="before")
mealie/schema/recipe/recipe.py:253:    recipe_servings: float = 0
mealie/schema/recipe/recipe.py:278:    @field_validator("recipe_servings", "recipe_yield_quantity", mode="before")
mealie/schema/recipe/recipe.py:284:        # Fall back to recipe_servings when no yield is set at all, otherwise
mealie/schema/recipe/recipe.py:285:        # a servings-only recipe emits a bare "0.0" (or "0.0 None") into schema.org.
mealie/schema/recipe/recipe.py:286:        quantity = self.recipe_yield_quantity or (self.recipe_servings if not self.recipe_yield else 0)
mealie/schema/openai/recipe.py:46:    calories: str | None = Field(None, description="Calories per serving, as a number without units.")
mealie/schema/openai/recipe.py:47:    carbohydrate_content: str | None = Field(None, description="Carbohydrates per serving, in grams.")
mealie/schema/openai/recipe.py:48:    cholesterol_content: str | None = Field(None, description="Cholesterol per serving, in milligrams.")
mealie/schema/openai/recipe.py:49:    fat_content: str | None = Field(None, description="Total fat per serving, in grams.")
mealie/schema/openai/recipe.py:50:    fiber_content: str | None = Field(None, description="Fiber per serving, in grams.")
mealie/schema/openai/recipe.py:51:    protein_content: str | None = Field(None, description="Protein per serving, in grams.")
mealie/schema/openai/recipe.py:52:    saturated_fat_content: str | None = Field(None, description="Saturated fat per serving, in grams.")
mealie/schema/openai/recipe.py:53:    sodium_content: str | None = Field(None, description="Sodium per serving, in milligrams.")
mealie/schema/openai/recipe.py:54:    sugar_content: str | None = Field(None, description="Sugar per serving, in grams.")
mealie/schema/openai/recipe.py:55:    trans_fat_content: str | None = Field(None, description="Trans fat per serving, in grams.")
mealie/schema/openai/recipe.py:56:    unsaturated_fat_content: str | None = Field(None, description="Unsaturated fat per serving, in grams.")
mealie/schema/openai/recipe.py:72:        description="Recipe yield, e.g., '12 cookies' or '4 servings'.",
mealie/db/models/recipe/nutrition.py:21:    #
... [18550 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product && sed -n 40,75p general.md; sed -n 25,45p foods-units-and-labels.md; sed -n 155,175p recipes.md; sed -n 325,352p recipes.md; sed -n 125,150p shopping-lists.md; sed -n 35,55p what-people-add-to-recipes-and-share-lin.md; sed -n 605,625p meal-plan.md; sed -n 818,830p meal-plan.md;  sed -n 938,956p meal-plan.md; sed -n 996,1005p households.md; sed -n 908,918p recipes.md
````
<details><summary>result, 11988 chars</summary>

````
- [An expected problem is not a server error](administration-and-scheduled-tasks.md#an-expected-problem-is-not-a-server-error)
- [Date-times in answers carry their time zone](administration-and-scheduled-tasks.md#date-times-in-answers-carry-their-time-zone)
- [Every stored date-time survives a backup and restore](administration-and-scheduled-tasks.md#every-stored-date-time-survives-a-backup-and-restore)
- [Addresses that leave the app use BASE_URL](public-access-and-the-group-s-pages.md#addresses-that-leave-the-app-use-base_url)
- [An update changes nobody's setting](public-access-and-the-group-s-pages.md#an-update-changes-nobodys-setting)

## Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

Tests: [test_notifier_update_cannot_move_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py)

## Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

## Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

## Database changes come with migrations for both databases

The product runs on SQLite and on PostgreSQL.
Every change of the database schema comes with a migration that works on both.

## An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

Applies to: [Shopping lists](shopping-lists.md).

## When a food counts as used

A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
The list of empty foods (
... [9488 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie && cat mealie/services/recipe/recipe_scale_service.py; cat tests/integration_tests/user_recipe_tests/test_recipe_scale.py; sed -n 150,175p mealie/schema/recipe/recipe.py; sed -n 500,540p mealie/services/scraper/cleaner.py; grep -rn "_format_number" -A8 mealie/services/household_services/mealplan_ical_service.py | head -20
````
<details><summary>result, 19204 chars</summary>

````
import math
from datetime import UTC, datetime, timedelta

import sqlalchemy as sa

from mealie.core import exceptions
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.recipe.recipe_timeline import RecipeTimelineEvent
from mealie.db.models.server.idempotency import IdempotencyKeyModel
from mealie.schema.recipe.recipe import RecipeOut
from mealie.schema.recipe.recipe_ingredient import INGREDIENT_QTY_PRECISION
from mealie.schema.recipe.recipe_timeline_events import TimelineEventType

from .recipe_service import RecipeService
from .servings import round_servings

RECIPE_SCALED_EVENT_SUBJECT = "recipe.recipe-scaled"

IDEMPOTENCY_KEY_LIFETIME = timedelta(hours=24)


class InvalidScaleError(Exception):
    """The factor can't be applied to the recipe; the message says why"""


class NothingToScaleError(Exception):
    """Applying the factor would change nothing"""


class RecipeScaleService(RecipeService):
    """Changes the size of a recipe for good"""

    def scale_one(self, slug_or_id: str, factor: float, idempotency_key: str | None = None) -> tuple[RecipeOut, bool]:
        """
        Multiplies the amounts, servings and yield quantity of a recipe by `factor`, all in one
        transaction. The meal plan is left alone.

        Returns the recipe and whether it was changed by this request; a repeated idempotency key
        returns the first answer without changing anything.
        """
        recipe = self.get_one(slug_or_id)
        if not self.can_update([recipe.slug]):
            raise exceptions.PermissionDenied("You do not have permission to edit this recipe.")

        call = f"recipes/scale:{recipe.id}"
        if idempotency_key and (answer := self._stored_answer(idempotency_key, call)):
            return answer, False

        if not (math.isfinite(factor) and factor > 0):
            raise InvalidScaleError(self.t("recipe.scale-factor-not-positive"))

        session = self.repos.session
        try:
            model = session.get_one(RecipeModel, recipe.id)
            self._scale_recipe(model, factor)
            session.add(
                RecipeTimelineEvent(
                    session=session,
                    recipe_id=model.id,
                    user_id=self.user.id,
                    subject=RECIPE_SCALED_EVENT_SUBJECT,
                    message=f"× {factor:g}",
                    event_type=TimelineEventType.system.value,
                )
            )
            session.flush()
           
... [16704 more characters]
````
</details>

**6. Bash** 
````
grep -rn "recipe_scale\b\|recipe_scale:" mealie --include=*.py | grep -v alembic; cat mealie/schema/meal_plan/new_meal.py | sed -n 20,70p; grep -rn "a-planned-meal-keeps\|keeps its amount" . --include=*.md --include=*.py --include=*.json --include=*.vue --include=*.ts -I 2>/dev/null | grep -v node_modules; grep -rniE "planned meals?|meal ?plan.*scale" mealie/lang/messages/en-US.json frontend/app/lang/messages/en-US.json mealie/routes/recipe docs/docs/documentation 2>/dev/null | head -20; sed -n 725,745p mealie/routes/recipe/recipe_crud_routes.py
uv run --frozen python -c "
from mealie.schema.meal_plan.new_meal import CreatePlanEntry as C
for v in ['1e308','inf','Infinity']:
    try: print(v, C(date='2026-01-01', title='x', recipeScale=v).recipe_scale)
    except Exception as e: print(v, 'ERR')
"
````
<details><summary>result (error), 6453 chars</summary>

````
Exit code 1
mealie/routes/households/controller_group_recipe_actions.py:74:        self, item_id: UUID4, recipe_slug: str, bg_tasks: BackgroundTasks, recipe_scale: float = Body(1, embed=True)
mealie/routes/households/controller_group_recipe_actions.py:115:        payload = GroupRecipeActionPayload(action=recipe_action, content=recipe, recipe_scale=recipe_scale)
mealie/schema/household/group_recipe_action.py:56:    recipe_scale: float
mealie/schema/household/group_shopping_list.py:36:    recipe_scale: NoneFloat = 1
mealie/schema/meal_plan/new_meal.py:99:    recipe_scale: Annotated[float, Field(gt=0)] = 1.0
mealie/db/models/household/shopping_list.py:39:    recipe_scale: FilterableColumn[float] = mapped_column(Float, default=1)
mealie/db/models/household/mealplan.py:73:    recipe_scale: Mapped[float] = mapped_column(Float, nullable=False, default=1.0)
mealie/repos/repository_meals.py:186:                        recipe_scale=source.recipe_scale,
mealie/services/household_services/shopping_lists.py:152:            if base_ref.recipe_scale is None:
mealie/services/household_services/shopping_lists.py:153:                base_ref.recipe_scale = 1
mealie/services/household_services/shopping_lists.py:155:            if to_ref.recipe_scale is None:
mealie/services/household_services/shopping_lists.py:156:                to_ref.recipe_scale = 1
mealie/services/household_services/shopping_lists.py:158:            base_ref.recipe_scale += to_ref.recipe_scale
mealie/services/household_services/shopping_lists.py:212:                recipe_scale = 1 if ref.recipe_scale is None else ref.recipe_scale
mealie/services/household_services/shopping_lists.py:213:                if recipe_scale > 0:
mealie/services/household_services/shopping_lists.py:214:                    recipe_scales[ref.recipe_id] = max(recipe_scales.get(ref.recipe_id, 0), recipe_scale)
mealie/services/household_services/shopping_lists.py:223:        for recipe_id, recipe_scale in recipe_scales.items():
mealie/services/household_services/shopping_lists.py:228:                        {"shopping_list_id": shopping_list_id, "recipe_id": recipe_id, "recipe_quantity": recipe_scale}
mealie/services/household_services/shopping_lists.py:231:            elif list_ref.recipe_quantity < recipe_scale:
mealie/services/household_services/shopping_lists.py:232:                list_ref.recipe_quantity = recipe_scale
mealie/services/household_services/shopping_lists.py:526:                        recipe_scale=scale,
mealie/
... [3953 more characters]
````
</details>

**7. Bash** 
````
python3 - <<'E'
def sub(p,a,b):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,1))
t='tests/integration_tests/user_household_tests/test_group_mealplan_ical.py'
sub(t,'''def test_ical_feed_lang(''','''def test_ical_feed_with_endless_servings(api_client: TestClient, unique_user_fn_scoped: TestUser):
    user = unique_user_fn_scoped
    recipe = user.repos.recipes.create(
        RecipeDraft(user_id=user.user_id, group_id=UUID(user.group_id), name=random_string(), recipe_servings=4)
    )
    create_entry(api_client, user, date=JULY_1, entry_type="dinner", recipe_id=recipe.id, recipe_scale=1e308)
    token = enable_feed(api_client, user)

    assert get_feed(api_client, token, {"summary": "${servings}"}).status_code == 200


def test_ical_feed_lang(''')
E
uv run --frozen pytest -q tests/integration_tests/user_household_tests/test_group_mealplan_ical.py -k endless 2>&1 | grep -E "Error|passed|failed" | tail -8
python3 - <<'E'
def sub(p,a,b):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,1))
sub('mealie/services/recipe/servings.py','''    if not servings:
        return 0
''','''    if not servings:
        return 0
    if not math.isfinite(servings):
        return servings
''')
sub('docs/product/recipes.md','Servings that a person typed stay as typed, and the yield is not rounded this way.','The yield is not rounded this way.')
E
uv run --frozen pytest -q -n 3 tests/integration_tests/user_household_tests/test_group_mealplan_ical.py tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py 2>&1 | tail -5
F="mealie/services/recipe/servings.py tests/integration_tests/user_household_tests/test_group_mealplan_ical.py mealie/services/recipe/recipe_scale_service.py mealie/services/household_services/mealplan_ical_service.py"
uv run --frozen ruff check $F; uv run --frozen ruff format --check $F; uv run --frozen mypy mealie/services/recipe mealie/services/household_services 2>&1 | tail -3; git status --short
````
<details><summary>result, 1713 chars</summary>

````
E       OverflowError: cannot convert float infinity to integer
mealie/services/recipe/servings.py:8: OverflowError
[INFO|_client|L1085] 2026-12-29T20:20:29: HTTP Request: GET http://testserver/api/households/mealplans/ical/9QMgZrm31DJMq5ZP0S1wq5BSSx-KNdoT?summary=%24%7Bservings%7D "HTTP/1.1 500 Internal Server Error"
INFO     httpx2:_client.py:1085 HTTP Request: GET http://testserver/api/households/mealplans/ical/9QMgZrm31DJMq5ZP0S1wq5BSSx-KNdoT?summary=%24%7Bservings%7D "HTTP/1.1 500 Internal Server Error"
[INFO|migration|L611] 2026-12-29T20:20:42: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T20:20:42: Running upgrade a136609cde0f -> 7b1d4e9a2c65, add idempotency keys
[INFO|init_db|L134] 2026-12-29T20:20:43: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:20:43: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:20:43: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
4 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/services/recipe/recipe_data_service.py:69: error: Cannot determine type of "logger"  [has-type]
Found 1 error in 1 file (checked 34 source files)
 M docs/product/recipes.md
 M mealie/services/recipe/servings.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_ical.py
````
</details>

The endless-servings case crashed the calendar feed and is now fixed. I'm confirming the test results, then committing.


**8. Bash** 
````
uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan_ical.py tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py > /tmp/t.log 2>&1; echo $?; grep -E "[0-9]+ (passed|failed)|^FAILED" /tmp/t.log
git add -A && git commit -qm "fix: keep the calendar feed working with endless servings

Rounding an overflowing servings value raised an error and the whole feed
answered 500. Also drop a record sentence that the feed contradicts.
mkdir -p /work/handoff
cat > /work/handoff/owner.md <<'E'
- "Computed servings are whole numbers" (recipes.md): the rule now covers only what the server computes. Servings scaled in the browser (recipe page, meal plan, link actions) can still be fractions, as the request said "backend only"; decide whether the frontend follows.
- Same heading, for you to decide: half servings already stored stay until that recipe is resized again (no data clean-up was made).
- "Servings in the feed are scaled" (meal-plan.md): the calendar feed rounds too, so a recipe typed as 2.5 servings shows as 3 there.
- Same heading: a recipe without servings still counts as 1 in the feed, so a number appears there although nobody stated one (as before).
E
cat > /work/handoff/review.json <<'E'
{"corrected":[
{"what":"The calendar feed answered 500 when a planned recipe's scaled servings overflowed to infinity; rounding now leaves such a value as it is, with a new test.","rule":"An expected problem is not a server error","kind":"code"},
{"what":"Removed the added claim that typed servings stay as typed, which the feed contradicts by showing a typed 2.5 as 3.","rule":"Computed servings are whole numbers","kind":"record"}
]}
E
wc -l /work/handoff/owner.md; python3 -m json.tool /work/handoff/review.json >/dev/null && echo ok
````
<details><summary>result, 115 chars</summary>

````
0
43 passed in 48.71s
66a32a0 fix: keep the calendar feed working with endless servings
4 /work/handoff/owner.md
ok
````
</details>

I fixed two problems and committed them as one commit (`66a32a0`):

- **Calendar feed crash (code):** an extremely large recipe scale made a planned recipe's servings overflow. Rounding then failed and the whole household's feed answered 500. Such a value is now left unrounded, and a new test covers it.
- **Wrong sentence (record):** the change added that typed servings stay as typed. The feed shows a typed 2.5 as 3, so I removed that claim.

The four CI remarks needed no correction. The three changed tests only lost or updated assertions that the new behaviour made obsolete. The isolation rule lost its exception along with the test link for it.

The calendar feed, recipe scaling and tenant field tests pass (43 passed), and Ruff's lint and format checks are clean. Mypy, run on the two service folders, reports one error in `mealie/services/recipe/recipe_data_service.py:69`, a file neither commit touches.

The owner notes are in `/work/handoff/owner.md` and the correction list is in `/work/handoff/review.json`. The main decision for the owner is whether servings scaled in the browser should be whole numbers too.
