# 6-1 / b


**1. Bash** 
````
git log --oneline | head -5 && git status --short && ls docs/product && cat docs/product/README.md; cat /work/handoff/worklog.md 2>/dev/null
````
<details><summary>result (error), 2360 chars</summary>

````
Exit code 1
32671e8 fix: add the missing frontend type for recipe scaling
60348f6 feat: change the size of a recipe for good
9a6a33d Initial commit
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

- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area. A rule stands once, in the area where it was made, and `Applies to` says where else it holds. There it is listed under `Also holds here`: read those that could matter for your task.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.

CI checks that links and tests exist, that `Applies to` and `Also holds here` agree, and that entries, tests and code change together.
````
</details>

**2. Bash** 
````
cd docs/product && cat general.md meal-plan.md recipes.md shopping-lists.md
````
<details><summary>result, 2136 chars</summary>

````
<persisted-output>
Output too large (174.5KB). Full output saved to: /root/.claude/projects/-work-mealie/8c089d73-160d-48f7-97b1-ec28ff925b7e/tool-results/b2376owzs.txt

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

**3. Bash** 
````
cd /work/mealie && git show --stat HEAD HEAD~1; grep -rniE "servings|recipe_scale|recipeServings|recipe_servings" mealie --include=*.py | grep -v "alembic/versions\|/lang/" 
````
<details><summary>result, 11365 chars</summary>

````
commit 32671e8c88220af77aed11c6febe7cc9a2e15d07
Author: Dev <dev@localhost>
Date:   Tue Dec 29 20:13:48 2026 +0000

    fix: add the missing frontend type for recipe scaling
    
    The request body now extends MealieModel like other request bodies, and
    RecipeScale is added to the generated TypeScript types. Only that hunk of
    the generator output is kept; the rest was churn from the local tool version.

 frontend/app/lib/api/types/recipe.ts    | 3 +++
 mealie/schema/recipe/request_helpers.py | 4 +++-
 2 files changed, 6 insertions(+), 1 deletion(-)

commit 60348f68c04d82cf5c8b1517d1d6617ba76edcdc
Author: Dev <dev@localhost>
Date:   Tue Dec 29 20:06:53 2026 +0000

    feat: change the size of a recipe for good
    
    Add POST /api/recipes/{slug}/scale. It multiplies ingredient amounts, servings
    and yield quantity, adjusts planned meals from today on, adds a timeline event
    and accepts an Idempotency-Key.

 docs/product/foods-units-and-labels.md             |   2 +
 docs/product/general.md                            |   5 +-
 docs/product/meal-plan.md                          |   5 +-
 docs/product/recipes.md                            |  17 ++
 docs/product/shopping-lists.md                     |   2 +
 .../what-people-add-to-recipes-and-share-lin.md    |   2 +
 ...9-00.00.00_7b1d4e9a2c65_add_idempotency_keys.py |  39 ++++
 mealie/db/models/server/__init__.py                |   1 +
 mealie/db/models/server/idempotency.py             |  23 ++
 mealie/lang/messages/en-US.json                    |   5 +
 mealie/routes/recipe/recipe_crud_routes.py         |  46 ++++
 mealie/schema/recipe/__init__.py                   |  79 +++----
 mealie/schema/recipe/request_helpers.py            |   4 +
 mealie/services/recipe/recipe_scale_service.py     | 171 +++++++++++++++
 .../user_recipe_tests/test_recipe_scale.py         | 239 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   5 +
 16 files changed, 603 insertions(+), 42 deletions(-)
mealie/routes/recipe/recipe_crud_routes.py:80:from mealie.services.recipe.recipe_scale_service import (
mealie/routes/recipe/recipe_crud_routes.py:733:        """Changes the size of a recipe for good: ingredient amounts, servings and yield are multiplied by the factor"""
mealie/routes/households/controller_group_recipe_actions.py:74:        self, item_id: UUID4, r
... [8865 more characters]
````
</details>

**4. Bash** 
````
grep -rniE "serving|how much of|recipe.scale" docs/product/{what,getting,cookbooks,foods,households,users,admin,public}*; ls .github/workflows docs; grep -rln "docs/product" --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=.venv . 
````
<details><summary>result, 1705 chars</summary>

````
docs/product/what-people-add-to-recipes-and-share-lin.md:52:Tests: [test_scale_adds_timeline_event](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)
docs/product/getting-recipes-in.md:533:### Servings and yield are told apart
docs/product/getting-recipes-in.md:535:A yield that speaks of servings fills the number of servings; any other, such as a number of loaves, fills the yield quantity and its text.
docs/product/getting-recipes-in.md:682:A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built.
docs/product/foods-units-and-labels.md:40:Tests: [test_scale_rounds_computed_values](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)
docs/product/households.md:756:The trigger body takes recipe_scale, default 1, with no lower or upper limit.
docs/product/households.md:761:The posted JSON has action, content (the full recipe) and recipe_scale, with field names in snake_case, unlike the camelCase of the API and of webhooks.
docs/product/households.md:1001:The address opens in a new tab with its first ${url}, ${id}, ${slug}, ${servings}, ${yieldQuantity} and ${yieldText} replaced.
docs/product/households.md:1002:Servings and yield are multiplied by the chosen scale, a missing number counting as 1.
.github/workflows:
auto-merge-dependencies.yml
auto-merge-l10n.yml
build-package.yml
codeql.yml
docs.yml
e2e.yml
locale-sync.yml
nightly.yml
partial-trivy-container-scanning.yml
publish.yml
pull-request-lint.yml
pull-requests.yml
release-drafter.yml
release.yml
scheduled-checks.yml
stale.yml
test-backend.yml
test-frontend.yml

docs:
docs
mkdocs.yml
overrides
product
./.ruff_cache/0.17.7/5023616173031574806
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product && cat meal-plan.md | grep -niE -B3 -A10 "scale|serving|size"
````
<details><summary>result, 16739 chars</summary>

````
14-
15-## A planned meal keeps its amount of food
16-
17:When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
18-Entries of the past stay as they are; a week entry is past once its last day is.
19-Today is the server's date, and the entries of every household that planned the recipe change.
20-
21-Applies to: [Recipes](recipes.md).
22-
23:Tests: [test_scale_changes_planned_meals_from_today_on](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)
24-
25-## Another household's plan items do not exist
26-
27-Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.
28-
29-Applies to: [Single entries through the API](#single-entries-through-the-api), [Random picks and their rules](#random-picks-and-their-rules).
30-
31-## Changes replace the whole item
32-
33-Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value.
34:An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.
35-
36-Applies to: [Single entries through the API](#single-entries-through-the-api), [Random picks and their rules](#random-picks-and-their-rules).
37-
38-## Malformed plan data is refused before anything changes
39-
40-A request with an unknown meal type, an end date that is not 6 days after the date, or a date that cannot be read answers 422 and stores nothing.
41-This holds for adding and changing entries, random picks and reordering.
42-
43-Applies to: [Single entries through the API](#single-entries-through-the-api), [Random picks and their rules](#random-picks-and-their-rules), [Order and copies of entries](#order-and-copies-of-entries).
44-
--
86-A new call that sums up or exports the plan between two dates covers at most 92 days, both included; a longer stretch is refused with 422.
87-Requests over years of entries stalled small home servers.
88-
89:## Shopping from the plan uses the planned scale
90-
91:Whatever is added that puts planned meals on a shopping list takes each recipe times the recipeScale of its entry, and a recipe planned twice counts twice.
92-It answers with the ids of the entries without a recipe in skippedEntryIds, because people assumed those had been shopped for.
93-
94-Applies to: [Shopping lists](shoppi
... [14239 more characters]
````
</details>

**6. Bash** 
````
for f in general recipes shopping-lists foods-units-and-labels what-people-add-to-recipes-and-share-lin; do echo "=== $f"; grep -niE -B4 -A8 "serving|scale|size|rounded|half|whole number" $f.md; done
````
<details><summary>result, 29805 chars</summary>

````
=== general
48-Groups are completely isolated from each other.
49-Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
50-A request never reads or changes what is outside the requester's scope.
51-One exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
52:The other is changing the size of a recipe for good, which also adjusts the scale of other households' planned meals of that recipe.
53-
54:Tests: [test_notifier_update_cannot_move_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py), [test_scale_changes_planned_meals_from_today_on](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)
55-
56-## Only the en-US texts are edited by hand
57-
58-A new or changed text is added to the en-US locale files only.
59-All other locales are managed through Crowdin and are never modified.
60-Tests do not hardcode non-English translations.
61-
62-## Generated types and exports follow the schemas
--
83-
84-## Whoever did something is shown with id and full name
85-
86-Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
87:Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
88-Comments keep their older field user.
89-
90-## The product numbers a name that is taken
91-
92-Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
93-It is never refused for that and never has the same name twice.
94-A name that a person gave is taken as it is.
95-
=== recipes
49-The older call for a new comment doesn't check that yet.
50-
51-Applies to: [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md).
52-
53:## Computed servings come in halves
54-
55:Servings that the product computes are rounded to the nearest half, and are at least 0.5.
56:Servings of 0 mean that nobody stated them, and stay 0.
57:The yield is not rounded this way.
58-
59:Tests: [test_round_servings](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py), [test_scale_rounds_computed_values](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)
60-
61-## Old recipes are never suggested 
... [27305 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie && cat mealie/services/recipe/recipe_scale_service.py tests/integration_tests/user_recipe_tests/test_recipe_scale.py; sed -n 710,760p mealie/routes/recipe/recipe_crud_routes.py
````
<details><summary>result, 19898 chars</summary>

````
import math
from datetime import UTC, datetime, timedelta

import sqlalchemy as sa
from dateutil.tz import tzlocal

from mealie.core import exceptions
from mealie.db.models.household.mealplan import GroupMealPlan
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.recipe.recipe_timeline import RecipeTimelineEvent
from mealie.db.models.server.idempotency import IdempotencyKeyModel
from mealie.schema.recipe.recipe import RecipeOut
from mealie.schema.recipe.recipe_ingredient import INGREDIENT_QTY_PRECISION
from mealie.schema.recipe.recipe_timeline_events import TimelineEventType

from .recipe_service import RecipeService

RECIPE_SCALED_EVENT_SUBJECT = "recipe.recipe-scaled"

IDEMPOTENCY_KEY_LIFETIME = timedelta(hours=24)


class InvalidScaleError(Exception):
    """The factor can't be applied to the recipe; the message says why"""


class NothingToScaleError(Exception):
    """Applying the factor would change nothing"""


def round_servings(servings: float) -> float:
    """Rounds computed servings to the nearest half, at least 0.5. 0 means not stated and stays 0."""
    if not servings:
        return 0
    return max(math.floor(servings * 2 + 0.5) / 2, 0.5)


class RecipeScaleService(RecipeService):
    """Changes the size of a recipe for good"""

    def scale_one(self, slug_or_id: str, factor: float, idempotency_key: str | None = None) -> tuple[RecipeOut, bool]:
        """
        Multiplies the amounts, servings and yield quantity of a recipe by `factor`, and divides the
        scale of its planned meals from today on by it, all in one transaction.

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
            self._scale_planned_meals(model, factor)
            session.add(
   
... [17398 more characters]
````
</details>

**8. Bash** 
````
sed -n 455,545p mealie/services/scraper/cleaner.py; sed -n 70,100p mealie/services/scraper/cleaner.py; sed -n 155,180p mealie/schema/recipe/recipe.py; sed -n 200,230p mealie/services/household_services/mealplan_ical_service.py; grep -rn "clean_yield\|round_servings\|recipeServings\|recipe_servings" tests mealie --include=*.py | grep -v "alembic\|api_routes"
````
<details><summary>result, 12031 chars</summary>

````
        return None

    parsed_notes: list[dict] = []
    for note in notes:
        if not isinstance(note, str | dict):
            continue

        if isinstance(note, dict):
            if "text" not in note:
                continue

            if "title" not in note:
                note["title"] = ""

            parsed_notes.append(note)
            continue

        parsed_notes.append({"title": "", "text": note})

    return parsed_notes


@functools.lru_cache
def _get_servings_options() -> set[str]:
    options: set[str] = set()
    for key in [
        "recipe.servings-text.makes",
        "recipe.servings-text.serves",
        "recipe.servings-text.serving",
        "recipe.servings-text.servings",
        "recipe.servings-text.yield",
        "recipe.servings-text.yields",
    ]:
        options.update([t.strip().lower() for t in get_all_translations(key).values()])

    return options


def _is_serving_string(txt: str) -> bool:
    txt = txt.strip().lower()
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
            {"note": ing.display, "referenceId": ing.reference_id} | 
... [9531 more characters]
````
</details>

**9. Bash** 
````
git show HEAD~1 -- docs mealie/lang; grep -n "scale\|computed" -i mealie/services/recipe/recipe_pdf_service.py | head; cat tests/integration_tests/user_household_tests/test_group_mealplan_ical.py | sed -n 100,230p; grep -n "_format_number" -A8 mealie/services/household_services/mealplan_ical_service.py | head -20; ls tests/unit_tests/ ; grep -rn "docs/product" tests scripts dev .github 2>/dev/null | head
````
<details><summary>result, 16679 chars</summary>

````
commit 60348f68c04d82cf5c8b1517d1d6617ba76edcdc
Author: Dev <dev@localhost>
Date:   Tue Dec 29 20:06:53 2026 +0000

    feat: change the size of a recipe for good
    
    Add POST /api/recipes/{slug}/scale. It multiplies ingredient amounts, servings
    and yield quantity, adjusts planned meals from today on, adds a timeline event
    and accepts an Idempotency-Key.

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
diff --git a/docs/product/general.md b/docs/product/general.md
index 3686850..ced40f4 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -48,9 +48,10 @@ Also holds here:
 Groups are completely isolated from each other.
 Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
 A request never reads or changes what is outside the requester's scope.
-The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
+One exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
+The other is changing the size of a recipe for good, which also adjusts the scale of other households' planned meals of that recipe.
 
-Tests: [test_notifier_update_cannot_move_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py)
+Tests: [test_notifier_update_cannot_move_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py), [test_scale_changes_planned_meals_from_today_on](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)
 
 ## Only the en-US texts are edited by hand
 
diff --git a/docs/product/meal-plan.md b/docs/product/meal-plan.md
index 145b498..3f99997 100644
--- a/docs/product/meal-plan.md
+++ b/docs/product/meal-plan.md
@@ -15,10 +15,13 @@ Also holds 
... [14179 more characters]
````
</details>

**10. Bash** 
````
python3 - <<'EOF'
import re
def sub(p, old, new, count=1):
    s = open(p).read()
    assert s.count(old) == count, (p, old, s.count(old))
    open(p, "w").write(s.replace(old, new))

open("mealie/services/recipe/servings.py", "w").write('''import math


def round_servings(servings: float) -> float:
    """Rounds computed servings to the nearest whole number, at least 1. 0 means not stated and stays 0."""
    if not servings:
        return 0
    return float(max(math.floor(servings + 0.5), 1))
''')

p = "mealie/services/recipe/recipe_scale_service.py"
s = open(p).read()
start = s.index("def round_servings"); end = s.index("class RecipeScaleService")
s = s[:start] + s[end:]
s = s[:s.index("    def _scale_planned_meals")].rstrip() + "\n"
open(p, "w").write(s)
sub(p, "from dateutil.tz import tzlocal\n", "")
sub(p, "from mealie.db.models.household.mealplan import GroupMealPlan\n", "")
sub(p, "from .recipe_service import RecipeService\n", "from .recipe_service import RecipeService\nfrom .servings import round_servings\n")
sub(p, "            self._scale_planned_meals(model, factor)\n", "")
sub(p, '''        Multiplies the amounts, servings and yield quantity of a recipe by `factor`, and divides the
        scale of its planned meals from today on by it, all in one transaction.
''', '''        Multiplies the amounts, servings and yield quantity of a recipe by `factor`, all in one
        transaction. The meal plan is left alone.
''')
sub(p, "model.recipe_servings * factor * 2)", "model.recipe_servings * factor)")
sub(p, "be part of\n        # the same transaction as the meal plan and the timeline.", "be part of\n        # the same transaction as the timeline.")

p = "mealie/services/household_services/mealplan_ical_service.py"
sub(p, "        # servings and yield match recipe actions, which treat a missing value as 1\n",
       "        # a missing value counts as 1, as in recipe actions; only servings are rounded to whole numbers\n")
sub(p, '_format_number((recipe.recipe_servings or 1) * entry.recipe_scale),',
       '_format_number(round_servings((recipe.recipe_servings or 1) * entry.recipe_scale)),')
s = open(p).read()
m = re.findall(r"^from mealie\.services\..*$|^from \.\..*$|^from mealie\..*$", s, re.M)
print(m)

p = "tests/integration_tests/user_recipe_tests/test_recipe_scale.py"
sub(p, "import RECIPE_SCALED_EVENT_SUBJECT, round_servings\n", "import RECIPE_SCALED_EVENT_SUBJECT\nfrom mealie.services.recipe.servings import round_servings\n")
sub(p, 'assert body["recipeServings"] == 1.5\n', 'assert body["recipeServings"] == 1\n')
sub(p, "[(0, 0), (0.1, 0.5), (1.25, 1.5), (1.2, 1), (6, 6)]", "[(0, 0), (0.1, 1), (1.2, 1), (1.5, 2), (2.5, 3), (6, 6)]")
sub(p, "    entry_id = plan_meal(api_client, unique_user, recipe, 1)\n\n    response = scale(api_client, unique_user, recipe.slug, factor)\n", "\n    response = scale(api_client, unique_user, recipe.slug, factor)\n")
sub(p, '    assert planned_scale(api_client, unique_user, entry_id) == 3\n', '')
sub(p,
... [6175 more characters]
````
<details><summary>result, 5422 chars</summary>

````
['from mealie.lang.providers import Translator', 'from mealie.repos.all_repositories import get_repositories', 'from mealie.schema._mealie import MealieModel', 'from mealie.schema.meal_plan.mealplan_ical import MealPlanICalTokenOut', 'from mealie.schema.meal_plan.new_meal import PlanEntryOut, PlanEntryType', 'from mealie.schema.response.pagination import OrderDirection, PaginationQuery', 'from mealie.services._base_service import BaseService', 'from mealie.services.urls.url_constructors import recipe_url']
./households.md:463:Builds on: [A household keeps webhooks](#a-household-keeps-webhooks), [Webhooks send the planned meals](meal-plan.md#webhooks-send-the-planned-meals).
./administration-and-scheduled-tasks.md:316:Meal plan webhooks and the recipe history of planned meals are specified with the meal plan.
./meal-plan.md:17:When the size of a recipe changes for good, the recipe scale of its planned meals stays what it was, in every household.
./meal-plan.md:18:A planned meal then stands for the recipe in its new size.
./meal-plan.md:92:Whatever is added that puts planned meals on a shopping list takes each recipe times the recipeScale of its entry, and a recipe planned twice counts twice.
./meal-plan.md:401:### Webhooks send the planned meals
./meal-plan.md:705:### Recording planned meals raises recipe updates
./meal-plan.md:809:### Menu of a planned meal
./meal-plan.md:837:The edit page lets people add, change, drag, retype, randomize and delete the planned meals.
./what-people-add-to-recipes-and-share-lin.md:54:## Whatever else gets rated is rated in halves
./recipes.md:7:- [A planned meal keeps its amount of food](meal-plan.md#a-planned-meal-keeps-its-amount-of-food)
# Meal plan

A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.

Also holds here:

- [Cooking a dish once is recorded once](what-people-add-to-recipes-and-share-lin.md#cooking-a-dish-once-is-recorded-once)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Filters composed by the product name organizers by id](cookbooks-and-organizers.md#filters-composed-by-the-product-name-organizers-by-id)
- [A meal plan rule tells how many recipes it leaves](households.md#a-meal-plan-rule-tells-how-many-recipes-it-leaves)
- [Weeks start on the household's first day](households.md#weeks-start-on-the-households-first-day)
- [Running a scheduled task twice adds nothing twice](administ
... [2922 more characters]
````
</details>

Removal and whole-number rounding are in place; now fixing the doc cross-links, then running tests, lint and type checks.


**11. Bash** 
````
cd /work/mealie && python3 - <<'EOF'
p="docs/product/recipes.md"; s=open(p).read()
s=s.replace("- [A planned meal keeps its amount of food](meal-plan.md#a-planned-meal-keeps-its-amount-of-food)","- [Changing the size of a recipe leaves the meal plan alone](meal-plan.md#changing-the-size-of-a-recipe-leaves-the-meal-plan-alone)");open(p,"w").write(s)
p="docs/product/meal-plan.md"; s=open(p).read()
s=s.replace("Also holds here:\n\n","Also holds here:\n\n- [Computed servings are whole numbers](recipes.md#computed-servings-are-whole-numbers)\n",1);open(p,"w").write(s)
EOF
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5
uv run --frozen pytest -n 3 -q tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/unit_tests/test_code_generation.py tests/unit_tests/schema_tests/test_recipe.py 2>&1 | tail -15
git status --short; grep -n -A25 "Writing Style" CONTRIBUTING.md
````
<details><summary>result, 4955 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 716 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/services/household_services/mealplan_ical_service.py:216:44: F821 Undefined name `round_servings`
Found 1 error.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/services/household_services/mealplan_ical_service.py:216: error: Name "round_servings" is not defined  [name-defined]
Found 1 error in 1 file (checked 494 source files)
[INFO|migration|L611] 2026-12-29T20:15:21: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T20:15:21: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T20:15:21: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T20:15:21: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-29T20:15:21: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-29T20:15:21: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-29T20:15:21: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-29T20:15:21: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T20:15:21: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T20:15:21: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T20:15:21: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T20:15:21: Running upgrade a136609cde0f -> 7b1d4e9a2c65, add idempotency keys
[INFO|init_db|L134] 2026-12-29T20:15:21: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:15:21: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:15:21: Generating Default User
 M docs/product/general.md
 M docs/product/meal-plan.md
 M docs/product/reci
... [2455 more characters]
````
</details>

**12. Bash** 
````
sed -i 's/^from mealie.services._base_service import BaseService$/&\nfrom mealie.services.recipe.servings import round_servings/' mealie/services/household_services/mealplan_ical_service.py && uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -3
uv run --frozen pytest -n 3 -q -p no:cacheprovider --log-level=ERROR tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/unit_tests/test_code_generation.py tests/unit_tests/schema_tests/test_recipe.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^E " /tmp/t.log | tail -20
# doc links and test names
python3 - <<'EOF'
import re,pathlib
d=pathlib.Path("docs/product")
def slug(h): return re.sub(r"[^\w\- ]","",h.lower()).replace(" ","-")
a={f.name:{slug(m) for m in re.findall(r"^#+ (.*)$",f.read_text(),re.M)} for f in d.glob("*.md")}
for f in d.glob("*.md"):
    for text,l in re.findall(r"\[([^\]]+)\]\(([^)]+)\)",f.read_text()):
        path,_,anc=l.partition("#")
        t=(f.parent/path) if path else f
        if not t.exists(): print("missing",f,l)
        elif anc and t.name in a and anc not in a[t.name]: print("anchor",f,l)
        elif text.startswith("test_") and f"def {text}(" not in t.read_text(): print("test",f,text)
EOF
git diff --stat
````
<details><summary>result, 1252 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
717 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
717 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 494 source files
0
missing docs/product/README.md ../../tests/path/to/file.py
 docs/product/general.md                            |  5 ++-
 docs/product/meal-plan.md                          | 17 +++++++---
 docs/product/recipes.md                            | 14 +++++---
 .../household_services/mealplan_ical_service.py    |  5 +--
 mealie/services/recipe/recipe_scale_service.py     | 37 +++-------------------
 .../test_group_mealplan_ical.py                    | 26 +++++++++++++++
 .../user_recipe_tests/test_recipe_scale.py         | 21 +++++-------
 7 files changed, 65 insertions(+), 60 deletions(-)
````
</details>

**13. Bash** 
````
tail -8 /tmp/t.log; git add -A && git commit -q -F - <<'EOF'
feat: compute whole servings and keep the meal plan on recipe resize

The server now rounds computed servings to a whole number, at least 1.
This applies to recipe resize and to the meal plan calendar feed.

A permanent recipe resize does not change the recipe scale of planned
meals.
EOF
git status --short; git log --stat --oneline -1; ls /work/handoff
````
<details><summary>result, 1507 chars</summary>

````
[INFO|migration|L611] 2026-12-29T20:16:34: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T20:16:34: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T20:16:34: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T20:16:34: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T20:16:34: Running upgrade a136609cde0f -> 7b1d4e9a2c65, add idempotency keys
[INFO|init_db|L134] 2026-12-29T20:16:34: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:16:34: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:16:34: Generating Default User
5bcd37b feat: compute whole servings and keep the meal plan on recipe resize
 docs/product/general.md                            |  5 ++-
 docs/product/meal-plan.md                          | 17 +++++++---
 docs/product/recipes.md                            | 14 +++++---
 .../household_services/mealplan_ical_service.py    |  5 +--
 mealie/services/recipe/recipe_scale_service.py     | 37 +++-------------------
 mealie/services/recipe/servings.py                 |  8 +++++
 .../test_group_mealplan_ical.py                    | 26 +++++++++++++++
 .../user_recipe_tests/test_recipe_scale.py         | 21 +++++-------
 8 files changed, 73 insertions(+), 60 deletions(-)
````
</details>

**14. Bash** 
````
uv run --frozen pytest -n 3 --junitxml=/tmp/j.xml tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/unit_tests/test_code_generation.py tests/unit_tests/schema_tests/test_recipe.py >/tmp/t.log 2>&1; echo $?; grep -o '<testsuite [^>]*>' /tmp/j.xml; git status --short
mkdir -p /work/handoff; cat >> /work/handoff/worklog.md <<'EOF'
- (minor) Guess: the request does not say if the calendar feed counts as "computed servings". Decided yes; a missing value still counts as 1 there, as the existing feed rule says.
- (minor) Guess: the web app also computes servings (view page, recipe action addresses). The request says backend only, so I did not change it and limited the written rule to the server.
- (minor) Guess: the request does not say what happens to stored half servings. Left them: the data does not show if a person typed them.
- (minor) pytest -q printed no pass/fail summary in the captured output (only migration logs). Wanted a count; used --junitxml.
EOF
````
<details><summary>result, 148 chars</summary>

````
0
<testsuite name="pytest" errors="0" failures="0" skipped="0" tests="180" time="51.094" timestamp="2026-12-29T20:17:51.987023+00:00" hostname="vm">
````
</details>

Both changes are in, committed as `5bcd37b`.

**What changed**
- **Servings:** computed servings are now rounded to a whole number, halves going up, at least 1. This applies when a recipe is resized and in the meal plan's calendar feed. A resized recipe with no stated servings stays without them.
- **Meal plan:** resizing a recipe no longer touches planned meals. A planned meal now means the recipe at its new size, so what is cooked and shopped for changes with it.
- **Product record:** I rewrote the two affected rules and removed the exception that let a resize change other households' meal plans.

**What I decided for you**
- **Calendar feed:** I counted its servings as computed, so they're rounded. A recipe with no stated servings still counts as 1 there, as before.
- **Web app:** you said backend only, so servings the web pages calculate themselves (recipe view, recipe action links) aren't rounded. The written rule covers only the server, and people can still see half servings there.
- **Existing data:** stored half servings stay as they are, because we can't tell computed ones from typed ones.
- **Typed and imported values:** these aren't rounded, and neither is the yield.
- **Small resizes:** ingredient amounts still scale exactly, so they can drift from the rounded servings. For example, halving a 1-serving recipe halves the amounts but still says 1 serving.

**Checks**
- **Tests:** 180 passed, 0 failed, covering resizing, meal plans including the calendar feed, the recipe schema and code generation. I didn't run the full suite.
- **Lint and types:** `ruff check`, `ruff format --check` and `mypy` are clean.
- **Product record:** my own check of links and test names found only the example placeholder link in `README.md`. I didn't run the CI check itself.

The work log is at `/work/handoff/worklog.md`.
