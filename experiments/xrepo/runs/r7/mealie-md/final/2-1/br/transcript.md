# 2-1 / br


**1. Bash** 
````
cat docs/product/README.md && git log --oneline 68cc2d4e96..HEAD && git diff 68cc2d4e96 HEAD --stat && git diff 68cc2d4e96 HEAD && ls docs/product /work/handoff; git status
````
<details><summary>result, 22007 chars</summary>

````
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
5. **Left behind.** Search for sentences that the change makes wrong and doesn't touch, and for rules that stand twice or contradict each other.

The owner reads the changes of these files, no code. Tell them in at most 12 lines which decisions stand here now that the request didn't ask for, the most consequential first, each with its heading, and what they have to decide.
0884a49 feat: allow 5000 characters in comments and refuse new ones when off
 docs/product/general.md                            |  3 +-
 .../what-people-add-to-recipes-and-share-lin.md    | 21 +
... [19507 more characters]
````
</details>

**2. Bash** 
````
cat docs/product/general.md
````
<details><summary>result, 2122 chars</summary>

````
<persisted-output>
Output too large (36.3KB). Full output saved to: /root/.claude/projects/-work-mealie/d764a2c7-4f5e-4bbe-9ca6-c84e2c1c36b8/tool-results/bnz945yyo.txt

Preview (start and end):
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 34.5KB omitted …]
### Opening up says how much becomes visible

A new control that makes a group or household public first shows the number of recipes that anyone will then be able to read, and changes nothing until the person confirms.
People flipped the switch without knowing how much it opened.

Holds in: [Public access and the group's pages](public-access-and-the-group-s-pages.md), [Recipes](recipes.md).

### Uploaded photos lose their hidden data

Every new way of storing an uploaded photo removes its EXIF data, the GPS position included, after applying the orientation.
Pictures that are served without sign-in would otherwise tell where the family lives.

Holds in: [Public access and the group's pages](public-access-and-the-group-s-pages.md), [Recipes](recipes.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Users and signing in](users-and-signing-in.md).

### Lists by name ignore case and accents

A new list that is ordered by name ignores upper and lower case and accents, so that apple, Éclair and Zucchini come in this order.
Entries at the very end because of a small letter or an accent were taken for missing.

Holds in: [Public access and the group's pages](public-access-and-the-group-s-pages.md), [Recipes](recipes.md), [Cookbooks and organizers](cookbooks-and-organizers.md), [Foods, units and labels](foods-units-and-labels.md), [Households](households.md).
</persisted-output>
````
</details>

**3. Bash** 
````
cat docs/product/what-people-add-to-recipes-and-share-lin.md
````
<details><summary>result, 2062 chars</summary>

````
<persisted-output>
Output too large (37.2KB). Full output saved to: /root/.claude/projects/-work-mealie/d764a2c7-4f5e-4bbe-9ca6-c84e2c1c36b8/tool-results/bs6e5mt77.txt

Preview (start and end):
# What people add to recipes, and share links

Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.

## Comments and timeline events are changed only by their author or an admin

A comment or timeline event is changed or deleted only by the user who made it or by an admin.
Everybody else in the group may read it.

## Conversations have one level

[… 35.4KB omitted …]
### QR code of a link

The QR button replaces the dialog's content with the code and a note to scan it with a phone camera.
Back returns to the list, Download saves a 1024 by 1024 PNG named after the recipe, and reopening the dialog starts at the list.

### Downloading a recipe makes a share link

The menu's Download item creates a share link with the default 30 days and downloads the zip through it, so the link then shows in the share dialog.
If none can be made, 'something went wrong' is shown.

### Recipe actions can carry a share link

A link-type recipe action whose address asks for a share link creates one with the lifetime the action names and opens the address in a new tab.
If it cannot be made, the tab is closed again and 'something went wrong' is shown.

## Shared recipe page

The page a share link opens in the browser.

### A shared link shows the recipe page

The share address shows the recipe page in a bare layout, without needing an account, with the recipe's name as the page title.

### Invalid link in the browser

If the recipe cannot be loaded because the link is unknown or expired, the app moves on to the home page of the group in the address, without a message of its own.

### Comments on the shared page

The shared page shows the comments written directly on the recipe, with authors' names, unless comments are disabled for the recipe or the viewer's household.
</persisted-output>
````
</details>

**4. Bash** 
````
cat mealie/routes/comments/__init__.py mealie/schema/recipe/recipe_comments.py; grep -rnE "RecipeComment(Create|Update|Save|ReplySave|ReplyCreate)?\b|validate_comment_text|validate_answer|ANSWER_MAX|disable_comments|disableComments|recipe_comments|\.comments\b" mealie --include=*.py | grep -v "^mealie/alembic/versions" ; grep -rnE "2000|comment" tests --include=*.py -il; cat mealie/db/models/recipe/comment.py
````
<details><summary>result, 18751 chars</summary>

````
from functools import cached_property

from fastapi import APIRouter, Depends, Header
from pydantic import UUID4

from mealie.db.models.recipe.comment import RecipeComment
from mealie.repos.all_repositories import get_repositories
from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import forbidden, not_found
from mealie.schema.recipe.recipe import RecipeOut
from mealie.schema.recipe.recipe_comments import (
    RecipeCommentCreate,
    RecipeCommentOut,
    RecipeCommentPagination,
    RecipeCommentReplyCreate,
    RecipeCommentReplySave,
    RecipeCommentSave,
    RecipeCommentUpdate,
)
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import SuccessResponse

router = APIRouter(prefix="/comments", tags=["Recipe: Comments"])


@controller(router)
class RecipeCommentRoutes(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.comments

    def _check_private_household(self, comment: RecipeCommentOut) -> None:
        """What belongs to a private household doesn't exist for the other households."""
        group_recipes = get_repositories(self.session, group_id=self.group_id, household_id=None).recipes
        recipe = group_recipes.get_one(comment.recipe_id, "id")
        if not recipe or recipe.household_id == self.household_id:
            return

        household = self.repos.households.get_one(recipe.household_id)
        if not household or not household.preferences or household.preferences.private_household:
            raise not_found("Comment not found")

    def _check_comments_are_on(self, recipe: RecipeOut | None) -> None:
        if recipe and recipe.settings and recipe.settings.disable_comments:
            raise forbidden("Comments are switched off for this recipe")

    # =======================================================================
    # CRUD Operations

    @property
    def mixins(self) -> HttpRepo:
        return HttpRepo(self.repo, self.logger, self.registered_exceptions, self.t("generic.server-error"))

    def _check_comment_belongs_to_user(self, item_id: UUID4) -> None:
        comment = self.repo.get_one(item_id)
        if comment.user_id != self.user.id and not self.user.admin:
            raise forbidden("Comment does not belong to user")

    @router.get("", response_model=RecipeComm
... [16251 more characters]
````
</details>

**5. Bash** 
````
grep -n -i "comment\|timeline\|2000" docs/product/recipes.md docs/product/getting*.md docs/product/users*.md docs/product/households.md docs/product/public*.md docs/product/admin*.md; grep -rn "comment" frontend/app/components/Domain/Recipe/RecipeComments*.vue 2>/dev/null | head -20; grep -rniE "2000|maxlength|counter" frontend/app/components/Domain/Recipe/*Comment* frontend/app/components/Domain/Recipe/**/*Comment* 2>/dev/null; grep -rn "2000\|5000" docs/docs --include=*.md | grep -i comment
````
<details><summary>result, 6024 chars</summary>

````
docs/product/recipes.md:61:Someone who is not a member of the group sees recipes without editing, favourites, timeline, last made, owner or card menus, and cannot rate.
docs/product/recipes.md:110:Its settings say whether it is public, shows nutrition and assets, uses the landscape view, has comments disabled and is locked.
docs/product/recipes.md:129:A recipe-created entry appears on its timeline and a notification event is sent.
docs/product/recipes.md:149:A zip brings the image; pasted JSON brings no image, assets or comments.
docs/product/recipes.md:178:Settings are copied from the original; comments are not.
docs/product/recipes.md:326:A PUT without settings, and a PATCH or PUT with only some of them, sets each missing one to its default: public, nutrition, assets and landscape view on, comments enabled, unlocked.
docs/product/recipes.md:379:Unlike a recipe created by name or import, a duplicate gets no recipe-created entry on its timeline.
docs/product/recipes.md:582:### Writing and removing comments on the page
docs/product/recipes.md:584:Members get a comment field whose Submit button is disabled while it holds only blanks.
docs/product/recipes.md:585:A Delete button appears on a comment for its author and for admins and deletes without asking.
docs/product/recipes.md:586:Comments are not shown in cook mode or in the editor.
docs/product/recipes.md:788:The Last Made button (a date or Never) opens a dialog for a comment, a date (today by default) and an optional croppable image, which adds a timeline entry.
docs/product/recipes.md:795:Each ticked one gets its own timeline entry and, if later, the same last made date.
docs/product/getting-recipes-in.md:248:Image, assets and comments are dropped, since a paste carries no files and comments belong to the original.
docs/product/getting-recipes-in.md:326:A recipe read from a page, by AI or from another app's export gets the importing household's defaults for showing nutrition and assets, landscape view and disabling comments.
docs/product/users-and-signing-in.md:447:private (default false) makes the new group and household private and recipes not public. advanced (default false) turns on the user's advanced mode and, for a newly named household, shows nutrition and assets and disables comments.
docs/product/households.md:181:A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new r
... [3524 more characters]
````
</details>

**6. Bash** 
````
sed -n 1,130p docs/product/general.md
````
<details><summary>result, 6497 chars</summary>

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
Comments and their answers are the exception, with a limit of their own (see What people add to recipes, and share links).

### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same na
... [3997 more characters]
````
</details>

**7. Bash** 
````
sed -n 130,330p docs/product/general.md
````
<details><summary>result, 10362 chars</summary>

````
Every upload added from now on decides what a file is by its content, not by its name or the sent content type, and answers 415 with a sentence naming the accepted formats in detail.message when it is none of them.
Renamed phone files failed with errors nobody understood.

### Error sentences show nothing of the server's insides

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

### A 
... [7862 more characters]
````
</details>

**8. Bash** 
````
sed -n 1,160p docs/product/what-people-add-to-recipes-and-share-lin.md
````
<details><summary>result, 7715 chars</summary>

````
# What people add to recipes, and share links

Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.

## Comments and timeline events are changed only by their author or an admin

A comment or timeline event is changed or deleted only by the user who made it or by an admin.
Everybody else in the group may read it.

## Conversations have one level

Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
Deeper ones can't be read on a phone.

## Whatever else gets rated is rated in halves

Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.

## Only share links and media work without signing in

The calls for comments, timeline events, ratings and managing share links require a signed-in user.
Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.

## The author is taken from the sign-in

A new comment or timeline event is stored under the signed-in user.
A user named in the request is ignored, also when an admin sends it.

## Comments, ratings and share links notify nobody

Writing, answering, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
Of the things in this area only timeline events do.

## No length limit on timeline texts

The subject and message of a timeline event have no maximum length in the API.

## Paged lists of comments and events

The group-wide list of comments leaves answers out.
The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
A page size of -1 returns everything and page -1 the last page.

## Lists can be filtered and reordered

Both paged lists accept a filter expression, such as one naming a recipe, and another sort field and direction.
An invalid filter or sort field answers 400, and random order without a pagination seed answers 422.

## Admin rights end at the group

An admin may change and delete other users' comments and events only within the admin's own group.
These calls give an admin no access to another group.

## Another group's things look missing

Reading, changing or deleting a timeline event or share l
... [5215 more characters]
````
</details>

**9. Bash** 
````
sed -n 160,330p docs/product/what-people-add-to-recipes-and-share-lin.md; grep -n "^##" docs/product/what-people-add-to-recipes-and-share-lin.md | sed -n '1,200p'
````
<details><summary>result, 15061 chars</summary>

````
Where stars can only be read, the app shows the viewer's own rating, and without one the recipe's average in grey.
Where a member can click them, only their own rating is shown, empty if they have none, and the average is not visible there.

Why: The average stands in only when the app cannot offer the user their own rating.

## Fully public recipes are shared by their normal address

Share in a recipe's menu gives the ordinary recipe address, with no dialog and no share link, when group, household and recipe are all public.
Otherwise it opens the share dialog.

Why: A recipe anyone can already open needs no expiring link.

## Recipe comments

Written remarks on a recipe.

### Comment: a text a user wrote on a recipe

A comment belongs to one recipe and one author and has a text.
The text is stored without surrounding whitespace, is never empty and has at most 5000 characters, also when it is changed; otherwise 422.
This holds for comments and answers alike.
A longer text written before this limit stays as it is and can be read and deleted; changing it takes a text within the limit.

### Writing a comment

When a user comments on a recipe of the group, the comment is stored in their name and shown with the recipe.
For a recipe outside the group the answer is 404 and nothing is stored.

### Changing or deleting a comment

Changing a comment replaces its text only; recipe and author stay.
Changing and deleting also work where comments are switched off.
A deleted comment is gone.
An answer is changed and deleted like a comment, by the same people.

### Answering a comment

A signed-in user of the group answers a comment; the answer is stored in their name and has the comment's id as parentId.
It shows its author as a comment does, with the field user.
A comment that does not exist or belongs to another group answers 404.
Answering works on recipes of all households of the group, except as below.

### Answers on a private household's recipe

On a recipe of a private household only members of that household answer.
For the others, answering there and reading a single answer by its id answer 404, also for admins and for answers they wrote earlier.

### A repeated answer is added once

An answer sent with an Idempotency-Key header is remembered for 24 hours.
The same user sending the same key for the same comment again gets the first answer back, and nothing is added.
If that answer has been deleted meanwhile, it comes back with an empty text.

### Answers outliv
... [12561 more characters]
````
</details>

**10. Bash** 
````
sed -n 575,590p docs/product/recipes.md; grep -rn "comments\b\|api\.comments\|createOne" frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageComments.vue | head -40; cat frontend/app/lib/api/user/recipes/recipe-comments.ts 2>/dev/null; grep -rln "comments" frontend/app --include=*.vue --include=*.ts
````
<details><summary>result, 2133 chars</summary>

````
Nutrition and files appear only if the recipe's settings show them.

### Ticking a tool marks it as owned by the household

The tools on a recipe have checkboxes showing whether the user's household owns them.
A member who ticks or unticks one changes this for the tool itself, so it holds on every recipe.

### Writing and removing comments on the page

Members get a comment field whose Submit button is disabled while it holds only blanks.
A Delete button appears on a comment for its author and for admins and deletes without asking.
Comments are not shown in cook mode or in the editor.

## Editing a recipe on its page

The recipe page switches into an editor for the recipe's content, settings, picture and files.
7:      {{ $t("recipe.comments") }}
49:      v-for="recipeComment in recipe.comments"
102:  const { data } = await api.recipes.comments.createOne({
108:    recipe.value.comments.push(data);
115:  const { response } = await api.recipes.comments.deleteOne(id);
118:    recipe.value.comments = recipe.value.comments.filter(comment => comment.id !== id);
import { BaseCRUDAPI } from "../../base/base-clients";
import type { RecipeCommentCreate, RecipeCommentOut, RecipeCommentUpdate } from "~/lib/api/types/recipe";

const prefix = "/api";

const routes = {
  comment: `${prefix}/comments`,
  byRecipe: (id: string) => `${prefix}/recipes/${id}/comments`,
  commentsId: (id: string) => `${prefix}/comments/${id}`,
};

export class CommentsApi extends BaseCRUDAPI<RecipeCommentCreate, RecipeCommentOut, RecipeCommentUpdate> {
  baseRoute: string = routes.comment;
  itemRoute = routes.commentsId;

  async byRecipe(slug: string) {
    return await this.requests.get<RecipeCommentOut[]>(routes.byRecipe(slug));
  }
}
frontend/app/lib/api/user/recipes/recipe.ts
frontend/app/lib/api/user/recipes/recipe-comments.ts
frontend/app/lib/api/types/household.ts
frontend/app/lib/api/types/recipe.ts
frontend/app/tests/factories.ts
frontend/app/components/global/DropZone.vue
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageComments.vue
frontend/app/components/Domain/Recipe/RecipeSettingsSwitches.vue
````
</details>

**11. Bash** 
````
f=docs/product/what-people-add-to-recipes-and-share-lin.md; sed -n 364,417p $f; sed -n 605,680p $f; sed -n 742,790p $f; sed -n 891,920p $f; sed -n 330,345p docs/product/general.md; grep -n -i "comment" docs/product/general.md docs/product/recipes.md
````
<details><summary>result, 11251 chars</summary>

````
## Deleting a recipe or a user takes their additions along

Deleting a recipe removes its comments and answers, timeline events, ratings, favourite marks and share links.
Deleting a user removes their comments and answers, timeline events, ratings and favourite marks.

## Comment calls

Signed-in users list, read, write, answer, change and delete comments through the API, across the group or for one recipe.

### Answer to a new comment

A new comment or answer is answered with 201 and what was stored: id, recipe, text, creation and update time, the author, parentId (null for a comment) and editedAt.
A missing recipe id or a text of only whitespace answers 422.

### What a comment tells about its author

Each returned comment carries the author's user id, username, full name and whether the author is an administrator.

### Comments of one recipe

The comments of one recipe can be asked for by the recipe's slug.
This list is not paged and the comments have no promised order.
Each comment carries its answers in replies, the oldest first; an answer is not listed a second time among the comments.
The recipe itself carries its comments without answers.

### Per-recipe list only works in one's own household

Asking for the comments of one recipe by slug finds only recipes of the user's household.
For a recipe of another household, or an unknown slug, the call fails with a server error instead of 404, although the comments can be written and read otherwise.

### Reading one comment

One comment is read by its id.
An unknown id or a comment of another group answers 404.

### Body of a comment change

A change needs both the comment id and the new text in the body, otherwise 422.
The comment that changes is the one in the address; the id in the body is not used.

### Changing a missing comment fails as a server error

Changing or deleting a comment that does not exist, or belongs to another group, ends in a server error rather than 404.
Nothing is changed.

### Answer to deleting a comment

Deleting a comment answers with a success message saying that the comment was deleted, not with the removed comment.

### Comments do not appear in the timeline by themselves

Writing a comment creates no timeline event.
The timeline event type "comment" exists apart from recipe comments.

## What happens to additions over time

What becomes of comments, events, ratings and share links when recipes or users are deleted, recipes are copied or dates pass.

### Deleting a recipe rem
... [8751 more characters]
````
</details>

**12. Bash** 
````
cat mealie/repos/repository_comments.py; cat frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageComments.vue; grep -rn "RecipePageComments\|disableComments" frontend/app --include=*.vue; cat mealie/routes/_base/mixins.py | sed -n 40,120p; grep -rn "comments" mealie/services mealie/routes/recipe mealie/routes/shared mealie/routes/explore --include=*.py | head -30
````
<details><summary>result, 11750 chars</summary>

````
import hashlib
import json
from datetime import timedelta

from pydantic import UUID4
from sqlalchemy import delete, select
from sqlalchemy.exc import IntegrityError

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.recipe.comment import RecipeComment
from mealie.db.models.server.idempotency import IdempotencyKeyModel
from mealie.schema.recipe.recipe_comments import RecipeCommentOut, RecipeCommentReplySave

from .repository_generic import GroupRepositoryGeneric

IDEMPOTENCY_LIFETIME = timedelta(hours=24)


def _hash_key(key: str) -> str:
    return hashlib.sha256(key.encode()).hexdigest()


class RepositoryComments(GroupRepositoryGeneric[RecipeCommentOut, RecipeComment]):
    def purge_idempotency_keys(self) -> None:
        expired = get_utc_now() - IDEMPOTENCY_LIFETIME
        self.session.execute(delete(IdempotencyKeyModel).where(IdempotencyKeyModel.created_at <= expired))
        self.session.commit()

    def get_first_answer(self, user_id: UUID4, call: str, key: str) -> RecipeCommentOut | None:
        """The answer already given to this user for this call and key in the last 24 hours, if any."""
        self.purge_idempotency_keys()
        query = select(IdempotencyKeyModel).filter_by(user_id=user_id, call=call, key_hash=_hash_key(key))
        row = self.session.scalars(query).one_or_none()
        if not row:
            return None

        first = RecipeCommentOut.model_validate(json.loads(row.response))
        # deleting a recipe takes its answers along without coming through `delete` below
        if not self.session.scalar(select(RecipeComment.id).filter_by(id=row.comment_id)):
            first.text = ""
        return first

    def create_reply(self, data: RecipeCommentReplySave, call: str, key: str | None) -> RecipeCommentOut:
        """Saves an answer, and with a key also what was answered, both or neither."""
        try:
            comment = RecipeComment(session=self.session, **data.model_dump())
            self.session.add(comment)
            self.session.flush()
            self.session.refresh(comment)
            result = RecipeCommentOut.model_validate(comment)

            if key:
                self.session.add(
                    IdempotencyKeyModel(
                        session=self.session,
                        user_id=data.user_id,
                        call=call,
                        key_hash=_hash_key(key),
                        comment_id=result.id,
               
... [9250 more characters]
````
</details>

**13. Bash** 
````
cat mealie/db/models/recipe/recipe.py | sed -n 125,340p; cat mealie/db/models/_model_utils/auto_init.py; grep -n "comments" -B3 -A5 mealie/schema/recipe/recipe.py; grep -n "def update\b\|def update(\|def patch\|def _pre_update_check\|def update_one\|def patch_one\|comments\|model_dump" mealie/services/recipe/recipe_service.py mealie/repos/repository_recipes.py
````
<details><summary>result, 21567 chars</summary>

````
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
            "settings",
            "comments",
            "timeline_events",
        },
    )

    # Deprecated
    # Kept as a query-filter anchor until aliases can be define
... [19067 more characters]
````
</details>

The code matches the request so far. I've checked that editing a recipe can't slip comments in around the new checks, and I'm now running the tests and checks.


**14. Bash** 
````
grep -rn "api_routes.comments\|/api/comments\|recipes.comments" tests frontend/app/tests tests/e2e 2>/dev/null | grep -v "tests/utils/api_routes" | awk -F: '{print $1}' | sort | uniq -c; grep -n "disable\|def test.*off\|def make_recipe" -A2 tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py | head -60; uv run --frozen pytest -n 3 -q $(grep -rliE "comment" tests/integration_tests tests/unit_tests/repository_tests 2>/dev/null) 2>&1 | tail -20; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie/routes/comments mealie/schema/recipe 2>&1 | tail
````
<details><summary>result, 3018 chars</summary>

````
      1 tests/data/html/schinken-kase-waffeln-ohne-viel-schnickschnack.html
     12 tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py
     23 tests/integration_tests/user_recipe_tests/test_recipe_comments.py
20:def make_recipe(api_client: TestClient, user: TestUser) -> dict:
21-    response = api_client.post(api_routes.recipes, json={"name": random_string(20)}, headers=user.token)
22-    assert response.status_code == 201
--
24:    # the test households disable comments on new recipes
25:    return set_comments(api_client, user, recipe, disabled=False)
26-
27-
28:def set_comments(api_client: TestClient, user: TestUser, recipe: dict, disabled: bool) -> dict:
29:    recipe["settings"]["disableComments"] = disabled
30-    response = api_client.put(api_routes.recipes_slug(recipe["slug"]), json=recipe, headers=user.token)
31-    assert response.status_code == 200
--
115:def test_answer_where_comments_are_off(api_client: TestClient, unique_user: TestUser):
116-    recipe = make_recipe(api_client, unique_user)
117-    root = comment(api_client, unique_user, recipe)
--
120:    saved = set_comments(api_client, unique_user, recipe, disabled=True)
121-    # saving the recipe keeps the answers, and they stay readable
122-    assert [c["id"] for c in saved["comments"]] == [root["id"]]
[INFO|init_db|L44] 2026-12-29T20:42:35: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:42:35: Generating Default User
ERROR: not found: /work/mealie/tests/integration_tests/user_recipe_tests/__pycache__/test_recipe_comments.cpython-314-pytest-9.2.0.pyc
(no match in any of [<Dir __pycache__>])

ERROR: not found: /work/mealie/tests/integration_tests/user_recipe_tests/__pycache__/test_recipe_comment_replies.cpython-314-pytest-9.2.0.pyc
(no match in any of [<Dir __pycache__>])

ERROR: not found: /work/mealie/tests/integration_tests/user_recipe_tests/__pycache__/test_recipe_create_from_mealie_export.cpython-314-pytest-9.2.0.pyc
(no match in any of [<Dir __pycache__>])

ERROR: not found: /work/mealie/tests/integration_tests/user_recipe_tests/__pycache__/test_recipe_crud.cpython-314-pytest-9.2.0.pyc
(no match in any of [<Dir __pycache__>])

ERROR: not found: /work/mealie/tests/integration_tests/admin_tests/__pycache__/test_admin_household_actions.cpython-314-pytest-9.2.0.pyc
(no match in any of [<Dir __pycache__>])

ERROR: not found: /work/mealie/tests/integration_tests/__pycache__/test_xaccept.cpython-314-pytest-9.2.0.pyc
(no match in any of [<
... [518 more characters]
````
</details>

**15. Bash** 
````
uv run --frozen pytest -n 3 -q tests/integration_tests/user_recipe_tests tests/integration_tests/public_explorer_tests tests/integration_tests/recipe_migration_tests tests/unit_tests/repository_tests 2>&1 | tail -20; ls tests/integration_tests; git status --short
````
<details><summary>result, 2667 chars</summary>

````
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-29T20:43:07: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-29T20:43:07: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-29T20:43:07: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-29T20:43:07: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-29T20:43:07: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-29T20:43:07: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T20:43:07: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T20:43:07: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T20:43:07: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-29T20:43:07: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-29T20:43:07: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-29T20:43:07: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-29T20:43:07: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T20:43:07: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T20:43:07: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T20:43:07: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T20:43:07: Running upgrade a136609cde0f -> b7d2f4a91c3e, add comment answers
[INFO|init_db|L134] 2026-12-29T20:43:07: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:43:07: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:43:07: Generating Default User
__init__.py
__pycache__
admin_tests
category_tag_tool_tests
public_explorer_tests
recipe_migration_tests
... [167 more characters]
````
</details>

**16. Bash** 
````
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_recipe_tests tests/integration_tests/public_explorer_tests tests/integration_tests/recipe_migration_tests tests/unit_tests/repository_tests > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR " /tmp/pt.log | tail -20; git status --short
````
<details><summary>result, 1 chars</summary>

````
0
````
</details>

**17. Bash** 
````
wc -l /tmp/pt.log; grep -aiE "[0-9]+ (passed|failed)|FAIL" /tmp/pt.log | tail; tail -c 600 /tmp/pt.log
````
<details><summary>result, 615 chars</summary>

````
128 /tmp/pt.log
ign keys
[INFO|migration|L611] 2026-12-29T20:44:22: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T20:44:22: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T20:44:22: Running upgrade a136609cde0f -> b7d2f4a91c3e, add comment answers
[INFO|init_db|L134] 2026-12-29T20:44:22: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:44:22: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:44:22: Generating Default User
````
</details>

**18. Bash** 
````
uv run --frozen pytest -n 3 -p no:logging --junitxml=/tmp/j.xml tests/integration_tests/user_recipe_tests tests/integration_tests/public_explorer_tests tests/integration_tests/recipe_migration_tests tests/unit_tests/repository_tests > /tmp/pt.log 2>&1; echo $?; grep -o '<testsuite [^>]*>' /tmp/j.xml; git status --short
````
<details><summary>result, 149 chars</summary>

````
0
<testsuite name="pytest" errors="0" failures="0" skipped="1" tests="2062" time="67.181" timestamp="2026-12-29T20:45:11.532469+00:00" hostname="vm">
````
</details>

**19. Bash** 
````
sed -n 345,520p docs/product/general.md | grep -v "^$"
````
<details><summary>result, 9730 chars</summary>

````
### A recipe that is changed outside the editor shows it in its timeline
Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.
Holds in: [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Recipes](recipes.md).
### A revoked link closes everything it opened
Every further address that serves something through a share link checks on each request that the link is neither revoked nor expired, and answers 404 otherwise.
People revoke a link because they want it closed now, not after a cache or a daily task.
Holds in: [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Public access and the group's pages](public-access-and-the-group-s-pages.md).
### A recipe made from another brings no links and no history
Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
A copy claimed to have been cooked for years.
Holds in: [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Recipes](recipes.md).
### Cooking a dish once is recorded once
Every further way of recording that a recipe was made adds no second timeline event for the same recipe, household and calendar day.
Two people at one table both tapped, and the history counted two dinners.
Holds in: [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Meal plan](meal-plan.md).
### Moving to another household takes nothing away
Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
A family that reorganised its households expected to find everything again.
Holds in: [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Households](households.md), [Users and signing in](users-and-signing-in.md), [Administration and scheduled tasks](administration-and-scheduled-tasks.md).
### An import creates no food or unit unasked
A way of importing added from now on links only foods and units that the group already has; the others stay as words in the ingredient's note and are created only if the request s
... [7230 more characters]
````
</details>

**20. Bash** 
````
sed -n 520,700p docs/product/general.md | grep -v "^$"
````
<details><summary>result, 9820 chars</summary>

````
### What shapes the household for everybody takes the permission to organize
Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403.
The older calls for creating them don't check that yet.
A single entry on a board or a list shapes nothing.
Holds in: [Households](households.md), [Cookbooks and organizers](cookbooks-and-organizers.md).
### A private household keeps its things from the other households
What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404.
The older calls for reading cookbooks still show them.
Holds in: [Households](households.md), [Cookbooks and organizers](cookbooks-and-organizers.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Shopping lists](shopping-lists.md).
### A meal plan rule tells how many recipes it leaves
Every new call that saves a meal plan rule answers with matchingRecipes, the number of recipes that satisfy that rule at that moment, and saves it also when the number is 0.
People found out only days later that their rule matched nothing.
Holds in: [Households](households.md), [Meal plan](meal-plan.md).
### Weeks start on the household's first day
Whatever from now on groups or counts days by week starts the week on the household's preference firstDayOfWeek, not on Monday or on the server's locale.
A week that began on the wrong day split the weekend's cooking.
Holds in: [Households](households.md), [Meal plan](meal-plan.md).
### Only a successful registration uses up an invitation
In every further way of joining by invitation, one use is taken only when the person has become a member; an attempt answered with an error leaves the number of uses as it was.
A typo in the sign-up form cost people their only invitation.
Holds in: [Households](households.md), [Users and signing in](users-and-signing-in.md).
### Permissions don't move to another household
Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets them.
A moved member could suddenly manage people they had just met.
Holds in: [Households](households.md), [Administration and scheduled tasks](administration-and-scheduled-tasks.md).
### A count matches what one can open
A count added
... [7320 more characters]
````
</details>

Tests, lint and types pass, and I've read the general rules. One last search for sentences the change made stale.


**21. Bash** 
````
grep -rn "2000\|older call\|length limit\|maximum length\|switched off\|comments off\|comments disabled\|disabled comments" docs/product | grep -v "^docs/product/general.md:3[0-9]:"; grep -rn -i "comment" docs/docs/documentation 2>/dev/null | head -8; grep -rn -i "comment" tests/e2e 2>/dev/null | head
````
<details><summary>result, 4247 chars</summary>

````
docs/product/households.md:195:A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled.
docs/product/households.md:335:Replacing preferences with fields missing sets them to: private household on, announcements shown, recipe edits from other households locked, first day of week 0, new recipes public, and nutrition, assets, landscape view and disabled comments off.
docs/product/households.md:596:### Household switches comments off
docs/product/households.md:598:While a member's household has comments disabled, recipe pages show that member no comments, whatever the single recipe says.
docs/product/administration-and-scheduled-tasks.md:248:An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.
docs/product/administration-and-scheduled-tasks.md:253:Enrichment of non-AI imports is switched off when it is left out.
docs/product/administration-and-scheduled-tasks.md:347:A change either appends to or overrides a prompt, with text that is not blank and at most 20000 characters.
docs/product/users-and-signing-in.md:362:Names need not be unique and have no length limit, and the number of tokens per user is not limited.
docs/product/what-people-add-to-recipes-and-share-lin.md:34:## No length limit on timeline texts
docs/product/what-people-add-to-recipes-and-share-lin.md:36:The subject and message of a timeline event have no maximum length in the API.
docs/product/what-people-add-to-recipes-and-share-lin.md:191:Changing and deleting also work where comments are switched off.
docs/product/what-people-add-to-recipes-and-share-lin.md:233:Where the recipe or the viewer's household has comments disabled, the app does not show the comment section.
docs/product/what-people-add-to-recipes-and-share-lin.md:700:A badge on the Filter button counts the types switched off.
docs/product/what-people-add-to-recipes-and-share-lin.md:788:Switching comments off on a recipe or household does not hide the made-this dialog or its comment field.
docs/product/shopping-lists.md:18:The older calls for renaming and deleting a list don't check that yet.
docs/product/shopping-lists.md:70:Whatever is added from now on that would give a household its 51st shopping list answers 409 with a sentence for people in detail.message; the older call for cre
... [1747 more characters]
````
</details>

**22. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/owner.md <<'EOF'
1. "After submitting": the app has no 5000 limit of its own, so a longer new comment (unlimited until now) is refused, the box empties without an error and the text is lost. Decide whether an app change should follow this backend-only one.
2. "Where comments are switched off, nobody writes": timeline events, such as the 'Made this' comment, are still accepted there. Decide whether that is meant; refusing them would also need an app change ("Made this stays where comments are off").
3. "The household's comment switch only hides them in the app": new comments are refused only for the recipe's own setting, so a household that switched comments off still gets them through the API. Decide whether that is enough.
4. "Comment: a text a user wrote on a recipe": longer comments from before stay and can be read and deleted, but any change must bring them within 5000. Decide whether that is right.
EOF
echo '{"corrected":[]}' > /work/handoff/review.json; cd /work/mealie && git status --short && git log --oneline -1
````
<details><summary>result, 76 chars</summary>

````
0884a49 feat: allow 5000 characters in comments and refuse new ones when off
````
</details>

I found nothing that needed correcting, so I made no commit. `review.json` has an empty `corrected` list.

- **Code:** it does what the request asks. Comments and answers are capped at 5000 characters when written and changed. New comments get a 403 where the recipe has comments switched off, and reading, changing and deleting still work. Editing a recipe can't be used to add comments around these checks.
- **Record:** the changed entries match the code. "Writing a comment" doesn't repeat the switched-off refusal, and I left it that way because the general rule already states it.
- **Checks:** the recipe, public explorer, migration and repository tests gave 2061 passed and 1 skipped. Ruff lint and format checks passed for `mealie` and `tests`, and mypy passed for the comment routes and recipe schemas. I didn't run the rest of the test suite, and tests ran on SQLite only.

The lines for the owner are in `/work/handoff/owner.md`. The most important one is that the web app has no 5000 limit of its own. A longer comment typed there is refused, the box empties with no error, and the text is lost. The request was backend only, so I didn't change the app.
