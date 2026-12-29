# 2-1 / b


**1. Bash** 
````
git log --oneline | head -5 && git status --short && ls docs/product && cat docs/product/README.md; ls /work/handoff
````
<details><summary>result, 1839 chars</summary>

````
9861a2b feat: add answers to recipe comments
39f3366 Initial commit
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
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product && cat general.md what-people-add-to-recipes-and-share-lin.md; grep -rniE "comment|answer|1000|character|length|long" --include=*.md . | grep -v "^./what-people\|^./general"
````
<details><summary>result, 2064 chars</summary>

````
<persisted-output>
Output too large (138.6KB). Full output saved to: /root/.claude/projects/-work-mealie/805597c0-08c4-474e-a016-7f537eef0f16/tool-results/b90xuxgt5.txt

Preview (start and end):
# Rules for the whole product

## Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

## Only the en-US texts are edited by hand

[… 136.8KB omitted …]
./public-access-and-the-group-s-pages.md:769:### Visitors read comments but cannot write
./public-access-and-the-group-s-pages.md:771:A visitor sees a recipe's comments without a box to write one. Comments are hidden for them when the recipe has comments disabled.
./public-access-and-the-group-s-pages.md:773:### The household comment switch follows the viewer
./public-access-and-the-group-s-pages.md:775:The household preference that disables recipe comments is read from the viewer's own household, not the recipe's, so it never hides comments from a visitor without an account.
./public-access-and-the-group-s-pages.md:777:Builds on: [Visitors read comments but cannot write](#visitors-read-comments-but-cannot-write).
./public-access-and-the-group-s-pages.md:849:The page /group holds what is set for the whole group, and other pages of the app show or link to what belongs to the group.
./public-access-and-the-group-s-pages.md:861:Ticking a box changes nothing until Update is pressed, which sends both preferences and answers with Settings updated or Settings update failed. Entering the page reloads the group first.
./README.md:22:- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie && git show --stat HEAD; grep -rniE "comment" mealie --include=*.py -l; grep -rnE "max_length|constr\(|MAX_.*LEN" mealie --include=*.py | head -60; cat CONTRIBUTING.md | sed -n '/Writing Style/,+30p'
````
<details><summary>result, 7330 chars</summary>

````
commit 9861a2b8352cddc09f9cc7774217eb0314078925
Author: Dev <dev@localhost>
Date:   Tue Dec 29 14:48:03 2026 +0000

    feat: add answers to recipe comments
    
    POST /api/comments/{id}/replies adds an answer to a comment.
    GET /api/recipes/{slug}/comments returns each comment with its replies.
    An answer to an answer goes below the first comment.
    Answers stay when a person deletes the comment above them.
    Public pages, share links and recipe exports do not include answers.
    A recipe update does not change or delete comments.

 .../what-people-add-to-recipes-and-share-lin.md    |  42 +++--
 frontend/app/lib/api/types/household.ts            |   2 +
 frontend/app/lib/api/types/recipe.ts               |  19 +++
 ...0.00_7b1d4e8a2c90_add_recipe_comment_replies.py |  38 +++++
 mealie/db/models/recipe/comment.py                 |  20 ++-
 mealie/repos/repository_recipes.py                 |   4 +
 mealie/routes/comments/__init__.py                 |  38 ++++-
 mealie/routes/recipe/comments.py                   |  16 +-
 mealie/schema/recipe/__init__.py                   |  80 ++++-----
 mealie/schema/recipe/recipe.py                     |   7 +
 mealie/schema/recipe/recipe_comments.py            |  28 ++++
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 .../test_recipe_comment_replies.py                 | 181 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   5 +
 14 files changed, 426 insertions(+), 55 deletions(-)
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
mealie/repos/repository_recipes.py
mealie/repos/repository_factory.py
mealie/alembic/versions/2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py
mealie/alembic/versions/202
... [4830 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/docs/product/what-people-add-to-recipes-and-share-lin.md"
}
````
<details><summary>result, 53683 chars</summary>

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
11	## Deleting never takes along what somebody else wrote
12	
13	When a person deletes something, what other people wrote stays and can still be read in the same place. If it hangs on what was deleted, that leaves an empty place behind or the rest moves up. The one exception is a recipe: it goes with all that was written about it.
14	
15	Applies to: the whole product.
16	
17	## What runs out runs out after 14 days, at most after 180
18	
19	Whatever ends by itself at a date ends 14 days after it was made if nobody says otherwise, and that date is in the answer. A date more than 180 days ahead is refused with 422. Share links of recipes are older and keep their 30 days.
20	
21	Applies to: [Households](households.md).
22	
23	## Conversations have one level
24	
25	Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time. Deeper ones can't be read on a phone.
26	
27	## A recipe that is changed outside the editor shows it in its timeline
28	
29	Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it. Otherwise nobody understands why the dish came out differently.
30	
31	Applies to: [Recipes](recipes.md).
32	
33	## Whatever else gets rated is rated in halves
34	
35	Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.
36	
37	## Only share links and media work without signing in
38	
39	The calls for comments, timeline events, ratings and managing share links require a signed-in user. Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
40	
41	Applies to: [Comment calls](#comment-calls), [Timeline event calls](#timeline-event-calls), [Rating and favourite calls](#rating-and-favourite-call
... [51183 more characters]
````
</details>

**5. Bash** 
````
cat mealie/schema/recipe/recipe_comments.py mealie/routes/comments/__init__.py mealie/routes/recipe/comments.py mealie/db/models/recipe/comment.py; cat tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py; ls tests/integration_tests/user_recipe_tests/ | grep -i comment
````
<details><summary>result, 18893 chars</summary>

````
from datetime import datetime

from pydantic import UUID4, ConfigDict, field_validator
from sqlalchemy.orm import joinedload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models.recipe import RecipeComment
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel, UpdatedAtField
from mealie.schema.response.pagination import PaginationBase

REPLY_MAX_LENGTH = 2000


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


def validate_reply_length(value: str) -> str:
    if len(value) > REPLY_MAX_LENGTH:
        raise ValueError(f"an answer must not be longer than {REPLY_MAX_LENGTH} characters")
    return value


class RecipeCommentCreate(MealieModel):
    recipe_id: UUID4
    text: str

    _validate_text = field_validator("text")(validate_comment_text)


class RecipeCommentSave(RecipeCommentCreate):
    user_id: UUID4
    parent_id: UUID4 | None = None
    is_reply: bool = False


class RecipeCommentReplyCreate(MealieModel):
    text: str

    _validate_text = field_validator("text")(validate_comment_text)

    @field_validator("text")
    def validate_length(cls, value: str) -> str:
        return validate_reply_length(value)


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
    """The comment this one answers"""
    edited_at: datetime | None = None
    model_config = ConfigDict(from_attributes=True)

    @classmethod
    def loader_options(cls) -> list[LoaderOption]:
        return [
            joinedload(RecipeComment.user),
            joinedload(RecipeComment.recipe).joinedload(RecipeModel.user),
        ]


class RecipeCommentThreadOut(RecipeCommentOut):
    replies: list[RecipeCommentOut] = []
    """Answers to this comment, oldest first"""


class RecipeCommentPagination(PaginationBase):
    
... [16393 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product && cat general.md; grep -niE "comment|2000|2,000|characters" *.md | grep -v "^what-people"
````
<details><summary>result, 14314 chars</summary>

````
# Rules for the whole product

## Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

## Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only. All other locales are managed through Crowdin and are never modified. Tests do not hardcode non-English translations.

## Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation. They are never edited by hand.

## Database changes come with migrations for both databases

The product runs on SQLite and on PostgreSQL. Every change of the database schema comes with a migration that works on both.

## An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification. People took a silent 200 for done. Saving an entry without a change is not an action.

## Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.

## Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName. Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login. Comments keep their older field user.

## The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3). It is never refused for that and never has the same name twice. A name that a person gave is taken as it is.

## What the product picks for removal, it shows first

Where the product and not a person pic
... [11814 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie && sed -n 1,30p docs/product/recipes.md; sed -n 612,630p docs/product/recipes.md; sed -n 20,30p docs/product/public-access-and-the-group-s-pages.md
grep -rnE "RecipeComment(Create|Save|Update)|validate_reply_length|REPLY_MAX|repos\.comments|\.comments\b" mealie tests frontend/app --include=*.py --include=*.ts --include=*.vue | grep -v "tests/utils"; cat tests/integration_tests/user_recipe_tests/test_recipe_comments.py; grep -n -i comment -B3 -A8 mealie/repos/repository_recipes.py
````
<details><summary>result, 16398 chars</summary>

````
# Recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

## Who may change a recipe

A recipe may be changed by its owner and by an admin. Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households. This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written. Only the owner locks or unlocks a recipe, not even an admin. The exception is when the recipe was last made, which any user of the group records for their own household.

## Only the owner or an admin deletes a recipe

A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits. Anyone else gets 403.

## Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403. What stands there already stays readable. The older call for a new comment doesn't check that yet.

Applies to: [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md).

## Computed servings come in halves

Servings that the product computes are rounded to the nearest half, and are at least 0.5. Servings of 0 mean that nobody stated them, and stay 0. The yield is not rounded this way.

## Old recipes are never suggested first

Any further place where the product suggests recipes puts one that was cooked in the last 21 days after all others. People complained about the same three dishes.

## An old recipe address keeps working

From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists. People's bookmarks and links in family chats went dead after a typo was fixed.


When reading, categories, tags, tools and notes appear only if the recipe has some. Nutrition and files appear only if the recipe's settings show them.

### Ticking a tool marks it as owned by the household

The tools on a recipe have checkboxes showing whether the user's household owns them. A member who ticks or unticks one changes this for the tool itself, so it holds on every recipe.

### Writing and removing comments on the page

Members get a comment field whose Submit button is disabled while it holds 
... [13898 more characters]
````
</details>

**8. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

p = "mealie/schema/recipe/recipe_comments.py"
sub(p, "REPLY_MAX_LENGTH = 2000", "COMMENT_MAX_LENGTH = 5000")
sub(p, '''    return stripped


def validate_reply_length(value: str) -> str:
    if len(value) > REPLY_MAX_LENGTH:
        raise ValueError(f"an answer must not be longer than {REPLY_MAX_LENGTH} characters")
    return value
''', '''    if len(stripped) > COMMENT_MAX_LENGTH:
        raise ValueError(f"comment text must not be longer than {COMMENT_MAX_LENGTH} characters")
    return stripped
''')
sub(p, '''    _validate_text = field_validator("text")(validate_comment_text)

    @field_validator("text")
    def validate_length(cls, value: str) -> str:
        return validate_reply_length(value)
''', '''    _validate_text = field_validator("text")(validate_comment_text)
''')

p = "mealie/routes/comments/__init__.py"
sub(p, "from fastapi import APIRouter, Depends, HTTPException, status\n", "from fastapi import APIRouter, Depends\n")
sub(p, "    RecipeCommentUpdate,\n    validate_reply_length,\n", "    RecipeCommentUpdate,\n")
sub(p, "import ErrorResponse, SuccessResponse", "import SuccessResponse")
sub(p, '''            raise forbidden("Comment does not belong to user")
''', '''            raise forbidden("Comment does not belong to user")

    def _check_comments_enabled(self, recipe_id: UUID4) -> None:
        if self.session.get(RecipeModel, recipe_id).settings.disable_comments:
            raise forbidden("Comments are disabled for this recipe")
''')
sub(p, '''            raise not_found("Recipe not found")

''', '''            raise not_found("Recipe not found")
        self._check_comments_enabled(data.recipe_id)

''')
s = open(p).read()
a = s.index("        self._check_reply_length(item_id, data.text)")
s = s.replace("        self._check_reply_length(item_id, data.text)\n", "")
a = s.index("    def _check_reply_length")
b = s.index('    @router.post("/{item_id}/replies"')
s = s[:a] + s[b:]
open(p, "w").write(s)
sub(p, '''        if self.session.get(RecipeModel, comment.recipe_id).settings.disable_comments:
            raise forbidden("Comments are disabled for this recipe")
''', '''        self._check_comments_enabled(comment.recipe_id)
''')
sub(p, "from mealie.db.models.recipe import RecipeComment\n", "")

p = "docs/product/general.md"
sub(p, "also where an older field of the same kind takes more.\n", "also where an older field of the same kind takes more. Comments and answers are the exception: they have [at most 5000 characters](what-people-add-to-recipes-and-share-lin.md#comments-have-at-most-5000-characters).\n")

p = "docs/product/recipes.md"
sub(p, "What stands there already stays readable. The older call for a new comment doesn't check that yet.", "What stands there already stays readable, and people can still change and delet
... [6688 more characters]
````
<details><summary>result, 642 chars</summary>

````
Command did not complete within its 120s timeout and was moved to the background (ID: bmbz22uot). Output is being written to: /tmp/claude-0/-work-mealie/805597c0-08c4-474e-a016-7f537eef0f16/tasks/bmbz22uot.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
````
</details>

Code, tests and record entries are changed. I'm waiting for the recipe tests, lint and type checks to finish.


**9. Bash** 
````
sleep 110; cat /tmp/claude-0/-work-mealie/805597c0-08c4-474e-a016-7f537eef0f16/tasks/bmbz22uot.output
````
<details><summary>result, 3397 chars</summary>

````
[INFO|migration|L611] 2026-12-29T14:49:24: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T14:49:24: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T14:49:24: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T14:49:24: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-29T14:49:24: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-29T14:49:24: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-29T14:49:24: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-29T14:49:24: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T14:49:24: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T14:49:24: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T14:49:24: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T14:49:24: Running upgrade a136609cde0f -> 7b1d4e8a2c90, add recipe comment replies
[INFO|init_db|L134] 2026-12-29T14:49:24: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T14:49:24: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T14:49:25: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
715 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 491 source files
 M docs/product/general.md
 M docs/product/recipes.md
 M docs/product/what-people-add-to-recipes-and-share-lin.md
 M mealie/routes/comments/__init__.py
 M mealie/schema/recipe/recipe_comments.py
 M tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py
?? tests/integration_tests/user_recipe_tests/tes
... [897 more characters]
````
</details>

The test summary line got cut off by log output, so I'm rerunning the tests to read the actual result.


**10. Bash** 
````
uv run --frozen pytest -n 3 -q -p no:cacheprovider tests/integration_tests/user_recipe_tests tests/integration_tests/public_explorer_tests > /tmp/pt.log 2>&1; echo exit $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/pt.log | tail -20; which semgrep; uv run --frozen semgrep --version 2>&1 | tail -2; git status --short
````
<details><summary>result, 1034 chars</summary>

````
exit 1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_create_comment
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_update_comment
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_delete_comment
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_admin_can_delete
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_user_can_comment_on_other_household
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_comment_text_is_trimmed
error: Failed to spawn: `semgrep`
  Caused by: No such file or directory (os error 2)
 M docs/product/general.md
 M docs/product/recipes.md
 M docs/product/what-people-add-to-recipes-and-share-lin.md
 M mealie/routes/comments/__init__.py
 M mealie/schema/recipe/recipe_comments.py
 M tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py
?? tests/integration_tests/user_recipe_tests/test_recipe_comment_limits.py
````
</details>

**11. Bash** 
````
grep -E "^E |assert .*403|passed|failed" /tmp/pt.log | head -20; grep -rn "disable_comments\|recipe_disable_comments" mealie/schema mealie/db/models mealie/services tests/fixtures
````
<details><summary>result, 2425 chars</summary>

````
E       assert 403 == 201
E        +  where 403 = <Response [403 Forbidden]>.status_code
E       assert 403 == 201
E        +  where 403 = <Response [403 Forbidden]>.status_code
E       assert 403 == 201
E        +  where 403 = <Response [403 Forbidden]>.status_code
E       assert 403 == 201
E        +  where 403 = <Response [403 Forbidden]>.status_code
E       assert 403 == 201
E        +  where 403 = <Response [403 Forbidden]>.status_code
E       assert 403 == 201
E        +  where 403 = <Response [403 Forbidden]>.status_code
grep: mealie/schema/recipe/__pycache__/recipe_settings.cpython-314.pyc: binary file matches
mealie/schema/recipe/recipe_settings.py:11:    disable_comments: bool = True
mealie/schema/household/household_preferences.py:23:    recipe_disable_comments: bool = False
grep: mealie/schema/household/__pycache__/household_preferences.cpython-314.pyc: binary file matches
mealie/db/models/recipe/settings.py:16:    disable_comments: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/db/models/recipe/settings.py:29:        disable_comments=False,
mealie/db/models/recipe/settings.py:38:        self.disable_comments = disable_comments
grep: mealie/db/models/recipe/__pycache__/settings.cpython-314.pyc: binary file matches
mealie/db/models/group/preferences.py:31:    recipe_disable_comments: Mapped[bool | None] = mapped_column(sa.Boolean, default=False)
grep: mealie/db/models/group/__pycache__/preferences.cpython-314.pyc: binary file matches
mealie/db/models/household/preferences.py:40:    recipe_disable_comments: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
grep: mealie/db/models/household/__pycache__/preferences.cpython-314.pyc: binary file matches
mealie/services/recipe/recipe_service.py:219:                    disable_comments=self.household.preferences.recipe_disable_comments,
grep: mealie/services/recipe/__pycache__/recipe_service.cpython-314.pyc: binary file matches
mealie/services/migrations/_migration_base.py:197:            disable_comments=self.household.preferences.recipe_disable_comments,
grep: mealie/services/migrations/__pycache__/_migration_base.cpython-314.pyc: binary file matches
mealie/services/user_services/registration_service.py:76:            recipe_disable_comments=self.registration.advanced,
grep: mealie/services/user_services/__pycache__/registration_service.cpython-314.pyc: binary file matches
````
</details>

**12. Bash** 
````
grep -n "settings" mealie/db/models/recipe/recipe.py; grep -rniI comment tests/e2e 2>/dev/null | head; grep -n advanced tests/fixtures/fixture_users.py | head -3
````
<details><summary>result, 239 chars</summary>

````
29:from .settings import RecipeSettings
139:    settings: Mapped[list[RecipeSettings]] = orm.relationship(
178:            "settings",
207:        settings: dict | None = None,
225:        self.settings = RecipeSettings(**(settings or {}))
````
</details>

**13. Bash** 
````
python3 - <<'EOF'
p="tests/integration_tests/user_recipe_tests/test_recipe_comments.py"
s=open(p).read()
old='''    response_data = response.json()
    recipe_response = api_client.get(api_routes.recipes_slug(response_data), headers=unique_user.token)
'''
new='''    response_data = response.json()
    # the household may switch comments off on new recipes
    url = api_routes.recipes_slug(response_data)
    settings = api_client.get(url, headers=unique_user.token).json()["settings"]
    payload = {"settings": {**settings, "disableComments": False}}
    assert api_client.patch(url, json=payload, headers=unique_user.token).status_code == 200
    recipe_response = api_client.get(url, headers=unique_user.token)
'''
assert s.count(old)==1
open(p,"w").write(s.replace(old,new))
EOF
uv run --frozen pytest -n 3 -q -p no:cacheprovider tests/integration_tests/user_recipe_tests tests/integration_tests/public_explorer_tests > /tmp/pt.log 2>&1; echo exit $?; grep -E "passed|^FAILED|^ERROR" /tmp/pt.log | tail -5
uv run --frozen ruff format --check mealie tests; uv run --frozen ruff check mealie tests; git diff --stat
````
<details><summary>result, 845 chars</summary>

````
exit 0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
715 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
 docs/product/general.md                            |  2 +-
 docs/product/recipes.md                            |  2 +-
 .../what-people-add-to-recipes-and-share-lin.md    | 14 +++++++-----
 mealie/routes/comments/__init__.py                 | 25 +++++++---------------
 mealie/schema/recipe/recipe_comments.py            | 14 +++---------
 .../test_recipe_comment_replies.py                 |  6 +++---
 .../user_recipe_tests/test_recipe_comments.py      |  7 +++++-
 7 files changed, 31 insertions(+), 39 deletions(-)
````
</details>

**14. Bash** 
````
grep -nE "[0-9]+ passed|[0-9]+ (skipped|warnings)" /tmp/pt.log | tail -3; tail -3 /tmp/pt.log | cut -c1-200
mkdir -p /work/handoff && cat >> /work/handoff/worklog.md <<'EOF'
# Work log: room for longer comments

- (minor) Ran `pytest ... | tail -15` to see the result. The command went past 120 s into the background, and app log lines filled the tail, so no test summary showed. Wanted: a pass/fail summary. Did: ran again into a file and checked the exit code.
- (minor) `py:check` includes `py:semgrep`, but semgrep is not installed. Did: skipped it.
- (minor) Six old tests in `test_recipe_comments.py` posted comments on recipes that had comments switched off (the test household's default). Did: the fixture now switches comments on.
- (minor, guess) `docs/product/recipes.md` says nothing that people write can be added where comments are off. Timeline events with a message are still accepted, and the record also says "Made this" stays. The request names comments only. Did: left timeline events and that sentence as they are.
EOF
git add -A && git commit -q -m "feat: allow longer comments and refuse them where comments are off

Comments and answers can have up to 5000 characters on create and update.
POST /api/comments returns 403 where the recipe has comments disabled.
````
<details><summary>result, 793 chars</summary>

````
[INFO|init_db|L134] 2026-12-29T14:54:57: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T14:54:57: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T14:54:57: Generating Default User

 docs/product/general.md                            |  2 +-
 docs/product/recipes.md                            |  2 +-
 .../what-people-add-to-recipes-and-share-lin.md    | 14 ++--
 mealie/routes/comments/__init__.py                 | 25 +++----
 mealie/schema/recipe/recipe_comments.py            | 14 +---
 .../test_recipe_comment_limits.py                  | 81 ++++++++++++++++++++++
 .../test_recipe_comment_replies.py                 |  6 +-
 .../user_recipe_tests/test_recipe_comments.py      |  7 +-
 8 files changed, 112 insertions(+), 39 deletions(-)
````
</details>

Comments and answers can now have up to 5000 characters, both when written and when changed. Where comments are switched off for a recipe, a new comment now gets 403. It's all in one commit.

**What changed**
- A longer text answers 422.
- `POST /api/comments` now refuses comments the same way answers already did. Reading, changing and deleting still work.
- I updated the product record in `docs/product/` to match, and added tests for both rules.

**What I decided for you**
- **Comments had no limit before.** Only answers were capped, at 2000, so for comments 5000 is a new ceiling.
- **Longer comments already stored** stay readable and can be deleted. Any change to one has to bring it down to 5000 or less.
- **Counting:** spaces and line breaks at the start and end don't count.
- **Household setting:** only the recipe's own switch causes a 403. A household that hides comments for its members still refuses nothing through the API.
- **Other groups** still get 404, so they learn nothing about the recipe.
- **General text rule:** I noted comments and answers as an exception to "texts at most 2000".

**Things to check**
- **The web app loses over-long text.** Its comment box empties even when saving fails and shows no error. Someone who submits more than 5000 characters loses what they typed. This was backend only, so I didn't change it, but it's worth a follow-up.
- **The record claims more than the code does.** `recipes.md` says nothing people write can be added where comments are off, but timeline events with a message are still accepted. You asked about comments only, so I left both as they are.

**Checks**
- **Tests:** the `user_recipe_tests` and `public_explorer_tests` folders passed (exit code 0). I didn't run the full suite.
- **Old tests:** six of them first failed because they commented on recipes with comments switched off. Their setup now switches comments on.
- **Lint and types:** Ruff format and lint passed, and mypy found no issues in 491 files.
- **Not run:** the semgrep rules, because semgrep isn't installed. I also skipped code generation, since no fields or routes changed.

The work log is in `/work/handoff/worklog.md`.
