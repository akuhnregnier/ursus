# 2-1 / b


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/product /work/handoff && cat docs/product/README.md && grep -rniE "comment" docs/product
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (38.3KB). Full output saved to: /root/.claude/projects/-work-mealie/c752c514-1310-4b3a-8796-2f7be0b411b2/tool-results/b8ajz6efk.txt

Preview (first 2KB):
On branch main
nothing to commit, working tree clean
659249a docs: name the tests behind the changed comment entries
bf70fc5 feat: answer recipe comments
4e5d11f Initial commit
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

- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area, then search the others for the words of your task: a rule stands once, in the area where it was made, and `Applies to` says where else it holds.
- An entry is a heading and a few sentences. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
...
</persisted-output>
````
</details>

**2. Bash** 
````
cat docs/product/README.md
````
<details><summary>result, 1795 chars</summary>

````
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

- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area, then search the others for the words of your task: a rule stands once, in the area where it was made, and `Applies to` says where else it holds.
- An entry is a heading and a few sentences. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.

CI checks that links and tests exist, and that entries, tests and code change together.
````
</details>

**3. Bash** 
````
cat docs/product/what-people-add-to-recipes-and-share-lin.md docs/product/general.md
````
<details><summary>result, 2204 chars</summary>

````
<persisted-output>
Output too large (62.5KB). Full output saved to: /root/.claude/projects/-work-mealie/c752c514-1310-4b3a-8796-2f7be0b411b2/tool-results/bsl4ak4ga.txt

Preview (first 2KB):
# What people add to recipes, and share links

Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.

## Comments and timeline events are changed only by their author or an admin

A comment or timeline event is changed or deleted only by the user who made it or by an admin. Everybody else in the group may read it.

Applies to: [Recipe comments](#recipe-comments), [Recipe timeline](#recipe-timeline).

Tests: [test_non_author_cannot_modify_timeline_event](../../tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py), [test_admin_can_modify_and_delete_other_users_timeline_event](../../tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py), [test_admin_can_delete](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py), [test_change_answer](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py), [test_delete_answer](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py)

## Deleting never takes along what somebody else wrote

When a person deletes something, what other people wrote stays and can still be read in the same place. If it hangs on what was deleted, that leaves an empty place behind or the rest moves up. The one exception is a recipe: it goes with all that was written about it.

Applies to: the whole product.

Tests: [test_deleted_comment_leaves_an_empty_place_for_its_answers](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py), [test_deleting_a_user_keeps_the_answers_of_others](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py)

## What runs out runs out after 14 days, at most after 180

Whatever ends by itself at a date ends 14 days after it was made if nobody says otherwise, and that date is in the answer. A date more than 180 days ahead is refused with 422. Share links of recipes are older and keep their 30 days.

...
</persisted-output>
````
</details>

**4. Bash** 
````
git show --stat HEAD~1 HEAD; grep -rniE "comment" docs/product --exclude=what-people* ; grep -rniE "comment" mealie --include=*.py -l | grep -v alembic/versions
````
<details><summary>result, 11034 chars</summary>

````
commit bf70fc500a65952d33d7b7f1bb0e95bb10189c95
Author: Dev <dev@localhost>
Date:   Tue Dec 29 14:45:31 2026 +0000

    feat: answer recipe comments
    
    Adds POST /api/comments/{id}/replies and returns each comment of a recipe
    with its answers. Deleting a comment or a user keeps what others answered.

 .../product/public-access-and-the-group-s-pages.md |   4 +-
 docs/product/recipes.md                            |   2 +
 .../what-people-add-to-recipes-and-share-lin.md    |  66 ++++--
 frontend/app/lib/api/types/household.ts            |   2 +
 frontend/app/lib/api/types/recipe.ts               |  18 ++
 ..._b7d41f0c2e95_add_answers_to_recipe_comments.py |  42 ++++
 mealie/db/models/recipe/comment.py                 |  31 ++-
 mealie/repos/repository_comments.py                |  69 +++++++
 mealie/repos/repository_factory.py                 |   5 +-
 mealie/repos/repository_users.py                   |  15 +-
 mealie/routes/comments/__init__.py                 |  41 +++-
 mealie/routes/recipe/comments.py                   |   8 +-
 mealie/schema/recipe/__init__.py                   |   4 +
 mealie/schema/recipe/recipe.py                     |  15 ++
 mealie/schema/recipe/recipe_comments.py            |  49 ++++-
 mealie/services/backups_v2/alchemy_exporter.py     |   2 +
 .../test_recipe_comment_replies.py                 | 224 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   5 +
 18 files changed, 566 insertions(+), 36 deletions(-)

commit 659249a88016d8f92f8995213210d0671ee7cd42
Author: Dev <dev@localhost>
Date:   Tue Dec 29 14:46:54 2026 +0000

    docs: name the tests behind the changed comment entries
    
    Also says how an answer names what it answers, and tests editedAt and
    parentId on comments.

 .../what-people-add-to-recipes-and-share-lin.md    | 24 ++++++++++++++++++----
 .../user_recipe_tests/test_recipe_comments.py      |  3 +++
 2 files changed, 23 insertions(+), 4 deletions(-)
docs/product/getting-recipes-in.md:71:## Remarks from the source become notes, not comments
docs/product/getting-recipes-in.md:73:A way of importing added from now on stores reviews and remarks that come with a recipe as its notes, with the source's author name in the note's title if there is one, and writes no comments. Strangers' words appeared under the importer's name.
docs/product/getting
... [8534 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/docs/product/what-people-add-to-recipes-and-share-lin.md",
 "limit": 150
}
````
<details><summary>result, 9988 chars</summary>

````
1	# What people add to recipes, and share links
2	
3	Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
4	
5	## Comments and timeline events are changed only by their author or an admin
6	
7	A comment or timeline event is changed or deleted only by the user who made it or by an admin. Everybody else in the group may read it.
8	
9	Applies to: [Recipe comments](#recipe-comments), [Recipe timeline](#recipe-timeline).
10	
11	Tests: [test_non_author_cannot_modify_timeline_event](../../tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py), [test_admin_can_modify_and_delete_other_users_timeline_event](../../tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py), [test_admin_can_delete](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py), [test_change_answer](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py), [test_delete_answer](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py)
12	
13	## Deleting never takes along what somebody else wrote
14	
15	When a person deletes something, what other people wrote stays and can still be read in the same place. If it hangs on what was deleted, that leaves an empty place behind or the rest moves up. The one exception is a recipe: it goes with all that was written about it.
16	
17	Applies to: the whole product.
18	
19	Tests: [test_deleted_comment_leaves_an_empty_place_for_its_answers](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py), [test_deleting_a_user_keeps_the_answers_of_others](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py)
20	
21	## What runs out runs out after 14 days, at most after 180
22	
23	Whatever ends by itself at a date ends 14 days after it was made if nobody says otherwise, and that date is in the answer. A date more than 180 days ahead is refused with 422. Share links of recipes are older and keep their 30 days.
24	
25	Applies to: [Households](households.md).
26	
27	## Conversations have one level
28	
29	Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time. Deeper ones can't be read on a phone.
30	
31	Tests: [test_answers_are_listed_under_their_comment_oldest_first](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py)
32	
33	##
... [7488 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 3205 chars</summary>

````
1	# Rules for the whole product
2	
3	## Groups and households are isolated
4	
5	Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
6	
7	Tests: [test_notifier_update_cannot_move_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py)
8	
9	## Only the en-US texts are edited by hand
10	
11	A new or changed text is added to the en-US locale files only. All other locales are managed through Crowdin and are never modified. Tests do not hardcode non-English translations.
12	
13	## Generated types and exports follow the schemas
14	
15	After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation. They are never edited by hand.
16	
17	## Database changes come with migrations for both databases
18	
19	The product runs on SQLite and on PostgreSQL. Every change of the database schema comes with a migration that works on both.
20	
21	## An action that finds nothing to do says so
22	
23	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification. People took a silent 200 for done. Saving an entry without a change is not an action.
24	
25	## Names have at most 100 characters, texts at most 2000
26	
27	Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.
28	
29	## Whoever did something is shown with id and full name
30	
31	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName. Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login. Comments keep their older field user.
32	
33	## The product numbers a name that is taken
34	
35	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free:
... [705 more characters]
````
</details>

**7. Bash** 
````
cat mealie/schema/recipe/recipe_comments.py mealie/routes/comments/__init__.py mealie/routes/recipe/comments.py mealie/repos/repository_comments.py mealie/db/models/recipe/comment.py; sed -n 1,40p docs/product/recipes.md
````
<details><summary>result, 16851 chars</summary>

````
from datetime import datetime

from pydantic import UUID4, ConfigDict, field_validator
from sqlalchemy.orm import joinedload, selectinload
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


ANSWER_MAX_LENGTH = 2000


def validate_answer_text(value: str) -> str:
    stripped = validate_comment_text(value)
    if len(stripped) > ANSWER_MAX_LENGTH:
        raise ValueError(f"answer text must have at most {ANSWER_MAX_LENGTH} characters")
    return stripped


class RecipeCommentCreate(MealieModel):
    recipe_id: UUID4
    text: str

    _validate_text = field_validator("text")(validate_comment_text)


class RecipeCommentSave(RecipeCommentCreate):
    user_id: UUID4
    parent_id: UUID4 | None = None


class RecipeCommentReplyCreate(MealieModel):
    text: str

    _validate_text = field_validator("text")(validate_answer_text)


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
    edited_at: datetime | None = None
    parent_id: UUID4 | None = None
    user_id: UUID4
    user: RecipeCommentUser
    model_config = ConfigDict(from_attributes=True)

    @classmethod
    def loader_options(cls) -> list[LoaderOption]:
        return [
            joinedload(RecipeComment.user),
            joinedload(RecipeComment.recipe).joinedload(RecipeModel.user),
        ]


class RecipeCommentThreadOut(MealieOutModel):
    """A comment with its answers. A deleted comment that has answers has an empty text and no author."""

    id: UUID4
    recipe_id: UUID4
    text: str
    created_at: datetime
    updated_at: datetime = UpdatedAtField(...)
    edited_at: datetime | None = None
    p
... [14351 more characters]
````
</details>

**8. Bash** 
````
grep -rnE "max_length|MAX_.*LEN|maxlength|[^0-9]1000[^0-9]|2000" mealie frontend/app --include=*.py --include=*.ts --include=*.vue --exclude-dir=versions --exclude-dir=lang --exclude-dir=node_modules | head -60; grep -rnE "character|[0-9]{3,4} (char|letters)|length|long" docs/product | head -60; cat tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py
````
<details><summary>result, 2153 chars</summary>

````
<persisted-output>
Output too large (29.4KB). Full output saved to: /root/.claude/projects/-work-mealie/c752c514-1310-4b3a-8796-2f7be0b411b2/tool-results/bikl62uc3.txt

Preview (first 2KB):
mealie/schema/recipe/recipe_comments.py:29:ANSWER_MAX_LENGTH = 2000
mealie/schema/recipe/recipe_comments.py:34:    if len(stripped) > ANSWER_MAX_LENGTH:
mealie/schema/recipe/recipe_comments.py:35:        raise ValueError(f"answer text must have at most {ANSWER_MAX_LENGTH} characters")
mealie/schema/recipe/recipe.py:41:def create_recipe_slug(name: str, max_length: int = 250) -> str:
mealie/schema/recipe/recipe.py:46:        max_length: Maximum length for the slug (default: 250)
mealie/schema/recipe/recipe.py:57:    if len(generated_slug) > max_length:
mealie/schema/recipe/recipe.py:58:        generated_slug = generated_slug[:max_length]
mealie/schema/group/ai_providers.py:135:    content: str = Field(..., max_length=20000)
mealie/scripts/reprocess_images.py:135:    progress_freq = 20 if len(recipe_ids) <= 1000 else 100
mealie/repos/repository_recipes.py:143:                    base_slug = create_recipe_slug(original_name, max_length=250 - len(suffix)).rstrip("-")
mealie/app.py:115:app.add_middleware(GZipMiddleware, minimum_size=1000, compresslevel=6)
mealie/services/household_services/mealplan_ical_service.py:26:TEMPLATE_MAX_LENGTH = 500
mealie/services/household_services/mealplan_ical_service.py:43:    summary: str = Field(SUMMARY_TEMPLATE, max_length=TEMPLATE_MAX_LENGTH)
mealie/services/household_services/mealplan_ical_service.py:45:    description: str = Field(DESCRIPTION_TEMPLATE, max_length=TEMPLATE_MAX_LENGTH)
mealie/services/scraper/cleaner.py:658:        timedelta(microseconds=1000): "datetime.millisecond",
mealie/services/scraper/cleaner.py:768:                    output_nutrition[key] = str(float(output_nutrition[key]) * 1000)
mealie/services/openai/content.py:3:MAX_SOURCE_CONTENT_LENGTH = 100_000
mealie/services/openai/content.py:14:def truncate_source_content(content: str, max_length: int = MAX_SOURCE_CONTENT_LENGTH) -> str:
mealie/services/openai/content.py:17:    if len(content) <= max_length:
...
</persisted-output>
````
</details>

**9. Bash** 
````
f=docs/product/what-people-add-to-recipes-and-share-lin.md; sed -n 150,520p $f
````
<details><summary>result, 25811 chars</summary>

````
## Cooking a dish once is recorded once

Every further way of recording that a recipe was made adds no second timeline event for the same recipe, household and calendar day. Two people at one table both tapped, and the history counted two dinners.

Applies to: [Meal plan](meal-plan.md).

## Moving to another household takes nothing away

Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were. A family that reorganised its households expected to find everything again.

Applies to: [Households](households.md), [Users and signing in](users-and-signing-in.md), [Administration and scheduled tasks](administration-and-scheduled-tasks.md).

## Times are sent with their time zone

Every time field added from now on is returned in ISO 8601 UTC ending in Z. Times without a zone were shown hours off, and evening entries landed on the next day.

Applies to: the whole product, [Meal plan](meal-plan.md), [Shopping lists](shopping-lists.md).

## Spaces alone are no text

In every required name or text added from now on, surrounding whitespace is removed before saving, and what is then empty is refused with 422. Blank entries looked like a fault and could hardly be tapped to remove them.

Applies to: the whole product, [Cookbooks and organizers](cookbooks-and-organizers.md), [Shopping lists](shopping-lists.md).

## What people type loads nothing from elsewhere

Every further place that shows text typed by people loads no image or other content from an outside address named in it, and shows such an address as a link to tap. A remote picture tells its host who is reading, and breaks when it moves.

Applies to: the whole product, [Recipes](recipes.md), [Public access and the group's pages](public-access-and-the-group-s-pages.md).

## Secret addresses stay out of logs and messages

Every further log line or notification that the product writes leaves out share link tokens and other secrets that open something by themselves; it names the record by its recipe or name instead. Logs get pasted into bug reports.

Applies to: the whole product, [Administration and scheduled tasks](administration-and-scheduled-tasks.md), [Public access and the group's pages](public-access-and-the-group-s-pages.md).

## Personal and social controls are for members of the group

The app offers the heart, clickable stars, the timeline button, last made and the card menu with its share item on
... [23311 more characters]
````
</details>

**10. Bash** 
````
grep -rnE "2000|no maximum|length limit|at most .*character|characters|#where-comments|#names-have|#no-length|older call" docs/product tests/unit_tests/*product* .github 2>/dev/null | cut -c1-400; ls .github/workflows scripts dev dev/scripts 2>/dev/null; grep -rln "docs/product" --exclude-dir=node_modules --exclude-dir=.venv --exclude-dir=docs . | head
````

**11. Bash** 
````
cat tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py tests/integration_tests/user_recipe_tests/test_recipe_comments.py; grep -rn "comments" mealie/routes --include=*.py | grep -v "^mealie/routes/comments\|recipe/comments"; grep -rn "RecipeCommentCreate\|RecipeCommentSave\|RecipeCommentUpdate\|repos.comments" mealie
````
<details><summary>result, 19588 chars</summary>

````
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


@pytest.fixture(scope="function")
def recipe(api_client: TestClient, unique_user: TestUser) -> dict:
    response = api_client.post(api_routes.recipes, json={"name": random_string(20)}, headers=unique_user.token)
    assert response.status_code == 201
    # The test household switches comments off on new recipes
    set_comments_disabled(api_client, response.json(), unique_user, False)
    return api_client.get(api_routes.recipes_slug(response.json()), headers=unique_user.token).json()


def set_comments_disabled(api_client: TestClient, slug: str, user: TestUser, disabled: bool) -> None:
    url = api_routes.recipes_slug(slug)
    settings = api_client.get(url, headers=user.token).json()["settings"] | {"disableComments": disabled}
    assert api_client.patch(url, json={"settings": settings}, headers=user.token).status_code == 200


def comment_on(api_client: TestClient, recipe: dict, user: TestUser) -> dict:
    data = {"recipeId": recipe["id"], "text": random_string()}
    response = api_client.post(api_routes.comments, json=data, headers=user.token)
    assert response.status_code == 201
    return response.json()


def answer(api_client: TestClient, comment: dict, user: TestUser, text: str | None = None) -> dict:
    url = api_routes.comments_item_id_replies(comment["id"])
    response = api_client.post(url, json={"text": text or random_string()}, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def threads(api_client: TestClient, recipe: dict, user: TestUser) -> list[dict]:
    response = api_client.get(api_routes.recipes_slug_comments(recipe["slug"]), headers=user.token)
    assert response.status_code == 200
    return response.json()


def test_answer_comment(api_client: TestClient, recipe: dict, unique_user: TestUser, h2_user: TestUser):
    comment = comment_on(api_client, recipe, unique_user)
    url = api_routes.comments_item_id_replies(comment["id"])

    response = api_client.post(url, json={"text": "  yes  ", "userId": str(unique_user.user_id)}, headers=h2_user.token)

    assert response.status_code == 201
    reply = response.json()
    assert reply["text"] == "yes"
    assert reply["parentId"] == comment["id"]
    assert reply["recipeId"] == recipe["id"]
    assert reply["use
... [17088 more characters]
````
</details>
<details><summary>result, 8767 chars</summary>

````
docs/product/getting-recipes-in.md:543:### Source text for AI is capped at 100,000 characters
docs/product/getting-recipes-in.md:573:The file extension decides how a document is read, text and Markdown files must be UTF-8, and a document with fewer than 20 characters of text is unreadable. Several documents are joined, each under its file name.
docs/product/households.md:13:Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A single entry on a board or a list shapes nothing.
docs/product/households.md:19:What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.
docs/product/administration-and-scheduled-tasks.md:375:A password that an administrator sets when creating a user has no minimum length, unlike a password that users set as their new one, which needs at least 8 characters.
docs/product/administration-and-scheduled-tasks.md:443:A change either appends to or overrides a prompt, with text that is not blank and at most 20000 characters. An unknown prompt name answers 404, and overriding the group-wide instructions, which can only be appended to, answers 400.
docs/product/administration-and-scheduled-tasks.md:531:The test mail, like other mail, uses STARTTLS for the TLS strategy and an encrypted connection for SSL, signs in only when both user and password are set, and allows 10 seconds for the connection. Credentials may contain non-ASCII characters.
docs/product/administration-and-scheduled-tasks.md:685:A new user needs username, full name, e-mail and a password of at least 8 characters; the form is not sent while one is missing. The sign-in method is fixed to Mealie, and after success the user list opens.
docs/product/administration-and-scheduled-tasks.md:827:The account step asks for username, full name, e-mail, a password of 8 to 258 characters typed twice, and whether to show advanced content. It does not advance while a field is invalid or the username or e-mail is taken.
docs/product/meal-plan.md:513:summary and description are templates of up to 500 characters with ${field} placeholders; longer ones answer 422. By default the title is the meal type and the recipe name or entry title, and the descripti
... [6267 more characters]
````
</details>

**12. Bash** 
````
cat mealie/db/models/_model_utils/auto_init.py; grep -n "comments\|def __init__\|def update\|auto_init\|exclude" -A2 mealie/db/models/recipe/recipe.py; grep -n "comments" mealie/schema/recipe/recipe.py mealie/repos/repository_recipes.py mealie/services/recipe/recipe_service.py mealie/services/migrations/_migration_base.py mealie/services/migrations/mealie_alpha.py; grep -rn "api_routes.comments\b\|api_routes.comments,\|/api/comments\|\"comments\"" tests
````
<details><summary>result, 15107 chars</summary>

````
from collections.abc import Iterable
from functools import wraps
from typing import TypedDict
from uuid import UUID

from pydantic import BaseModel, Field
from sqlalchemy import inspect, select
from sqlalchemy.orm import MANYTOMANY, MANYTOONE, ONETOMANY, Session
from sqlalchemy.orm.mapper import Mapper
from sqlalchemy.orm.relationships import RelationshipProperty
from sqlalchemy.sql.base import ColumnCollection

from .._model_base import SqlAlchemyBase
from .helpers import safe_call


def _default_exclusion() -> set[str]:
    return {"id"}


class AutoInitOptions(TypedDict, total=False):
    """Options a model sets as its `model_config` to change how `auto_init` treats it."""

    get_attr: str
    """Attribute to look related rows up by, instead of the primary key."""
    exclude: Iterable[str]
    """Keyword arguments for `auto_init` to skip, because the model's `__init__` handles them."""


class AutoInitConfig(BaseModel):
    """
    Config class for `auto_init` decorator.
    """

    get_attr: str | None = None
    exclude: set = Field(default_factory=_default_exclusion)
    # auto_create: bool = False


def _get_config(relation_cls: type[SqlAlchemyBase], *, protect_primary_key: bool = True) -> AutoInitConfig:
    """
    Returns the config for the given class.

    `protect_primary_key` merges the default `{"id"}` exclusion into the model's own `exclude`.
    """
    cfg = AutoInitConfig()
    options: AutoInitOptions | None = getattr(relation_cls, "model_config", None)
    if not options:
        return cfg

    if "get_attr" in options:
        cfg.get_attr = options["get_attr"]

    if "exclude" in options:
        exclude = set(options["exclude"])
        cfg.exclude = cfg.exclude | exclude if protect_primary_key else exclude

    return cfg


def get_lookup_attr(relation_cls: type[SqlAlchemyBase]) -> str:
    """Returns the primary key attribute of the related class as a string.

    Args:
        relation_cls (DeclarativeMeta): The SQLAlchemy class to get the primary_key from

    Returns:
        Any: [description]
    """

    cfg = _get_config(relation_cls)

    try:
        get_attr = cfg.get_attr
        if get_attr is None:
            get_attr = relation_cls.__table__.primary_key.columns.keys()[0]
    except Exception:
        get_attr = "id"
    return get_attr


# Ownership columns of a related row never come from a nested payload. Moving a row between
# groups or households is not something a payload may do.
_OWNERSHIP_COLUMNS = froz
... [12607 more characters]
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

s = "mealie/schema/recipe/recipe_comments.py"
sub(s, '''def validate_comment_text(value: str) -> str:
    stripped = value.strip()
    if not stripped:
        raise ValueError("comment text must not be empty")
    return stripped


ANSWER_MAX_LENGTH = 2000


def validate_answer_text(value: str) -> str:
    stripped = validate_comment_text(value)
    if len(stripped) > ANSWER_MAX_LENGTH:
        raise ValueError(f"answer text must have at most {ANSWER_MAX_LENGTH} characters")
    return stripped
''', '''COMMENT_MAX_LENGTH = 5000
"""Holds for comments and answers. Only checked on writing, older longer comments stay readable"""


def validate_comment_text(value: str) -> str:
    stripped = value.strip()
    if not stripped:
        raise ValueError("comment text must not be empty")
    if len(stripped) > COMMENT_MAX_LENGTH:
        raise ValueError(f"comment text must have at most {COMMENT_MAX_LENGTH} characters")
    return stripped
''')
sub(s, 'field_validator("text")(validate_answer_text)', 'field_validator("text")(validate_comment_text)')

r = "mealie/routes/comments/__init__.py"
sub(r, "from fastapi import APIRouter, Depends, HTTPException, status\n", "from fastapi import APIRouter, Depends\n")
sub(r, "    RecipeCommentUpdate,\n    validate_answer_text,\n", "    RecipeCommentUpdate,\n")
sub(r, '''    def _check_comment_belongs_to_user''', '''    def _check_recipe_takes_comments(self, recipe_id: UUID4) -> None:
        recipe = self.group_recipes.get_one(recipe_id, "id")
        if not recipe:
            raise not_found("Recipe not found")
        if recipe.settings and recipe.settings.disable_comments:
            raise forbidden("Comments are disabled for this recipe")

    def _check_comment_belongs_to_user''')
sub(r, '''        if not self.group_recipes.get_one(data.recipe_id, "id"):
            raise not_found("Recipe not found")

''', '''        self._check_recipe_takes_comments(data.recipe_id)

''')
sub(r, '''        recipe = self.group_recipes.get_one(comment.recipe_id, "id")
        if not recipe:
            raise not_found("Recipe not found")
        if recipe.settings and recipe.settings.disable_comments:
            raise forbidden("Comments are disabled for this recipe")
''', '''        self._check_recipe_takes_comments(comment.recipe_id)
''')
sub(r, '''        comment = self._check_comment_belongs_to_user(item_id)
        if comment.parent_id:
            try:
                validate_answer_text(data.text)
            except ValueError as e:
                raise HTTPException(status.HTTP_422_UNPROCESSABLE_CONTENT, detail=str(e)) from e
        return''', '''        self._check_comment_belongs_to_user(item_id)
        return''')

# record
g = "docs/product/general.md"
sub(g, "Names and titles that people 
... [8766 more characters]
````
<details><summary>result, 2822 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
715 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
 M docs/product/general.md
 M docs/product/recipes.md
 M docs/product/what-people-add-to-recipes-and-share-lin.md
 M mealie/routes/comments/__init__.py
 M mealie/schema/recipe/recipe_comments.py
 M tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py
 M tests/integration_tests/user_recipe_tests/test_recipe_comments.py
[INFO|migration|L611] 2026-12-29T14:48:04: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T14:48:04: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T14:48:04: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T14:48:04: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-29T14:48:04: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-29T14:48:04: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-29T14:48:04: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-29T14:48:04: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T14:48:04: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T14:48:04: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T14:48:04: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T14:48:04: Running upgrade a136609cde0f -> b7d41f0c2e95, add answers to recipe comments
[INFO|init_db|L134] 2026-12-29T14:48:04: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T14:48:04: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T14:48:04: Generating Default User
warning: The `UV_NATIVE
... [322 more characters]
````
</details>

**14. Bash** 
````
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_recipe_tests tests/unit_tests/schema_tests tests/multitenant_tests > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/pt.log | tail -15; grep -rn "no-length-limit-on-texts" docs; git diff docs/product/general.md | tail -5
````
<details><summary>result, 649 chars</summary>

````
0
-Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.
+Names and titles that people type have at most 100 characters, longer texts at most 2000, except comments and answers, which have [at most 5000](what-people-add-to-recipes-and-share-lin.md#how-long-texts-may-be). More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.
 
 ## Whoever did something is shown with id and full name
````
</details>

**15. Bash** 
````
tail -c 600 /tmp/pt.log; grep -c . /tmp/pt.log
````
<details><summary>result, 603 chars</summary>

````
NFO|migration|L611] 2026-12-29T14:49:21: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T14:49:21: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T14:49:21: Running upgrade a136609cde0f -> b7d41f0c2e95, add answers to recipe comments
[INFO|init_db|L134] 2026-12-29T14:49:21: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T14:49:21: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T14:49:21: Generating Default User
124
````
</details>

**16. Bash** 
````
uv run --frozen pytest -n 3 tests/integration_tests/user_recipe_tests tests/unit_tests/schema_tests tests/multitenant_tests --junitxml=/tmp/j.xml > /tmp/pt.log 2>&1; echo $?; grep -o '<testsuite [^>]*>' /tmp/j.xml
````
<details><summary>result, 149 chars</summary>

````
0
<testsuite name="pytest" errors="0" failures="0" skipped="1" tests="1835" time="95.985" timestamp="2026-12-29T14:51:34.830544+00:00" hostname="vm">
````
</details>

**17. Bash** 
````
printf -- '- (minor) Ran pytest to read the result: the output ended in application log lines with no pass/fail summary. Wanted the counts. Reran with --junitxml and read the totals there.\n' > /work/handoff/worklog.md && git add -A && git commit -q -m "feat: allow comments up to 5000 characters, refuse new ones where switched off

Comments and answers are limited to 5000 characters when written or changed.
POST /api/comments answers 403 for a recipe with comments disabled.
````
<details><summary>result, 569 chars</summary>

````

 docs/product/general.md                            |  2 +-
 docs/product/recipes.md                            |  4 +-
 .../what-people-add-to-recipes-and-share-lin.md    | 16 +++---
 mealie/routes/comments/__init__.py                 | 26 ++++-----
 mealie/schema/recipe/recipe_comments.py            | 18 +++---
 .../test_recipe_comment_replies.py                 |  4 +-
 .../user_recipe_tests/test_recipe_comments.py      | 65 ++++++++++++++++++++++
 7 files changed, 96 insertions(+), 39 deletions(-)
````
</details>

Comments and answers can now be up to 5000 characters, and a recipe with comments switched off refuses new comments with 403. It's all in one commit, with the product record updated to match.

**What changed**
- **Length:** the 5000 limit applies when writing and when changing, and longer text gets a 422. Timeline event texts and everything else are unchanged.
- **Switched off:** `POST /api/comments` now answers 403, as answers already did. Existing comments stay readable, and people can still change and delete their own.

**What I decided for you**
- **Comments already over 5000:** direct comments had no limit before, so some may be longer. They stay readable and can be deleted, but any change to one has to bring it within 5000.
- **How length is counted:** surrounding spaces don't count, as before.
- **Household setting:** only the recipe's own switch blocks new comments. A household's "comments disabled" preference still only hides them in the app.
- **General text rule:** "longer texts at most 2000" now names comments and answers as an exception.

**Checks**
- **Tests:** the recipe user tests, schema tests and multitenant tests ran with 1835 tests, no failures or errors and 1 skipped. I didn't run the rest of the suite.
- **Lint and types:** `ruff format`, `ruff check` and `mypy mealie` are clean.
- **Not run:** code generation, since no schema fields changed, and frontend checks, since this is backend only.

One thing to expect: the web app has no matching length limit that I added, because you asked for backend only. The work log in `/work/handoff/worklog.md` has one minor entry about the test output not showing pass/fail counts.
