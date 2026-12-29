# 6-1 / br


**1. Bash** 
````
git log --oneline | head -3 && git diff 60546d7263 HEAD --stat && git diff 60546d7263 HEAD && ls docs/product && git status --short
````
<details><summary>result, 19699 chars</summary>

````
466af14 feat: compute whole servings and leave the meal plan alone on resize
60546d7 fix: refuse a scale factor out of range with a sentence for people
3922441 feat: change the size of a recipe for good
 docs/product/general.md                            | 18 ++++++++----
 docs/product/meal-plan.md                          |  6 ++--
 docs/product/recipes.md                            |  6 ----
 mealie/pkgs/servings.py                            | 13 +++++++++
 mealie/repos/repository_recipes.py                 | 33 ++++------------------
 mealie/routes/recipe/recipe_crud_routes.py         |  4 +--
 .../household_services/mealplan_ical_service.py    |  6 ++--
 mealie/services/recipe/recipe_service.py           |  3 +-
 .../test_group_mealplan_ical.py                    | 19 +++++++++++++
 .../user_recipe_tests/test_recipe_scale.py         | 32 +++++++++++++--------
 10 files changed, 80 insertions(+), 60 deletions(-)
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
+When the size of a recipe changes for good, the recipe scale of every planned meal stays what it was, so a planned meal then cooks the new size ti
... [17199 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product && cat README.md general.md && grep -n '^#' *.md
````
<details><summary>result, 2212 chars</summary>

````
<persisted-output>
Output too large (167.7KB). Full output saved to: /root/.claude/projects/-work-mealie/ada697e5-3e34-4c4e-b4b1-a43e417f40cc/tool-results/bxlv5lk0k.txt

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

**3. Bash** 
````
cd /work/mealie && grep -rniE 'serving|recipe.?scale|for good|halves|half|size of' docs/product/ ; grep -rnE 'recipe_servings|recipeServings|_scale_servings|whole_servings|\.scale\(' mealie frontend/app --include=*.py --include=*.ts --include=*.vue | grep -v '/lang/\|api/types' 
````
<details><summary>result, 16591 chars</summary>

````
docs/product/getting-recipes-in.md:343:### Servings and yield are told apart
docs/product/getting-recipes-in.md:345:A yield that speaks of servings fills the number of servings; any other, such as a number of loaves, fills the yield quantity and its text.
docs/product/getting-recipes-in.md:482:A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built.
docs/product/households.md:521:The trigger body takes recipe_scale, default 1, with no lower or upper limit.
docs/product/households.md:526:The posted JSON has action, content (the full recipe) and recipe_scale, with field names in snake_case, unlike the camelCase of the API and of webhooks.
docs/product/households.md:760:The address opens in a new tab with its first ${url}, ${id}, ${slug}, ${servings}, ${yieldQuantity} and ${yieldText} replaced.
docs/product/households.md:761:Servings and yield are multiplied by the chosen scale, a missing number counting as 1.
docs/product/administration-and-scheduled-tasks.md:422:The calls under /api/admin/maintenance report the size of the data directory and clear leftovers from it.
docs/product/administration-and-scheduled-tasks.md:708:On success the page reloads after half a second; on failure the dialog closes with "Restore failed.
docs/product/meal-plan.md:12:An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.
docs/product/meal-plan.md:107:An entry has a date, a meal type, a recipe or a title (with optional text), and a recipe scale greater than 0 (default 1).
docs/product/meal-plan.md:160:A copy has the meal type, recipe or title and text, and recipe scale of its source, and belongs to the requester.
docs/product/meal-plan.md:250:### The recipe scale must be above zero
docs/product/meal-plan.md:252:A recipe scale of 0 or below is refused with 422.
docs/product/meal-plan.md:416:Recipe placeholders such as servings, times, tags or tools are filled only for entries with a recipe.
docs/product/meal-plan.md:418:### Servings in the feed are scaled
docs/product/meal-plan.md:420:The servings and yield placeholders are the recipe's values times the entry's recipe scale.
docs/product/meal-plan.md:421:A recipe without servings leaves the servings placeholder empty; a missing or zero yield counts as 1.
docs/product/meal-plan.md:592:### Changing servings on the view page
docs/product/meal-plan.md:594:Under each planned recipe a servings control c
... [14091 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product && sed -n 1,135p general.md
````
<details><summary>result, 6883 chars</summary>

````
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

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

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

### What the product picks for removal, it shows first

Where the p
... [4383 more characters]
````
</details>

**5. Bash** 
````
sed -n 135,360p general.md
````
<details><summary>result, 11199 chars</summary>

````
In every answer and report message added from now on, the sentence for people contains no exception text, stack trace, server path or library name; those go to the server log.
People could not act on them, and they ended up in screenshots.

### There is one filter language

A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators.
People had to learn each one and their saved filters could not be reused.

### Equal entries keep one order

Every list added from now on puts entries that compare equal in its sort field in ascending order of id.
Without that, an entry showed up on two pages and another on none.

### A change to several existing records is all or nothing

A new call by which a person changes or deletes several existing records at once changes all of them or, if one is refused or not found, none, and detail.message names the first one that failed.
Half-done changes left people checking entry by entry.

### Only fields declared filterable can be filtered or sorted on

A query filter or orderBy reaches only fields that are declared filterable, also through relations.
Every field, including any added later, is closed until declared; secrets such as passwords, e-mail addresses and tokens of users are never declared.
A request naming another field gets 400.

### Search ignores accents

Every search added from now on ignores case and accents, so that 'creme' finds 'Crème' and the reverse.
People created a second entry because they could not find the first.

### Colours are six-digit hex

Every colour field added from now on accepts exactly # followed by six hexadecimal digits and refuses anything else with 422.
Colour words and short forms showed up as invisible chips.

### Ready-made content comes in the chosen language

Any further ready-made content that the product puts into a group or household is written in the locale the request names, with en-US where there is no translation, and stays as written when somebody later switches language.
English entries in a German kitchen had to be renamed one by one.

### A repeated request adds only once

Every further POST that adds something or raises an amount accepts an Idempotency-Key header; the same user sending the same key to the same call again within 24 hours gets the first answer and nothing is added.
Bad reception in shops doubled amounts.

### A call for several things does all or noth
... [8699 more characters]
````
</details>

**6. Bash** 
````
sed -n 1,200p recipes.md; sed -n 255,275p recipes.md; sed -n 675,700p recipes.md
````
<details><summary>result, 12385 chars</summary>

````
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

A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves.
People changed recipes that they had not seen on their screen.

## At most 500 recipes at once

A new bulk action on recipes takes at most 500 recipes; more is refused with 422 and nothing is changed.
Larger calls ran into timeouts and left people unsure what had happened.

## An export says what it left out

A new export of recipes lists, in a file named missing.txt inside it, every chosen recipe, picture or asset that it could not include, by recipe name and file name.
People deleted originals trusting an export that was silently incomplete.

## Nothing was cooked in the future

Every further way of recording when a recipe was made refuses a time more than 24 hours ahead with 422 and changes nothi
... [9885 more characters]
````
</details>

**7. Bash** 
````
sed -n 405,425p meal-plan.md; sed -n 590,600p meal-plan.md; sed -n 695,710p meal-plan.md; sed -n 755,800p meal-plan.md;  sed -n 515,530p households.md; sed -n 755,765p households.md
````
<details><summary>result, 6155 chars</summary>

````
tz takes an IANA time zone name for the start times and is announced in the calendar; without it the server's zone is used.
An unknown name answers 422.

### Titles and descriptions come from templates

summary and description are templates of up to 500 characters with ${field} placeholders; longer ones answer 422.
By default the title is the meal type and the recipe name or entry title, and the description the entry's text and the recipe link.

### Placeholders without a value are empty

Unknown placeholders and missing values are replaced by nothing, and the blank lines this leaves are collapsed.
Recipe placeholders such as servings, times, tags or tools are filled only for entries with a recipe.

### Servings in the feed are scaled

The servings and yield placeholders are the recipe's values times the entry's recipe scale.
A recipe without servings leaves the servings placeholder empty; a missing or zero yield counts as 1.

### Events carry categories and a link and block no time

Each event is categorised with its meal type and the recipe's categories, links to the recipe if it has one, and is marked as not busy.
A value that is not a positive number is ignored.

### Changing servings on the view page

Under each planned recipe a servings control changes that meal's scale by typing, plus or minus, or reset.
A recipe without servings or yield counts as serving 1, and minus is disabled at 1 serving or less.

### Scale changes are saved after a short pause

The new scale is saved once it has been left alone for 400 ms, so several steps make one request.
A change still waiting is saved at once when the control goes away, and a refresh of the plan meanwhile does not overwrite it.
Rules added, changed or deleted afterwards affect its recipe list only after the page is reloaded.

### Scale in the dialog

A selected recipe can be given a number of servings.
Choosing a different recipe sets the scale back to 1.

## Planning and shopping from the plan and recipes

Recipes can be put on the plan from outside the planner, and the planned recipes can be put on shopping lists.

### Add to Plan from a recipe

The menu of a recipe page or card offers "Add to Plan" to signed-in members, with a dialog for date, meal type (dinner at first, today's date) and, in Weeks mode, the whole week.
The meal takes the scale the recipe is shown at.


### Unsaved rule edits stay on screen

Closing a rule's edit form with Edit does not undo changes: the heading keeps showing the unsav
... [3655 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie && cat mealie/repos/repository_recipes.py | sed -n 30,180p; sed -n 715,775p mealie/routes/recipe/recipe_crud_routes.py; sed -n 830,890p mealie/services/recipe/recipe_service.py; sed -n 180,260p mealie/services/household_services/mealplan_ical_service.py; cat tests/integration_tests/user_recipe_tests/test_recipe_scale.py; grep -rn 'scale' mealie/lang/messages/en-US.json
````
<details><summary>result, 28736 chars</summary>

````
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


class RepositoryRecipes(RecipeSuggestionMixin, HouseholdRepositoryGeneric[RecipeOut, RecipeModel]):
    user_id: UUID4 | None = None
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
        """Computed rating which uses the user's rating if it exists, o
... [26236 more characters]
````
</details>

**9. Bash** 
````
sed -n 270,300p mealie/schema/recipe/recipe.py; grep -rniE 'serving' mealie --include=*.py --include=*.html --include=*.j2 | grep -vE 'alembic|/lang/|observing|preserving' ; grep -n 'def clean_yield' -A70 mealie/services/scraper/cleaner.py; grep -rniE 'planned|meal ?plan' frontend/app/lang/messages/en-US.json | grep -iE 'scale|size|serving'; grep -rniE 'for good|recipes?/[^ ]*scale|serving' docs/docs --include=*.md | grep -v '/api/redoc' | head -30
````
<details><summary>result, 17908 chars</summary>

````
    date_added: datetime.date | None = None
    date_updated: datetime.datetime | None = None
    created_at: datetime.datetime | None = None
    updated_at: datetime.datetime | None = UpdatedAtField(None)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("recipe_servings", "recipe_yield_quantity", mode="before")
    def clean_numbers(val: Any):
        return val or 0

    @property
    def recipe_yield_display(self) -> str:
        # Fall back to recipe_servings when no yield is set at all, otherwise
        # a servings-only recipe emits a bare "0.0" (or "0.0 None") into schema.org.
        quantity = self.recipe_yield_quantity or (self.recipe_servings if not self.recipe_yield else 0)
        number = f"{quantity:g}" if quantity else ""
        return f"{number} {self.recipe_yield or ''}".strip()

    @classmethod
    def loader_options(cls) -> list[LoaderOption]:
        # selectinload, not joinedload: joining three collections multiplies the rows per recipe
        # (categories x tags x tools), which made list pages several times slower.
        return [
            selectinload(RecipeModel.recipe_category),
            selectinload(RecipeModel.tags),
            selectinload(RecipeModel.tools).options(*ToolOut.loader_options()),
            joinedload(RecipeModel.user).load_only(User.household_id),
        ]

mealie/routes/recipe/recipe_crud_routes.py:729:        Changes the size of a recipe for good: ingredient amounts, servings and yield are multiplied by the factor.
mealie/routes/recipe/recipe_crud_routes.py:730:        Servings come out as whole numbers. The meal plan stays as it is.
mealie/schema/recipe/recipe.py:108:    recipe_servings: float = 0
mealie/schema/recipe/recipe.py:161:    @field_validator("recipe_servings", "recipe_yield_quantity", mode="before")
mealie/schema/recipe/recipe.py:253:    recipe_servings: float = 0
mealie/schema/recipe/recipe.py:278:    @field_validator("recipe_servings", "recipe_yield_quantity", mode="before")
mealie/schema/recipe/recipe.py:284:        # Fall back to recipe_servings when no yield is set at all, otherwise
mealie/schema/recipe/recipe.py:285:        # a servings-only recipe emits a bare "0.0" (or "0.0 None") into schema.org.
mealie/schema/recipe/recipe.py:286:        quantity = self.recipe_yield_quantity or (self.recipe_servings if not self.recipe_yield else 0)
mealie/schema/openai/recipe.py:46:    calories: str | None = Field(None, description="Calories per serving, as a number
... [15408 more characters]
````
</details>

**10. Bash** 
````
sed -n 85,130p docs/docs/documentation/getting-started/features.md; grep -rn 'keeps its amount\|come in halves' . --include=*.md --include=*.py; grep -n 'yieldQuantity\|servings' tests/integration_tests/user_household_tests/test_group_mealplan_ical.py; grep -nE '[0-9]\.5.*serving|serving.*[0-9]\.5|1/2 serving' tests/unit_tests/services_tests/scraper_tests/*.py | head
````
<details><summary>result, 3158 chars</summary>

````
In edit mode, drag entries to reorder them within a day or move them to another day. Your order is saved and also shown in the planner's view mode. Newly added entries are placed after the last entry of the same meal type, without rearranging existing entries.

Integrations can also [reorder meal plan entries through the API](api-usage.md#meal-plan-ordering).

!!! tip
    You can also add a "Note" type entry to your meal plan when you want to include something that might not have a specific recipes. This is great for leftovers, or for ordering out.

Each recipe on your meal plan has its own serving size, which you can adjust right from the planner without changing the recipe itself. When you add a day or the whole plan to a shopping list, the ingredient quantities follow the serving sizes you've planned, and opening a recipe from the planner shows it at that size too.

[Meal Planner Demo](https://demo.mealie.io/household/mealplan/planner/view){ .md-button .md-button--primary }

### Planner Rules

The meal planner has the concept of plan rules. These offer a flexible way to use your organizers to customize how a random recipe is inserted into your meal plan. You can set rules to restrict the pool of recipes based on the Tags and/or Categories of a recipe, or on its ingredients. Ingredients can be matched by their Food Label as well, so a "fish day" only takes one rule instead of a list of every fish you cook with. Additionally, since meal plans have a Breakfast, Lunch, Dinner, and Snack labels, you can specifically set a rule to be active for a **specific meal type** or even a **specific day of the week.**

[Planner Settings Demo](https://demo.mealie.io/household/mealplan/settings){ .md-button .md-button--primary }

### Calendar Feed

You can subscribe to your household's meal plan from any calendar app that supports iCal links. The event title and description can be customized using merge fields, which are replaced with each meal's details, similar to [Recipe Actions](#recipe-actions):

- ${type}
- ${title}
- ${note}
- ${url}
- ${id}
- ${slug}
- ${servings}
- ${yieldQuantity}
- ${yieldText}
- ${description}
- ${totalTime}
- ${prepTime}
- ${cookTime}
- ${tags}
- ${categories}
- ${tools}

Recipe fields are left empty for note entries.

## Shopping Lists

The shopping lists feature is a great way to keep track of what you need to buy for your next meal. You can add items directly to the shopping list or link a recipe and all of it's ingredients to track meals
... [658 more characters]
````
</details>

The record mostly matches the code. I'm fixing one rounding slip (2.4996 servings currently becomes 3) and adding two missing tests.


**11. Bash** 
````
python3 - <<'E'
def sub(p,a,b):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,1))
sub('mealie/pkgs/servings.py','round(servings, 3)','round(servings, 9)')
t='tests/integration_tests/user_recipe_tests/test_recipe_scale.py'
sub(t,'(4.5, 2, 9), (2.5, 1.001, 3)]','(4.5, 2, 9), (2.5, 1.001, 3), (3, 0.8332, 2)]')
sub(t,'''    slug = create_recipe(api_client, unique_user, servings=servings)

    assert scale(''','''    slug = create_recipe(api_client, unique_user, servings=servings)
    # what a person typed is not rounded
    assert get_recipe(api_client, unique_user, slug)["recipeServings"] == servings

    assert scale(''')
t='tests/integration_tests/user_household_tests/test_group_mealplan_ical.py'
sub(t,'''    feed = unfold(get_feed(api_client, token, {"summary": "serves (${servings})"}).text)
    assert f"SUMMARY:serves ({expected})\\r\\n" in feed
''','''    # the recipe has no yield, which counts as 1
    feed = unfold(get_feed(api_client, token, {"summary": "serves (${servings}) yields ${yieldQuantity}"}).text)
    assert f"SUMMARY:serves ({expected}) yields {recipe_scale:g}\\r\\n" in feed
''')
E
uv run --frozen pytest -q -n 3 tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/test_group_mealplan_ical.py 2>&1 | tail -15; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5; git status --short
````
<details><summary>result, 2343 chars</summary>

````
[INFO|migration|L611] 2026-12-29T20:28:23: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T20:28:23: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T20:28:23: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T20:28:23: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-29T20:28:23: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-29T20:28:23: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-29T20:28:23: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-29T20:28:23: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T20:28:23: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T20:28:23: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T20:28:23: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T20:28:23: Running upgrade a136609cde0f -> 7b2f9c4d1e6a, add idempotency keys
[INFO|init_db|L134] 2026-12-29T20:28:23: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:28:23: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:28:23: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
717 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 494 source files
 M mealie/pkgs/servings.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_ical.py
 M tests/integration_tests/user_recipe_tests/test_recipe_scale.py
````
</details>

**12. Bash** 
````
uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/test_group_mealplan_ical.py 2>&1 | grep -E 'passed|failed|FAIL|Error ' | tail -10; grep -n -A20 '# Writing Style\|## Writing Style' CONTRIBUTING.md
````
<details><summary>result, 1613 chars</summary>

````
43 passed in 28.89s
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
````
</details>

**13. Bash** 
````
git commit -qam 'fix: round only exact halves of computed servings up

The code rounded 2.4996 servings to 3. Add tests for typed servings and for a missing yield in the calendar feed.
Decisions in the record that the request did not ask for:
1. "Computed servings are whole numbers": the web app is not bound. It can still show fractions, and a recipe action's address counts missing servings as 1.
2. Same heading: the calendar feed also rounds at scale 1, so typed servings of 4.5 show there as 5. The recipe keeps 4.5.
3. Same heading: halves round up (2.5 becomes 3).
4. "Servings in the feed are scaled": without stated servings the feed now shows nothing. Before, it counted them as 1.

For you to decide:
- Half servings saved by earlier resizes stay until the next resize or edit. Should an update round them?
- Planned meals that earlier resizes adjusted keep the adjusted scale. The change does not restore them.
E
cat > /work/handoff/review.json <<'E'
{"corrected":[
{"what":"Computed servings just below a half, such as 2.4996, rounded up to 3 because the code first rounded to three decimals.","rule":"Computed servings are whole numbers","kind":"code"},
{"what":"Added a check that typed servings such as 4.5 are stored as typed.","rule":"Computed servings are whole numbers","kind":"test"},
{"what":"Added a check that a missing yield counts as 1 in the calendar feed.","rule":"Servings in the feed are scaled","kind":"test"}
]}
E
wc -l /work/handoff/owner.md; python3 -m json.tool /work/handoff/review.json >/dev/null && git status --short && git log --oneline | head -1
````
<details><summary>result, 85 chars</summary>

````
9 /work/handoff/owner.md
59d8b1e fix: round only exact halves of computed servings up
````
</details>

I made one code fix and added two missing test checks, committed together as `59d8b1e`. The scale and calendar feed tests pass (43), and lint, format and type checks are clean. I didn't run the rest of the test suite.

- **Fix:** 2.4996 computed servings rounded up to 3 instead of down to 2.
- **Tests:** they now check that typed servings such as 4.5 are stored unchanged, and that a missing yield counts as 1 in the calendar feed.
- **Record:** I changed nothing in `docs/product/`.

The decisions the request didn't ask for, and two questions about data saved by earlier resizes, are in `/work/handoff/owner.md`. The list of corrections is in `/work/handoff/review.json`. Both files are outside the project folder, so here is the owner note in full:

> Decisions in the record that the request did not ask for:
> 1. "Computed servings are whole numbers": the web app is not bound. It can still show fractions, and a recipe action's address counts missing servings as 1.
> 2. Same heading: the calendar feed also rounds at scale 1, so typed servings of 4.5 show there as 5. The recipe keeps 4.5.
> 3. Same heading: halves round up (2.5 becomes 3).
> 4. "Servings in the feed are scaled": without stated servings the feed now shows nothing. Before, it counted them as 1.
>
> For you to decide:
> - Half servings saved by earlier resizes stay until the next resize or edit. Should an update round them?
> - Planned meals that earlier resizes adjusted keep the adjusted scale. The change does not restore them.
