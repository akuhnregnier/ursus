# 1-1 / 6b


**1. Bash** 
````
git log --oneline | head -8 && git status --short && ls docs/product /work/handoff; cat docs/product/README.md
````
<details><summary>result, 4137 chars</summary>

````
c5baa38 fix: keep what others added to a notice from being removed by its author
afa6143 feat: keep notices longer and let every member change them
12f1a77 fix: answer a refused clean-up request with a sentence and correct its record
66a5c39 feat: clean up the foods that are not in use
f1be738 test: cover the cookbook limit between save attempts and correct the numbering rule
e8dfeb3 feat: number names without brackets and allow 50 cookbooks
62383ff test: cover what a change of size leaves alone and correct its record
b5919a9 feat: change the size of a recipe for good
/work/handoff:

docs/product:
README.md
accounts
cooking
general.md
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 20 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.

## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
- **Both moved:** take every difference by itself. The side that moved since bo
... [1637 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product && find . -type f | xargs wc -c; cat general.md cooking/*.md; grep -h '^#' accounts/*.md
````
<details><summary>result, 1981 chars</summary>

````
<persisted-output>
Output too large (40.1KB). Full output saved to: /root/.claude/projects/-work-mealie/bcc7fc69-1874-4e81-855e-f28a50ca334d/tool-results/b3vsx7enr.txt

Preview (start and end):
 12405 ./cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13646 ./cooking/recipes/cookbooks-organizers/query-filters.md
 10077 ./cooking/recipes/cookbooks-organizers/cookbooks.md
  1412 ./cooking/recipes/cookbooks-organizers/general.md
 10868 ./cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  6293 ./cooking/recipes/comments-ratings-sharing/comments.md
  7611 ./cooking/recipes/comments-ratings-sharing/share-links.md
[… 38.4KB omitted …]
## Opening up says how much becomes visible

A new control that makes a group or household public first shows the number of recipes that anyone will then be able to read, and changes nothing until the person confirms.
People flipped the switch without knowing how much it opened.

Holds in: [Group settings](public-access/group-settings.md), [Writing and deleting recipes](recipes/recipe-basics/writing-and-deleting.md).

## Lists by name ignore case and accents

A new list that is ordered by name ignores upper and lower case and accents, so that apple, Éclair and Zucchini come in this order.
Entries at the very end because of a small letter or an accent were taken for missing.

Holds in: [Public groups](public-access/exploring-public-groups.md), [Recipe search and suggestions](recipes/recipe-basics/search-and-suggestions.md), [Categories, tags and tools](recipes/cookbooks-organizers/categories-tags-tools.md), [Cookbooks](recipes/cookbooks-organizers/cookbooks.md), [Foods, units and labels](foods-units-labels/stored-data-and-api.md), [Members and invitations](households/members-and-invitations.md).
# Rules for accounts and administration
## At most one mail of a kind per hour
## A refused sign-in can be traced in the log
## The list of accounts says why somebody cannot sign in
</persisted-output>
````
</details>

**3. Bash** 
````
cat general.md cooking/general.md cooking/recipes/general.md; grep -rniE 'serving|yield|size of a recipe|scale' . 
````
<details><summary>result, 2007 chars</summary>

````
<persisted-output>
Output too large (52.4KB). Full output saved to: /root/.claude/projects/-work-mealie/bcc7fc69-1874-4e81-855e-f28a50ca334d/tool-results/bicjbloih.txt

Preview (start and end):
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists, notices and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
[… 50.6KB omitted …]
./cooking/meal-plan/planner-pages.md:233:The planner's overflow menu puts the recipes of all meals shown onto a shopping list, each at its planned scale.
./cooking/general.md:54:When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
./cooking/general.md:60:## Shopping from the plan uses the planned scale
./cooking/general.md:62:Whatever is added that puts planned meals on a shopping list takes each recipe times the recipeScale of its entry, and a recipe planned twice counts twice.
./cooking/general.md:76:Any way of merging or replacing recipes that is added moves the meal plan entries of the recipe that goes to the one that stays, with date, meal type, position and recipeScale unchanged.
./cooking/public-access/visitors-in-the-web-app.md:162:The head of a recipe page shows visitors the description, yield and times, but not who owns the recipe and not when it was last made.
./cooking/public-access/visitors-in-the-web-app.md:167:A scale given in the address applies to anyone, if it is a positive number.
./general.md:10:There are two exceptions: whoever holds the household's secret feed address can read the meal plan's calendar feed, and changing the size of a recipe for good also adjusts the planned meals of that recipe in the other households of the group, without showing them.
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/mealie && git show --stat HEAD~7 HEAD~6 && grep -rniE 'serving|recipe_scale|yield_quantity' mealie --include=*.py | grep -v '^mealie/lang' 
````
<details><summary>result, 18063 chars</summary>

````
commit b5919a9844be633c8d7da461e997af1e68d24724
Author: Dev <dev@localhost>
Date:   Wed Dec 30 02:09:43 2026 +0000

    feat: change the size of a recipe for good
    
    Add POST /api/recipes/{slug}/scale, which multiplies the ingredient amounts,
    servings and yield quantity of a recipe. Planned meals from today on are scaled
    the other way, the timeline records who did it, and an Idempotency-Key keeps a
    repeated request from multiplying twice.
    
    The planned meals of other households in the group are adjusted too; the
    isolation rule in the product record now names this exception.

 docs/product/cooking/general.md                    |   1 +
 docs/product/cooking/meal-plan/general.md          |   4 +-
 .../recipes/recipe-basics/writing-and-deleting.md  |  22 ++
 docs/product/general.md                            |   2 +-
 frontend/app/lib/api/types/recipe.ts               |   3 +
 ...-00.00.00_7c1e4a9d3b52_add_recipe_scale_keys.py |  37 ++++
 mealie/db/models/recipe/__init__.py                |   1 +
 mealie/db/models/recipe/scale.py                   |  21 ++
 mealie/lang/messages/en-US.json                    |   5 +
 mealie/repos/repository_recipe_scale.py            | 143 +++++++++++++
 mealie/routes/recipe/__init__.py                   |   3 +-
 mealie/routes/recipe/scale_routes.py               |  83 ++++++++
 mealie/schema/recipe/__init__.py                   |   3 +-
 mealie/schema/recipe/request_helpers.py            |   8 +-
 .../user_recipe_tests/test_recipe_scale.py         | 232 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   5 +
 16 files changed, 567 insertions(+), 6 deletions(-)

commit 62383ffc8a840c110699c44d1fe1580cf64e1ffd
Author: Dev <dev@localhost>
Date:   Wed Dec 30 02:11:47 2026 +0000

    test: cover what a change of size leaves alone and correct its record

 docs/product/cooking/meal-plan/general.md          |  2 +-
 .../timeline-and-last-made.md                      |  4 +-
 .../recipes/recipe-basics/writing-and-deleting.md  |  2 +-
 .../user_recipe_tests/test_recipe_scale.py         | 73 ++++++++++++++++++++++
 4 files changed, 77 insertions(+), 4 deletions(-)
mealie/routes/recipe/scale_routes.py:8:from mealie.repos.repository_recipe_scale import NothingToScale, RepositoryRecipeScale, ScaledAmountOutOfRange
mealie/routes/recipe/scale_routes.py:47:
... [15563 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 21606 chars</summary>

````
1	# Rules for the whole product
2	
3	## In every area
4	
5	### Groups and households are isolated
6	
7	Groups are completely isolated from each other.
8	Households of a group share recipes and organizers; meal plans, shopping lists, notices and integrations are accessible only within their household.
9	A request never reads or changes what is outside the requester's scope.
10	There are two exceptions: whoever holds the household's secret feed address can read the meal plan's calendar feed, and changing the size of a recipe for good also adjusts the planned meals of that recipe in the other households of the group, without showing them.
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
37	Comments and the answers to them are the exception and have a limit of their own, see [Comments](cooking/recipes/comments-ratings-sharing/comments.md).
38	More is refused with 422, never cut off.
39	This holds for every field added from now on, also where an older field of the same kind takes more.
40	
41	### Whoever did something is shown with id and full name
42	
43	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
44	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
45	Comments and
... [19106 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/general.md"
}
````
<details><summary>result, 18466 chars</summary>

````
1	# Rules for cooking: recipes, meals and households
2	
3	## Members change and remove what they entered themselves
4	
5	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
6	Otherwise the answer is 403.
7	Shopping list items are the exception, there everybody may do everything, and so is finishing a shopping trip.
8	Changing a notice is one too: every member may change any of them.
9	
10	## Integration and rule lists are paged, newest first
11	
12	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
13	
14	## A bad list query is refused
15	
16	These paged lists accept a query filter and an order.
17	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
18	
19	## Another household's item does not exist
20	
21	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
22	
23	## A change replaces the whole object
24	
25	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
26	A notifier's address is the exception and is kept.
27	
28	## Some household reads need no permission
29	
30	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
31	
32	## Editors save on a button
33	
34	Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
35	Member permissions are the exception and save on the click.
36	
37	## Most changes are confirmed only by the screen
38	
39	Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
40	Only the household preferences report the result of saving.
41	
42	## Lists follow the server after a change
43	
44	After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.
45	
46	## A change never moves an item to another household
47	
48	Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and house
... [15966 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/docs/product/cooking; cat recipes/general.md; ls -R; grep -niE 'serving|yield|size of a recipe|change of size|scale' -r recipes meal-plan public-access/visitors* shopping* 2>/dev/null
````
<details><summary>result, 14313 chars</summary>

````
# Rules for everything about recipes

## Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there already stays readable, and people can still change and delete their own.

Holds in: [The recipe page](recipe-basics/recipe-page.md), [Comments](comments-ratings-sharing/comments.md).

## An import says that the recipe is already there

Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
Families collected the same dish several times without noticing.

Holds in: [Writing and deleting recipes](recipe-basics/writing-and-deleting.md), [Importing web pages](importing/web-pages-and-pasted-input.md), [Migrations and bulk imports](importing/migrations-bulk-and-zip.md).

## What narrows recipes can be saved as a cookbook

Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
People found a useful selection and then could not keep it as a cookbook.

Holds in: [Recipe search and suggestions](recipe-basics/search-and-suggestions.md), [Query filters](cookbooks-organizers/query-filters.md).

## A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.

Holds in: [Timeline and last made](comments-ratings-sharing/timeline-and-last-made.md), [Writing and deleting recipes](recipe-basics/writing-and-deleting.md).

## A recipe made from another brings no links and no history

Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
A copy claimed to have been cooked for years.

Holds in: [Share links](comments-ratings-sharing/share-links.md), [Timeline and last made](comments-ratings-sharing/timeline-and-last-made.md), [Writing and deleting recipes](recipe-basics/writing-and-deleting.md).

## Folders of another app become tags

A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
People found their menu ful
... [11813 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_recipe_scale.py mealie/routes/recipe/scale_routes.py
````
<details><summary>result, 9640 chars</summary>

````
import math
from datetime import datetime, timedelta

from pydantic import UUID4
from sqlalchemy import delete, or_, select, update
from sqlalchemy.orm import Session

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household.mealplan import GroupMealPlan
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.recipe.recipe_timeline import RecipeTimelineEvent
from mealie.db.models.recipe.scale import RecipeScaleKey
from mealie.schema.recipe.recipe import RecipeOut
from mealie.schema.recipe.recipe_timeline_events import TimelineEventType

IDEMPOTENCY_WINDOW = timedelta(hours=24)
SCALED_EVENT_SUBJECT = "recipe.recipe-scaled"


class NothingToScale(Exception):
    pass


class ScaledAmountOutOfRange(Exception):
    pass


def _checked(value: float) -> float:
    """Refuses a factor that would turn an amount into nothing or into something that is no number"""
    if value == 0 or not math.isfinite(value):
        raise ScaledAmountOutOfRange
    return value


def _scale_amount(amount: float | None, factor: float) -> float | None:
    return _checked(round(amount * factor, 3)) if amount else amount


def _scale_servings(servings: float | None, factor: float) -> float | None:
    """Rounded to the nearest half and at least 0.5; 0 means not stated and stays"""
    if not servings:
        return servings
    halves = _checked(servings * factor) * 2
    return max(0.5, math.floor(halves + 0.5) / 2) if math.isfinite(halves) else _checked(halves)


class RepositoryRecipeScale:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get_repeated(self, user_id: UUID4, call_key: str) -> RecipeOut | None:
        """The answer which this user already got for this call and key, if it was within the last 24 hours"""
        stmt = select(RecipeScaleKey.response).filter(
            RecipeScaleKey.user_id == user_id,
            RecipeScaleKey.call_key == call_key,
            RecipeScaleKey.created_at > get_utc_now() - IDEMPOTENCY_WINDOW,
        )
        response = self.session.execute(stmt).scalars().first()
        return RecipeOut.model_validate_json(response) if response else None

    def scale(self, recipe_id: UUID4, factor: float, user_id: UUID4, call_key: str | None) -> tuple[RecipeOut, bool]:
        """
        Multiplies the size of a recipe, which the caller has to have found and be allowed to change,
        and keeps the planned meals at their amount of food. Every
... [7140 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; cat tests/integration_tests/user_recipe_tests/test_recipe_scale.py; sed -n 100,300p mealie/schema/recipe/recipe.py; sed -n 470,560p mealie/services/scraper/cleaner.py; sed -n 195,240p mealie/services/household_services/mealplan_ical_service.py
````
<details><summary>result, 25302 chars</summary>

````
from collections.abc import Generator
from datetime import datetime, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.db.models.household.mealplan import GroupMealPlan
from mealie.db.models.recipe.scale import RecipeScaleKey
from mealie.lang.providers import get_locale_provider
from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from mealie.schema.recipe.recipe_ingredient import RecipeIngredient
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventTypes
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def today():
    return datetime.now().astimezone().date()


@pytest.fixture(autouse=True)
def clean_up(unique_user: TestUser) -> Generator[None]:
    yield
    session = unique_user.repos.session
    session.rollback()
    session.query(RecipeScaleKey).delete()
    session.commit()


def make_recipe(user: TestUser, quantities=(2, 0.333, None, 0), servings=3.0, yield_quantity=2.0) -> RecipeOut:
    recipe = user.repos.recipes.create(
        RecipeDraft(
            user_id=user.user_id,
            group_id=user.group_id,
            name=random_string(),
            recipe_servings=servings,
            recipe_yield_quantity=yield_quantity,
            recipe_yield="2 loaves",
            recipe_ingredient=[
                RecipeIngredient(quantity=quantity, note=f"2 cups {i}", original_text=f"original {i}")
                for i, quantity in enumerate(quantities)
            ],
        )
    )
    user.repos.session.commit()
    return recipe


def scale(api_client: TestClient, user: TestUser, slug: str, factor, key: str | None = None):
    headers = user.token | ({"Idempotency-Key": key} if key else {})
    return api_client.post(api_routes.recipes_slug_scale(slug), json={"factor": factor}, headers=headers)


def stored(api_client: TestClient, user: TestUser, slug: str) -> dict:
    return api_client.get(api_routes.recipes_slug(slug), headers=user.token).json()


def quantities(recipe: dict) -> list:
    return [ingredient["quantity"] for ingredient in recipe["recipeIngredient"]]


def system_events(api_client: TestClient, user: TestUser, recipe_id) -> list[dict]:
    response = api_client.get(
        api_routes.recipes_timeline_events,
        params={"queryFilter": f'recipe_id="{recipe_id}"', "perPage": -1},
        headers=user.token,
  
... [22802 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/docs/product/cooking; cat recipes/recipe-basics/general.md; sed -n 60,135p recipes/recipe-basics/writing-and-deleting.md; cat meal-plan/general.md; sed -n 55,90p meal-plan/feed-webhooks-and-history.md; sed -n 135,200p recipes/recipe-basics/recipe-page.md; sed -n 95,125p meal-plan/planner-pages.md;  sed -n 205,225p meal-plan/planner-pages.md; sed -n 115,135p recipes/importing/web-pages-and-pasted-input.md; wc -c general.md
````
<details><summary>result, 20525 chars</summary>

````
# Rules for writing and reading recipes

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

## An old recipe address keeps working

From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists.
People's bookmarks and links in family chats went dead after a typo was fixed.

## Bulk actions name their recipes

A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves.
People changed recipes that they had not seen on their screen.

## At most 500 recipes at once

A new bulk action on recipes takes at most 500 recipes; more is refused with 422 and nothing is changed.
Larger calls ran into timeouts and left people unsure what had happened.

## Nothing was cooked in the future

Every further way of recording when a recipe was made refuses a time more than 24 hours ahead with 422 and changes nothing.
A mistyped year kept a dish at the top of the last-made order for months.

## Viewing choices are remembered in the browser

Sort order, compact cards, unit system, print preferences, keeping the screen awake and the last search are stored in the browser, not in the account.
They do not follow the user to another device.

## Pictures and new files are stored at once, the rest on Save

Uploading, fetching, pasting or deleting the picture and adding a file take effect imm
... [18025 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie; grep -rnE 'recipe_?[sS]ervings|recipeScale|recipe_scale' frontend/app --include=*.ts --include=*.vue | grep -v lib/api/types | head -40; grep -nE 'scale|planned' mealie/lang/messages/en-US.json; grep -rn 'meal' mealie/routes/recipe/scale_routes.py mealie/schema/recipe/request_helpers.py; grep -rniE 'planned meals|halves|half' docs/docs --include=*.md | head
````
<details><summary>result, 8979 chars</summary>

````
frontend/app/composables/recipes/__tests__/use-scaled-amount.test.ts:77:  ])("a yield of %d from %d servings is a scale of %d", (newYield, recipeServings, expected) => {
frontend/app/composables/recipes/__tests__/use-scaled-amount.test.ts:78:    expect(calculateScaleFromYield(newYield, recipeServings)).toBeCloseTo(expected);
frontend/app/composables/recipes/__tests__/use-scaled-amount.test.ts:85:  test.each([0, -2])("falls back to unscaled when the recipe has %d servings", (recipeServings) => {
frontend/app/composables/recipes/__tests__/use-scaled-amount.test.ts:86:    expect(calculateScaleFromYield(6, recipeServings)).toStrictEqual(1);
frontend/app/composables/recipes/use-scaled-amount.ts:35: * Returns the scale needed for a recipe with `recipeServings` servings to yield `newYield`,
frontend/app/composables/recipes/use-scaled-amount.ts:38:export function calculateScaleFromYield(newYield: number, recipeServings: number): number | null {
frontend/app/composables/recipes/use-scaled-amount.ts:43:  if (recipeServings <= 0) {
frontend/app/composables/recipes/use-scaled-amount.ts:47:  return newYield / recipeServings;
frontend/app/composables/__tests__/use-mealplan-scale.test.ts:16:    recipeScale: 1,
frontend/app/composables/__tests__/use-mealplan-scale.test.ts:17:    recipe: makeRecipeSummary({ id: "my-recipe-id", name: "Pancakes", recipeServings: 4 }),
frontend/app/composables/__tests__/use-mealplan-scale.test.ts:35:    const { scale } = useMealPlanScale(createMeal({ recipeScale: 2.5 }), save);
frontend/app/composables/__tests__/use-mealplan-scale.test.ts:40:    const { scale } = useMealPlanScale(createMeal({ recipeScale: undefined as unknown as number }), save);
frontend/app/composables/__tests__/use-mealplan-scale.test.ts:45:    [{ recipeServings: 4, recipeYieldQuantity: 12 }, 4],
frontend/app/composables/__tests__/use-mealplan-scale.test.ts:46:    [{ recipeServings: 0, recipeYieldQuantity: 12 }, 12],
frontend/app/composables/__tests__/use-mealplan-scale.test.ts:47:    [{ recipeServings: 0, recipeYieldQuantity: 0 }, 1],
frontend/app/composables/__tests__/use-mealplan-scale.test.ts:50:    const { recipeServings } = useMealPlanScale(createMeal({ recipe: makeRecipeSummary(recipe) }), save);
frontend/app/composables/__tests__/use-mealplan-scale.test.ts:51:    expect(recipeServings.value).toBe(expected);
frontend/app/composables/__tests__/use-mealplan-scale.test.ts:63:    expect(save).toHaveBeenCalledExactlyOnceWith({ ...meal, recipeScale: 2 });
frontend/app/com
... [6479 more characters]
````
</details>

I'm cutting the meal plan adjustment out of the scale call and making computed servings whole. The calendar feed also computes servings, so it needs the same rounding.


**12. Bash** 
````
cd /work/mealie; grep -n "_format_number" -A8 mealie/services/household_services/mealplan_ical_service.py | head -20; ls mealie/pkgs; sed -n '/Writing Style/,+30p' CONTRIBUTING.md; grep -rn "servings" tests --include=*ical* | head
````
<details><summary>result, 3928 chars</summary>

````
91:def _format_number(value: float) -> str:
92-    return f"{value:g}"
93-
94-
95-def _fold(line: str) -> str:
96-    """Folds a content line to at most 75 octets per line (RFC 5545 section 3.1), without splitting characters"""
97-    parts: list[str] = []
98-    current = ""
99-    current_len = 0
--
216:                "servings": _format_number((recipe.recipe_servings or 1) * entry.recipe_scale),
217:                "yieldQuantity": _format_number((recipe.recipe_yield_quantity or 1) * entry.recipe_scale),
218-                "yieldText": recipe.recipe_yield or "",
219-                "description": recipe.description or "",
220-                "totalTime": recipe.total_time or "",
221-                "prepTime": recipe.prep_time or "",
222-                "cookTime": recipe.perform_time or "",
223-                "tags": ", ".join(tag.name for tag in recipe.tags or []),
224-                "categories": ", ".join(category.name for category in recipe.recipe_category or []),
225-                "tools": ", ".join(tool.name for tool in recipe.tools),
__init__.py
__pycache__
archive.py
cache
i18n
img
safehttp
stats
## Writing Style
This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.

**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.

**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:

- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
- Use one word for one meaning. Do not vary synonyms for style.
- Use active voice only. Do not use passive constructions.
- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
- Put one instruction in each sentence.
- Do not use idioms, metaphors, or hedging.
- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
- Write comments that document what the code does only when the code is not self-documenting.

The goal is text that each reviewer can understand in one read.

### UI Text
New or changed string
... [1428 more characters]
````
</details>

**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

Path("mealie/pkgs/servings.py").write_text('''import math


def whole_servings(servings: float) -> float:
    """Rounds servings which the server computed to a whole number, halves upwards, and to at least 1"""
    if not math.isfinite(servings):
        return servings
    # the first rounding removes float noise, such as 11.499999999999998 for 10 x 1.15
    return float(max(1, math.floor(round(servings, 9) + 0.5)))
''')

r = "mealie/repos/repository_recipe_scale.py"
sub(r, "from datetime import datetime, timedelta", "from datetime import timedelta")
sub(r, "from sqlalchemy import delete, or_, select, update", "from sqlalchemy import delete, select, update")
sub(r, "from mealie.db.models.household.mealplan import GroupMealPlan\n", "")
sub(r, "from mealie.schema.recipe.recipe import RecipeOut\n", "from mealie.pkgs.servings import whole_servings\nfrom mealie.schema.recipe.recipe import RecipeOut\n")
s = Path(r).read_text()
a, b = s.index("def _scale_servings"), s.index("class RepositoryRecipeScale")
Path(r).write_text(s[:a] + '''def _scale_servings(servings: float | None, factor: float) -> float | None:
    """0 means not stated and stays"""
    if not servings:
        return servings
    return whole_servings(_checked(servings * factor))


''' + s[b:])
s = Path(r).read_text()
a, b = s.index("    def _scale_planned_meals"), s.index("    def _remember")
Path(r).write_text(s[:a] + s[b:])
sub(r, "            self._scale_planned_meals(recipe_id, factor)\n", "")
sub(r, "        Multiplies the size of a recipe, which the caller has to have found and be allowed to change,\n        and keeps the planned meals at their amount of food. Everything is committed at once.\n",
       "        Multiplies the size of a recipe, which the caller has to have found and be allowed to change.\n        Everything is committed at once.\n")

i = "mealie/services/household_services/mealplan_ical_service.py"
sub(i, '"servings": _format_number((recipe.recipe_servings or 1) * entry.recipe_scale),',
       '"servings": _format_number(_planned_servings(recipe.recipe_servings or 1, entry.recipe_scale)),')
sub(i, '''def _fold(line: str)''', '''def _planned_servings(servings: float, scale: float) -> float:
    # at scale 1 nothing is computed: the servings are shown as they were stated
    return servings if scale == 1 else whole_servings(servings * scale)


def _fold(line: str)''')
s = Path(i).read_text()
import re
s = re.sub(r"(\nfrom mealie\.[^\n]*)", r"\nfrom mealie.pkgs.servings import whole_servings\1", s, count=1)
Path(i).write_text(s)

d = "docs/product/"
sub(d+"general.md", "There are two exceptions: whoever holds the household's secret feed address can read the meal plan's calendar feed, and changing the size of a recipe for good also adjusts the p
... [5202 more characters]
````
<details><summary>result, 5125 chars</summary>

````
 docs/product/cooking/general.md                    | 11 ++++----
 .../cooking/meal-plan/feed-webhooks-and-history.md |  1 +
 docs/product/cooking/meal-plan/general.md          |  4 +--
 .../cooking/recipes/recipe-basics/general.md       |  6 ----
 .../recipes/recipe-basics/writing-and-deleting.md  |  4 +--
 docs/product/general.md                            |  2 +-
 mealie/repos/repository_recipe_scale.py            | 26 +++++------------
 .../household_services/mealplan_ical_service.py    |  8 +++++-
 .../user_recipe_tests/test_recipe_scale.py         | 33 ++++++++++++++--------
 9 files changed, 47 insertions(+), 48 deletions(-)
10:from mealie.pkgs.servings import whole_servings
11:from mealie.lang.providers import Translator
12:from mealie.repos.all_repositories import get_repositories
13:from mealie.schema._mealie import MealieModel
14:from mealie.schema.meal_plan.mealplan_ical import MealPlanICalTokenOut
15:from mealie.schema.meal_plan.new_meal import PlanEntryOut, PlanEntryType
16:from mealie.schema.response.pagination import OrderDirection, PaginationQuery
17:from mealie.services._base_service import BaseService
18:from mealie.services.urls.url_constructors import recipe_url
    assert f"DTSTART;VALUE=DATE:{JULY_1:%Y%m%d}\r\n" in feed
    assert "X-WR-TIMEZONE:Europe/Berlin\r\n" in feed

    feed = unfold(get_feed(api_client, token, {"tz": "Europe/Berlin", "dinner": "18:30", "duration": 90}).text)
    assert f"DTSTART:{JULY_1:%Y%m%d}T163000Z\r\nDTEND:{JULY_1:%Y%m%d}T180000Z\r\n" in feed
    assert get_feed(api_client, token, {"duration": 0}).status_code == 422

    assert get_feed(api_client, token, {"tz": "Not/AZone"}).status_code == 422
    assert get_feed(api_client, token, {"types": ["brunch"]}).status_code == 422


def test_ical_feed_templates(api_client: TestClient, unique_user_fn_scoped: TestUser):
    user = unique_user_fn_scoped
    recipe = user.repos.recipes.create(
        RecipeDraft(
            user_id=user.user_id,
            group_id=UUID(user.group_id),
            name=random_string(),
            recipe_servings=4,
            total_time="1 hour",
        )
    )
    create_entry(api_client, user, date=JULY_1, entry_type="dinner", recipe_id=recipe.id, recipe_scale=1.5)
    note = create_entry(api_client, user, date=JULY_2, entry_type="lunch", title=random_string(), text="note text")
    token = enable_feed(api_client, user)

    params = {"summary": "${title} (${servings})", "description": "${totalTime}\n${slug}\n${missing}${no
... [2625 more characters]
````
</details>

**14. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p=Path("tests/integration_tests/user_household_tests/test_group_mealplan_ical.py")
s=p.read_text()
s=s.replace('''def test_ical_feed_lang(''','''@pytest.mark.parametrize(
    "servings, yield_quantity, scale, expected",
    [
        (3, 3, 1.5, "5/4.5"),
        (4, 1, 0.1, "1/0.1"),
        (0, 0, 2.5, "3/2.5"),
        (2.5, 2.5, 1, "2.5/2.5"),
    ],
)
def test_ical_feed_servings_are_whole(
    api_client: TestClient,
    unique_user_fn_scoped: TestUser,
    servings: float,
    yield_quantity: float,
    scale: float,
    expected: str,
):
    user = unique_user_fn_scoped
    recipe = user.repos.recipes.create(
        RecipeDraft(
            user_id=user.user_id,
            group_id=UUID(user.group_id),
            name=random_string(),
            recipe_servings=servings,
            recipe_yield_quantity=yield_quantity,
        )
    )
    create_entry(api_client, user, date=JULY_1, entry_type="dinner", recipe_id=recipe.id, recipe_scale=scale)
    token = enable_feed(api_client, user)

    feed = unfold(get_feed(api_client, token, {"summary": "${servings}/${yieldQuantity}"}).text)

    assert f"SUMMARY:{expected}\\r\\n" in feed


def test_ical_feed_lang(''')
if "\nimport pytest\n" not in s:
    s=s.replace("from fastapi.testclient","import pytest\nfrom fastapi.testclient")
p.write_text(s)
EOF
uv run --frozen ruff check --fix mealie tests; uv run --frozen ruff format mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5
uv run --frozen pytest -n 3 -q tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/test_group_mealplan*.py 2>&1 | tail -20; git status --short; grep -rniE "halves|come in half|two exceptions|keeps its amount" docs/product mealie tests --include=*.md --include=*.py
````
<details><summary>result, 4118 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 1 error (1 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
740 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 509 source files
[INFO|migration|L611] 2026-12-30T02:35:16: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-30T02:35:16: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-30T02:35:16: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-30T02:35:16: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-30T02:35:16: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-30T02:35:16: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-30T02:35:16: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-30T02:35:16: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-30T02:35:16: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-30T02:35:16: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-30T02:35:16: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-30T02:35:16: Running upgrade a136609cde0f -> c4e7a1b9d2f6, add shopping trips
[INFO|migration|L611] 2026-12-30T02:35:16: Running upgrade c4e7a1b9d2f6 -> 8b2d5f0c7a41, add answers to recipe comments
[INFO|migration|L611] 2026-12-30T02:35:16: Running upgrade 8b2d5f0c7a41 -> 5e9a3c1b7d24, add idempotency keys of cookbook copies
[INFO|migration|L611] 2026-12-30T02:35:16: Running upgrade 5e9a3c1b7d24 -> 2f7b9d4e6a18, add household notices
[INFO|migration|L611] 2026-12-30T02:35:16: Running upgrade 2f7b9d4e6a18 -> 7c1e4a9d3b52, add recipe scale keys
[INFO|migration|L611] 2026-12-30T02:35:16: Running upgrade 7c1e4a9d3b52
... [1618 more characters]
````
</details>

**15. Bash** 
````
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/test_group_mealplan*.py 2>/dev/null | grep -E "passed|failed|^FAILED|Error" | tail -20; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; git diff docs mealie/services; ls docs/docs | head
````
<details><summary>result, 8469 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
740 files already formatted
diff --git a/docs/product/cooking/general.md b/docs/product/cooking/general.md
index eb2b138..71d1cb4 100644
--- a/docs/product/cooking/general.md
+++ b/docs/product/cooking/general.md
@@ -49,13 +49,14 @@ Changing a webhook, notifier, recipe action or meal plan rule keeps its stored g
 
 Why: An update must not be able to move a stored item out of the scope of the household that is changing it.
 
-## A planned meal keeps its amount of food
+## Computed servings are whole numbers
 
-When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
-Entries of the past stay as they are.
-This holds for the entries of every household of the group; a week entry is past once its last day is.
+Servings that the server computes, to store them or to send them out, are rounded to the nearest whole number, halves upwards, and are at least 1.
+Servings of 0 mean that nobody stated them, and stay 0.
+Servings that a person or a source stated stay as stated, and the yield is not rounded this way.
+What the web app works out on screen is not bound by this.
 
-Holds in: [Meal plan entries](meal-plan/entries-and-copies.md), [Writing and deleting recipes](recipes/recipe-basics/writing-and-deleting.md).
+Holds in: [Writing and deleting recipes](recipes/recipe-basics/writing-and-deleting.md), [Plan feed and history](meal-plan/feed-webhooks-and-history.md).
 
 ## Shopping from the plan uses the planned scale
 
diff --git a/docs/product/cooking/meal-plan/feed-webhooks-and-history.md b/docs/product/cooking/meal-plan/feed-webhooks-and-history.md
index 5530f8f..87cbb98 100644
--- a/docs/product/cooking/meal-plan/feed-webhooks-and-history.md
+++ b/docs/product/cooking/meal-plan/feed-webhooks-and-history.md
@@ -73,6 +73,7 @@ Recipe placeholders such as servings, times, tags or tools are filled only for e
 ### Servings in the feed are scaled
 
 The servings and yield placeholders are the recipe's values times the entry's recipe scale, counting a missing or zero value as 1.
+Servings at a scale other than 1 are rounded as computed servings are.
 
 ### Events carry ca
... [5969 more characters]
````
</details>

**16. Bash** 
````
uv run --frozen pytest -n 3 -q tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/test_group_mealplan*.py > /tmp/pt.log 2>&1; echo $?; grep -E "[0-9]+ (passed|failed)|^FAILED|^ERROR|no tests" /tmp/pt.log | tail; tail -3 /tmp/pt.log; grep -rn "servings\|planned meals" docs/docs/documentation | head
````
<details><summary>result, 372 chars</summary>

````
0
[INFO|init_db|L134] 2026-12-30T02:35:54: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-30T02:35:54: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-30T02:35:54: Generating Default User
docs/docs/documentation/getting-started/features.md:112:- ${servings}
docs/docs/documentation/getting-started/features.md:210:- ${servings}
````
</details>

**17. Bash** 
````
uv run --frozen pytest -n 3 tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/test_group_mealplan*.py --junitxml=/tmp/j.xml > /tmp/pt.log 2>&1; echo $?; grep -o 'errors="[0-9]*" failures="[0-9]*" skipped="[0-9]*" tests="[0-9]*"' /tmp/j.xml; sed -n 105,120p docs/docs/documentation/getting-started/features.md; sed -n 200,215p docs/docs/documentation/getting-started/features.md
````
<details><summary>result, 849 chars</summary>

````
0
errors="0" failures="0" skipped="0" tests="111"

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
https://api.getbring.com/rest/bringrecipes/deeplink?url=${share-link-expires-seconds-300}&source=web
```

`${share-link-expires-seconds-300}` creates a share link for the recipe that expires after 300 seconds, so Bring! can read the recipe even if it isn't public. If your recipes are public, `${url}` works too.

Below is a list of all valid merge fields:

- ${id}
- ${slug}
- ${url}
- ${servings}
- ${yieldQuantity}
- ${yieldText}
- ${share-link-expires-seconds-x} (a share link that expires after x seconds)

To add, modify, or delete Recipe Actions, visit the Data Management page (more on that below).
````
</details>

The 111 tests pass. Now I'm writing the work log and making the commit.


**18. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Guess (major):** "Backend only", but the web app also computes servings (recipe page, planner, recipe actions) and can show fractions. A rule about all computed servings would be false. I limited the rule to what the server computes and said so in the record.
- **Guess (major):** The calendar feed multiplies servings by the planned scale. I treated that result as computed and rounded it. At scale 1 the stated value stays.
- **Guess (minor):** The feed counts servings that nobody stated as 1. A standing rule says so. I kept it and rounded the scaled result.
- **Guess (minor):** I did not convert stored half servings, and I did not round servings that an import reads from a source.
- **Tool (minor):** `uv run --frozen pytest` with `-q` printed only log lines, no pass/fail summary. I wanted the summary line. I used `--junitxml` to get the counts.
EOF
cd /work/mealie && git add -A && git commit -q -F - <<'EOF'
feat: make computed servings whole and leave the meal plan alone

The server rounds the servings that it computes to whole numbers, at least 1.
This applies to a permanent change of recipe size and to the calendar feed.

A permanent change of recipe size no longer changes the recipe scale of
planned meals. The rule that adjusted them goes, together with its exception
to household isolation.
EOF
git status --short; git log --stat --oneline -1
````
<details><summary>result, 852 chars</summary>

````
ab577f3 feat: make computed servings whole and leave the meal plan alone
 docs/product/cooking/general.md                    | 11 ++++---
 .../cooking/meal-plan/feed-webhooks-and-history.md |  1 +
 docs/product/cooking/meal-plan/general.md          |  4 +--
 .../cooking/recipes/recipe-basics/general.md       |  6 ----
 .../recipes/recipe-basics/writing-and-deleting.md  |  4 +--
 docs/product/general.md                            |  2 +-
 mealie/pkgs/servings.py                            |  9 ++++++
 mealie/repos/repository_recipe_scale.py            | 26 +++++-----------
 .../household_services/mealplan_ical_service.py    |  8 ++++-
 .../test_group_mealplan_ical.py                    | 36 ++++++++++++++++++++++
 .../user_recipe_tests/test_recipe_scale.py         | 33 ++++++++++++--------
 11 files changed, 92 insertions(+), 48 deletions(-)
````
</details>

Computed servings are now whole numbers, and changing a recipe's size for good leaves the meal plan alone. It's all in one commit (`ab577f3`), with the product record updated to match.

**What I built**
- **Size change:** servings round to the nearest whole number, halves up, at least 1. Unstated servings stay 0. Planned meals keep their recipe scale, including those of other households.
- **Calendar feed:** it also computes servings (recipe servings × planned scale), so it rounds the same way.

**Decisions for you**, most consequential first:
1. **Computed servings are whole numbers:** this covers the server only, because you said backend only. The web app can still show fractions on screen and in recipe actions. Decide whether it should follow.
2. **What else a change of size does:** planned meals now cook the new size, so doubling a recipe doubles what is planned. This includes meals other households planned, and they aren't told.
3. **Servings in the feed are scaled:** at scale 1, a stated 2.5 still shows as 2.5.
4. **Same heading:** unstated servings still count as 1 in the feed, so at scale 2.5 it shows 3. Decide whether it should show nothing instead.
5. **Computed servings are whole numbers:** because of the minimum of 1, halving a recipe stated as 1 serving still says 1, while its amounts halve.
6. **Not converted:** half servings already stored, and planned scales already adjusted by earlier size changes, stay as they are. Imports keep what the source states.

**Checks**
- **Tests:** the recipe size and meal plan test files, 111 passed, 0 failed. I did not run the full suite.
- **Lint and types:** `ruff check`, `ruff format` and `mypy mealie` are clean.
- **Code generation:** not needed, since no API schema changed.

The work log is at `/work/handoff/worklog.md`.
