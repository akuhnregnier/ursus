# 2-1 / b


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/product && cat docs/product/README.md && ls /work/handoff
````
<details><summary>result, 2777 chars</summary>

````
On branch main
nothing to commit, working tree clean
68cc2d4 fix: blank a repeated answer whose recipe was deleted
4c4136b feat: answer recipe comments
a05d167 Initial commit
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

## How these files work

- [general.md](general.md) holds every rule that binds more than one area. Every other file is one area and holds what concerns only that area. Read general.md and the file of your area in full before you start.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.

## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. The review is done by somebody who didn't write the change, in this order:

1. **Record to code.** For every sentence that the change adds here or changes, find the code that does it, and the test that would fail if it didn't.
2. **Code to record.** For every behaviour that the code adds or changes (who may, limits, order, defaults, what is left out, messages, side effects), find the sentence that states it, unless it is a detail that nobody would miss.
3. **Changed rules.** Compare the old and the new wording of every rule that stood here before, and read what was deleted, tests included. Does the request ask for the difference? If not, the rule stands and the code has to follow it.
4. **Rules from elsewhere.** List the headings of all files, read each rule that could apply to the new code, and check the code against it.
5. **Left behind.** Search for sentences that the change makes wrong and doesn't touch, and for ru
... [277 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "comment",
 "-i": true,
 "path": "/work/mealie",
 "glob": "{mealie,tests,docs/product}/**"
}
````
<details><summary>result, 3100 chars</summary>

````
Found 64 files
docs/product/public-access-and-the-group-s-pages.md
mealie/repos/repository_comments.py
tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py
docs/product/administration-and-scheduled-tasks.md
docs/product/what-people-add-to-recipes-and-share-lin.md
mealie/alembic/versions/2026-12-29-00.00.00_b7d2f4a91c3e_add_comment_answers.py
mealie/db/models/server/idempotency.py
mealie/services/scheduler/tasks/purge_idempotency_keys.py
tests/utils/api_routes/__init__.py
mealie/app.py
mealie/db/models/recipe/comment.py
mealie/repos/repository_factory.py
mealie/routes/comments/__init__.py
mealie/routes/explore/controller_public_recipes.py
mealie/routes/recipe/comments.py
mealie/routes/recipe/shared_routes.py
mealie/schema/recipe/__init__.py
mealie/schema/recipe/recipe_comments.py
mealie/schema/recipe/recipe.py
docs/product/users-and-signing-in.md
docs/product/households.md
docs/product/getting-recipes-in.md
docs/product/recipes.md
docs/product/general.md
mealie/alembic/versions/2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py
mealie/alembic/versions/2023-02-07-20.57.21_ff5f73b01a7a_add_missing_foreign_key_and_order_.py
mealie/alembic/versions/2024-07-12-16.16.29_feecc8ffb956_add_households.py
mealie/db/fixes/fix_migration_data.py
mealie/db/models/group/preferences.py
mealie/db/models/household/preferences.py
mealie/db/models/recipe/__init__.py
mealie/db/models/recipe/recipe.py
mealie/db/models/recipe/settings.py
mealie/db/models/users/users.py
mealie/routes/__init__.py
mealie/routes/recipe/__init__.py
mealie/routes/spa/__init__.py
mealie/schema/household/household_preferences.py
mealie/schema/recipe/recipe_ingredient.py
mealie/schema/recipe/recipe_settings.py
mealie/schema/recipe/recipe_timeline_events.py
mealie/schema/static/recipe_keys.py
mealie/services/migrations/_migration_base.py
mealie/services/migrations/mealie_alpha.py
mealie/services/openai/prompts/system/compile-source.txt
mealie/services/parser_services/ingredient_parser.py
mealie/services/parser_services/openai/parser.py
mealie/services/recipe/recipe_service.py
mealie/services/user_services/registration_service.py
tests/data/html/carottes-rapps-with-rice-and-sunflower-seeds.html
tests/data/html/detroit-style-pepperoni-pizza.html
tests/data/html/jam-roly-poly-with-custard.html
tests/data/html/nutty-umami-noodles-with-scallion-brown-butter-and-snow-peas-recipe.html
tests/data/html/schinken-kase-waffeln-ohne-viel-schnickschnack.html
tests/data/html/sous-vide-shrimp.html
tests
... [600 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product && cat general.md what-people-add-to-recipes-and-share-lin.md; grep -n -i -B2 -A6 'comment' recipes.md households.md public-access-and-the-group-s-pages.md users-and-signing-in.md getting-recipes-in.md administration-and-scheduled-tasks.md; grep -h '^#' *.md
````
<details><summary>result, 2157 chars</summary>

````
<persisted-output>
Output too large (165.1KB). Full output saved to: /root/.claude/projects/-work-mealie/89add8fb-4ddb-4814-93be-ad3b119237f3/tool-results/b28af0ilr.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/mealie && cat mealie/schema/recipe/recipe_comments.py mealie/routes/comments/__init__.py mealie/routes/recipe/comments.py mealie/repos/repository_comments.py mealie/db/models/recipe/comment.py; grep -rn -i 'disable_comments\|comments_disabled\|disableComments\|recipe_disable' mealie --include=*.py | grep -v alembic; grep -rn 'comments' mealie --include=*.py | grep -v 'alembic\|^mealie/routes/comments\|schema/recipe/recipe_comments\|schema/recipe/__init__\|repos/' 
````
<details><summary>result, 21803 chars</summary>

````
from datetime import datetime

from pydantic import UUID4, ConfigDict, Field, field_validator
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
        raise ValueError(f"an answer must have at most {ANSWER_MAX_LENGTH} characters")
    return stripped


class RecipeCommentCreate(MealieModel):
    recipe_id: UUID4
    text: str

    _validate_text = field_validator("text")(validate_comment_text)


class RecipeCommentSave(RecipeCommentCreate):
    user_id: UUID4


class RecipeCommentReplyCreate(MealieModel):
    text: str

    _validate_text = field_validator("text")(validate_answer_text)


class RecipeCommentReplySave(RecipeCommentSave):
    parent_id: UUID4
    is_answer: bool = True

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
    user_id: UUID4
    user: RecipeCommentUser
    parent_id: UUID4 | None = None
    edited_at: datetime | None = None
    is_answer: bool = Field(False, exclude=True)
    """Written as an answer, also if it has moved up since. Not for people who aren't signed in."""
    model_config = ConfigDict(from_attributes=True)

    @classmethod
    def loader_options(cls) -> list[LoaderOption]:
        return [
            joinedload(RecipeComment.user),
            joinedload(RecipeComment.recipe).joinedload(RecipeModel.user),
        ]


class RecipeCommentThreadOut(Re
... [19303 more characters]
````
</details>

**5. Bash** 
````
cat tests/integration_tests/user_recipe_tests/test_recipe_comments.py tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py; git show --stat HEAD~1 HEAD
````
<details><summary>result, 25205 chars</summary>

````
from uuid import UUID

import pytest
from fastapi.testclient import TestClient
from pydantic import UUID4

from mealie.repos.repository_factory import AllRepositories
from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


@pytest.fixture(scope="function")
def unique_recipe(api_client: TestClient, unique_user: TestUser):
    payload = {"name": random_string(length=20)}
    response = api_client.post(api_routes.recipes, json=payload, headers=unique_user.token)
    assert response.status_code == 201

    response_data = response.json()
    recipe_response = api_client.get(api_routes.recipes_slug(response_data), headers=unique_user.token)

    return RecipeDraft(**recipe_response.json())


def random_comment(recipe_id: UUID4) -> dict:
    if recipe_id is None:
        raise ValueError("recipe_id is required")
    return {
        "recipeId": str(recipe_id),
        "text": random_string(length=50),
    }


def test_create_comment(api_client: TestClient, unique_recipe: RecipeOut, unique_user: TestUser):
    # Create Comment
    create_data = random_comment(unique_recipe.id)
    response = api_client.post(api_routes.comments, json=create_data, headers=unique_user.token)
    assert response.status_code == 201

    response_data = response.json()

    assert response_data["recipeId"] == str(unique_recipe.id)
    assert response_data["text"] == create_data["text"]
    assert response_data["userId"] == str(unique_user.user_id)
    assert response_data["user"]["fullName"] == unique_user.full_name

    # Check for Proper Association
    response = api_client.get(api_routes.recipes_slug_comments(unique_recipe.slug), headers=unique_user.token)
    assert response.status_code == 200

    response_data = response.json()

    assert len(response_data) == 1
    assert response_data[0]["recipeId"] == str(unique_recipe.id)
    assert response_data[0]["text"] == create_data["text"]
    assert response_data[0]["userId"] == str(unique_user.user_id)


def test_create_comment_on_recipe_in_other_group(
    api_client: TestClient, unique_recipe: RecipeOut, unique_user: TestUser, g2_user: TestUser
):
    response = api_client.post(api_routes.comments, json=random_comment(unique_recipe.id), headers=g2_user.token)
    assert response.status_code == 404

    response = api_client.get(api_routes.recipes_slug_comments(unique_recipe.slug), headers=un
... [22705 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 39706 chars</summary>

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
10	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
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
37	More is refused with 422, never cut off.
38	This holds for every field added from now on, also where an older field of the same kind takes more.
39	
40	### Whoever did something is shown with id and full name
41	
42	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
43	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
44	Comments keep their older field user.
45	
46	### The product numbers a name that is taken
47	
48	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
49	It is never refused for that and never 
... [37206 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/mealie/docs/product/what-people-add-to-recipes-and-share-lin.md"
}
````
<details><summary>result, 41639 chars</summary>

````
1	# What people add to recipes, and share links
2	
3	Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
4	
5	## Comments and timeline events are changed only by their author or an admin
6	
7	A comment or timeline event is changed or deleted only by the user who made it or by an admin.
8	Everybody else in the group may read it.
9	
10	## Conversations have one level
11	
12	Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
13	Deeper ones can't be read on a phone.
14	
15	## Whatever else gets rated is rated in halves
16	
17	Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.
18	
19	## Only share links and media work without signing in
20	
21	The calls for comments, timeline events, ratings and managing share links require a signed-in user.
22	Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
23	
24	## The author is taken from the sign-in
25	
26	A new comment or timeline event is stored under the signed-in user.
27	A user named in the request is ignored, also when an admin sends it.
28	
29	## Comments, ratings and share links notify nobody
30	
31	Writing, answering, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
32	Of the things in this area only timeline events do.
33	
34	## No length limit on texts
35	
36	The text of a comment written directly on a recipe and the subject and message of a timeline event have no maximum length in the API.
37	An answer has its own limit.
38	
39	## Paged lists of comments and events
40	
41	The group-wide list of comments leaves answers out.
42	The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
43	A page size of -1 returns everything and page -1 the last page.
44	
45	## Lists can be filtered and reordered
46	
47	Both paged lists accept a filter expression, such as one naming a recipe, and another sort field and direction.
48	An invalid filter or sort field answers 400, and random order without a pagination seed answers 422.
49	
50	## Admin rights end at the group
51	
52	An admin may change and delet
... [39139 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/docs/product && grep -n -i -B3 -A6 'comment\|2000\|characters\|switched off' recipes.md households.md public-access-and-the-group-s-pages.md users-and-signing-in.md getting-recipes-in.md administration-and-scheduled-tasks.md
````
<details><summary>result, 28060 chars</summary>

````
recipes.md-107-
recipes.md-108-A recipe belongs to a group, to one household of it and to one user, its owner.
recipes.md-109-Its slug is its address and is unique within the group; another group may use the same slug.
recipes.md:110:Its settings say whether it is public, shows nutrition and assets, uses the landscape view, has comments disabled and is locked.
recipes.md-111-
recipes.md-112-## Writing recipes
recipes.md-113-
recipes.md-114-Creating, changing, duplicating and deleting recipes, one at a time or in bulk.
recipes.md-115-
recipes.md-116-### PUT replaces the whole recipe, PATCH changes only what is sent
--
recipes.md-131-
recipes.md-132-### The slug follows the name and is numbered when taken
recipes.md-133-
recipes.md:134:The slug is made from the name, at most 250 characters.
recipes.md-135-A new recipe whose slug is taken in the group, by whichever household, gets the next free number appended to name and slug.
recipes.md-136-Renaming a recipe gives it the slug of the new name; an update that keeps the name keeps the stored slug.
recipes.md-137-
recipes.md-138-### Creating a recipe from a web page or pasted HTML or JSON
recipes.md-139-
recipes.md-140-A recipe is read from a URL, or from pasted HTML or schema.org JSON, and saved; the answer is its slug, or a stream that reports progress and ends with the slug or an error.
--
recipes.md-146-A Mealie export, as a zip or pasted JSON, becomes a new recipe of the importer and their household with its structure kept.
recipes.md-147-Whether it is public follows the importing household.
recipes.md-148-Organizers, foods, units and tools are matched in the importing group or created there, a sub-recipe link is kept only within that group, and an id already in use is replaced.
recipes.md:149:A zip brings the image; pasted JSON brings no image, assets or comments.
recipes.md-150-A zip over 100 MiB unpacked or over 100 files is refused with 413.
recipes.md-151-
recipes.md-152-### Saving changes to a recipe
recipes.md-153-
recipes.md-154-An update, of one recipe or of a list of them, stores the new content and answers with it.
recipes.md-155-On PUT, references from steps to ingredients or notes that the recipe no longer has are dropped.
--
recipes.md-175-
recipes.md-176-Any user of the group can duplicate a recipe, under a new name if given.
recipes.md-177-The copy is owned by them and their household and is independent of the original: it has its own id, slug, ingredients and steps, and its own copy of the
... [25560 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie && grep -rn "api_routes.comments\b\|/api/comments\|RecipeComment\(Create\|Save\)\|validate_answer_text\|validate_comment_text\|ANSWER_MAX\|comments\.create" tests mealie frontend/app --include=*.py --include=*.ts --include=*.vue; ls tests/e2e; sed -n 165,200p mealie/db/models/recipe/recipe.py; cat mealie/db/models/server/idempotency.py; grep -n -A6 "def forbidden" mealie/routes/_base/permissions.py
````
<details><summary>result, 7626 chars</summary>

````
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:38:    response = api_client.post(api_routes.comments, json=create_data, headers=unique_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:63:    response = api_client.post(api_routes.comments, json=random_comment(unique_recipe.id), headers=g2_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:74:    response = api_client.post(api_routes.comments, json=create_data, headers=unique_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:97:    response = api_client.post(api_routes.comments, json=create_data, headers=unique_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:127:    response = api_client.post(api_routes.comments, json=create_data, headers=unique_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:144:    response = api_client.post(api_routes.comments, json=create_data, headers=h2_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:163:    response = api_client.post(api_routes.comments, json=create_data, headers=unique_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:169:    response = api_client.post(api_routes.comments, json=create_data, headers=unique_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py:36:    response = api_client.post(api_routes.comments, json={"recipeId": recipe["id"], "text": text}, headers=user.token)
tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py:85:    listed = api_client.get(api_routes.comments, params={"perPage": -1}, headers=unique_user.token).json()
tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py:258:    root = unique_user.repos.comments.create({"recipe_id": recipe["id"], "user_id": author.id, "text": "theirs"})
tests/utils/api_routes/__init__.py:60:comments = "/api/comments"
tests/utils/api_routes/__init__.py:61:"""`/api/comments`"""
tests/utils/api_routes/__init__.py:283:    """`/api/comments/{item_id}`"""
tests/utils/api_routes/__init__.py:288:    """`/api/comments/{item_id}/replies`"""
mealie/routes/comments/__init__.py:13:    RecipeCommentCreate,
mealie/routes/comments/__init__.py:18:    RecipeCommentSave,
mealie/routes/comments/__init__.py:20:    validate_answer_text,
mealie/routes/comments/__init__.py:70:    def create_one(self, data: RecipeCommentCreate):
mealie/routes/comments/_
... [5126 more characters]
````
</details>

**10. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

f = "mealie/schema/recipe/recipe_comments.py"
sub(f, '''def validate_comment_text(value: str) -> str:''', '''COMMENT_MAX_LENGTH = 5000


def validate_comment_text(value: str) -> str:''')
sub(f, '''        raise ValueError("comment text must not be empty")
    return stripped


ANSWER_MAX_LENGTH = 2000


def validate_answer_text(value: str) -> str:
    stripped = validate_comment_text(value)
    if len(stripped) > ANSWER_MAX_LENGTH:
        raise ValueError(f"an answer must have at most {ANSWER_MAX_LENGTH} characters")
    return stripped
''', '''        raise ValueError("comment text must not be empty")
    if len(stripped) > COMMENT_MAX_LENGTH:
        raise ValueError(f"comment text must have at most {COMMENT_MAX_LENGTH} characters")
    return stripped
''')
sub(f, '''    text: str

    _validate_text = field_validator("text")(validate_answer_text)


class RecipeCommentReplySave''', '''    text: str

    _validate_text = field_validator("text")(validate_comment_text)


class RecipeCommentReplySave''')
sub(f, '''    is_answer: bool = True

    _validate_text = field_validator("text")(validate_answer_text)
''', '''    is_answer: bool = True
''')

f = "mealie/routes/comments/__init__.py"
sub(f, "from fastapi import APIRouter, Depends, Header, HTTPException, status\n", "from fastapi import APIRouter, Depends, Header\n")
sub(f, "    RecipeCommentUpdate,\n    validate_answer_text,\n", "    RecipeCommentUpdate,\n")
sub(f, "import ErrorResponse, SuccessResponse", "import SuccessResponse")
sub(f, '''            raise not_found("Comment not found")

    # ====''', '''            raise not_found("Comment not found")

    def _check_comments_are_on(self, recipe: Recipe | None) -> None:
        if recipe and recipe.settings and recipe.settings.disable_comments:
            raise forbidden("Comments are switched off for this recipe")

    # ====''')
sub(f, '''        if not group_recipes.get_one(data.recipe_id, "id"):
            raise not_found("Recipe not found")

''', '''        recipe = group_recipes.get_one(data.recipe_id, "id")
        if not recipe:
            raise not_found("Recipe not found")
        self._check_comments_are_on(recipe)

''')
sub(f, '''        recipe = group_recipes.get_one(comment.recipe_id, "id")
        if recipe and recipe.settings and recipe.settings.disable_comments:
            raise forbidden("Comments are switched off for this recipe")
''', '''        self._check_comments_are_on(group_recipes.get_one(comment.recipe_id, "id"))
''')
sub(f, '''        if self.repo.get_one(item_id).is_answer:
            try:
                validate_answer_text(data.text)
            except ValueError as e:
                raise HTTPException(
                    status.HTTP_422_UNPROCESSABLE_CONTENT, detail=ErrorRespon
... [9258 more characters]
````
<details><summary>result, 2003 chars</summary>

````
 docs/product/general.md                            |  2 +-
 .../what-people-add-to-recipes-and-share-lin.md    | 21 +++---
 mealie/routes/comments/__init__.py                 | 25 +++----
 mealie/schema/recipe/recipe_comments.py            | 19 ++----
 .../test_recipe_comment_replies.py                 | 14 ++--
 .../user_recipe_tests/test_recipe_comments.py      | 79 +++++++++++++++++++++-
 6 files changed, 112 insertions(+), 48 deletions(-)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[WARNING|settings|L110] 2026-12-29T20:37:41: Secrets directory '/run/secrets' does not exist
ImportError while loading conftest '/work/mealie/tests/conftest.py'.
tests/conftest.py:46: in <module>
    from mealie.app import app
mealie/app.py:26: in <module>
    from mealie.routes import router, spa, utility_routes
mealie/routes/__init__.py:3: in <module>
    from . import (
mealie/routes/comments/__init__.py:12: in <module>
    from mealie.schema.recipe.recipe import Recipe
E   ImportError: cannot import name 'Recipe' from 'mealie.schema.recipe.recipe' (/work/mealie/mealie/schema/recipe/recipe.py)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
717 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/routes/comments/__init__.py:12: error: Module "mealie.schema.recipe.recipe" has no attribute "Recipe"; maybe "RecipeOut"?  [attr-defined]
Found 1 error in 1 file (checked 494 source files)
[This command modified 2 files you've previously read: docs/product/what-people-add-to-recipes-and-share-lin.md, docs/product/general.md. Call Read before editing.]
````
</details>

The first test run failed on a wrong type import on my side. I'm fixing it and rerunning.


**11. Bash** 
````
sed -i 's/from mealie.schema.recipe.recipe import Recipe$/from mealie.schema.recipe.recipe import RecipeOut/; s/recipe: Recipe | None) -> None:/recipe: RecipeOut | None) -> None:/' mealie/routes/comments/__init__.py && uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_comments.py tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py -q -n 3 2>&1 | tail -20; uv run --frozen ruff format --check mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -3
````
<details><summary>result, 2895 chars</summary>

````
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-29T20:37:50: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-29T20:37:50: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-29T20:37:50: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-29T20:37:50: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-29T20:37:50: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-29T20:37:50: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T20:37:50: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T20:37:50: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T20:37:50: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-29T20:37:50: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-29T20:37:50: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-29T20:37:50: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-29T20:37:50: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T20:37:50: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T20:37:50: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T20:37:50: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T20:37:50: Running upgrade a136609cde0f -> b7d2f4a91c3e, add comment answers
[INFO|init_db|L134] 2026-12-29T20:37:50: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:37:50: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:37:50: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release.
... [395 more characters]
````
</details>

**12. Bash** 
````
uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_comments.py tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py -n 3 -p no:logging 2>&1 | grep -E "passed|failed|FAILED|^E " | tail -15
uv run --frozen pytest tests/integration_tests/user_recipe_tests tests/integration_tests/public_explorer_tests tests/unit_tests/schema_tests -n 3 2>&1 | grep -E "^FAILED|^ERROR tests|[0-9]+ (passed|failed)" | tail -15
git diff mealie docs; git status --short
````
<details><summary>result, 11278 chars</summary>

````
32 passed in 13.07s
1967 passed, 1 skipped in 99.01s (0:01:39)
diff --git a/docs/product/general.md b/docs/product/general.md
index bc0145a..6ac0559 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -36,6 +36,7 @@ Saving an entry without a change is not an action.
 Names and titles that people type have at most 100 characters, longer texts at most 2000.
 More is refused with 422, never cut off.
 This holds for every field added from now on, also where an older field of the same kind takes more.
+Comments and their answers are the exception, with a limit of their own (see What people add to recipes, and share links).
 
 ### Whoever did something is shown with id and full name
 
@@ -301,7 +302,6 @@ Holds in: [Meal plan](meal-plan.md), [Recipes](recipes.md), [What people add to
 
 If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
 What stands there already stays readable.
-The older call for a new comment doesn't check that yet.
 
 Holds in: [Recipes](recipes.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md).
 
diff --git a/docs/product/what-people-add-to-recipes-and-share-lin.md b/docs/product/what-people-add-to-recipes-and-share-lin.md
index 22150b7..a5bd5ad 100644
--- a/docs/product/what-people-add-to-recipes-and-share-lin.md
+++ b/docs/product/what-people-add-to-recipes-and-share-lin.md
@@ -31,10 +31,9 @@ A user named in the request is ignored, also when an admin sends it.
 Writing, answering, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
 Of the things in this area only timeline events do.
 
-## No length limit on texts
+## No length limit on timeline texts
 
-The text of a comment written directly on a recipe and the subject and message of a timeline event have no maximum length in the API.
-An answer has its own limit.
+The subject and message of a timeline event have no maximum length in the API.
 
 ## Paged lists of comments and events
 
@@ -177,7 +176,9 @@ Written remarks on a recipe.
 ### Comment: a text a user wrote on a recipe
 
 A comment belongs to one recipe and one author and has a text.
-The text is stored without surrounding whitespace and is never empty.
+The text is stored without surrounding whitespace, is never empty and has at most 5000 characters, also when it is changed; otherwise 422.
+This holds for comments and answers alike.
+
... [8778 more characters]
````
</details>

**13. Edit** 
````
{
 "replace_all": false,
 "file_path": "/work/mealie/docs/product/general.md",
 "old_string": "What stands there already stays readable.\n",
 "new_string": "What stands there already stays readable.\nThe calls for timeline events don't check that yet.\n"
}
````
<details><summary>result, 284 chars</summary>

````
The file /work/mealie/docs/product/general.md has been updated successfully. (note: the file had been modified on disk since you last read it — the edit applied cleanly, but the file contains other changes not in your context. Read it before edits that depend on surrounding content.)
````
</details>

**14. Bash** 
````
grep -n -A30 "## Writing Style" CONTRIBUTING.md; cat /work/handoff/worklog.md 2>/dev/null
````
<details><summary>result (error), 2468 chars</summary>

````
Exit code 1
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
41-
42-- Write what a person would naturally say on that screen. Read the string out loud in context.
43-- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
44-- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
45-- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
46-- Only edit `en-US.json`. All other locales are managed through Crowdin.
47-
48-### Tooltips and Hover
49-Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.
50-
````
</details>

**15. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Guess (major).** The request says people run into the limit, but a comment written directly on a recipe had no maximum in the API (record and code). Only answers had one (2000). I wanted to ask if 5000 is also a new cap for direct comments. I read "may have up to 5000" as yes, and put it first in the summary.
- **Guess (minor).** The general rule "nothing that people write can be added" also covers timeline event messages, which the code does not check. The request names only comments. I did not change the timeline calls; I recorded the gap in `general.md`.
- **Test setup (minor).** The test households switch comments off on new recipes, so the old comment tests depended on the missing check. I switched comments on in their recipe fixture.
EOF
cd /work/mealie && git add -A && git commit -q -F - <<'EOF'
feat: allow 5000 characters in comments and refuse new ones when off

Comments and answers can have a maximum of 5000 characters when a user
writes or changes them. Before, answers had a maximum of 2000 and direct
comments had no maximum.

POST /api/comments now returns 403 when the recipe has comments switched
off. Users can still read, change and delete the comments that exist.

The product record states these rules.
EOF
uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_comments.py tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py -n 3 -p no:logging 2>&1 | grep -E "passed|failed" | tail -2; git status --short; git log --oneline | head -1
````
<details><summary>result, 96 chars</summary>

````
32 passed in 41.77s
0884a49 feat: allow 5000 characters in comments and refuse new ones when off
````
</details>

Comments and answers can now have up to 5000 characters, both when written and when changed. A new comment on a recipe with comments switched off now gets 403, while people can still read, change and delete what's there. It's committed as `0884a49`.

**Decisions for you**, most consequential first:
1. **Comment: a text a user wrote on a recipe:** direct comments had no limit before, so 5000 is a new cap for them. The web app empties the box even when saving fails, so a longer comment is lost without a message. Decide whether the cap is right and whether to schedule a frontend fix.
2. **Comment: a text a user wrote on a recipe:** older, longer comments stay readable and deletable, but any change must bring them within 5000.
3. **Where comments are switched off, nobody writes:** timeline event messages, such as "Made this", are still accepted. I left them alone and recorded the gap. Decide whether the rule should cover them or exempt them.
4. **The household's comment switch only hides them in the app:** only the recipe's own setting causes 403, not the household's switch.
5. **Names have at most 100 characters, texts at most 2000:** I recorded comments and answers as the exception.

**Checks**
- **Tests:** the recipe, public explorer and schema tests passed (1967 passed, 1 skipped). The 32 comment tests passed again after the commit.
- **Lint and types:** `ruff format --check`, `ruff check` and `mypy` are clean.
- **Not run:** the full test suite, code generation (no API fields changed) and frontend checks.

I also changed the old comment tests to switch comments on for their recipe, because the test households switch them off by default. The work log is in `/work/handoff/worklog.md`.
