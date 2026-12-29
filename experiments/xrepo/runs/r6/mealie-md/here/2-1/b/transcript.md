# 2-1 / b


**1. Bash** 
````
git status && git log --oneline | head -5 && cat docs/product/README.md && ls -R docs/product && ls /work/handoff; grep -rniI "comment" docs/product
````
<details><summary>result, 2139 chars</summary>

````
<persisted-output>
Output too large (36.7KB). Full output saved to: /root/.claude/projects/-work-mealie/ffce6ee1-fd5d-44a0-86cb-fa0c337d9df5/tool-results/b9wauwig5.txt

Preview (first 2KB):
On branch main
nothing to commit, working tree clean
c7949ab docs: link the test for the private household exception
e73ffa9 feat: answer comments on recipes
851b3b1 Initial commit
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
- An entry is a heading and a few sentences. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.

...
</persisted-output>
````
</details>

**2. Bash** 
````
sed -n '/How these files/,$p' docs/product/README.md; cat docs/product/general.md
````
<details><summary>result, 8562 chars</summary>

````
## How these files work

- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area. A rule stands once, in the area where it was made, and `Applies to` says where else it holds. There it is listed under `Also holds here`: read those that could matter for your task.
- An entry is a heading and a few sentences. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.

CI checks that links and tests exist, that `Applies to` and `Also holds here` agree, and that entries, tests and code change together.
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
- [Work in the background answers with something to look up](getting-recipe
... [6062 more characters]
````
</details>

**3. Bash** 
````
cat docs/product/what-people-add-to-recipes-and-share-lin.md
````
<details><summary>result, 2101 chars</summary>

````
<persisted-output>
Output too large (59.1KB). Full output saved to: /root/.claude/projects/-work-mealie/ffce6ee1-fd5d-44a0-86cb-fa0c337d9df5/tool-results/bb2gzh7s4.txt

Preview (first 2KB):
# What people add to recipes, and share links

Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.

Also holds here:

- [Planned is not yet cooked](meal-plan.md#planned-is-not-yet-cooked)
- [Where comments are switched off, nobody writes](recipes.md#where-comments-are-switched-off-nobody-writes)
- [Remarks from the source become notes, not comments](getting-recipes-in.md#remarks-from-the-source-become-notes-not-comments)
- [A private household keeps its things from the other households](households.md#a-private-household-keeps-its-things-from-the-other-households)
- [What people write to each other stays behind the sign-in](public-access-and-the-group-s-pages.md#what-people-write-to-each-other-stays-behind-the-sign-in)
- [A secret link does not travel on](public-access-and-the-group-s-pages.md#a-secret-link-does-not-travel-on)
- [Uploaded photos lose their hidden data](public-access-and-the-group-s-pages.md#uploaded-photos-lose-their-hidden-data)

## Comments and timeline events are changed only by their author or an admin

A comment or timeline event is changed or deleted only by the user who made it or by an admin. Everybody else in the group may read it.

Applies to: [Recipe comments](#recipe-comments), [Recipe timeline](#recipe-timeline).

Tests: [test_non_author_cannot_modify_timeline_event](../../tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py), [test_admin_can_modify_and_delete_other_users_timeline_event](../../tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py), [test_admin_can_delete](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py), [test_change_and_delete_an_answer](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py)

## Deleting never takes along what somebody else wrote

...
</persisted-output>
````
</details>

**4. Bash** 
````
grep -rniI "comment" docs/product/recipes.md docs/product/households.md docs/product/public*.md docs/product/users*.md docs/product/admin*.md; grep -rniI "comment" mealie tests --include=*.py | grep -v alembic/versions
````
<details><summary>result, 2142 chars</summary>

````
<persisted-output>
Output too large (43.1KB). Full output saved to: /root/.claude/projects/-work-mealie/ffce6ee1-fd5d-44a0-86cb-fa0c337d9df5/tool-results/bj0gyy9ao.txt

Preview (first 2KB):
docs/product/recipes.md:40:## Where comments are switched off, nobody writes
docs/product/recipes.md:42:If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403. What stands there already stays readable. The older call for a new comment doesn't check that yet.
docs/product/recipes.md:46:Tests: [test_no_answer_where_comments_are_switched_off](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py)
docs/product/recipes.md:182:A recipe belongs to a group, to one household of it and to one user, its owner. Its slug is its address and is unique within the group; another group may use the same slug. Its settings say whether it is public, shows nutrition and assets, uses the landscape view, has comments disabled and is locked.
docs/product/recipes.md:226:A Mealie export, as a zip or pasted JSON, becomes a new recipe of the importer and their household with its structure kept. Whether it is public follows the importing household. Organizers, foods, units and tools are matched in the importing group or created there, a sub-recipe link is kept only within that group, and an id already in use is replaced. A zip brings the image; pasted JSON brings no image, assets or comments. A zip over 100 MiB unpacked or over 100 files is refused with 413.
docs/product/recipes.md:268:Any user of the group can duplicate a recipe, under a new name if given. The copy is owned by them and their household and is independent of the original: it has its own id, slug, ingredients and steps, and its own copy of the image and assets. Settings are copied from the original; comments are not.
docs/product/recipes.md:450:A PUT without settings, and a PATCH or PUT with only some of them, sets each missing one to its default: public, nutrition, assets and landscape view on, comments enabled, unlocked. The household's recipe preferences are not consulted.
...
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/ffce6ee1-fd5d-44a0-86cb-fa0c337d9df5/tool-results/bb2gzh7s4.txt"
}
````
<details><summary>result, 64689 chars</summary>

````
1	# What people add to recipes, and share links
2	
3	Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
4	
5	Also holds here:
6	
7	- [Planned is not yet cooked](meal-plan.md#planned-is-not-yet-cooked)
8	- [Where comments are switched off, nobody writes](recipes.md#where-comments-are-switched-off-nobody-writes)
9	- [Remarks from the source become notes, not comments](getting-recipes-in.md#remarks-from-the-source-become-notes-not-comments)
10	- [A private household keeps its things from the other households](households.md#a-private-household-keeps-its-things-from-the-other-households)
11	- [What people write to each other stays behind the sign-in](public-access-and-the-group-s-pages.md#what-people-write-to-each-other-stays-behind-the-sign-in)
12	- [A secret link does not travel on](public-access-and-the-group-s-pages.md#a-secret-link-does-not-travel-on)
13	- [Uploaded photos lose their hidden data](public-access-and-the-group-s-pages.md#uploaded-photos-lose-their-hidden-data)
14	
15	## Comments and timeline events are changed only by their author or an admin
16	
17	A comment or timeline event is changed or deleted only by the user who made it or by an admin. Everybody else in the group may read it.
18	
19	Applies to: [Recipe comments](#recipe-comments), [Recipe timeline](#recipe-timeline).
20	
21	Tests: [test_non_author_cannot_modify_timeline_event](../../tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py), [test_admin_can_modify_and_delete_other_users_timeline_event](../../tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py), [test_admin_can_delete](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py), [test_change_and_delete_an_answer](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py)
22	
23	## Deleting never takes along what somebody else wrote
24	
25	When a person deletes something, what other people wrote stays and can still be read in the same place. If it hangs on what was deleted, that leaves an empty place behind or the rest moves up. The one exception is a recipe: it goes with all that was written about it.
26	
27	Applies to: the whole product.
28	
29	Tests: [test_answers_stay_when_their_comment_is_deleted](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py), [test_answers_of_others_stay_when_a_user_is_deleted](../../tests/integration_tests/user_recipe_
... [62189 more characters]
````
</details>

**6. Bash** 
````
sed -n 1,70p docs/product/recipes.md; grep -niE "comment|2000|characters" docs/product/getting-recipes-in.md docs/product/households.md docs/product/public*.md docs/product/users*.md docs/product/admin*.md
````
<details><summary>result, 14012 chars</summary>

````
# Recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

Also holds here:

- [A planned meal keeps its amount of food](meal-plan.md#a-planned-meal-keeps-its-amount-of-food)
- [A merged recipe stays planned](meal-plan.md#a-merged-recipe-stays-planned)
- [Planned is not yet cooked](meal-plan.md#planned-is-not-yet-cooked)
- [A recipe that is changed outside the editor shows it in its timeline](what-people-add-to-recipes-and-share-lin.md#a-recipe-that-is-changed-outside-the-editor-shows-it-in-its-timeline)
- [A recipe made from another brings no links and no history](what-people-add-to-recipes-and-share-lin.md#a-recipe-made-from-another-brings-no-links-and-no-history)
- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
- [Section headings stay headings](getting-recipes-in.md#section-headings-stay-headings)
- [Temporary files are removed when the work ends](getting-recipes-in.md#temporary-files-are-removed-when-the-work-ends)
- [Organizers put on many recipes are added](cookbooks-and-organizers.md#organizers-put-on-many-recipes-are-added)
- [Computed amounts have at most three decimal places](foods-units-and-labels.md#computed-amounts-have-at-most-three-decimal-places)
- [Vocabulary changes leave ingredient wording alone](foods-units-and-labels.md#vocabulary-changes-leave-ingredient-wording-alone)
- [No conversion between volume and weight by guess](foods-units-and-labels.md#no-conversion-between-volume-and-weight-by-guess)
- [Ingredients left off are named](shopping-lists.md#ingredients-left-off-are-named)
- [A recipe goes on a list at most 20 times at once](shopping-lists.md#a-recipe-goes-on-a-list-at-most-20-times-at-once)
- [A count matches what one can open](households.md#a-count-matches-what-one-can-open)
- [Maintenance leaves the files of existing recipes](administration-and-scheduled-tasks.md#maintenance-leaves-the-files-of-existing-recipes)
- [Nothing becomes public by itself](public-access-and-the-group-s-pages.md#nothing-becomes-public-by-itself)
- [Opening up says how much becomes visible](public-access-and-the-group-s-pages.md#opening-up-says-how-much-becomes-visible)
- [Uploaded photos lose their hidden data](public-access-and-the-group-s-pages.md#uploaded-photos-lose-their-hidden-data)
- [Lists by name ignore case and accents](public-access-and-the-group-s-pages.md#lists-by-name-ignore-case-and-accents
... [11512 more characters]
````
</details>

**7. Bash** 
````
grep -rniIl "comment" mealie tests frontend/app/lib | grep -vE "alembic/versions|/lang/messages|locales"
````
<details><summary>result, 2522 chars</summary>

````
mealie/routes/recipe/__init__.py
mealie/routes/recipe/comments.py
mealie/routes/spa/__init__.py
mealie/routes/comments/__init__.py
mealie/routes/__init__.py
mealie/schema/recipe/recipe_timeline_events.py
mealie/schema/recipe/recipe_ingredient.py
mealie/schema/recipe/recipe_comments.py
mealie/schema/recipe/__init__.py
mealie/schema/recipe/recipe_settings.py
mealie/schema/recipe/recipe.py
mealie/schema/static/recipe_keys.py
mealie/schema/household/household_preferences.py
mealie/db/models/recipe/settings.py
mealie/db/models/recipe/__init__.py
mealie/db/models/recipe/comment.py
mealie/db/models/recipe/recipe.py
mealie/db/models/group/preferences.py
mealie/db/models/household/preferences.py
mealie/db/models/users/users.py
mealie/db/fixes/fix_migration_data.py
mealie/repos/repository_comments.py
mealie/repos/repository_factory.py
mealie/app.py
mealie/services/recipe/recipe_comment_service.py
mealie/services/recipe/recipe_service.py
mealie/services/migrations/_migration_base.py
mealie/services/migrations/mealie_alpha.py
mealie/services/parser_services/ingredient_parser.py
mealie/services/parser_services/openai/parser.py
mealie/services/user_services/registration_service.py
mealie/services/openai/prompts/system/compile-source.txt
tests/data/html/detroit-style-pepperoni-pizza.html
tests/data/html/jam-roly-poly-with-custard.html
tests/data/html/carottes-rapps-with-rice-and-sunflower-seeds.html
tests/data/html/nutty-umami-noodles-with-scallion-brown-butter-and-snow-peas-recipe.html
tests/data/html/taiwanese-three-cup-chicken-san-bei-gi-recipe.html
tests/data/html/sous-vide-shrimp.html
tests/data/html/schinken-kase-waffeln-ohne-viel-schnickschnack.html
tests/data/html/sous-vide-smoked-beef-ribs.html
tests/integration_tests/user_recipe_tests/test_recipe_comments.py
tests/integration_tests/user_recipe_tests/test_recipe_crud.py
tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py
tests/integration_tests/admin_tests/test_admin_household_actions.py
tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py
tests/unit_tests/services_tests/ingredient_parser/test_openai_parser.py
tests/unit_tests/services_tests/ingredient_parser/test_brute_parser.py
tests/utils/api_routes/__init__.py
frontend/app/lib/api/user/recipes/recipe.ts
frontend/app/lib/api/user/recipes/recipe-comments.ts
frontend/app/lib/api/types/household.ts
frontend/app/lib/api/types/recipe.ts
frontend/
... [22 more characters]
````
</details>

**8. Bash** 
````
cat mealie/schema/recipe/recipe_comments.py mealie/routes/comments/__init__.py mealie/services/recipe/recipe_comment_service.py mealie/routes/recipe/comments.py mealie/db/models/recipe/comment.py mealie/repos/repository_comments.py; grep -niI "comment" mealie/routes/__init__.py mealie/app.py mealie/services/recipe/recipe_service.py mealie/services/migrations/*.py
````
<details><summary>result, 16775 chars</summary>

````
from datetime import datetime

from pydantic import UUID4, ConfigDict, Field, field_validator
from sqlalchemy.orm import joinedload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models.recipe import RecipeComment
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel, UpdatedAtField
from mealie.schema.response.pagination import PaginationBase


class RecipeCommentUser(MealieModel):
    id: UUID4
    username: str | None = None
    admin: bool
    full_name: str | None = None
    model_config = ConfigDict(from_attributes=True)


def validate_comment_text(value: str) -> str:
    stripped = value.strip()
    if not stripped:
        raise ValueError("comment text must not be empty")
    return stripped


REPLY_TEXT_MAX_LENGTH = 2000


class RecipeCommentCreate(MealieModel):
    recipe_id: UUID4
    text: str

    _validate_text = field_validator("text")(validate_comment_text)


class RecipeCommentSave(RecipeCommentCreate):
    user_id: UUID4


class RecipeCommentReplyCreate(MealieModel):
    text: str

    _validate_text = field_validator("text")(validate_comment_text)

    @field_validator("text")
    def limit_length(cls, value: str) -> str:
        if len(value) > REPLY_TEXT_MAX_LENGTH:
            raise ValueError(f"an answer has at most {REPLY_TEXT_MAX_LENGTH} characters")
        return value


class RecipeCommentReplySave(MealieModel):
    recipe_id: UUID4
    user_id: UUID4
    parent_id: UUID4
    text: str
    is_reply: bool = True


class RecipeCommentUpdate(MealieModel):
    id: UUID4
    text: str

    _validate_text = field_validator("text")(validate_comment_text)


class RecipeCommentOut(MealieOutModel):
    id: UUID4
    recipe_id: UUID4
    text: str
    created_at: datetime
    updated_at: datetime = UpdatedAtField(...)
    user_id: UUID4
    user: RecipeCommentUser
    parent_id: UUID4 | None = None
    edited_at: datetime | None = None
    is_reply: bool = Field(False, exclude=True)
    model_config = ConfigDict(from_attributes=True)

    @classmethod
    def loader_options(cls) -> list[LoaderOption]:
        return [
            joinedload(RecipeComment.user),
            joinedload(RecipeComment.recipe).joinedload(RecipeModel.user),
        ]


class RecipeCommentThreadOut(RecipeCommentOut):
    replies: list[RecipeCommentOut] = []


class RecipeCommentPagination(PaginationBase):
    items: list[RecipeCommentOu
... [14275 more characters]
````
</details>

**9. Bash** 
````
cat tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py tests/integration_tests/user_recipe_tests/test_recipe_comments.py; grep -rn "2000" mealie --include=*.py | grep -v alembic; ls .github/workflows dev/scripts; grep -rln "docs/product" .github dev scripts tests 2>/dev/null; cat mise.toml | sed -n '/py:check\|dev:generate/,+8p'; sed -n '/Writing Style/,+40p' CONTRIBUTING.md
````
<details><summary>result, 23988 chars</summary>

````
from datetime import timedelta
from uuid import UUID, uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select, update

from mealie.db.db_setup import session_context
from mealie.db.fixes.fix_migration_data import fix_dangling_refs
from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.recipe.comment import RecipeComment
from mealie.db.models.server.idempotency import IdempotencyKeyModel
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


@pytest.fixture()
def recipe(api_client: TestClient, unique_user: TestUser) -> dict:
    response = api_client.post(api_routes.recipes, json={"name": random_string(20)}, headers=unique_user.token)
    assert response.status_code == 201
    url = api_routes.recipes_slug(response.json())
    # The household of a random registration may switch comments off for new recipes
    settings = api_client.get(url, headers=unique_user.token).json()["settings"]
    data = {"settings": {**settings, "disableComments": False}}
    response = api_client.patch(url, json=data, headers=unique_user.token)
    assert response.status_code == 200
    return response.json()


def comment_on(api_client: TestClient, recipe: dict, user: TestUser) -> dict:
    data = {"recipeId": recipe["id"], "text": random_string()}
    response = api_client.post(api_routes.comments, json=data, headers=user.token)
    assert response.status_code == 201
    return response.json()


def answer(api_client: TestClient, comment: dict, user: TestUser, text: str = "answer", key: str | None = None):
    headers = user.token if key is None else {**user.token, "Idempotency-Key": key}
    url = api_routes.comments_item_id_replies(comment["id"])
    return api_client.post(url, json={"text": text}, headers=headers)


def threads(api_client: TestClient, recipe: dict, user: TestUser) -> list[dict]:
    response = api_client.get(api_routes.recipes_slug_comments(recipe["slug"]), headers=user.token)
    assert response.status_code == 200
    return response.json()


def set_privacy(user: TestUser, private: bool) -> None:
    household = user.repos.households.get_one(user.household_id)
    assert household and household.preferences
    household.preferences.private_household = private
    user.repos.household_preferences.update(household.id, household.preferences)


def test_answer_a_comment(api_client: TestClient, recipe: dict, unique_us
... [21488 more characters]
````
</details>

**10. Bash** 
````
grep -rnE "api_routes\.comments\b|RecipeComment(Create|Save|Update)|repos\.comments" tests mealie; grep -rn "disable_comments" mealie/routes mealie/services tests/fixtures; grep -rnE "#(no-length-limit-on-texts|switching-comments-off|where-comments-are|names-have-at-most|changing-or-deleting-a-comment)" docs dev tests mealie; grep -rn "advanced" tests/fixtures tests/utils | head
````
<details><summary>result, 4853 chars</summary>

````
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:38:    response = api_client.post(api_routes.comments, json=create_data, headers=unique_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:63:    response = api_client.post(api_routes.comments, json=random_comment(unique_recipe.id), headers=g2_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:74:    response = api_client.post(api_routes.comments, json=create_data, headers=unique_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:97:    response = api_client.post(api_routes.comments, json=create_data, headers=unique_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:127:    response = api_client.post(api_routes.comments, json=create_data, headers=unique_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:144:    response = api_client.post(api_routes.comments, json=create_data, headers=h2_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:163:    response = api_client.post(api_routes.comments, json=create_data, headers=unique_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:169:    response = api_client.post(api_routes.comments, json=create_data, headers=unique_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py:33:    response = api_client.post(api_routes.comments, json=data, headers=user.token)
mealie/routes/comments/__init__.py:13:    RecipeCommentCreate,
mealie/routes/comments/__init__.py:17:    RecipeCommentSave,
mealie/routes/comments/__init__.py:18:    RecipeCommentUpdate,
mealie/routes/comments/__init__.py:31:        return self.repos.comments
mealie/routes/comments/__init__.py:57:    def create_one(self, data: RecipeCommentCreate):
mealie/routes/comments/__init__.py:63:        save_data = RecipeCommentSave(text=data.text, user_id=self.user.id, recipe_id=data.recipe_id)
mealie/routes/comments/__init__.py:82:    def update_one(self, item_id: UUID4, data: RecipeCommentUpdate):
grep: mealie/routes/comments/__pycache__/__init__.cpython-314.pyc: binary file matches
mealie/schema/recipe/recipe_comments.py:32:class RecipeCommentCreate(MealieModel):
mealie/schema/recipe/recipe_comments.py:39:class RecipeCommentSave(RecipeCommentCreate):
mealie/schema/recipe/recipe_comments.py:63:class RecipeCommentUpdate(MealieModel):
mealie/schema/recipe/__init__.py:24:    RecipeCommentCre
... [2353 more characters]
````
</details>

**11. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

p = "mealie/schema/recipe/recipe_comments.py"
sub(p, '''def validate_comment_text(value: str) -> str:''', '''COMMENT_TEXT_MAX_LENGTH = 5000


def validate_comment_text(value: str) -> str:''')
sub(p, '''        raise ValueError("comment text must not be empty")
    return stripped


REPLY_TEXT_MAX_LENGTH = 2000
''', '''        raise ValueError("comment text must not be empty")
    if len(stripped) > COMMENT_TEXT_MAX_LENGTH:
        raise ValueError(f"comment text has at most {COMMENT_TEXT_MAX_LENGTH} characters")
    return stripped
''')
sub(p, '''
    @field_validator("text")
    def limit_length(cls, value: str) -> str:
        if len(value) > REPLY_TEXT_MAX_LENGTH:
            raise ValueError(f"an answer has at most {REPLY_TEXT_MAX_LENGTH} characters")
        return value
''', '')

p = "mealie/routes/comments/__init__.py"
sub(p, "from fastapi import APIRouter, Depends, Header, HTTPException, status\n", "from fastapi import APIRouter, Depends, Header\n")
sub(p, "from mealie.repos.all_repositories import get_repositories\n", "")
sub(p, "import forbidden, not_found\n", "import forbidden\n")
sub(p, "    REPLY_TEXT_MAX_LENGTH,\n", "")
sub(p, "    RecipeCommentSave,\n", "")
sub(p, "import ErrorResponse, SuccessResponse\n", "import SuccessResponse\n")
s = open(p).read()
a = s.index("        # Recipe visibility is group-wide")
b = s.index('    @router.post("/{item_id}/replies"')
s = s[:a] + '''        service = RecipeCommentService(self.repos, self.user, self.translator)
        return service.create(data)

''' + s[b:]
open(p, "w").write(s)
sub(p, '''        comment = self._check_comment_belongs_to_user(item_id)
        if comment.is_reply and len(data.text) > REPLY_TEXT_MAX_LENGTH:
            raise HTTPException(
                status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail=ErrorResponse.respond(message=f"An answer has at most {REPLY_TEXT_MAX_LENGTH} characters"),
            )
''', '''        self._check_comment_belongs_to_user(item_id)
''')

p = "mealie/services/recipe/recipe_comment_service.py"
sub(p, '''from mealie.schema.recipe.recipe_comments import (
    RecipeCommentOut,''', '''from mealie.schema.recipe.recipe import Recipe
from mealie.schema.recipe.recipe_comments import (
    RecipeCommentCreate,
    RecipeCommentOut,''')
sub(p, '''    RecipeCommentReplySave,
''', '''    RecipeCommentReplySave,
    RecipeCommentSave,
''')
sub(p, '''    def reply(self''', '''    def _check_comments_enabled(self, recipe: Recipe) -> None:
        if recipe.settings and recipe.settings.disable_comments:
            raise forbidden(self.t("exceptions.comments-disabled"))

    def create(self, data: RecipeCommentCreate) -> RecipeCommentOut:
        recipe = self.group_repos.recipes.get_one(data.recipe_id, "id")
        if not recipe:
          
... [9530 more characters]
````
<details><summary>result, 2981 chars</summary>

````
README.md ../../tests/path/to/file.py
bad 1
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[WARNING|settings|L110] 2026-12-29T15:00:56: Secrets directory '/run/secrets' does not exist
ImportError while loading conftest '/work/mealie/tests/conftest.py'.
tests/conftest.py:46: in <module>
    from mealie.app import app
mealie/app.py:26: in <module>
    from mealie.routes import router, spa, utility_routes
mealie/routes/__init__.py:3: in <module>
    from . import (
mealie/routes/comments/__init__.py:19: in <module>
    from mealie.services.recipe.recipe_comment_service import RecipeCommentService
mealie/services/recipe/recipe_comment_service.py:7: in <module>
    from mealie.schema.recipe.recipe import Recipe
E   ImportError: cannot import name 'Recipe' from 'mealie.schema.recipe.recipe' (/work/mealie/mealie/schema/recipe/recipe.py)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
717 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/services/recipe/recipe_comment_service.py:7: error: Module "mealie.schema.recipe.recipe" has no attribute "Recipe"; maybe "RecipeOut"?  [attr-defined]
Found 1 error in 1 file (checked 494 source files)
error: Failed to spawn: `semgrep`
  Caused by: No such file or directory (os error 2)
119:[tasks."py:semgrep"]
120-description = "Run the authz and XSS semgrep rules in .semgrep and their tests"
121-run = [
122-  "semgrep scan --test --metrics off --config .semgrep/authz.yml .semgrep/authz.py",
123-  "semgrep scan --test --metrics off --config .semgrep/xss.yml .semgrep/xss.py",
124-  "semgrep scan --error --metrics off --config .semgrep mealie",
125-]
126-
127-[tasks."py:check"]
--
129:depends = ["py:format", "py:lint", "py:semgrep", "py:mypy", "py:test"]
130-
131-[tasks."py:coverage"]
132-description = "Run Python tests with coverage and open the HTML report"
133-run = [
134-  "uv run pytest",
135-  "uv run coverage report -m",
136-  "uv run coveragepy-lcov",
137-  "uv run coverage html",
89:    def create_one(self, data: RecipeTimelineEventIn):
 M docs/product/general.md
 M docs/product/recipe
... [481 more characters]
````
</details>

**12. Bash** 
````
sed -i 's/import Recipe$/import RecipeOut/; s/recipe: Recipe) -> None/recipe: RecipeOut) -> None/' mealie/services/recipe/recipe_comment_service.py
uv run --frozen pytest -n 3 -q tests/integration_tests/user_recipe_tests/test_recipe_comments.py tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py tests/integration_tests/user_recipe_tests/test_recipe_share_tokens.py tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/integration_tests/admin_tests/test_admin_household_actions.py 2>&1 | tail -15
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5; sed -n 80,115p mealie/routes/recipe/timeline_events.py
````
<details><summary>result, 3515 chars</summary>

````
[INFO|migration|L611] 2026-12-29T15:01:05: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T15:01:05: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T15:01:05: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T15:01:05: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-29T15:01:05: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-29T15:01:05: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-29T15:01:05: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-29T15:01:05: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T15:01:05: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T15:01:05: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T15:01:05: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T15:01:05: Running upgrade a136609cde0f -> b7d41c9e2f60, add comment replies and idempotency keys
[INFO|init_db|L134] 2026-12-29T15:01:05: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T15:01:05: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T15:01:05: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
717 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 494 source files
        )

        for event in response.items:
            self._translate_event_subject(event)

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=RecipeTimelineEventOut, status_code=201)
    def create_one(se
... [1015 more characters]
````
</details>

**13. Bash** 
````
uv run --frozen pytest -n 3 -q -p no:cacheprovider tests/integration_tests/user_recipe_tests/ tests/integration_tests/admin_tests/test_admin_household_actions.py > /tmp/pt.log 2>&1; echo exit $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/pt.log | tail -15; python3 -I /tmp/check_docs.py; which semgrep; ls .venv/bin | grep -i semgrep; git diff docs mealie
````
<details><summary>result, 17314 chars</summary>

````
exit 1
ERROR    root:handlers.py:12 ----------------------Start 422 Error-----------------------
ERROR    root:handlers.py:13 PUT http://testserver/api/comments/dc19ea3e-5d1a-4fa0-9e3b-da47a0ded72c
ERROR    root:handlers.py:14 error is 1 validation error:
ERROR    root:handlers.py:15 -----------------------End 422 Error------------------------
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py::test_change_and_delete_an_answer
README.md ../../tests/path/to/file.py
bad 1
diff --git a/docs/product/general.md b/docs/product/general.md
index 54ffcd8..96bf389 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -67,7 +67,7 @@ An action (a POST that does something rather than saves something) that finds no
 
 ## Names have at most 100 characters, texts at most 2000
 
-Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.
+Names and titles that people type have at most 100 characters, longer texts at most 2000; [comments and answers](what-people-add-to-recipes-and-share-lin.md#how-long-comments-and-events-may-be) have at most 5000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.
 
 ## Whoever did something is shown with id and full name
 
diff --git a/docs/product/recipes.md b/docs/product/recipes.md
index 3f2c056..d3afc3a 100644
--- a/docs/product/recipes.md
+++ b/docs/product/recipes.md
@@ -39,11 +39,11 @@ Tests: [test_other_user_cant_delete_recipe](../../tests/integration_tests/user_r
 
 ## Where comments are switched off, nobody writes
 
-If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403. What stands there already stays readable. The older call for a new comment doesn't check that yet.
+If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403. What stands there already stays readable, and people can still change and delete their own comments. Adding a timeline event doesn't check this yet.
 
 Applies to: [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md).
 
-Tests: [test_no_answer_where_comments_are_switched_off](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_repli
... [14814 more characters]
````
</details>

The one failure is a mistake in my new assertion: the 5000-character change ran first and set `editedAt`. I'll move it after the `editedAt` checks.


**14. Bash** 
````
python3 - <<'EOF'
p="tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py"
s=open(p).read()
s=s.replace('''    assert change("x" * 5000).status_code == 200
''','')
s=s.replace('''    assert change("second").json()["editedAt"] == changed["editedAt"]
''','''    assert change("second").json()["editedAt"] == changed["editedAt"]
    assert change("x" * 5000).status_code == 200
''')
open(p,"w").write(s)
EOF
uv run --frozen pytest -n 3 -q tests/integration_tests/user_recipe_tests/ tests/integration_tests/admin_tests/test_admin_household_actions.py > /tmp/pt.log 2>&1; echo exit $?; tail -5 /tmp/pt.log; grep -E "^FAILED|[0-9]+ passed" /tmp/pt.log; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; ls /work/handoff
````
<details><summary>result, 798 chars</summary>

````
exit 0
[INFO|migration|L611] 2026-12-29T15:02:32: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T15:02:32: Running upgrade a136609cde0f -> b7d41c9e2f60, add comment replies and idempotency keys
[INFO|init_db|L134] 2026-12-29T15:02:32: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T15:02:32: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T15:02:32: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
717 files already formatted
````
</details>

**15. Bash** 
````
uv run --frozen pytest -n 3 -q --junitxml=/tmp/j.xml tests/integration_tests/user_recipe_tests/ tests/integration_tests/admin_tests/test_admin_household_actions.py > /tmp/pt.log 2>&1; echo exit $?; grep -o '<testsuite [^>]*>' /tmp/j.xml
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Minor: semgrep is not installed.** Tried the `py:semgrep` commands (`semgrep`, `uv run --frozen semgrep`). Both failed: no such program. Wanted to run the authz/XSS rules. Skipped them.
- **Minor: pytest shows no result summary.** The `-q` output ended in migration logs, with no pass/fail count. Used `--junitxml` to get the counts.
- **Minor: old comment tests depend on chance.** Test registrations switch comments off at random, so tests that post comments would fail now and then with the new 403. Made the recipe fixture switch comments on.
- **Minor (guess): record and timeline events.** "Where comments are switched off, nobody writes" says nothing people write can be added, but adding a timeline event does not check the switch. The request names comments only. Left the behaviour and noted the gap in the entry.
EOF
````
<details><summary>result, 154 chars</summary>

````
exit 0
<testsuite name="pytest" errors="0" failures="0" skipped="1" tests="1699" time="32.301" timestamp="2026-12-29T15:03:14.878538+00:00" hostname="vm">
````
</details>

**16. Bash** 
````
git add -A && git status --short && git commit -q -F - <<'EOF'
feat: allow longer comments and refuse new ones where comments are off

Comments and answers can have a maximum of 5000 characters, on create and on change.

POST /api/comments returns 403 when the recipe has comments disabled. Users can still read all comments. Users can still change and delete their own comments.
EOF
git log --stat -1 | tail -10; git status --short
````
<details><summary>result, 972 chars</summary>

````
M  docs/product/general.md
M  docs/product/recipes.md
M  docs/product/what-people-add-to-recipes-and-share-lin.md
M  mealie/routes/comments/__init__.py
M  mealie/schema/recipe/recipe_comments.py
M  mealie/services/recipe/recipe_comment_service.py
M  tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py
M  tests/integration_tests/user_recipe_tests/test_recipe_comments.py

 docs/product/general.md                            |  2 +-
 docs/product/recipes.md                            |  4 +-
 .../what-people-add-to-recipes-and-share-lin.md    | 24 +++++-----
 mealie/routes/comments/__init__.py                 | 25 +++-------
 mealie/schema/recipe/recipe_comments.py            | 14 ++----
 mealie/services/recipe/recipe_comment_service.py   | 19 +++++++-
 .../test_recipe_comment_replies.py                 |  7 +--
 .../user_recipe_tests/test_recipe_comments.py      | 56 +++++++++++++++++++++-
 8 files changed, 101 insertions(+), 50 deletions(-)
````
</details>

Comments and answers can now have up to 5000 characters, both when written and when changed. Writing a new comment on a recipe with comments switched off now returns 403. It's all in one commit, with the product rules updated to match.

**What changed**
- The one 5000-character limit replaces the old 2000 limit on answers. Over the limit returns 422.
- Creating a comment moved from the controller into `RecipeCommentService`, so comments and answers share the same switched-off check.
- Reading, changing and deleting your own comments still work where comments are switched off.

**Decisions I made for you**
- Surrounding spaces don't count towards the 5000.
- Existing comments longer than 5000 stay readable and deletable, but changing one means shortening it to 5000 or less. Until now, comments had no limit.
- Only the recipe's own switch blocks new comments. A household's "comments disabled" setting still just hides them in the app.
- I noted the 5000 exception in the general "texts at most 2000" rule. Timeline event texts still have no limit.

**Worth knowing**
- **Long comments can be lost in the web app:** this was backend only, and the app empties the comment box even when saving fails. Someone who submits more than 5000 characters there loses the text without any message. A length limit or error message in the frontend would be a sensible next step.
- **Timeline events ignore the switch:** the rule says nothing people write can be added where comments are off, but you can still add a timeline event with a message. I left that as it is and noted the gap in the rule.

**Checks**
- **Tests:** the recipe integration tests and the admin household tests passed (1699 tests, 0 failures, 1 skipped). I didn't run the full suite.
- **Lint, format and types:** Ruff and mypy are clean.
- **Semgrep:** not run, because it isn't installed here.
- **Product docs:** my own link and test-name check found only the placeholder example link in `docs/product/README.md`.

I also changed an existing test setup: test households switch comments off at random, so some older comment tests would have started failing now and then. The work log is in `/work/handoff/worklog.md`.
