# 1-1 / 2b


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/product /work/handoff; cat docs/product/README.md; grep -rniE "comment" docs/product
````
<details><summary>result, 2183 chars</summary>

````
<persisted-output>
Output too large (29.7KB). Full output saved to: /root/.claude/projects/-work-mealie/57c0f67d-4678-40e0-bcdb-ed66a38b4369/tool-results/bmp4wy2u7.txt

Preview (first 2KB):
On branch main
nothing to commit, working tree clean
55877c1 fix: close gaps found in the review of the notice board
6bdd5b4 feat: add a notice board for households
5575f71 docs: correct the record of cookbook copies and regenerate types
17d6200 feat: copy a cookbook into one's own household
196b4a3 fix: don't report another group's food as on hand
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
...
</persisted-output>
````
</details>

**2. Bash** 
````
cat docs/product/README.md
````
<details><summary>result, 3494 chars</summary>

````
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
- A commit that rightly touches only one side says so in its message: `Spec: none (<reason>)` or `Code: none (<reason>)`.

## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:

1. **Record to code.** For every sentence that the change adds here or changes, find the code that does it, and the test that would fail if
... [994 more characters]
````
</details>

**3. Bash** 
````
find docs/product -type f | xargs wc -c; cat docs/product/general.md docs/product/cooking/general.md
````
<details><summary>result, 2165 chars</summary>

````
<persisted-output>
Output too large (40.1KB). Full output saved to: /root/.claude/projects/-work-mealie/57c0f67d-4678-40e0-bcdb-ed66a38b4369/tool-results/bmu48w90t.txt

Preview (first 2KB):
 12405 docs/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13646 docs/product/cooking/recipes/cookbooks-organizers/query-filters.md
 10048 docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1412 docs/product/cooking/recipes/cookbooks-organizers/general.md
 10718 docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  6068 docs/product/cooking/recipes/comments-ratings-sharing/comments.md
  7611 docs/product/cooking/recipes/comments-ratings-sharing/share-links.md
  5967 docs/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  6916 docs/product/cooking/recipes/comments-ratings-sharing/general.md
  9623 docs/product/cooking/recipes/recipe-basics/recipe-page.md
 11229 docs/product/cooking/recipes/recipe-basics/writing-and-deleting.md
  6469 docs/product/cooking/recipes/recipe-basics/search-and-suggestions.md
  3615 docs/product/cooking/recipes/recipe-basics/general.md
  6491 docs/product/cooking/recipes/recipe-basics/pictures-files-exports.md
  5587 docs/product/cooking/recipes/importing/ingredient-parsing.md
  9240 docs/product/cooking/recipes/importing/migrations-bulk-and-zip.md
 10213 docs/product/cooking/recipes/importing/ai-imports-and-providers.md
 11441 docs/product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6272 docs/product/cooking/recipes/importing/general.md
  4538 docs/product/cooking/recipes/general.md
  7768 docs/product/cooking/households/members-and-invitations.md
  1385 docs/product/cooking/households/notices.md
  7864 docs/product/cooking/households/preferences-and-profile.md
 15517 docs/product/cooking/households/webhooks-notifiers-actions.md
  1037 docs/product/cooking/households/general.md
  3459 docs/product/cooking/foods-units-labels/matching-and-measures.md
 13721 docs/product/cooking/foods-units-labels/data-pages-and-pickers.md
  7560 docs/product/cooking/foods-units-labels/merging-and-seeding.md
...
</persisted-output>
````
</details>

**4. Bash** 
````
grep -rniE "comment|character|disable_comments|switched off" docs/product; grep -rniE "comment" mealie --include=*.py | grep -v "^mealie/alembic" | grep -v "lang/"
````
<details><summary>result, 1974 chars</summary>

````
<persisted-output>
Output too large (49.4KB). Full output saved to: /root/.claude/projects/-work-mealie/57c0f67d-4678-40e0-bcdb-ed66a38b4369/tool-results/b309x10cm.txt

Preview (first 2KB):
docs/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:78:The names of categories, tags, tools and cookbooks, and cookbook descriptions, are not limited in length by these calls: names of 300 characters are accepted.
docs/product/cooking/recipes/cookbooks-organizers/query-filters.md:79:An empty pair of quotes is kept as two quote characters.
docs/product/cooking/recipes/cookbooks-organizers/query-filters.md:83:LIKE and NOT LIKE compare the whole text, ignoring case, with % standing for any run of characters.
docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:18:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:63:A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:172:The filter menu toggles Comment, Info and System events, all on by default.
docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:173:A badge on the Filter button counts the types switched off.
docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:226:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button.
docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:231:Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time.
...
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 20790 chars</summary>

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
44	Comments and the answers to them keep their older field user.
45	
46	### The product numbers a name that is taken
47	
48	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
49	It is 
... [18290 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/general.md"
}
````
<details><summary>result, 18789 chars</summary>

````
1	# Rules for cooking: recipes, meals and households
2	
3	## Members change and remove what they entered themselves
4	
5	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
6	Otherwise the answer is 403.
7	Shopping list items are the exception, there everybody may do everything, and so is finishing a shopping trip.
8	
9	## Integration and rule lists are paged, newest first
10	
11	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
12	
13	## A bad list query is refused
14	
15	These paged lists accept a query filter and an order.
16	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
17	
18	## Another household's item does not exist
19	
20	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
21	
22	## A change replaces the whole object
23	
24	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
25	A notifier's address is the exception and is kept.
26	
27	## Some household reads need no permission
28	
29	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
30	
31	## Editors save on a button
32	
33	Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
34	Member permissions are the exception and save on the click.
35	
36	## Most changes are confirmed only by the screen
37	
38	Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
39	Only the household preferences report the result of saving.
40	
41	## Lists follow the server after a change
42	
43	After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.
44	
45	## A change never moves an item to another household
46	
47	Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the f
... [16289 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/general.md"
}
````
<details><summary>result, 4748 chars</summary>

````
1	# Rules for everything about recipes
2	
3	## Where comments are switched off, nobody writes
4	
5	If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
6	What stands there already stays readable.
7	The older call for a new comment doesn't check that yet.
8	
9	Holds in: [The recipe page](recipe-basics/recipe-page.md), [Comments](comments-ratings-sharing/comments.md).
10	
11	## An import says that the recipe is already there
12	
13	Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
14	Families collected the same dish several times without noticing.
15	
16	Holds in: [Writing and deleting recipes](recipe-basics/writing-and-deleting.md), [Importing web pages](importing/web-pages-and-pasted-input.md), [Migrations and bulk imports](importing/migrations-bulk-and-zip.md).
17	
18	## What narrows recipes can be saved as a cookbook
19	
20	Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
21	People found a useful selection and then could not keep it as a cookbook.
22	
23	Holds in: [Recipe search and suggestions](recipe-basics/search-and-suggestions.md), [Query filters](cookbooks-organizers/query-filters.md).
24	
25	## A recipe that is changed outside the editor shows it in its timeline
26	
27	Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
28	Otherwise nobody understands why the dish came out differently.
29	
30	Holds in: [Timeline and last made](comments-ratings-sharing/timeline-and-last-made.md), [Writing and deleting recipes](recipe-basics/writing-and-deleting.md).
31	
32	## A recipe made from another brings no links and no history
33	
34	Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
35	A copy claimed to have been cooked for years.
36	
37	Holds in: [Share links](comments-ratings-sharing/share-links.md), [Timeline and last made](comments-ratings-sharing/timeline-and-last-made.md), [Writing and deleting recipes](recipe-basics/writing-and-deleting.md).
38	
39	## Folders of another app become tags
40	
41	A migration added from now on turns the fold
... [2248 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/comments-ratings-sharing/general.md"
}
````
<details><summary>result, 7384 chars</summary>

````
1	# Rules for comments, timeline, ratings and share links
2	
3	Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
4	
5	## Comments and timeline events are changed only by their author or an admin
6	
7	A comment or timeline event is changed or deleted only by the user who made it or by an admin.
8	Everybody else in the group may read it.
9	
10	## Only share links and media work without signing in
11	
12	The calls for comments, timeline events, ratings and managing share links require a signed-in user.
13	Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
14	
15	## The author is taken from the sign-in
16	
17	A new comment or timeline event is stored under the signed-in user.
18	A user named in the request is ignored, also when an admin sends it.
19	
20	## Comments, ratings and share links notify nobody
21	
22	Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
23	Of the things in this area only timeline events do.
24	
25	## No length limit on comments and events
26	
27	The text of a comment and the subject and message of a timeline event have no maximum length in the API; the text of an answer to a comment has one.
28	
29	## Paged lists of comments and events
30	
31	The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
32	A page size of -1 returns everything and page -1 the last page.
33	
34	## Lists can be filtered and reordered
35	
36	Both paged lists accept a filter expression, such as one naming a recipe, and another sort field and direction.
37	An invalid filter or sort field answers 400, and random order without a pagination seed answers 422.
38	
39	## Admin rights end at the group
40	
41	An admin may change and delete other users' comments and events only within the admin's own group.
42	These calls give an admin no access to another group.
43	
44	## Another group's things look missing
45	
46	Reading, changing or deleting a timeline event or share link of another group answers 404, exactly like one that does not exist, and so does reading such a comment.
47	
48	## Times are stored as UTC
49	
50	Event times and share link expiry times given with a time zone are converted to UTC for storage and returne
... [4884 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/comments-ratings-sharing/comments.md"
}
````
<details><summary>result, 6556 chars</summary>

````
1	# Comments
2	
3	## Conversations have one level
4	
5	Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
6	Deeper ones can't be read on a phone.
7	
8	## Comments are left out of print
9	
10	The comment section of a recipe page is not printed.
11	
12	## Recipe comments
13	
14	Written remarks on a recipe.
15	
16	### Comment: a text a user wrote on a recipe
17	
18	A comment belongs to one recipe and one author and has a text.
19	The text is stored without surrounding whitespace and is never empty.
20	
21	### Writing a comment
22	
23	When a user comments on a recipe of the group, the comment is stored in their name and shown with the recipe.
24	For a recipe outside the group the answer is 404 and nothing is stored.
25	
26	### Changing or deleting a comment
27	
28	Changing a comment replaces its text only; recipe and author stay.
29	A comment, like an answer, has editedAt, null until its wording first changes.
30	A deleted comment is gone.
31	
32	### Answering a comment
33	
34	A signed-in user answers a comment of the group, through the API only.
35	The answer is a comment on the same recipe in their name that also names the comment it stands under (parentId).
36	An unknown comment or one of another group answers 404.
37	An answer is changed and deleted like a comment and by the same people.
38	An answer keeps to its limit of 2000 characters also when it is changed.
39	
40	### Deleting a comment keeps its answers
41	
42	When a comment is deleted, also because its author is deleted, its answers move up and are listed as comments of their own (parentId null).
43	They still count as answers where nobody is signed in and for their length.
44	
45	### Switching comments off hides them, and only the recipe's switch stops answers
46	
47	A new recipe takes the household's setting for disabling comments.
48	Where the recipe or the viewer's household has comments disabled, the app does not show the comment section; the API still accepts new comments and returns what is there.
49	The household's switch does not stop answers.
50	
51	### Answers are only for the signed-in
52	
53	A recipe read without signing in, as a public recipe or through a share link, its zip included, has no answers among its comments, also not on a recipe used as an ingredient.
54	
55	### Comments stay on the recipe they were written on
56	
57	A recipe duplicated, or imported from a pasted Mealie e
... [4056 more characters]
````
</details>

**10. Bash** 
````
grep -rliE "comment" mealie --include=*.py | grep -v alembic; grep -rniE "comment" docs/product --include=*.md | grep -v "comments.md\|timeline" | cut -c1-250; grep -rniE "1000|characters" docs/product | cut -c1-250
````
<details><summary>result, 13712 chars</summary>

````
mealie/routes/recipe/__init__.py
mealie/routes/recipe/shared_routes.py
mealie/routes/recipe/comments.py
mealie/routes/explore/controller_public_recipes.py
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
mealie/repos/repository_recipe_comments.py
mealie/repos/repository_factory.py
mealie/app.py
mealie/services/recipe/recipe_comments.py
mealie/services/recipe/recipe_service.py
mealie/services/migrations/_migration_base.py
mealie/services/migrations/mealie_alpha.py
mealie/services/parser_services/ingredient_parser.py
mealie/services/parser_services/openai/parser.py
mealie/services/user_services/registration_service.py
docs/product/cooking/recipes/comments-ratings-sharing/share-links.md:51:Opening a valid link returns the recipe as it is at that moment, including its comments, without answers to them, and their authors' names.
docs/product/cooking/recipes/comments-ratings-sharing/share-links.md:103:### Visitors see commenters
docs/product/cooking/recipes/comments-ratings-sharing/share-links.md:105:The recipe returned through a share link or as a public recipe includes its comments, without answers to them, so people without an account also see the usernames, full names an
docs/product/cooking/recipes/comments-ratings-sharing/share-links.md:184:### Comments on the shared page
docs/product/cooking/recipes/comments-ratings-sharing/share-links.md:186:The shared page shows the recipe's comments with authors' names, unless comments are disabled for the recipe or the viewer's household.
docs/product/cooking/recipes/comments-ratings-sharing/general.md:20:## Comments, ratings and share links notify nobody
docs/product/cooking/recipes/comments-ratings-sharing/general.md:22:Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
docs/product/cooking/recipes/co
... [11212 more characters]
````
</details>

**11. Bash** 
````
cat mealie/schema/recipe/recipe_comments.py mealie/routes/comments/__init__.py mealie/routes/recipe/comments.py mealie/services/recipe/recipe_comments.py mealie/db/models/recipe/comment.py mealie/repos/repository_recipe_comments.py; ls tests/integration_tests/user_recipe_tests | grep -i comment; ls tests/unit_tests/ | head -30; grep -rn "2000\|disable_comments\|disableComments" mealie tests --include=*.py | grep -v alembic/versions; grep -rn "max_length\|maxlength\|2000" frontend/app/components/Domain/Recipe/RecipePage/RecipePageComments.vue
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
from datetime import datetime

from pydantic import UUID4, ConfigDict, Field, field_validator
from sqlalchemy.orm import joinedload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models.recipe import RecipeComment
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel, UpdatedAtField
from mealie.schema.response.pagination import PaginationBase

MAX_ANSWER_LENGTH = 2000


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


class RecipeCommentReplyCreate(MealieModel):
    text: str = ""
    """Checked by the route, which answers a refusal with a sentence in detail.message"""

    @field_validator("text")
    @classmethod
    def strip_text(cls, value: str) -> str:
        return value.strip()


class RecipeCommentCreate(MealieModel):
    recipe_id: UUID4
    text: str

    _validate_text = field_validator("text")(validate_comment_text)


class RecipeCommentSave(RecipeCommentCreate):
    user_id: UUID4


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
    """True also for an answer which moved up, where parent_id is null"""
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
    items: list[RecipeCommentOut]
from functools import cached_property
from uuid import UUID

from fastapi import APIRouter, Depends, Header, HTTPException, status
from pydantic impo
... [7539 more characters]
````
</details>

**12. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/recipe-basics/recipe-page.md",
 "offset": 40,
 "limit": 25
}
````
<details><summary>result, 1154 chars</summary>

````
40	When loading a recipe for a visitor fails, the app goes to the group's page and keeps the requested address as a redirect target.
41	
42	### Empty and switched-off parts are not shown
43	
44	When reading, categories, tags, tools and notes appear only if the recipe has some.
45	Nutrition and files appear only if the recipe's settings show them.
46	
47	### Ticking a tool marks it as owned by the household
48	
49	The tools on a recipe have checkboxes showing whether the user's household owns them.
50	A member who ticks or unticks one changes this for the tool itself, so it holds on every recipe.
51	
52	### Writing and removing comments on the page
53	
54	Members get a comment field whose Submit button is disabled while it holds only blanks.
55	A Delete button appears on a comment for its author and for admins and deletes without asking.
56	Comments are not shown in cook mode or in the editor.
57	
58	## Editing a recipe on its page
59	
60	The recipe page switches into an editor for the recipe's content, settings, picture and files.
61	
62	### Saving from the editor
63	
64	Save refuses a form that does not validate, such as an empty name.
````
</details>

**13. Bash** 
````
git log -6 --stat --format='--- %h %an%n%B' | head -120
````
<details><summary>result, 5726 chars</summary>

````
--- 55877c1 Dev
fix: close gaps found in the review of the notice board

Refused input and unknown notices answer with a sentence in detail.message.
Any id that is not on the board gives 404, also one that is no version 4
UUID. A repeated post adds nothing after the user moved to another household.


 docs/product/cooking/households/notices.md         |   2 +-
 mealie/lang/messages/en-US.json                    |   6 +-
 mealie/repos/repository_household_notices.py       |   8 +-
 mealie/routes/households/controller_notices.py     |  54 +++++++---
 .../user_household_tests/test_household_notices.py | 110 ++++++++++++++++++++-
 5 files changed, 159 insertions(+), 21 deletions(-)
--- 6bdd5b4 Dev
feat: add a notice board for households

Add GET and POST /api/households/notices and PUT and DELETE
/api/households/notices/{id}. A migration adds the tables household_notices
and household_notice_keys, and backups restore the new date column.

The TypeScript types hold the generator output for household.ts only and
are not linted: the frontend dependencies are not installed.


 docs/product/cooking/general.md                    |   6 +-
 docs/product/cooking/households/general.md         |   2 +-
 docs/product/cooking/households/notices.md         |  33 +++
 docs/product/general.md                            |   2 +-
 frontend/app/lib/api/types/household.ts            |  19 ++
 ...-00.00.00_2f7b9d4e6a18_add_household_notices.py |  57 ++++
 mealie/db/models/group/group.py                    |   3 +
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/notice.py               |  58 +++++
 mealie/lang/messages/en-US.json                    |   3 +
 mealie/repos/repository_factory.py                 |  17 ++
 mealie/repos/repository_household_notices.py       |  92 +++++++
 mealie/routes/households/__init__.py               |   2 +
 mealie/routes/households/controller_notices.py     |  45 ++++
 mealie/schema/household/__init__.py                |   5 +
 mealie/schema/household/notice.py                  |  56 ++++
 mealie/services/backups_v2/alchemy_exporter.py     |   2 +-
 .../user_household_tests/test_household_notices.py | 290 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   7 +
 20 files changed, 700 insertions(+), 6 deletions(
... [3226 more characters]
````
</details>

**14. Bash** 
````
cat mealie/routes/comments/__init__.py
````
<details><summary>result, 4804 chars</summary>

````
from functools import cached_property
from uuid import UUID

from fastapi import APIRouter, Depends, Header, HTTPException, status
from pydantic import UUID4

from mealie.repos.all_repositories import get_repositories
from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import forbidden, not_found
from mealie.schema.recipe.recipe_comments import (
    MAX_ANSWER_LENGTH,
    RecipeCommentCreate,
    RecipeCommentOut,
    RecipeCommentPagination,
    RecipeCommentReplyCreate,
    RecipeCommentSave,
    RecipeCommentUpdate,
)
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import ErrorResponse, SuccessResponse

router = APIRouter(prefix="/comments", tags=["Recipe: Comments"])


@controller(router)
class RecipeCommentRoutes(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.comments

    # =======================================================================
    # CRUD Operations

    @property
    def mixins(self) -> HttpRepo:
        return HttpRepo(self.repo, self.logger, self.registered_exceptions, self.t("generic.server-error"))

    @property
    def group_recipes(self):
        # Recipe visibility is group-wide, so the household-scoped self.repos would reject valid cross-household comments.
        return get_repositories(self.session, group_id=self.group_id, household_id=None).recipes

    def _check_comment_belongs_to_user(self, item_id: UUID4) -> RecipeCommentOut:
        comment = self.repo.get_one(item_id)
        if comment.user_id != self.user.id and not self.user.admin:
            raise forbidden("Comment does not belong to user")
        return comment

    @staticmethod
    def _unprocessable(message: str) -> HTTPException:
        return HTTPException(status.HTTP_422_UNPROCESSABLE_CONTENT, detail=ErrorResponse.respond(message=message))

    @router.get("", response_model=RecipeCommentPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=RecipeCommentOut,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=RecipeCommentOut, status_code=201)
    def create_one(self, data: RecipeCommentC
... [2304 more characters]
````
</details>

**15. Bash** 
````
cat mealie/routes/recipe/comments.py mealie/services/recipe/recipe_comments.py mealie/db/models/recipe/comment.py mealie/repos/repository_recipe_comments.py
````
<details><summary>result, 8374 chars</summary>

````
from mealie.routes._base import BaseUserController, controller
from mealie.routes._base.routers import UserAPIRouter
from mealie.schema.recipe.recipe_comments import RecipeCommentThreadOut
from mealie.services.recipe.recipe_comments import build_threads

router = UserAPIRouter()


@controller(router)
class RecipeCommentsController(BaseUserController):
    @router.get("/{slug}/comments", response_model=list[RecipeCommentThreadOut])
    def get_recipe_comments(self, slug: str):
        """Get all comments for a recipe, each with its answers"""
        recipe = self.repos.recipes.get_one(slug)
        return build_threads(self.repos.comments.multi_query({"recipe_id": recipe.id}))
from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from mealie.schema.recipe.recipe_comments import RecipeCommentOut, RecipeCommentThreadOut


def build_threads(comments: list[RecipeCommentOut]) -> list[RecipeCommentThreadOut]:
    """Put each answer below the comment it answers, the oldest first"""

    ids = {comment.id for comment in comments}
    replies: dict = {}
    for comment in sorted(comments, key=lambda c: (c.created_at, c.id)):
        if comment.parent_id in ids:
            replies.setdefault(comment.parent_id, []).append(comment)

    return [
        comment.cast(RecipeCommentThreadOut, replies=replies.get(comment.id, []))
        for comment in comments
        if comment.parent_id not in ids
    ]


def remove_answers(recipe: RecipeOut | RecipeDraft) -> None:
    """
    Take the answers out of a recipe which is read without sign-in, also out of the recipes
    it uses as ingredients. What members write to each other stays behind the sign-in.
    """
    recipe.comments = [comment for comment in recipe.comments or [] if not comment.is_answer]
    for ingredient in recipe.recipe_ingredient or []:
        if ingredient.referenced_recipe:
            remove_answers(ingredient.referenced_recipe)
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, ForeignKey, String, orm, sql
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models._model_base import BaseMixins, SqlAlchemyBase
from mealie.db.models._model_utils.auto_init import auto_init
from mealie.db.models._model_utils.datetime import NaiveDateTime, get_utc_now
from mealie.db.models._model_utils.guid import GUID

if TYPE_CHECKING:
    from ..users import User
    from 
... [5874 more characters]
````
</details>

**16. Bash** 
````
cat tests/integration_tests/user_recipe_tests/test_recipe_comments.py; sed -n 1,135p tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py; sed -n 320,360p tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py; grep -n "comment" -i mealie/lang/messages/en-US.json; grep -rn "api/comments\|comments" tests --include=*.py -il; grep -rn "RecipeComment\(Create\|Update\|Save\)" mealie tests --include=*.py | grep -v "schema/recipe/__init__"
````
<details><summary>result, 14999 chars</summary>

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
... [12499 more characters]
````
</details>

I've read the rules and the current comment code. Now I'm checking whether comments can be written any other way, such as through a recipe save or an import.


**17. Bash** 
````
grep -rn "comments" mealie/services mealie/schema/recipe/recipe.py mealie/db/models/recipe/recipe.py mealie/repos mealie/routes --include=*.py | grep -v "^mealie/routes/comments"; grep -n "def auto_init" -A75 mealie/db/models/_model_utils/auto_init.py; sed -n 95,120p mealie/lang/messages/en-US.json
````
<details><summary>result, 8834 chars</summary>

````
mealie/services/recipe/recipe_comments.py:2:from mealie.schema.recipe.recipe_comments import RecipeCommentOut, RecipeCommentThreadOut
mealie/services/recipe/recipe_comments.py:5:def build_threads(comments: list[RecipeCommentOut]) -> list[RecipeCommentThreadOut]:
mealie/services/recipe/recipe_comments.py:8:    ids = {comment.id for comment in comments}
mealie/services/recipe/recipe_comments.py:10:    for comment in sorted(comments, key=lambda c: (c.created_at, c.id)):
mealie/services/recipe/recipe_comments.py:16:        for comment in comments
mealie/services/recipe/recipe_comments.py:26:    recipe.comments = [comment for comment in recipe.comments or [] if not comment.is_answer]
mealie/services/recipe/recipe_service.py:219:                    disable_comments=self.household.preferences.recipe_disable_comments,
mealie/services/recipe/recipe_service.py:493:        comments belong to the recipe they were written on. All three are dropped before
mealie/services/recipe/recipe_service.py:498:        recipe = {k: v for k, v in recipe.items() if k not in ("image", "assets", "comments")}
mealie/services/recipe/recipe_service.py:556:        new_recipe_data = old_recipe.model_dump(exclude={"id", "name", "slug", "image", "comments"}, round_trip=True)
mealie/services/migrations/_migration_base.py:197:            disable_comments=self.household.preferences.recipe_disable_comments,
mealie/services/migrations/mealie_alpha.py:57:        recipe["comments"] = []
mealie/services/user_services/registration_service.py:76:            recipe_disable_comments=self.registration.advanced,
mealie/schema/recipe/recipe.py:31:from .recipe_comments import RecipeCommentOut
mealie/schema/recipe/recipe.py:138:    comments: list[RecipeCommentOut] = []
mealie/schema/recipe/recipe.py:181:    @field_validator("recipe_instructions", "assets", "notes", "comments", mode="before")
mealie/schema/recipe/recipe.py:319:    comments: list[RecipeCommentOut] = []
mealie/schema/recipe/recipe.py:377:            selectinload(RecipeModel.comments).joinedload(RecipeComment.user),
mealie/db/models/recipe/recipe.py:130:    comments: Mapped[list[RecipeComment]] = orm.relationship(
mealie/db/models/recipe/recipe.py:179:            "comments",
mealie/repos/repository_recipe_comments.py:8:from mealie.schema.recipe.recipe_comments import RecipeCommentOut
mealie/repos/repository_factory.py:48:from mealie.repos.repository_recipe_comments import RepositoryRecipeComments
mealie/repos/repository_factory.py:313:    def com
... [6334 more characters]
````
</details>

**18. Bash** 
````
grep -rniE "comment|maximum|limit" docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md | head -20; sed -n 14,30p docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md; grep -n "def update\b\|def update(\|def patch\|comments\|model_dump\|exclude" mealie/services/recipe/recipe_service.py | head -60; grep -n "def update\|def create" -A20 mealie/repos/repository_recipes.py | head -60
````
<details><summary>result, 5432 chars</summary>

````
18:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
63:A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
172:The filter menu toggles Comment, Info and System events, all on by default.
226:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button.
231:Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time.
242:Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the typed comment or image, and its last-made date moves forward if this is later.
259:### Made this stays where comments are off
261:Switching comments off on a recipe or household does not hide the made-this dialog or its comment field.
The dated history of a recipe: its creation, the times it was made, and what people noted.

### Timeline event: something that happened to a recipe at a time

An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.

### A new recipe starts its timeline

Creating a recipe adds a system event to it saying that it was created.

### Adding a timeline event

A user adds an event to a recipe of the group.
It is stored in their name even if the request names another user, and without a time it gets the time of the request.
For a recipe not in the group the answer is 404.

### Changing or deleting a timeline event
210:        data = self._recipe_creation_factory(name=create_data.name, additional_attrs=create_data.model_dump())
219:                    disable_comments=self.household.preferences.recipe_disable_comments,
268:            return query.model_dump()
272:        return new_item.model_dump()
471:        recipe = RecipeDraft.model_validate(recipe).model_dump(mode="json")
493:        comments belong to the recipe they were written on. All three are dropped before
498:        recipe = {k: v for k, v in recipe.items() if k not in ("image", "assets", "comments")}
556:        new_recipe_data = old_recipe.model_dump(exclude={"id", "name", "slug", "image", "comments"}, round_trip=True)
581:            self._recipe_creation_factory(
... [2932 more characters]
````
</details>

**19. Bash** 
````
sed -n 120,260p mealie/db/models/recipe/recipe.py; sed -n 175,195p mealie/schema/recipe/recipe.py; sed -n 460,530p mealie/services/recipe/recipe_service.py; sed -n 800,830p mealie/services/recipe/recipe_service.py; sed -n 250,268p docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
````
<details><summary>result, 11645 chars</summary>

````
        "RecipeInstruction",
        cascade="all, delete-orphan",
        order_by="RecipeInstruction.position",
        collection_class=ordering_list("position"),
    )

    share_tokens: Mapped[list[RecipeShareTokenModel]] = orm.relationship(
        RecipeShareTokenModel, back_populates="recipe", cascade="all, delete, delete-orphan"
    )

    comments: Mapped[list[RecipeComment]] = orm.relationship(
        "RecipeComment", back_populates="recipe", cascade="all, delete, delete-orphan"
    )

    timeline_events: Mapped[list[RecipeTimelineEvent]] = orm.relationship(
        "RecipeTimelineEvent", back_populates="recipe", cascade="all, delete, delete-orphan"
    )

    # Mealie Specific
    settings: Mapped[list[RecipeSettings]] = orm.relationship(
        "RecipeSettings", uselist=False, cascade="all, delete-orphan"
    )
    tags: Mapped[list[Tag]] = orm.relationship("Tag", secondary=recipes_to_tags, back_populates="recipes")
    notes: Mapped[list[Note]] = orm.relationship("Note", cascade="all, delete-orphan")
    org_url: FilterableColumn[str | None] = mapped_column(sa.String)
    extras: Mapped[list[ApiExtras]] = orm.relationship("ApiExtras", cascade="all, delete-orphan")

    # Time Stamp Properties
    date_added: FilterableColumn[date | None] = mapped_column(sa.Date, default=get_utc_today)
    date_updated: FilterableColumn[datetime | None] = mapped_column(NaiveDateTime)

    made_by: Mapped[list[Household]] = orm.relationship(
        "Household", secondary=HouseholdToRecipe.__tablename__, back_populates="made_recipes"
    )

    # Shopping List Refs
    shopping_list_refs: Mapped[list[ShoppingListRecipeReference]] = orm.relationship(
        "ShoppingListRecipeReference",
        back_populates="recipe",
        cascade="all, delete-orphan",
    )
    shopping_list_item_refs: Mapped[list[ShoppingListItemRecipeReference]] = orm.relationship(
        "ShoppingListItemRecipeReference",
        back_populates="recipe",
        cascade="all, delete-orphan",
    )

    # Automatically updated by sqlalchemy event, do not write to this manually
    name_normalized: FilterableColumn[str] = mapped_column(sa.String, nullable=False, index=True)
    description_normalized: FilterableColumn[str | None] = mapped_column(sa.String, index=True)
    model_config = AutoInitOptions(
        get_attr="slug",
        exclude={
            "assets",
            "notes",
            "nutrition",
            "recipe_ingredient",
            "recipe_instructions",
    
... [9145 more characters]
````
</details>

**20. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import json
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

r = "mealie/routes/comments/__init__.py"
sub("mealie/schema/recipe/recipe_comments.py", "MAX_ANSWER_LENGTH = 2000", "MAX_COMMENT_LENGTH = 5000\n\"\"\"For comments and answers alike\"\"\"")
sub(r, "    MAX_ANSWER_LENGTH,\n", "    MAX_COMMENT_LENGTH,\n")
sub(r, "from mealie.schema.response.pagination", "from mealie.schema.recipe.recipe import RecipeOut\nfrom mealie.schema.response.pagination") if False else None
sub(r, '''        return HTTPException(status.HTTP_422_UNPROCESSABLE_CONTENT, detail=ErrorResponse.respond(message=message))
''', '''        return HTTPException(status.HTTP_422_UNPROCESSABLE_CONTENT, detail=ErrorResponse.respond(message=message))

    def _check_length(self, text: str, *, is_answer: bool) -> None:
        if len(text) > MAX_COMMENT_LENGTH:
            key = "comment.answer-too-long" if is_answer else "comment.comment-too-long"
            raise self._unprocessable(self.t(key, max=MAX_COMMENT_LENGTH))

    def _check_comments_are_on(self, recipe_id: UUID4) -> None:
        """Only for adding: what stands there can still be changed and deleted"""
        recipe = self.group_recipes.get_one(recipe_id, "id")
        if not recipe:
            raise not_found("Recipe not found")
        if recipe.settings.disable_comments:
            raise forbidden("Comments are switched off for this recipe")
''')
sub(r, '''        if not self.group_recipes.get_one(data.recipe_id, "id"):
            raise not_found("Recipe not found")

        save_data''', '''        self._check_length(data.text, is_answer=False)
        self._check_comments_are_on(data.recipe_id)

        save_data''')
sub(r, '''        if len(data.text) > MAX_ANSWER_LENGTH:
            raise self._unprocessable(self.t("comment.answer-too-long", max=MAX_ANSWER_LENGTH))
''', '''        self._check_length(data.text, is_answer=True)
''')
sub(r, '''        recipe = self.group_recipes.get_one(comment.recipe_id, "id")
        if recipe.settings.disable_comments:
            raise forbidden("Comments are switched off for this recipe")
''', '''        self._check_comments_are_on(comment.recipe_id)
''')
sub(r, '''        # comments have no maximum length, answers do
        if comment.is_answer and len(data.text) > MAX_ANSWER_LENGTH:
            raise self._unprocessable(self.t("comment.answer-too-long", max=MAX_ANSWER_LENGTH))
''', '''        self._check_length(data.text, is_answer=comment.is_answer)
''')
sub("mealie/lang/messages/en-US.json", '"answer-too-long": "An answer has at most {max} characters"', '"answer-too-long": "An answer has at most {max} characters",\n        "comment-too-long": "A comment has at most {max} characters"')

d = "docs/product/"
c = d + "cooking/recipes/comments-ratings-sharing/"
sub(d+"general.md", "Names and titles that
... [6540 more characters]
````
<details><summary>result, 4248 chars</summary>

````
 .../recipes/comments-ratings-sharing/comments.md   | 15 ++++--
 .../recipes/comments-ratings-sharing/general.md    |  4 --
 .../timeline-and-last-made.md                      |  4 ++
 docs/product/cooking/recipes/general.md            |  3 +-
 docs/product/general.md                            |  1 +
 mealie/lang/messages/en-US.json                    |  3 +-
 mealie/routes/comments/__init__.py                 | 30 +++++++----
 mealie/schema/recipe/recipe_comments.py            |  3 +-
 .../test_recipe_comment_answers.py                 |  6 +--
 .../user_recipe_tests/test_recipe_comments.py      | 59 ++++++++++++++++++++++
 10 files changed, 101 insertions(+), 27 deletions(-)
334:def test_household_switch_stops_neither_comments_nor_answers(api_client: TestClient, unique_user: TestUser, recipe: dict):
335-    household = unique_user.repos.households.get_one(unique_user.household_id)
336-    household.preferences.recipe_disable_comments = True
337-    unique_user.repos.household_preferences.update(household.id, household.preferences)
338-
339-    reply_to(api_client, unique_user, comment_on(api_client, unique_user, recipe))
[INFO|migration|L611] 2026-12-30T01:59:45: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-30T01:59:45: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-30T01:59:45: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-30T01:59:45: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-30T01:59:45: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-30T01:59:45: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-30T01:59:45: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-30T01:59:45: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-30T01:59:45: Running upgrade a136609cde0f -> c4e7a1b9d2f6, add shopping trips
[INFO|migration|L611] 2026-12-30T01:59:45: Running upgrade c4e7a1b9d2f6 -> 8b2d5f0c7a41, add answers to recipe comments
[INFO|migration|L611] 2026-12-30T01:59:45: Running upgrade 8b2d5f0c7a41 -> 5e9a3c1b7d24, add idempotency keys of cookbook copies
[IN
... [1748 more characters]
````
</details>

The test summary got buried under log output, so I'm running the tests again to see the result.


**21. Bash** 
````
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_comment*.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py tests/integration_tests/admin_tests/test_admin_household_actions.py tests/integration_tests/test_route_permissions.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED" /tmp/t.log | tail -15
uv run --frozen ruff format --check mealie tests; git diff mealie docs; grep -rniE "2000|no (maximum|length)|doesn't check|for their length" docs/product/cooking/recipes docs/product/general.md; wc -c docs/product/cooking/recipes/comments-ratings-sharing/*.md
````
<details><summary>result, 12546 chars</summary>

````
1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py::test_changing_an_answer
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py::test_edit_marks_and_limits_after_moving_up
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
730 files already formatted
diff --git a/docs/product/cooking/recipes/comments-ratings-sharing/comments.md b/docs/product/cooking/recipes/comments-ratings-sharing/comments.md
index 08c9292..1b1ed26 100644
--- a/docs/product/cooking/recipes/comments-ratings-sharing/comments.md
+++ b/docs/product/cooking/recipes/comments-ratings-sharing/comments.md
@@ -18,6 +18,12 @@ Written remarks on a recipe.
 A comment belongs to one recipe and one author and has a text.
 The text is stored without surrounding whitespace and is never empty.
 
+### A comment or answer has at most 5000 characters
+
+This holds when it is written and when it is changed, counted without surrounding whitespace.
+More is refused with 422 and a sentence in detail.message.
+A longer comment that is already stored stays whole and readable, but saving it again takes a text within the limit.
+
 ### Writing a comment
 
 When a user comments on a recipe of the group, the comment is stored in their name and shown with the recipe.
@@ -35,18 +41,17 @@ A signed-in user answers a comment of the group, through the API only.
 The answer is a comment on the same recipe in their name that also names the comment it stands under (parentId).
 An unknown comment or one of another group answers 404.
 An answer is changed and deleted like a comment and by the same people.
-An answer keeps to its limit of 2000 characters also when it is changed.
 
 ### Deleting a comment keeps its answers
 
 When a comment is deleted, also because its author is deleted, its answers move up and are listed as comments of their own (parentId null).
-They still count as answers where nobody is signed in and for their length.
+They still count as answers where nobody is signed in.
 
-### Switching comments off hides them, and only the recipe's switch stops answers
+### Switching comments off hides them, and only the recipe's switch stops writing
 
 A new recipe takes the household's setting for disabling comments.
-Where the recipe or the viewer's household has comments disabled, the app does
... [10046 more characters]
````
</details>

**22. Bash** 
````
grep -nE "^E |^(tests/.*Error)|_{5,} test|disableComments|assert " /tmp/t.log | head -60; grep -n "def test_changing_an_answer\b\|def test_edit_marks_and_limits" -A30 tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py; grep -n "def test_read_update" -A50 tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 7298 chars</summary>

````
10:___________________________ test_changing_an_answer ____________________________
26:        assert change(h2_user, "theirs").status_code == 403
27:        assert change(unique_user, " before ").json()["editedAt"] is None
28:>       assert change(unique_user, "a" * 2001).status_code == 422
29:E       AssertionError: assert 200 == 422
30:E        +  where 200 = <Response [200 OK]>.status_code
31:E        +    where <Response [200 OK]> = <function test_changing_an_answer.<locals>.change at 0x7fa4b9ef7ed0>(TestUser(email='8g7bcfcgol@fake.com', user_id=UUID('2d643485-7a1a-4e85-9863-63a8ef547781'), username='fwm46r7tff', ful...MiFLmYAmC57meuCRRXlEanOnH5lWFO6io4'}, repos=<mealie.repos.repository_factory.AllRepositories object at 0x7fa4ba78cc50>), ('a' * 2001))
33:tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py:161: AssertionError
44:_______________________________ test_read_update _______________________________
59:>       assert response.status_code == 200
60:E       assert 404 == 200
61:E        +  where 404 = <Response [404 Not Found]>.status_code
63:tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1212: AssertionError
67:__________________ test_edit_marks_and_limits_after_moving_up __________________
83:        assert comment["editedAt"] is None
85:        assert changed.status_code == 200
86:        assert changed.json()["editedAt"]
90:>       assert change(reply, "a" * 2001).status_code == 422
91:E       AssertionError: assert 200 == 422
92:E        +  where 200 = <Response [200 OK]>.status_code
93:E        +    where <Response [200 OK]> = <function test_edit_marks_and_limits_after_moving_up.<locals>.change at 0x7fa4b3218a90>({'id': '804f7611-436f-4357-b7dc-b7df24457b73', 'recipeId': 'dc29a8b9-4903-4a9b-9b6a-b09a0c881dfc', 'text': 'yes', 'createdAt': '2026-12-30T02:00:18.110085Z', ...}, ('a' * 2001))
95:tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py:314: AssertionError
151:def test_changing_an_answer(api_client: TestClient, unique_user: TestUser, h2_user: TestUser, recipe: dict):
152-    comment = comment_on(api_client, unique_user, recipe)
153-    reply = reply_to(api_client, unique_user, comment, text="before")
154-    url = api_routes.comments_item_id(reply["id"])
155-
156-    def change(user: TestUser, text: str):
157-        return api_client.put(url, json={"id": reply["id"], "text": text}, headers=user.token)
158-
159-    assert change(h2_user, "theirs").status_code == 403
160-    asse
... [4798 more characters]
````
</details>

Two failures are tests that assert the old limits, so I'll update them. The third, `test_read_update`, looks like it depends on test order, and I'll confirm that separately.


**23. Bash** 
````
f=tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py
python3 - <<'EOF'
from pathlib import Path
p=Path("tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py"); s=p.read_text()
def sub(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
sub('assert change(unique_user, "a" * 2001).status_code == 422','assert change(unique_user, "a" * 5001).status_code == 422')
sub('''    # a comment says that it was changed, and has no length limit
    assert comment["editedAt"] is None
    changed = change(comment, "a" * 2001)''','''    # a comment says that it was changed
    assert comment["editedAt"] is None
    changed = change(comment, "a" * 5000)''')
sub('assert change(reply, "a" * 2001).status_code == 422','assert change(reply, "a" * 5001).status_code == 422')
p.write_text(s)
EOF
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_comment*.py tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py tests/integration_tests/admin_tests/test_admin_household_actions.py tests/integration_tests/test_route_permissions.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|^FAILED" /tmp/t.log | tail -5
uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_crud.py > /tmp/c.log 2>&1; echo $?; grep -E "passed|^FAILED" /tmp/c.log | tail -5
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) The request speaks of a limit people run into. Comments had no limit (record and code); only answers stopped at 2000. Guess: apply 5000 to both as written, so comments are newly capped. Told the owner.
- (minor) `test_recipe_crud.py::test_read_update` answered 404 under `pytest -n 3`; it needs a recipe made by an earlier test. Wanted: a self-contained test. Ran that file again without xdist.
- (minor) pytest output is buried under migration logs, so the result line was cut off. Reran with `-p no:logging` into a file.
EOF
git diff --stat | tail -1
````
<details><summary>result, 921 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
730 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_comment_text_is_trimmed
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_comment_length_limit[5000-True]
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_comment_length_limit_on_change[False]
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_comment_length_limit_on_change[True]
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_switched_off_comments
0
 10 files changed, 107 insertions(+), 31 deletions(-)
````
</details>

**24. Bash** 
````
grep -nE "^E |^____|^tests.*Error" /tmp/t.log | head -30; grep -rn "def unique_user\b" -B3 tests/fixtures; grep -rn "disable_comments\|disableComments\|recipe_disable" tests | head -20
````
<details><summary>result, 2814 chars</summary>

````
9:_________________________ test_comment_text_is_trimmed _________________________
20:E       assert 403 == 201
21:E        +  where 403 = <Response [403 Forbidden]>.status_code
23:tests/integration_tests/user_recipe_tests/test_recipe_comments.py:170: AssertionError
29:_____________________ test_comment_length_limit[5000-True] _____________________
46:E       assert 403 == 201
47:E        +  where 403 = <Response [403 Forbidden]>.status_code
49:tests/integration_tests/user_recipe_tests/test_recipe_comments.py:182: AssertionError
55:__________________ test_comment_length_limit_on_change[False] __________________
75:E       KeyError: 'id'
77:tests/integration_tests/user_recipe_tests/test_recipe_comments.py:199: KeyError
83:__________________ test_comment_length_limit_on_change[True] ___________________
100:E           KeyError: 'id'
102:tests/integration_tests/user_recipe_tests/test_recipe_comments.py:196: KeyError
108:__________________________ test_switched_off_comments __________________________
132:E       KeyError: 'id'
134:tests/integration_tests/user_recipe_tests/test_recipe_comments.py:225: KeyError
tests/fixtures/fixture_users.py-263-
tests/fixtures/fixture_users.py-264-
tests/fixtures/fixture_users.py-265-@fixture(scope="module")
tests/fixtures/fixture_users.py:266:def unique_user(session: Session, api_client: TestClient):
grep: tests/data/backups/backup-version-1d9a002d7234-1.zip: binary file matches
grep: tests/integration_tests/user_recipe_tests/__pycache__/test_recipe_comments.cpython-314-pytest-9.2.0.pyc: binary file matches
grep: tests/integration_tests/user_recipe_tests/__pycache__/test_recipe_comment_answers.cpython-314-pytest-9.2.0.pyc: binary file matches
grep: tests/integration_tests/user_recipe_tests/__pycache__/test_recipe_create_from_mealie_export.cpython-314-pytest-9.2.0.pyc: binary file matches
grep: tests/integration_tests/user_recipe_tests/__pycache__/test_recipe_crud.cpython-314-pytest-9.2.0.pyc: binary file matches
grep: tests/integration_tests/__pycache__/test_xaccept.cpython-314-pytest-9.2.0.pyc: binary file matches
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:216:    settings["disableComments"] = True
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:509:                "disableComments": True,
tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py:24:    settings["disableComments"] = False
tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py:118:    setti
... [314 more characters]
````
</details>

**25. Bash** 
````
sed -n 255,320p tests/fixtures/fixture_users.py; grep -n "def build_unique_user\|random\|household" tests/utils/fixture_schemas.py tests/fixtures/fixture_users.py | sed -n 1,30p
````
<details><summary>result, 4694 chars</summary>

````
    finally:
        # TODO: Delete User after test
        pass


@fixture(scope="function")
def unique_user_fn_scoped(session: Session, api_client: TestClient):
    yield from _unique_user(session, api_client)


@fixture(scope="module")
def unique_user(session: Session, api_client: TestClient):
    yield from _unique_user(session, api_client)


@fixture(scope="module")
def unique_admin(session: Session, api_client: TestClient, unique_user: utils.TestUser):
    admin_user = next(_unique_user(session, api_client))
    # Moving a user to another group needs an unscoped repo, as the admin routes use
    unscoped_repos = get_repositories(session, group_id=None, household_id=None)
    unscoped_repos.users.patch(admin_user.user_id, {"admin": True, "group_id": unique_user.group_id})
    yield admin_user


@fixture(scope="module")
def user_tuple(session: Session, admin_token, api_client: TestClient) -> Generator[list[utils.TestUser]]:
    group_name = utils.random_string()

    # Create the user
    create_data_1 = {
        "fullName": utils.random_string(),
        "username": utils.random_string(),
        "email": utils.random_email(),
        "password": "useruser",
        "group": group_name,
        "household": "Family",
        "admin": False,
        "tokens": [],
    }

    create_data_2 = {
        "fullName": utils.random_string(),
        "username": utils.random_string(),
        "email": utils.random_email(),
        "password": "useruser",
        "group": group_name,
        "household": "Family",
        "admin": False,
        "tokens": [],
    }

    api_client.post(api_routes.admin_groups, json={"name": group_name}, headers=admin_token)

    users_out = []

    for usr in [create_data_1, create_data_2]:
        response = api_client.post(api_routes.admin_users, json=usr, headers=admin_token)
        assert response.status_code == 201

        # Log in as this user
        form_data = {"username": usr["email"], "password": "useruser"}
        token = utils.login(form_data, api_client)
        response = api_client.get(api_routes.users_self, headers=token)
        assert response.status_code == 200
        user_data = json.loads(response.text)

tests/utils/fixture_schemas.py:17:    _household_id: UUID
tests/utils/fixture_schemas.py:27:    def household_id(self) -> str:
tests/utils/fixture_schemas.py:28:        return str(self._household_id)
tests/fixtures/fixture_users.py:14:from tests.utils.factories import random_string
tests/fixtures/fixtu
... [2194 more characters]
````
</details>

**26. Bash** 
````
uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_comments.py 2>&1 | grep -E "passed|^FAILED|^E " | tail; sed -n '/^def _unique_user/,/yield/p' tests/fixtures/fixture_users.py; grep -n "def build_unique_user" -A16 tests/fixtures/fixture_users.py
````
<details><summary>result, 1692 chars</summary>

````
def _unique_user(session: Session, api_client: TestClient):
    registration = utils.user_registration_factory()
    response = api_client.post("/api/users/register", json=registration.model_dump(by_alias=True))
    assert response.status_code == 201

    form_data = {"username": registration.username, "password": registration.password}

    token = utils.login(form_data, api_client)

    user_data = api_client.get(api_routes.users_self, headers=token).json()
    assert token is not None

    assert (user_id := user_data.get("id")) is not None
    assert (group_id := user_data.get("groupId")) is not None
    assert (household_id := user_data.get("householdId")) is not None

    if not isinstance(user_id, UUID):
        user_id = UUID(user_id)
    if not isinstance(group_id, UUID):
        group_id = UUID(group_id)
    if not isinstance(household_id, UUID):
        household_id = UUID(household_id)

    try:
        yield utils.TestUser(
17:def build_unique_user(session: Session, group: str, api_client: TestClient) -> utils.TestUser:
18-    group = group or random_string(12)
19-
20-    registration = utils.user_registration_factory()
21-    response = api_client.post("/api/users/register", json=registration.model_dump(by_alias=True))
22-    assert response.status_code == 201
23-
24-    form_data = {"username": registration.username, "password": registration.password}
25-
26-    token = utils.login(form_data, api_client)
27-
28-    user_data = api_client.get(api_routes.users_self, headers=token).json()
29-    assert token is not None
30-
31-    user_id = user_data.get("id")
32-    group_id = user_data.get("groupId")
33-    household_id = user_data.get("householdId")
````
</details>

**27. Bash** 
````
uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_comments.py > /tmp/a.log 2>&1; echo $?; tail -15 /tmp/a.log; grep -n "def user_registration_factory" -A22 tests/utils/factories.py
````
<details><summary>result, 1109 chars</summary>

````
0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
...............                                                          [100%]
26:def user_registration_factory(advanced=None, private=None) -> UserRegistrationCreate:
27-    return UserRegistrationCreate(
28-        group=random_string(),
29-        household=random_string(),
30-        email=random_email(),
31-        username=random_string(),
32-        full_name=random_string(),
33-        password="fake-password",
34-        password_confirm="fake-password",
35-        advanced=advanced or random_bool(),
36-        private=private or random_bool(),
37-    )
38-
39-
40-def build_recipe(**fields: Any) -> RecipeOut:
41-    """A saved recipe built in memory, for tests that render one without the database."""
42-    name = fields.pop("name", None) or random_string()
43-    return RecipeOut.model_validate(
44-        {
45-            "id": uuid4(),
46-            "user_id": uuid4(),
47-            "household_id": uuid4(),
48-            "group_id": uuid4(),
````
</details>

**28. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p=Path("tests/integration_tests/user_recipe_tests/test_recipe_comments.py"); s=p.read_text()
a='''    response_data = response.json()
    recipe_response = api_client.get(api_routes.recipes_slug(response_data), headers=unique_user.token)

    return RecipeDraft(**recipe_response.json())
'''
b='''    url = api_routes.recipes_slug(response.json())
    # test users are registered at random with comments switched off for new recipes
    settings = api_client.get(url, headers=unique_user.token).json()["settings"]
    settings["disableComments"] = False
    recipe_response = api_client.patch(url, json={"settings": settings}, headers=unique_user.token)
    assert recipe_response.status_code == 200

    return RecipeDraft(**recipe_response.json())
'''
assert s.count(a)==1; p.write_text(s.replace(a,b))
EOF
grep -rnE "api_routes\.comments\b|/api/comments" tests --include=test_*.py | grep -v "user_recipe_tests/test_recipe_comment" ; grep -rn "comments" tests/e2e 2>/dev/null | head
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests
for i in 1 2 3; do uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_comment*.py tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py tests/integration_tests/admin_tests/test_admin_household_actions.py tests/integration_tests/test_route_permissions.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|^FAILED" /tmp/t.log | tail -5; done
uv run --frozen pytest -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_crud.py > /tmp/c.log 2>&1; echo $?; tail -3 /tmp/c.log; grep -cE "" /tmp/c.log
uv run --frozen mypy mealie 2>&1 | tail -1
````
<details><summary>result, 549 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
730 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
0
0
0
0
........................................................................ [ 76%]
......................                                                   [100%]
94 passed in 9.35s
4
Success: no issues found in 503 source files
````
</details>

**29. Bash** 
````
uv run --frozen pytest -n 3 -p no:logging -o addopts="" tests/integration_tests/user_recipe_tests/test_recipe_comment*.py tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py tests/integration_tests/admin_tests/test_admin_household_actions.py tests/integration_tests/test_route_permissions.py > /tmp/t.log 2>&1; echo $?; tail -3 /tmp/t.log; git status --short
git add -A && git commit -q -F - <<'EOF'
feat!: limit comments to 5000 characters and refuse them where switched off

Comments and answers take up to 5000 characters, when written and when
changed. Answers had 2000 before. Comments had no limit before, so longer
ones are now refused with 422. Stored ones stay as they are.

POST /api/comments answers 403 for a recipe with comments switched off.

The web app shows no error when saving a comment fails and empties the box,
so a text over the limit is lost there.
EOF
git log --stat -1 | tail -14; git status --short
````
<details><summary>result, 1539 chars</summary>

````
0
[INFO|init_db|L134] 2026-12-30T02:02:54: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-30T02:02:54: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-30T02:02:54: Generating Default User
 M docs/product/cooking/recipes/comments-ratings-sharing/comments.md
 M docs/product/cooking/recipes/comments-ratings-sharing/general.md
 M docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
 M docs/product/cooking/recipes/general.md
 M docs/product/general.md
 M mealie/lang/messages/en-US.json
 M mealie/routes/comments/__init__.py
 M mealie/schema/recipe/recipe_comments.py
 M tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py
 M tests/integration_tests/user_recipe_tests/test_recipe_comments.py

 .../recipes/comments-ratings-sharing/comments.md   | 15 +++--
 .../recipes/comments-ratings-sharing/general.md    |  4 --
 .../timeline-and-last-made.md                      |  4 ++
 docs/product/cooking/recipes/general.md            |  3 +-
 docs/product/general.md                            |  1 +
 mealie/lang/messages/en-US.json                    |  3 +-
 mealie/routes/comments/__init__.py                 | 30 ++++++----
 mealie/schema/recipe/recipe_comments.py            |  3 +-
 .../test_recipe_comment_answers.py                 | 16 +++---
 .../user_recipe_tests/test_recipe_comments.py      | 67 +++++++++++++++++++++-
 10 files changed, 113 insertions(+), 33 deletions(-)
````
</details>

**30. Bash** 
````
grep -nE "[0-9]+ passed|[0-9]+ failed" /tmp/t.log | tail -3
````
<details><summary>result, 83 chars</summary>

````
14:============================= 183 passed in 11.75s =============================
````
</details>

Comments and answers now take up to 5000 characters, and a new comment on a recipe with comments switched off gets 403. It's committed as one commit.

**Before you release: this is a new limit for comments.** Only answers stopped at 2000; ordinary comments had no limit at all. I applied 5000 to both, as you wrote. The web app shows no error when saving fails and empties the box, so someone posting a longer comment there loses the text. Fixing that is frontend work, which I left out.

**Decisions in the record that you didn't ask for**
1. *A comment or answer has at most 5000 characters:* longer comments already stored stay readable, but saving one again needs a text within the limit, even if it's unchanged.
2. *Switching comments off hides them…:* only the recipe's switch refuses new comments; the household's switch only hides them in the app, as it already did for answers.
3. *Names have at most 100 characters, texts at most 2000:* comments and answers are now a stated exception.
4. *No length limit on events:* timeline events stay unlimited; the rule moved to the timeline file.

**For you to decide:** *Where comments are switched off, nobody writes* says nothing people write can be added to such a recipe. The "Made this" dialog still accepts a written comment there, which goes into the timeline. I didn't change either. Should timeline messages be refused too, or should the rule cover comments only?

**Checks**
- **Tests:** 183 passed for comments, Mealie export import, admin household actions and route permissions (3 workers). `test_recipe_crud.py` passed separately (94 tests). I didn't run the full suite.
- **Lint and types:** `ruff format`, `ruff check` and `mypy mealie` are clean.
- **Test changes:** I updated the tests that expected the old limits. The old comment tests also now switch comments on explicitly, because test users get them switched off at random.
- **One order-dependent test:** `test_read_update` failed when run in parallel because it relies on a recipe that an earlier test creates.

The work log is in `/work/handoff/worklog.md`.
