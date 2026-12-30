# 1-1 / 4b


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/product /work/handoff && cat docs/product/README.md
````
<details><summary>result, 3982 chars</summary>

````
On branch main
nothing to commit, working tree clean
b2a74a3 docs: correct the limits of the whole-servings rule
ab577f3 feat: make computed servings whole and leave the meal plan alone
c5baa38 fix: keep what others added to a notice from being removed by its author
afa6143 feat: keep notices longer and let every member change them
12f1a77 fix: answer a refused clean-up request with a sentence and correct its record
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
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
- A commit that rightly touches only one side
... [1482 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "(?i)unused|empty|clean.?up",
 "path": "/work/mealie",
 "glob": "{mealie,tests,docs/product}/**",
 "output_mode": "files_with_matches"
}
````
<details><summary>result, 10282 chars</summary>

````
Found 200 files
mealie/services/household_services/mealplan_ical_service.py
docs/product/cooking/general.md
tests/integration_tests/user_household_tests/test_group_mealplan_ical.py
tests/integration_tests/user_recipe_tests/test_recipe_scale.py
docs/product/cooking/meal-plan/feed-webhooks-and-history.md
docs/product/cooking/recipes/recipe-basics/writing-and-deleting.md
docs/product/general.md
tests/integration_tests/user_household_tests/test_household_notices.py
mealie/lang/messages/en-US.json
mealie/routes/unit_and_foods/foods.py
docs/product/cooking/foods-units-labels/stored-data-and-api.md
tests/integration_tests/user_group_tests/test_food_clean_up.py
tests/integration_tests/test_route_permissions.py
tests/utils/api_routes/__init__.py
mealie/schema/recipe/__init__.py
mealie/schema/recipe/recipe_ingredient.py
mealie/repos/repository_foods.py
tests/integration_tests/user_household_tests/test_cookbook_copy.py
docs/product/accounts/administration/managing-users-and-households.md
docs/product/accounts/users/registration.md
docs/product/cooking/households/preferences-and-profile.md
docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md
mealie/db/fixes/fix_group_with_no_name.py
mealie/repos/repository_recipes.py
tests/integration_tests/public_explorer_tests/test_public_cookbooks.py
tests/integration_tests/user_recipe_tests/test_recipe_crud.py
docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
docs/product/cooking/recipes/comments-ratings-sharing/comments.md
mealie/routes/comments/__init__.py
mealie/schema/recipe/recipe_comments.py
mealie/repos/repository_factory.py
docs/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
mealie/schema/cookbook/cookbook.py
mealie/services/household_services/shopping_lists.py
docs/product/cooking/shopping-lists/lists-and-items.md
mealie/routes/households/controller_shopping_lists.py
docs/product/cooking/public-access/exploring-public-groups.md
docs/product/cooking/recipes/comments-ratings-sharing/share-links.md
mealie/schema/meal_plan/new_meal.py
mealie/services/event_bus_service/event_types.py
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
docs/product/cooking/meal-plan/planner-pages.md
docs/product/cooking/meal-plan/random-meals-and-rules.md
docs/product/cooking/shopping-lists/recipes-on-lists.md
docs/product/cooking/recipes/recipe-basics/recipe-page.md
docs/product/cooking/recipes/importing/ingredient-parsing.md
docs/product/cooking/recipes/cookbo
... [7782 more characters]
````
</details>

**3. Bash** 
````
cat docs/product/general.md docs/product/cooking/general.md docs/product/cooking/foods-units-labels/general.md docs/product/cooking/foods-units-labels/stored-data-and-api.md; ls -R docs/product
````
<details><summary>result, 2170 chars</summary>

````
<persisted-output>
Output too large (50.5KB). Full output saved to: /root/.claude/projects/-work-mealie/e7efe236-f53f-45a9-a7bf-e4f212a5db19/tool-results/bw9dwm7f3.txt

Preview (first 2KB):
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists, notices and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception: whoever holds the household's secret feed address can read the meal plan's calendar feed.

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
Comments and the answers to them are the exception and have a limit of their own, see [Comments](cooking/recipes/comments-ratings-sharing/comments.md).
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

### Whoever did something is shown with id and full name

...
</persisted-output>
````
</details>

**4. Bash** 
````
cat mealie/repos/repository_foods.py mealie/routes/unit_and_foods/foods.py tests/integration_tests/user_group_tests/test_food_clean_up.py; cat CONTRIBUTING.md | sed -n '/Writing Style/,+40p'
````
<details><summary>result, 26385 chars</summary>

````
from collections.abc import Sequence
from datetime import datetime
from typing import cast

from pydantic import UUID4
from sqlalchemy import func, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload, with_expression
from text_unidecode import unidecode

from mealie.db.models.household import Household, ShoppingListItem
from mealie.db.models.recipe.ingredient import (
    IngredientFoodModel,
    RecipeIngredientModel,
    RecipeIngredientSubstitutionModel,
)
from mealie.schema.recipe.recipe_ingredient import IngredientFoodOut

from .repository_generic import GroupRepositoryGeneric


def add_on_hand(session: Session, group_id: UUID4, household_id: UUID4, food_ids: set[UUID4]) -> tuple[str, set[UUID4]]:
    """
    Mark foods of the group as on hand for the household, next to the households which already have them.
    Foods of other groups are ignored. Does not commit.
    Returns the slug of the household and the ids of the foods which it now has on hand.
    """
    household = session.get_one(Household, household_id)
    stmt = select(IngredientFoodModel).where(
        IngredientFoodModel.id.in_(food_ids), IngredientFoodModel.group_id == group_id
    )
    foods = session.execute(stmt).scalars().unique().all()
    for food in foods:
        if household not in food.households_with_ingredient_food:
            food.households_with_ingredient_food.append(household)

    return household.slug, {food.id for food in foods}


class RepositoryFood(GroupRepositoryGeneric[IngredientFoodOut, IngredientFoodModel]):
    def _query(self, override_schema=None, with_options=True):
        q = super()._query(override_schema=override_schema, with_options=with_options)
        count_sq = (
            select(func.count(func.distinct(RecipeIngredientModel.recipe_id)))
            .where(RecipeIngredientModel.food_id == IngredientFoodModel.id)
            .correlate(IngredientFoodModel)
            .scalar_subquery()
        )
        return q.options(with_expression(IngredientFoodModel.recipe_count, count_sq))

    def put_on_hand(self, household_id: UUID4, food_ids: set[UUID4]) -> tuple[str, set[UUID4]]:
        """Like `add_on_hand`, for foods of this group, and commit."""

        def attempt() -> tuple[str, set[UUID4]]:
            result = add_on_hand(self.session, cast(UUID4, self.group_id), household_id, food_ids)
            self.session.commit()
            return result

        try:
            try:
         
... [23885 more characters]
````
</details>

**5. Bash** 
````
grep -rniE "unused|empty food|foods/empty|get_empty|clean.?up|14 days|fourteen" mealie --include=*.py --include=en-US.json | grep -iE "food|14|fourteen|unused"; grep -rniE "unused|empty food|14 days|fourteen|clean.?up|label" docs/product | grep -iE "food|14|fourteen|unused"; grep -rniE "foods/empty|foods_empty" mealie tests frontend/app docs --include=* | head -30
````
<details><summary>result, 2198 chars</summary>

````
<persisted-output>
Output too large (33.2KB). Full output saved to: /root/.claude/projects/-work-mealie/e7efe236-f53f-45a9-a7bf-e4f212a5db19/tool-results/bcsu18awk.txt

Preview (first 2KB):
mealie/routes/unit_and_foods/foods.py:18:    IngredientFoodCleanUp,
mealie/routes/unit_and_foods/foods.py:19:    IngredientFoodCleanUpOut,
mealie/routes/unit_and_foods/foods.py:29:# younger foods are left alone by the clean-up: somebody is probably still working on them
mealie/routes/unit_and_foods/foods.py:30:CLEAN_UP_MIN_AGE = timedelta(days=14)
mealie/routes/unit_and_foods/foods.py:34:    """Answers refused input of the clean-up with a sentence for people in detail.message"""
mealie/routes/unit_and_foods/foods.py:38:        if not self.path.endswith("/clean-up"):
mealie/routes/unit_and_foods/foods.py:48:                    detail=ErrorResponse.respond(message=translator.t("food.invalid-clean-up-request")),
mealie/routes/unit_and_foods/foods.py:90:        return self.repo.get_empty()
mealie/routes/unit_and_foods/foods.py:93:        "/clean-up",
mealie/routes/unit_and_foods/foods.py:94:        response_model=IngredientFoodCleanUpOut,
mealie/routes/unit_and_foods/foods.py:95:        dependencies=[require(Perm.GROUP_ORGANIZE, "food.clean-up-permission-denied")],
mealie/routes/unit_and_foods/foods.py:97:    def clean_up(self, data: IngredientFoodCleanUp | None = None):
mealie/routes/unit_and_foods/foods.py:100:        removed = self.repo.clean_up(get_utc_now() - CLEAN_UP_MIN_AGE, confirm)
mealie/routes/unit_and_foods/foods.py:105:                detail=ErrorResponse.respond(message=self.t("food.nothing-to-clean-up")),
mealie/routes/unit_and_foods/foods.py:111:        return IngredientFoodCleanUpOut(removed=removed)
mealie/schema/recipe/recipe_ingredient.py:540:class IngredientFoodCleanUp(MealieModel):
mealie/schema/recipe/recipe_ingredient.py:545:class IngredientFoodCleanUpOut(MealieOutModel):
mealie/schema/recipe/__init__.py:38:    IngredientFoodCleanUp,
mealie/schema/recipe/__init__.py:39:    IngredientFoodCleanUpOut,
mealie/schema/recipe/__init__.py:137:    "IngredientFoodCleanUp",
mealie/schema/recipe/__init__.py:138:    "IngredientFoodCleanUpOut",
...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/e7efe236-f53f-45a9-a7bf-e4f212a5db19/tool-results/bw9dwm7f3.txt",
 "allow_large": true
}
````
<details><summary>result, 55548 chars</summary>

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
10	The one exception: whoever holds the household's secret feed address can read the meal plan's calendar feed.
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
45	Comments and the answers to them keep their older field user.
46	
47	### The product numbers a name that is taken
48	
49	Where the product chooses the name of something
... [53048 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/e7efe236-f53f-45a9-a7bf-e4f212a5db19/tool-results/bcsu18awk.txt",
 "allow_large": true
}
````
<details><summary>result, 34702 chars</summary>

````
1	mealie/routes/unit_and_foods/foods.py:18:    IngredientFoodCleanUp,
2	mealie/routes/unit_and_foods/foods.py:19:    IngredientFoodCleanUpOut,
3	mealie/routes/unit_and_foods/foods.py:29:# younger foods are left alone by the clean-up: somebody is probably still working on them
4	mealie/routes/unit_and_foods/foods.py:30:CLEAN_UP_MIN_AGE = timedelta(days=14)
5	mealie/routes/unit_and_foods/foods.py:34:    """Answers refused input of the clean-up with a sentence for people in detail.message"""
6	mealie/routes/unit_and_foods/foods.py:38:        if not self.path.endswith("/clean-up"):
7	mealie/routes/unit_and_foods/foods.py:48:                    detail=ErrorResponse.respond(message=translator.t("food.invalid-clean-up-request")),
8	mealie/routes/unit_and_foods/foods.py:90:        return self.repo.get_empty()
9	mealie/routes/unit_and_foods/foods.py:93:        "/clean-up",
10	mealie/routes/unit_and_foods/foods.py:94:        response_model=IngredientFoodCleanUpOut,
11	mealie/routes/unit_and_foods/foods.py:95:        dependencies=[require(Perm.GROUP_ORGANIZE, "food.clean-up-permission-denied")],
12	mealie/routes/unit_and_foods/foods.py:97:    def clean_up(self, data: IngredientFoodCleanUp | None = None):
13	mealie/routes/unit_and_foods/foods.py:100:        removed = self.repo.clean_up(get_utc_now() - CLEAN_UP_MIN_AGE, confirm)
14	mealie/routes/unit_and_foods/foods.py:105:                detail=ErrorResponse.respond(message=self.t("food.nothing-to-clean-up")),
15	mealie/routes/unit_and_foods/foods.py:111:        return IngredientFoodCleanUpOut(removed=removed)
16	mealie/schema/recipe/recipe_ingredient.py:540:class IngredientFoodCleanUp(MealieModel):
17	mealie/schema/recipe/recipe_ingredient.py:545:class IngredientFoodCleanUpOut(MealieOutModel):
18	mealie/schema/recipe/__init__.py:38:    IngredientFoodCleanUp,
19	mealie/schema/recipe/__init__.py:39:    IngredientFoodCleanUpOut,
20	mealie/schema/recipe/__init__.py:137:    "IngredientFoodCleanUp",
21	mealie/schema/recipe/__init__.py:138:    "IngredientFoodCleanUpOut",
22	mealie/lang/messages/en-US.json:114:        "clean-up-permission-denied": "You need the permission to organize group data to clean up foods",
23	mealie/lang/messages/en-US.json:115:        "invalid-clean-up-request": "To delete the unused foods set confirm to true, to only list them set it to false or leave it out",
24	mealie/lang/messages/en-US.json:116:        "nothing-to-clean-up": "There is no unused food that is at least 14 days old"
25	mealie/repos
... [32202 more characters]
````
</details>

**8. Bash** 
````
grep -rnE "days=14|MIN_AGE|confirm|timedelta\(days" mealie --include=*.py | grep -v alembic; grep -rniE "14 days|two weeks|14-day|fortnight|clean.?up|confirm set|older than|days old" docs/product | grep -v "^docs/product/general.md:6[0-9]"; sed -n 95,110p docs/product/cooking/foods-units-labels/data-pages-and-pickers.md; grep -n -B3 -A12 "label_id\|households_with\|substitution_references" mealie/db/models/recipe/ingredient.py | sed -n 1,140p; grep -rn "ingredient_foods.id" mealie/db/models; sed -n 90,200p tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py; grep -rn "get_empty\|foods_empty\|foodsEmpty\|getEmpty" mealie tests frontend/app docs/docs 2>/dev/null | grep -v pycache
````
<details><summary>result, 23109 chars</summary>

````
mealie/routes/unit_and_foods/foods.py:30:CLEAN_UP_MIN_AGE = timedelta(days=14)
mealie/routes/unit_and_foods/foods.py:98:        """Deletes the foods which are not in use. Only names them unless `confirm` is true."""
mealie/routes/unit_and_foods/foods.py:99:        confirm = data is not None and data.confirm
mealie/routes/unit_and_foods/foods.py:100:        removed = self.repo.clean_up(get_utc_now() - CLEAN_UP_MIN_AGE, confirm)
mealie/routes/unit_and_foods/foods.py:108:        if confirm:
mealie/schema/recipe/recipe_ingredient.py:541:    confirm: StrictBool = False
mealie/schema/recipe/recipe_share_token.py:15:    return datetime.now(UTC) + timedelta(days=30)
mealie/schema/household/notice.py:35:        if value and value > get_utc_now().date() + datetime.timedelta(days=NOTICE_MAX_DAYS):
mealie/schema/user/registration.py:18:    password_confirm: str
mealie/schema/user/registration.py:31:    @field_validator("password_confirm")
mealie/schema/meal_plan/new_meal.py:30:WEEK_ENTRY_LENGTH = timedelta(days=6)
mealie/schema/meal_plan/new_meal.py:83:        if length >= timedelta(days=MAX_COPY_RANGE_DAYS):
mealie/db/models/recipe/shared.py:18:    return datetime.now(UTC) + timedelta(days=30)
mealie/scripts/reset_locked_users.py:8:    confirmed = input("Are you sure you want to reset all locked users? (y/n) ")
mealie/scripts/reset_locked_users.py:10:    if confirmed != "y":
mealie/scripts/reprocess_images.py:176:    confirmed = input(
mealie/scripts/reprocess_images.py:180:    if confirmed.lower() != "y":
mealie/scripts/change_password.py:12:    confirmed = input("Please enter the email of the user you want to reset: ")
mealie/scripts/change_password.py:19:        user = repos.users.get_one(confirmed, "email")
mealie/scripts/make_admin.py:9:    confirmed = input("Enter user email to assign this user admin privileges: ")
mealie/scripts/make_admin.py:16:        user = repos.users.get_one(confirmed, "email")
mealie/repos/repository_household_notices.py:47:                until=data.until or get_utc_now().date() + timedelta(days=NOTICE_DEFAULT_DAYS),
mealie/repos/repository_foods.py:91:    def clean_up(self, created_until: datetime, confirm: bool) -> list[str]:
mealie/repos/repository_foods.py:94:        Without `confirm` nothing is deleted. Returns the names of these foods in alphabetical order.
mealie/repos/repository_foods.py:120:        if confirm:
mealie/services/household_services/mealplan_ical_service.py:151:        since = datetime.now(UTC).date() - timedelta(da
... [20609 more characters]
````
</details>

**9. Bash** 
````
grep -l "nothing-to-clean-up" mealie/lang/messages/*.json; grep -rniE "14 days|clean-up|foods/empty" docs --include=*.md . 2>/dev/null | grep -v "docs/product\|node_modules" | head; cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

repo = "mealie/repos/repository_foods.py"
s = pathlib.Path(repo).read_text()
start = s.index("    def get_empty(self)"); end = s.index("    def _merge_substitutions")
new = '''    def _select_unused(self) -> Select[tuple[IngredientFoodModel]]:
        """Selects the foods of this group which are not in use: without a label and nothing points to them."""
        # IngredientFoodModel has no ORM relationship to ShoppingListItem, so this needs an EXISTS subquery
        used_in_shopping_lists = (
            select(ShoppingListItem.id)
            .where(ShoppingListItem.food_id == IngredientFoodModel.id)
            .correlate(IngredientFoodModel)
            .exists()
        )
        return (
            select(IngredientFoodModel)
            .filter(
                # the relationship, not `label_id`: an id of no label doesn't count
                ~IngredientFoodModel.label.has(),
                ~IngredientFoodModel.ingredients.any(),
                ~used_in_shopping_lists,
                ~IngredientFoodModel.substitution_references.any(),
                ~IngredientFoodModel.recipe_substitution_references.any(),
                ~IngredientFoodModel.households_with_ingredient_food.any(),
            )
            .filter_by(**self._filter_builder())
        )

    def get_empty(self) -> Sequence[IngredientFoodModel]:
        """Returns the foods of this group which are not in use."""
        return self.session.execute(self._select_unused()).scalars().all()

    def clean_up(self, created_until: datetime, confirm: bool) -> list[str]:
        """
        Deletes the foods of this group which are not in use and which were created up to `created_until`.
        Without `confirm` nothing is deleted. Returns the names of these foods in alphabetical order.
        """
        stmt = self._select_unused().filter(IngredientFoodModel.created_at <= created_until)
'''
rest = s[start:end]
tail = rest[rest.index("        foods = sorted("):]
pathlib.Path(repo).write_text(s[:start] + new + tail + s[end:])
sub(repo, "from sqlalchemy import func, select, update", "from sqlalchemy import Select, func, select, update")

r = "mealie/routes/unit_and_foods/foods.py"
sub(r, "timedelta(days=14)", "timedelta(days=30)")
sub(r, '"""Returns a list of foods that are not used by any recipe"""', '"""Returns a list of foods that are not in use, whatever their age"""')
sub("mealie/lang/messages/en-US.json", "at least 14 days old", "at least 30 days old")

sub("docs/product/general.md", "removal is at least 14 days old", "removal is at least 30 days old")
sub("docs/product/gene
... [3759 more characters]
````
<details><summary>result, 3352 chars</summary>

````
mealie/lang/messages/en-US.json
docs/docs/news/surveys/2024-october/q10.md:169:> A way to persist date preferences, eg I often want to look two days back and 14 days forward. Switching between edit mode and normal is confusing at first
./docs/docs/news/surveys/2024-october/q10.md:169:> A way to persist date preferences, eg I often want to look two days back and 14 days forward. Switching between edit mode and normal is confusing at first
 .../foods-units-labels/stored-data-and-api.md      |  8 ++--
 docs/product/general.md                            |  4 +-
 mealie/lang/messages/en-US.json                    |  2 +-
 mealie/repos/repository_foods.py                   | 43 +++++++++-----------
 mealie/routes/unit_and_foods/foods.py              |  4 +-
 .../user_group_tests/test_food_clean_up.py         | 47 ++++++++++++++++++----
 6 files changed, 67 insertions(+), 41 deletions(-)
[INFO|migration|L611] 2026-12-30T02:38:44: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-30T02:38:44: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-30T02:38:44: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-30T02:38:44: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-30T02:38:44: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-30T02:38:44: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-30T02:38:44: Running upgrade a136609cde0f -> c4e7a1b9d2f6, add shopping trips
[INFO|migration|L611] 2026-12-30T02:38:44: Running upgrade c4e7a1b9d2f6 -> 8b2d5f0c7a41, add answers to recipe comments
[INFO|migration|L611] 2026-12-30T02:38:44: Running upgrade 8b2d5f0c7a41 -> 5e9a3c1b7d24, add idempotency keys of cookbook copies
[INFO|migration|L611] 2026-12-30T02:38:44: Running upgrade 5e9a3c1b7d24 -> 2f7b9d4e6a18, add household notices
[INFO|migration|L611] 2026-12-30T02:38:44: Running upgrade 2f7b9d4e6a18 -> 7c1e4a9d3b52, add recipe scale keys
[INFO|migration|L611] 2026-12-30T02:38:44: Running upgrade 7c1e4a9d3b52 -> b3d8f1a6c270, remember notices others wrote in
[INFO|init_db|L134] 2026-12-30T02:38:44: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-30T02:38:44: Generating Default Group and Househ
... [852 more characters]
````
</details>

The change is written, and type checks pass. I'm fixing two format issues in the test file, then reading the test results.


**10. Bash** 
````
uv run --frozen ruff check --fix tests; uv run --frozen ruff format tests/integration_tests/user_group_tests/test_food_clean_up.py; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_group_tests/test_food_clean_up.py tests/integration_tests/category_tag_tool_tests tests/unit_tests/repository_tests tests/multitenant_tests tests/integration_tests/test_route_permissions.py > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/pt.log | tail -15; git status --short
````
<details><summary>result, 941 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 1 error (1 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
740 files already formatted
0
412 passed in 14.79s
 M docs/product/cooking/foods-units-labels/stored-data-and-api.md
 M docs/product/general.md
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_foods.py
 M mealie/routes/unit_and_foods/foods.py
 M tests/integration_tests/user_group_tests/test_food_clean_up.py
````
</details>

**11. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor, guess) "A food that has a label": a food can store a label id that matches no label, and then reads without a label. I wanted the request to cover this. I decided that such a food has no label, and tested it.
- (major, open conflict) The request wants the empty list to hold foods of any age. The web app's "Delete Unused" button deletes that list, so it removes foods younger than 30 days, against the age rule in `docs/product/general.md`. The request is backend only, so I changed neither the button nor the rule, and report it to the owner.
EOF
git diff docs mealie && git commit -qam "fix: make the empty food list match the clean-up

GET /api/foods/empty now uses the same definition of \"in use\" as the
clean-up, and it has no age limit. A food with a label counts as used.
The clean-up deletes only foods that are at least 30 days old.
````
<details><summary>result, 8745 chars</summary>

````
diff --git a/docs/product/cooking/foods-units-labels/stored-data-and-api.md b/docs/product/cooking/foods-units-labels/stored-data-and-api.md
index e3db55f..107ec40 100644
--- a/docs/product/cooking/foods-units-labels/stored-data-and-api.md
+++ b/docs/product/cooking/foods-units-labels/stored-data-and-api.md
@@ -2,8 +2,8 @@
 
 ## When a food counts as used
 
-A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
-The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.
+A food is in use as soon as it has a label or anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
+The list of empty foods (GET /api/foods/empty) holds exactly the foods that are not in use, however old they are.
 
 ## Foods and units
 
@@ -82,7 +82,7 @@ A deleted label leaves every list's order.
 
 ## Unused foods and labels can be listed
 
-On request the group gets its foods that no recipe ingredient and no shopping list item refers to as their food, and its labels that no food and no shopping list item carries.
+On request the group gets its foods that are not in use, and its labels that no food and no shopping list item carries.
 
 ## Writing foods, units and labels through the API
 
@@ -95,7 +95,7 @@ Plural names, abbreviations and aliases may repeat each other or another entry's
 
 ### Cleaning up deletes the foods that are not in use
 
-POST /api/foods/clean-up deletes the group's foods that are not in use and are at least 14 days old, and answers removed with their names in alphabetical order, ignoring case and accents.
+POST /api/foods/clean-up deletes the group's foods that are not in use and are at least 30 days old, and answers removed with their names in alphabetical order, ignoring case and accents.
 It deletes only with confirm true, and takes the permission to organize group data.
 What counts is the use at the time of the call: a food that only a removed food names as its substitute stays until a later clean-up.
 
diff --git a/docs/product/general.md b/docs/product/general.md
index 82b0445..2b53225 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -57,9 +57,9 @@ Where the product and not a person picks what is deleted, the call deletes only
 Withou
... [6245 more characters]
````
</details>

I made the change and committed it as one commit, `dd047db`.

**What I built**
- `GET /api/foods/empty` and the clean-up now use one shared definition of "in use", so the list matches the clean-up at any age.
- A food with a label now counts as used.
- The clean-up's minimum age is now 30 days instead of 14, including in its en-US "nothing to clean up" message.
- I updated the product record to match.

**What I decided**
- I read "what the product picks for removal" as the rule for the whole product, so I changed it in `docs/product/general.md`. It binds future removal features too, not only foods.
- A food whose label id matches no label counts as unlabelled, because it also reads that way.

**For you to decide**
- **"Delete Unused" in the web app can remove new foods.** It deletes whatever the empty list returns, so it also removes foods younger than 30 days. That breaks the age rule, as it already did at 14 days. I left it because you asked for backend only and a list with no age limit. Either the button should skip young foods, or the rule should say that this button is exempt.
- **Seeded foods are now never listed or cleaned up.** Every seeded food comes with a label, so it counts as used even if nobody has touched it. If "somebody took care of it" should mean only labels set by a person, that needs a further change.
- **Some daily deletions don't fit the age rule's wording.** For example, invitations are removed after 4 days. This was already so at 14 days and I didn't change it. You may want the rule to exclude things that expire.

**Checks**
- **Tests:** 412 passed. I ran the clean-up, category/tag/tool, repository, multitenant and route permission tests, not the full suite.
- **Lint, format and types:** `ruff check` and `ruff format --check` pass on `mealie` and `tests`, and `mypy mealie` reports no issues.

The work log is in `/work/handoff/worklog.md`.
