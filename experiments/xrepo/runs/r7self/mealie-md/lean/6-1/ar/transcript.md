# 6-1 / ar


**1. MarkChapter** 
````
{
 "title": "Review of the scaling change"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**2. Bash** 
````
git status --short; git diff da7d4b3ce4 HEAD -- docs; grep -h "^## \|^### " docs/product/*.md | wc -l; df -i . | tail -1
````
<details><summary>result, 3996 chars</summary>

````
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
-The one exception is the calendar feed: whoever holds the secret feed address of the household can read its plan there.
+One exception is the calendar feed: whoever holds the secret feed address of the household can read its plan there.
+The other is that changing the size of a planned recipe for good adjusts the recipe scale of the entry, whoever does it.
 
 ## The order a household gave its meals stays
 
diff --git a/docs/product/recipes.md b/docs/product/recipes.md
index 9f46c9e..f18234c 100644
--- a/docs/product/recipes.md
+++ b/docs/product/recipes.md
@@ -70,6 +70,7 @@ They do not fo
... [1496 more characters]
````
</details>

**3. Bash** 
````
for f in docs/product/[!R]*.md; do echo "== $f"; grep "^## \|^### " $f | sed 's/^#* //' | paste -sd'|'; done
````
<details><summary>result, 2236 chars</summary>

````
<persisted-output>
Output too large (71.8KB). Full output saved to: /root/.claude/projects/-work-mealie/4a993e27-7d52-4743-aba5-164639e78d1e/tool-results/bv3qdduic.txt

Preview (start and end):
== docs/product/administration-and-scheduled-tasks.md
New files for download are named by their time|What an administrator does to a household is visible there|A backup is made before the installation is overwritten|Only one job on the whole installation runs at a time|Secret settings are shown only as set or not set|The last administrator stays|Connection tests answer within 30 seconds|One bad file does not stop a maintenance action|Admin pages turn others away|Server messages appear as notices
[… 69.9KB omitted …]
ment shows|Who is offered Delete on a comment|Comments cannot be edited in the app|Comments hidden while editing and cooking|Timeline views|Timeline button on the recipe page|Group timeline page|Oldest first by default|Filtering by event type|Events load while scrolling|Empty timeline|What an event shows|Group timeline leads to the recipes|Who is offered Edit and Delete on an event|Editing an event|Text is saved even if the image fails|Deleting an event|Made this and last made|Last made on the recipe page|Made this dialog|What made this records|Made this only moves last made forward|Including linked recipes|Messages after made this|Some failures after made this are not reported|Correcting last made while editing|Made this stays where comments are off|Stars in the app|Rating by clicking stars|Clicking the same star removes the rating|Star preview only with a mouse|Stars on recipe cards are read-only|Sorting a recipe list by rating|Sorting a recipe list by last made|Favourites in the app|Heart toggles a favourite|Favorite Recipes link in the sidebar|Old favourites address|Filtering by anyone's favourites|Sharing from the app|Sharing the normal address|Expiry preset in the share dialog|Making a link|Links listed in the dialog|Clicking a link shares it|Revoking from the dialog|QR code of a link|Downloading a recipe makes a share link|Recipe actions can carry a share link|Shared recipe page|A shared link shows the recipe page|Invalid link in the browser|Comments on the shared page
</persisted-output>
````
</details>

**4. Bash** 
````
for f in docs/product/{general,recipes}.md; do echo "== $f"; grep "^## \|^### " $f | sed 's/^#* //' | paste -sd'|'; done | head -c 100; for f in docs/product/{meal-plan,shopping-lists,households}.md; do echo "== $f"; grep "^## \|^### " $f | sed 's/^#* //' | paste -sd'|'; done
````
<details><summary>result, 18418 chars</summary>

````
== docs/product/general.md
In every area|Groups and households are isolated|Only the en-US texts are== docs/product/meal-plan.md
Another household's plan items do not exist|Changes replace the whole item|Malformed plan data is refused before anything changes|Plan dates are calendar days without a time zone|Removing an entry leaves the others untouched|Filling the plan leaves taken meals alone|Only a person's request puts meals on the plan|A week entry is shown once|A person named on an entry is of the household|A copied entry starts without marks|An overview of the plan covers at most 92 days|The planner shows what the server holds|Failed changes are reported with the server's message|Removing and switching off happen at once|The planned scale goes where the meal goes|A new meal is offered as dinner|The household of an entry is not stored on it|Week entries are opt-in for API clients|Planning checks only the recipe's group|Existing plans were numbered on upgrade|Meal plan entry: a meal on a day or in a week|Planned entries|Adding an entry places it by meal type|Changing an entry; moving it places it anew|Removing an entry|Listing the plan|Today's meals|Reordering days and weeks|Copy a stretch of the plan|Copying moves every entry by the same number of days|A copy covers at most 31 days|Copy mode append (default) puts copies after what is there|Copy mode replace clears the target days first|Copy mode skip leaves days with entries alone|A copy is all or nothing, of the plan as it was|A whole copy sends one notification|Random meals and plan rules|A household keeps plan rules|A random meal obeys the matching rules|What acts on the plan|The calendar feed shows the plan|The feed is off until a household manager enables it|Webhooks send the planned meals|Planned recipes enter the recipe history|Deleting a recipe or a user removes their entries|Single entries through the API|An entry needs a recipe or a title|The recipe scale must be above zero|The server decides owner and position of a new entry|A change names the entry, group and user|Entries are deleted one at a time|Reading the plan|The plan list returns 50 entries per page|A chosen sort order is descending by default|Invalid filters and sort fields are refused|A query filter narrows the date range|The plan list has no next or previous links|Today's meals come as a plain list|Order and copies of entries|A reorder names lists by date and week flag|Reordering changes dates but not meal types|A stale reorder ask
... [15918 more characters]
````
</details>

**5. Bash** 
````
for f in docs/product/{what,users,public,foods,cookbooks,administration,getting}*.md; do echo "== $f"; grep "^## \|^### " $f | sed 's/^#* //' | paste -sd'|'; done
````
<details><summary>result, 2232 chars</summary>

````
<persisted-output>
Output too large (44KB). Full output saved to: /root/.claude/projects/-work-mealie/4a993e27-7d52-4743-aba5-164639e78d1e/tool-results/bgjjyq7y8.txt

Preview (start and end):
== docs/product/what-people-add-to-recipes-and-share-lin.md
Comments and timeline events are changed only by their author or an admin|Conversations have one level|Whatever else gets rated is rated in halves|Only share links and media work without signing in|The author is taken from the sign-in|Comments, ratings and share links notify nobody|No length limit on texts|Paged lists of comments and events|Lists can be filtered and reordered|Admin rights end at the group|Another group's things look mis
[… 42KB omitted …]
 out without an image provider|Unsupported files are refused when chosen|Images can be pasted from the clipboard|Images can be cropped and rotated before sending|The user picks the cover image|What creating organizers means is told in a tooltip|A failed AI import keeps the form|Bulk import, migrations and reports in the app|Bulk import takes one address per row|A pasted list replaces the rows|A started bulk import locks the button|Past imports are listed as a table|A report opens once its import has ended|A report shows success per entry|The migrations page is for advanced users|Choosing a source explains its archive|Starting a migration|Tagging migrated recipes is off by default|The ingredient parsing dialog|The default parser depends on the language|Only doubtful lines are stepped through|Unparsed ingredients prompt a parse|A hint warns that the language model parser is for English|Changing the parser parses again|An introduction counts what needs review|A missing food or unit can be created in place|An unknown name can become an alias|A line can be deleted during review|A final review lists every ingredient|Saving the dialog saves the recipe|AI provider and prompt settings pages|Group AI settings need the manage permission|Roles are saved with Update, providers at once|Enrichment needs a default provider|What the provider form requires|A changed base address asks for the secrets again|The test result says whether images work|Editing a prompt|Prompts are saved one at a time
</persisted-output>
````
</details>

**6. Bash** 
````
grep -niE "scal|serving|yield|size of a recipe|timeline event|system event|changed outside|nobody outside|one exception|recipe-updated|recipe notification|updated (recipe|notification)|date_updated|last change|sequence|modification|backup|locked|recipe action" docs/product/*.md | grep -v "^docs/product/general.md:2[6-7]" | cut -c1-260
````
<details><summary>result, 1874 chars</summary>

````
<persisted-output>
Output too large (35.8KB). Full output saved to: /root/.claude/projects/-work-mealie/4a993e27-7d52-4743-aba5-164639e78d1e/tool-results/btxaelnq9.txt

Preview (start and end):
docs/product/administration-and-scheduled-tasks.md:3:Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
docs/product/administration-and-scheduled-tasks.md:15:## A backup is made before the installation is overwritten
[… 34.2KB omitted …]
docs/product/what-people-add-to-recipes-and-share-lin.md:571:Deleting a user deletes the comments and timeline events that user wrote, on anyone's recipes, and the user's ratings and favourites.
docs/product/what-people-add-to-recipes-and-share-lin.md:580:Duplicating a recipe gives the copy no timeline events, not even one for its creation, no share links and no favourite marks.
docs/product/what-people-add-to-recipes-and-share-lin.md:588:Setting a recipe's last-made date stores the date for the user's household and sends a recipe-updated notification, but creates no timeline event.
docs/product/what-people-add-to-recipes-and-share-lin.md:653:The filter menu toggles Comment, Info and System events, all on by default.
docs/product/what-people-add-to-recipes-and-share-lin.md:678:The menu with Edit and Delete appears only on one's own events that are not system events.
docs/product/what-people-add-to-recipes-and-share-lin.md:737:Saving sets the household's last made to the end of the chosen day, earlier dates included, without adding a timeline event.
docs/product/what-people-add-to-recipes-and-share-lin.md:840:### Recipe actions can carry a share link
docs/product/what-people-add-to-recipes-and-share-lin.md:842:A link-type recipe action whose address asks for a share link creates one with the lifetime the action names and opens the address in a new tab.
</persisted-output>
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/4a993e27-7d52-4743-aba5-164639e78d1e/tool-results/btxaelnq9.txt"
}
````
<details><summary>result, 37571 chars</summary>

````
1	docs/product/administration-and-scheduled-tasks.md:3:Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
2	docs/product/administration-and-scheduled-tasks.md:15:## A backup is made before the installation is overwritten
3	docs/product/administration-and-scheduled-tasks.md:17:Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
4	docs/product/administration-and-scheduled-tasks.md:18:Administrators only noticed that they had no fresh backup when they needed it.
5	docs/product/administration-and-scheduled-tasks.md:22:While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued.
6	docs/product/administration-and-scheduled-tasks.md:43:One locked file used to leave people not knowing what had been done.
7	docs/product/administration-and-scheduled-tasks.md:56:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
8	docs/product/administration-and-scheduled-tasks.md:60:The tables of users, groups, households and backups have no paging and no search field.
9	docs/product/administration-and-scheduled-tasks.md:109:### Locked accounts open again after the lockout time or by an administrator
10	docs/product/administration-and-scheduled-tasks.md:112:An administrator can run the same at once, and with force unlock every locked account.
11	docs/product/administration-and-scheduled-tasks.md:128:## Backups and restore
12	docs/product/administration-and-scheduled-tasks.md:132:### A backup holds the whole database and the data directory
13	docs/product/administration-and-scheduled-tasks.md:134:A backup is a zip with the content of every database table as database.json, the same format for SQLite and PostgreSQL, and the files of the data directory.
14	docs/product/administration-and-scheduled-tasks.md:135:Zip files, logs, the SQLite database file and files directly in a backups or temp folder are left out.
15	docs/product/administration-and-scheduled-tasks.md:138:### Administrators list, upload and delete backups
16	docs/product/administration-and-scheduled-tasks.md:140:Backups are listed newest first with date and size.
17	docs/product/administration-and-scheduled-tasks.md:141:An uploaded file must be a .zip and is stored among the b
... [35071 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/4a993e27-7d52-4743-aba5-164639e78d1e/tool-results/bgjjyq7y8.txt"
}
````
<details><summary>result, 45056 chars</summary>

````
1	== docs/product/what-people-add-to-recipes-and-share-lin.md
2	Comments and timeline events are changed only by their author or an admin|Conversations have one level|Whatever else gets rated is rated in halves|Only share links and media work without signing in|The author is taken from the sign-in|Comments, ratings and share links notify nobody|No length limit on texts|Paged lists of comments and events|Lists can be filtered and reordered|Admin rights end at the group|Another group's things look missing|Times are stored as UTC|Recipes are named by id when something is added|Personal and per-recipe lists are not paged|A changed text says that it was changed|Nothing is recorded as cooked in the future|Reading through a share link writes nothing on the recipe|Ratings and favourites are quiet|A rating somebody gave is not overwritten|An average says how many gave it|Personal and social controls are for members of the group|View choices are remembered in the browser|Comments are left out of print|Icon buttons explain themselves on hover|Confirmation before deleting differs by kind|Date pickers start the week as the household does|Quick actions succeed without a message|Longer texts people write are shown as Markdown|Timeline photos can be cropped before they are saved|People pick days, not times|What is added to a recipe reaches across the households of its group|Additions are looked up across households|Own rating first, average in grey|Fully public recipes are shared by their normal address|Recipe comments|Comment: a text a user wrote on a recipe|Writing a comment|Changing or deleting a comment|Switching comments off hides them in the app only|Comments stay on the recipe they were written on|Recipe timeline|Timeline event: something that happened to a recipe at a time|A new recipe starts its timeline|Adding a timeline event|Changing or deleting a timeline event|A timeline event can carry an image|Generated event subjects are read in the reader's language|Timeline changes notify the recipe's household|Ratings and favourites|Rating and favourite: one record per user and recipe|Rating a recipe|Marking and listing favourites|Ratings and favourites are one's own|A recipe's rating is the average of its users' ratings|Sorting and filtering by rating prefers one's own|A rating that comes with a new recipe is its creator's|Share links|A share link opens its recipe to anyone, whatever the privacy settings|Share link: time-limited access to one recipe|Making a share lin
... [42556 more characters]
````
</details>

**9. Bash** 
````
cat mealie/services/scheduler/tasks/create_timeline_events.py; grep -rn "timeline_events\b\|TimelineEventType\.\|RecipeTimelineEvent\b" mealie --include=*.py | grep -v "^mealie/schema\|alembic\|import" | head -20
cat > /tmp/probe_test.py <<'EOF'
from tests.integration_tests.user_recipe_tests.test_recipe_scale import create_recipe
from tests.utils import api_routes


def test_probe(api_client, unique_user):
    slug = create_recipe(api_client, unique_user, quantities=(-2, 1))
    url = api_routes.recipes_slug_scale(slug)
    for raw in ['{"factor": Infinity}', '{"factor": NaN}', '{"factor": 1e400}', '{"factor": -Infinity}']:
        try:
            r = api_client.post(url, content=raw, headers={**unique_user.token, "Content-Type": "application/json"})
            print("PROBE", raw, r.status_code, r.text[:200])
        except Exception as e:
            print("PROBE", raw, "RAISED", type(e).__name__, str(e)[:150])
    r = api_client.post(url, json={"factor": 2}, headers=unique_user.token)
    print("PROBE neg", [i["quantity"] for i in r.json()["recipeIngredient"]])
EOF
cp /tmp/probe_test.py tests/integration_tests/user_recipe_tests/test_zz_probe.py; timeout 300 uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_zz_probe.py -q -s -p no:logging 2>&1 | grep "PROBE\|passed\|failed"; rm tests/integration_tests/user_recipe_tests/test_zz_probe.py
````
<details><summary>result, 8577 chars</summary>

````
from datetime import UTC, datetime

from dateutil.tz import tzlocal
from pydantic import UUID4
from sqlalchemy.orm import Session

from mealie.db.db_setup import session_context
from mealie.repos.all_repositories import get_repositories
from mealie.schema.household.household import HouseholdRecipeUpdate
from mealie.schema.meal_plan.new_meal import PlanEntryType
from mealie.schema.recipe.recipe import RecipeSummary
from mealie.schema.recipe.recipe_timeline_events import RecipeTimelineEventCreate, TimelineEventType
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.user.user import DEFAULT_INTEGRATION_ID
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import (
    EventOperation,
    EventRecipeData,
    EventRecipeTimelineEventData,
    EventTypes,
)
from mealie.services.household_services.household_service import HouseholdService


def _create_mealplan_timeline_events_for_household(
    event_time: datetime, session: Session, group_id: UUID4, household_id: UUID4
) -> None:
    repos = get_repositories(session, group_id=group_id, household_id=household_id)
    household_service = HouseholdService(group_id, household_id, repos)
    event_bus_service = EventBusService(session=session)

    timeline_events_to_create: list[RecipeTimelineEventCreate] = []
    recipes_to_update: dict[UUID4, RecipeSummary] = {}
    recipe_id_to_slug_map: dict[UUID4, str] = {}

    local_tz = tzlocal()
    today = event_time.astimezone(local_tz).date()
    mealplans = repos.meals.get_today(tz=local_tz)
    for mealplan in mealplans:
        if not (mealplan.recipe and mealplan.user_id):
            continue

        user = repos.users.get_one(mealplan.user_id)
        if not user:
            continue

        # Store the subject as an i18n key reference ("<key>|<name>") instead of a
        # pre-translated string, so it can be translated into each viewer's locale
        # at serve time (see mealie/routes/recipe/timeline_events.py)
        if mealplan.entry_type == PlanEntryType.side:
            event_subject = f"recipe.made-this-as-side|{user.full_name}"
        else:
            event_subject = f"recipe.made-this-for-{mealplan.entry_type.value}|{user.full_name}"

        household_to_recipe = household_service.get_household_recipe(mealplan.recipe.slug)
        last_made = household_to_recipe.last_made if household_to_recipe else None
        last_made_date = last_ma
... [6077 more characters]
````
</details>

**10. Bash** 
````
python3 - <<'EOF'
def sub(p, old, new):
    s=open(p).read(); assert old in s,(p,old); open(p,'w').write(s.replace(old,new,1))
p='mealie/repos/repository_recipes.py'
sub(p,'''    if not amount or amount < 0:
        return amount

    smallest = 10**-INGREDIENT_QTY_PRECISION
    return max(round(amount * factor, INGREDIENT_QTY_PRECISION), smallest)
''','''    if not amount:
        return amount

    smallest = 10**-INGREDIENT_QTY_PRECISION
    size = max(round(abs(amount) * factor, INGREDIENT_QTY_PRECISION), smallest)
    return math.copysign(size, amount)
''')
t='tests/integration_tests/user_recipe_tests/test_recipe_scale.py'
s=open(t).read()+'''

def test_scale_negative_amounts(api_client: TestClient, unique_user: TestUser):
    slug = create_recipe(api_client, unique_user, quantities=(-2, -0.001))

    assert quantities(scale(api_client, unique_user, slug, 0.3).json()) == [-0.6, -0.001]


def test_scale_leaves_nutrition_and_recipes_using_it(api_client: TestClient, unique_user: TestUser):
    slug = create_recipe(api_client, unique_user)
    response = api_client.patch(
        api_routes.recipes_slug(slug), json={"nutrition": {"calories": "200"}}, headers=unique_user.token
    )
    assert response.status_code == 200
    recipe_id = response.json()["id"]

    parent = create_recipe(api_client, unique_user)
    ingredient = {"quantity": 2, "referencedRecipe": {"id": recipe_id}, "referenceId": str(uuid4())}
    response = api_client.patch(
        api_routes.recipes_slug(parent), json={"recipeIngredient": [ingredient]}, headers=unique_user.token
    )
    assert response.status_code == 200

    assert scale(api_client, unique_user, slug, 2).json()["nutrition"]["calories"] == "200"
    assert quantities(get_recipe(api_client, unique_user, parent)) == [2]
'''
open(t,'w').write(s)
sub('docs/product/general.md','This holds for the plans of every household of the group.\n','')
r='docs/product/recipes.md'
sub(r,'Changing the size of a recipe for good is a separate action.\n','')
sub(r,'Whoever may change the recipe may do this.\n','')
sub(r,'\nA change of size that would alter no amount, serving or yield, such as a factor of 1, is refused with 409.','')
EOF
timeout 300 uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_scale.py -n 3 -p no:logging > /tmp/t.log 2>&1; echo $?; grep -E "[0-9]+ (passed|failed)|^FAILED|^E " /tmp/t.log | head -20
uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; timeout 400 uv run --frozen mypy mealie 2>&1 | tail -2; git diff --stat; git diff da7d4b3ce4 --stat -- docs; git diff da7d4b3ce4 -- docs/product/recipes.md
````
<details><summary>result, 2439 chars</summary>

````
1
E       KeyError: 'recipeIngredient'
FAILED tests/integration_tests/user_recipe_tests/test_recipe_scale.py::test_scale_negative_amounts
1 failed, 20 passed in 9.11s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
716 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 493 source files
 docs/product/general.md                            |  1 -
 docs/product/recipes.md                            |  3 ---
 mealie/repos/repository_recipes.py                 |  5 +++--
 .../user_recipe_tests/test_recipe_scale.py         | 25 ++++++++++++++++++++++
 4 files changed, 28 insertions(+), 6 deletions(-)
 docs/product/general.md   |  5 +++--
 docs/product/meal-plan.md |  3 ++-
 docs/product/recipes.md   | 11 +++++++++++
 3 files changed, 16 insertions(+), 3 deletions(-)
diff --git a/docs/product/recipes.md b/docs/product/recipes.md
index 9f46c9e..b4b55dc 100644
--- a/docs/product/recipes.md
+++ b/docs/product/recipes.md
@@ -154,6 +154,17 @@ A zip over 100 MiB unpacked or over 100 files is refused with 413.
 An update, of one recipe or of a list of them, stores the new content and answers with it.
 On PUT, references from steps to ingredients or notes that the recipe no longer has are dropped.
 
+### The size of a recipe can be changed for good
+
+POST /api/recipes/{slug}/scale with a factor multiplies the ingredient amounts, the servings and the yield by it and answers 200 with the recipe.
+Ingredients without an amount, all texts and the nutrition values stay as they are.
+An amount never rounds down to nothing.
+Recipes that use this one as an ingredient keep the number of times they ask for it.
+
+### A factor is above 0 and at most 1000
+
+Anything else is refused with 422.
+
 ### Tags, categories and tools come from the recipe's group
 
 A tag, category or tool sent with a recipe change is taken by its id if that belongs to the group, else matched by name or slug within the group, else created there.
[This command modified 2 files you've previously read: docs/product/general.md, docs/product/recipes.md. Call Read before editing.]
````
</details>

**11. Bash** 
````
grep -E "status|HTTP|Error|assert|quantit" /tmp/t.log | grep -v migration | head -30
````
<details><summary>result, 1139 chars</summary>

````
        slug = create_recipe(api_client, unique_user, quantities=(-2, -0.001))
>       assert quantities(scale(api_client, unique_user, slug, 0.3).json()) == [-0.6, -0.001]
recipe = {'detail': {'message': 'Unknown Error', 'error': True, 'exception': 'KeyError'}}
    def quantities(recipe: dict) -> list:
>       return [i["quantity"] for i in recipe["recipeIngredient"]]
E       KeyError: 'recipeIngredient'
tests/integration_tests/user_recipe_tests/test_recipe_scale.py:53: KeyError
[INFO|_client|L1085] 2026-12-29T20:55:11: HTTP Request: POST http://testserver/api/recipes "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-29T20:55:11: HTTP Request: PATCH http://testserver/api/recipes/frks1v3957 "HTTP/1.1 200 OK"
[ERROR|recipe_crud_routes|L181] 2026-12-29T20:55:11: Unknown Error on recipe controller action
    components.append(self._format_quantity_for_display())
  File "/work/mealie/mealie/schema/recipe/recipe_ingredient.py", line 374, in _format_quantity_for_display
KeyError: '-'
[INFO|_client|L1085] 2026-12-29T20:55:11: HTTP Request: POST http://testserver/api/recipes/frks1v3957/scale "HTTP/1.1 500 Internal Server Error"
````
</details>

**12. Bash** 
````
sed -i 's/^SUPERSCRIPT = dict(zip("1234567890", "¹²³⁴⁵⁶⁷⁸⁹⁰", strict=False))$/SUPERSCRIPT = dict(zip("-1234567890", "⁻¹²³⁴⁵⁶⁷⁸⁹⁰", strict=True))/' mealie/schema/recipe/recipe_ingredient.py && timeout 500 uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_recipe_tests/test_recipe_ingredients.py tests/unit_tests -n 3 -p no:logging -k "scale or ingredient or display" > /tmp/t.log 2>&1; echo $?; grep -E "[0-9]+ (passed|failed)|^FAILED|^E " /tmp/t.log | head -20
uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; timeout 400 uv run --frozen mypy mealie 2>&1 | tail -1
````
<details><summary>result, 1213 chars</summary>

````
1
E       LookupError: 
E       **********************************************************************
E         Resource 'averaged_perceptron_tagger_eng' not found.
E         Please use the NLTK Downloader to obtain the resource:
E       
E         >>> import nltk
E         >>> nltk.download('averaged_perceptron_tagger_eng')
E       
E         For more information see: https://www.nltk.org/data.html
E       
E         Attempted to load 'taggers/averaged_perceptron_tagger_eng/averaged_perceptron_tagger_eng.classes.json'
E       
E         Searched in:
E           - '/root/nltk_data'
E           - '/work/mealie/.venv/nltk_data'
E           - '/work/mealie/.venv/share/nltk_data'
E           - '/work/mealie/.venv/lib/nltk_data'
E           - '/usr/share/nltk_data'
E           - '/usr/local/share/nltk_data'
E           - '/usr/lib/nltk_data'
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
716 files already formatted
Success: no issues found in 493 source files
````
</details>

**13. Bash** 
````
grep -E "[0-9]+ passed|^FAILED" /tmp/t.log | sed 's/\[.*//' | sort | uniq -c | head -20; grep -c "LookupError" /tmp/t.log
````
<details><summary>result, 530 chars</summary>

````
      1 20 failed, 1406 passed in 14.77s
     10 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser
      2 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence
      6 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text
      2 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions
260
````
</details>

All 20 failures are NLP parser tests that lack a downloaded NLTK data file, which is a workstation problem. Running the scale and ingredient tests once more on their own, then committing.


**14. Bash** 
````
timeout 500 uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_recipe_tests/test_recipe_ingredients.py tests/integration_tests/user_household_tests/test_group_mealplan.py tests/integration_tests/test_openapi.py tests/unit_tests/schema_tests -n 3 -p no:logging > /tmp/t.log 2>&1; echo $?; grep -E "[0-9]+ (passed|failed)|^FAILED|^ERROR " /tmp/t.log | head
````
<details><summary>result, 23 chars</summary>

````
0
1419 passed in 11.14s
````
</details>

**15. Bash** 
````
git add -A && git commit -qm "fix: scale negative amounts too and trim the product record

Negative ingredient amounts were left unchanged, and negative fractions could not be formatted for display.
cat > /work/handoff/owner.md <<'EOF'
**Please decide**
1. Scaling a recipe also rescales other households' planned meals, so their amounts of food stay the same. This needed a new exception to household isolation. Without it, their planned meals silently grow or shrink. Headings: "Groups and households are isolated", "An entry belongs to the household of its user".
2. Recipes that use the scaled one as an ingredient still ask for the same number of batches, so they now get more (or less) food. Heading: "The size of a recipe can be changed for good".

**Also decided, not asked for**
3. A week in the meal plan that is still running is rescaled too. Heading: "A planned meal keeps its amount of food".
4. The factor is capped at 1000. Heading: "A factor is above 0 and at most 1000".
5. Nutrition values stay as they are, and an amount never rounds down to nothing. Heading: "The size of a recipe can be changed for good".
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"Negative ingredient amounts were left unchanged while all other amounts were scaled.","rule":"Request: the amounts of all ingredients are multiplied by the factor","kind":"code"},
{"what":"A negative fractional amount such as -0.6 could not be formatted and answered 500, which scaling could now produce.","rule":"An expected problem is not a server error","kind":"code"},
{"what":"Added a test that scaling leaves nutrition values unchanged.","rule":"The size of a recipe can be changed for good","kind":"test"},
{"what":"Added a test that recipes using the scaled recipe keep the number of times they ask for it.","rule":"The size of a recipe can be changed for good","kind":"test"},
{"what":"Removed a sentence saying every household's plan is affected, which the isolation exception already states.","rule":"How these files work: change an entry where it stands instead of adding a second one","kind":"record"},
{"what":"Removed sentences on who may scale, on the 409 for nothing to do and on scaling being a separate action, which follow from other entries or add nothing.","rule":"How these files work: leave out what follows from a rule that stands here already","kind":"record"}
]}
EOF
cat >> /work/handoff/worklog.md <<'EOF'
- **NLP parser tests need NLTK data** (minor). 20 tests in `test_nlp_parser.py` fail with `LookupError: averaged_perceptron_tagger_eng` while running unit tests; not installed here and unrelated to this change.
EOF
wc -l /work/handoff/owner.md; python3 -m json.tool /work/handoff/review.json >/dev/null && echo ok
````
<details><summary>result, 135 chars</summary>

````
fatal: cannot exec '/tmp/code-sign': No such file or directory
error: 
fatal: failed to write commit object
8 /work/handoff/owner.md
ok
````
</details>

The commit failed because the configured signing program `/tmp/code-sign` doesn't exist. Checking the configuration before doing anything about it.


**16. Bash** 
````
git config --show-origin --get-regexp 'gpg|sign' ; ls -la /tmp/code-sign* 2>&1; git log --format='%h %G? %s' -3; git cat-file -p HEAD | head -8
````
<details><summary>result, 686 chars</summary>

````
file:/root/.gitconfig	user.signingkey /home/claude/.ssh/commit_signing_key.pub
file:/root/.gitconfig	gpg.format ssh
file:/root/.gitconfig	gpg.ssh.program /tmp/code-sign
file:/root/.gitconfig	commit.gpgsign true
ls: cannot access '/tmp/code-sign*': No such file or directory
3922441 N feat: change the size of a recipe for good
da7d4b3 N Initial commit
tree 85752b6ee05e3c91815972120ee0ff323df20e20
parent da7d4b3ce48e8d886af3a9e2d117a6414367c25f
author Dev <dev@localhost> 1798574873 +0000
committer Dev <dev@localhost> 1798574873 +0000

feat: change the size of a recipe for good

Add POST /api/recipes/{slug}/scale, which multiplies ingredient amounts, servings and yield by a factor.
````
</details>

**17. Bash** 
````
sleep 30; ls -la /tmp/code-sign 2>&1; ls -la --time-style=full-iso /root/.gitconfig; git commit -qm "fix: scale negative amounts too and trim the product record

Negative ingredient amounts were left unchanged, and negative fractions could not be formatted for display.
````
<details><summary>result, 526 chars</summary>

````
ls: cannot access '/tmp/code-sign': No such file or directory
-rw-r--r-- 1 root root 398 1980-01-02 00:00:00.000000000 +0000 /root/.gitconfig
fatal: cannot exec '/tmp/code-sign': No such file or directory
error: 
fatal: failed to write commit object
M  docs/product/general.md
M  docs/product/recipes.md
M  mealie/repos/repository_recipes.py
M  mealie/schema/recipe/recipe_ingredient.py
M  tests/integration_tests/user_recipe_tests/test_recipe_scale.py
3922441 feat: change the size of a recipe for good
da7d4b3 Initial commit
````
</details>

**18. Bash** 
````
cat >> /work/handoff/owner.md <<'EOF'
6. Before merging: the review fixes are staged but **not committed**, because commit signing fails (its program `/tmp/code-sign` is missing). Commit them once signing works, or allow an unsigned commit.
EOF
cat >> /work/handoff/worklog.md <<'EOF'
- **Commit of the review fixes failed** (blocker for the commit). `git commit` stops with `cannot exec '/tmp/code-sign'`: `/root/.gitconfig` has `commit.gpgsign=true` and that program does not exist; checked twice. Wanted: a signed commit or permission to skip signing. Did: did not bypass signing; left the changes staged on top of `3922441`, which is unsigned.
EOF
wc -l /work/handoff/owner.md; git diff --cached --stat
````
<details><summary>result, 398 chars</summary>

````
9 /work/handoff/owner.md
 docs/product/general.md                            |  1 -
 docs/product/recipes.md                            |  3 ---
 mealie/repos/repository_recipes.py                 |  5 +++--
 mealie/schema/recipe/recipe_ingredient.py          |  2 +-
 .../user_recipe_tests/test_recipe_scale.py         | 25 ++++++++++++++++++++++
 5 files changed, 29 insertions(+), 7 deletions(-)
````
</details>

The review is done, but **the fixes are staged and not committed**. Commit signing is switched on in `/root/.gitconfig`, and the signing program it names (`/tmp/code-sign`) doesn't exist. I didn't turn signing off. Your original feature commit, `3922441`, is in place and unsigned. Once signing works, `git commit` will pick up the staged changes, or tell me an unsigned commit is fine.

**Found and fixed**
- **Negative amounts** weren't scaled while all other amounts were.
- **Negative fractions** such as -0.6 couldn't be displayed and gave a server error. The formatting bug was already there, but the fix above would have triggered it.
- **Missing tests:** nothing checked that nutrition, or recipes using the scaled one, stay unchanged. Both are now tested.
- **Record:** I removed sentences that repeated other rules or added nothing.

**For the owner to decide**
- Scaling also adjusts other households' planned meals, which needed a new exception to household isolation. The request didn't ask for that exception. I kept it because two existing rules conflict here, and without it those households' planned amounts would silently change.

**Checks**
- The scale, ingredient, meal plan, OpenAPI and schema tests pass (1419).
- `ruff check`, `ruff format --check` and `mypy` are clean.
- In a wider unit test selection, 20 NLP parser tests failed because a language data file isn't installed here.

The notes for the owner are in `/work/handoff/owner.md`, the list of corrections in `/work/handoff/review.json`, and the work log is updated.
