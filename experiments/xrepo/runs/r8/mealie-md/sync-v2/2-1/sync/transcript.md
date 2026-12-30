# 2-1 / sync


**1. Bash** 
````
cat docs/product/README.md && ls -R docs/product && git log --oneline 111ee79f59..HEAD && git status --short
````
<details><summary>result, 3880 chars</summary>

````
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 45 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.

## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
- A commit that rightly touches only one side says so in its message: `Spec: none (<reason>)` or `Code: none (<reason>)`.

## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:

1. **Record to code.** For every sentence that the change adds here or changes, find the code that does it, and the test that would fail if
... [1380 more characters]
````
</details>

**2. Bash** 
````
git log -p 111ee79f59..HEAD
````
<details><summary>result, 2370 chars</summary>

````
commit 9a04ee28d84ecc51b7cd7b1fcfa62a6626522aad
Author: Dev <dev@localhost>
Date:   Wed Dec 30 01:02:10 2026 +0000

    Share one permission check between changing and deleting comments

diff --git a/mealie/routes/comments/__init__.py b/mealie/routes/comments/__init__.py
index 38288ad..4cb1390 100644
--- a/mealie/routes/comments/__init__.py
+++ b/mealie/routes/comments/__init__.py
@@ -49,10 +49,17 @@ class RecipeCommentRoutes(BaseUserController):
     def mixins(self) -> HttpRepo:
         return HttpRepo(self.repo, self.logger, self.registered_exceptions, self.t("generic.server-error"))
 
-    def _check_comment_belongs_to_user(self, item_id: UUID4) -> None:
+    def _get_changeable_comment(self, item_id: UUID4) -> RecipeCommentOut:
+        """The comment, if the user may change and delete it"""
         comment = self.repo.get_one(item_id)
-        if comment.user_id != self.user.id and not self.user.admin:
-            raise forbidden("Comment does not belong to user")
+        if comment.user_id == self.user.id or self.user.admin:
+            return comment
+
+        recipe = self.repos.recipes.get_one(comment.recipe_id, "id")
+        if recipe and self.user.can_manage_household:
+            return comment
+
+        raise forbidden("Comment does not belong to user")
 
     @router.get("", response_model=RecipeCommentPagination)
     def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
@@ -113,8 +120,8 @@ class RecipeCommentRoutes(BaseUserController):
 
     @router.put("/{item_id}", response_model=RecipeCommentOut)
     def update_one(self, item_id: UUID4, data: RecipeCommentUpdate):
-        self._check_comment_belongs_to_user(item_id)
-        if self.repo.get_one(item_id).is_answer:
+        comment = self._get_changeable_comment(item_id)
+        if comment.is_answer:
             try:
                 validate_answer_text(data.text)
             except ValueError as e:
@@ -125,6 +132,6 @@ class RecipeCommentRoutes(BaseUserController):
 
     @router.delete("/{item_id}", response_model=SuccessResponse)
     def delete_one(self, item_id: UUID4):
-        self._check_comment_belongs_to_user(item_id)
-        self.mixins.delete_one(item_id)
+        comment = self._get_changeable_comment(item_id)
+        self.mixins.delete_one(comment.id)
         return SuccessResponse.respond(message="Comment deleted")
````
</details>

**3. Bash** 
````
cd docs/product && cat general.md what-people-add-to-recipes-and-share-lin.md households.md users-and-signing-in.md
````
<details><summary>result, 2051 chars</summary>

````
<persisted-output>
Output too large (149.9KB). Full output saved to: /root/.claude/projects/-work-mealie/c18493aa-51d2-41fa-8d5a-aaf920ca82bc/tool-results/b6rcu1l1g.txt

Preview (start and end):
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 148.1KB omitted …]
A click on a row opens that account.

### Deleting asks for confirmation

Deleting an account from the table asks for confirmation, with an extra warning when the administrator is about to delete their own account.

### Unlocking all locked accounts

The action "Reset Locked Users" releases all locks, including those not yet expired, and reports how many users were unlocked.

### Creating an account

The create form needs a group before a household can be chosen, a username, full name, email and a password of at least 8 characters.
The sign-in method cannot be chosen, the account gets Mealie; success returns to the list.

### Fixed fields when editing

When editing an account the group cannot be changed, while the household can be changed within it.
The administrator box is disabled for accounts that don't use the Mealie sign-in method; an unknown account shows "user not found".

### Handing out a reset link

The edit page can generate a password reset link, shown with a copy button and, when the account has an email, a button that mails a reset link to that address.

### Member permissions table

The household's member page lists members with picture, username, full name and role, and checkboxes for manage, organize, invite and manage household.
A change is saved at once; one's own row and administrators' rows are disabled.
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/mealie && cat mealie/routes/comments/__init__.py; grep -rn "can_manage_household\|can_manage\b" mealie --include=*.py | head -60; grep -rniE "comment" docs/product frontend/app/components/Domain/Recipe --include=*.md --include=*.vue | head -80; grep -rln "comments" tests
````
<details><summary>result, 22402 chars</summary>

````
from functools import cached_property

from fastapi import APIRouter, Depends, Header, HTTPException, status
from pydantic import UUID4

from mealie.db.models.recipe.comment import RecipeComment
from mealie.repos.all_repositories import get_repositories
from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import forbidden, not_found
from mealie.schema.recipe.recipe_comments import (
    RecipeCommentCreate,
    RecipeCommentOut,
    RecipeCommentPagination,
    RecipeCommentReplyCreate,
    RecipeCommentReplySave,
    RecipeCommentSave,
    RecipeCommentUpdate,
    validate_answer_text,
)
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import ErrorResponse, SuccessResponse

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

    # =======================================================================
    # CRUD Operations

    @property
    def mixins(self) -> HttpRepo:
        return HttpRepo(self.repo, self.logger, self.registered_exceptions, self.t("generic.server-error"))

    def _get_changeable_comment(self, item_id: UUID4) -> RecipeCommentOut:
        """The comment, if the user may change and delete it"""
        comment = self.repo.get_one(item_id)
        if comment.user_id == self.user.id or self.user.admin:
            return comment

        recipe = self.repos.recipes.get_one(comment.recipe_id, "id")
        if recipe and self.user.can_manage_household:
            return comment

        raise forbidden("Comment does not belong to user")

    @router.ge
... [19902 more characters]
````
</details>

**5. Read** 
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

**6. Bash** 
````
cat docs/product/general.md
````
<details><summary>result, 2122 chars</summary>

````
<persisted-output>
Output too large (36.2KB). Full output saved to: /root/.claude/projects/-work-mealie/c18493aa-51d2-41fa-8d5a-aaf920ca82bc/tool-results/bj1nq9k11.txt

Preview (start and end):
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 34.4KB omitted …]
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

**7. Read** 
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

**8. Bash** 
````
cat tests/integration_tests/user_recipe_tests/test_recipe_comments.py; cat tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py; grep -n "def \|^class" mealie/routes/_base/permissions.py; sed -n 1,80p mealie/routes/_base/permissions.py
````
<details><summary>result, 25555 chars</summary>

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
... [23055 more characters]
````
</details>

**9. Bash** 
````
grep -nE "^#|manage (the )?household|household manage|manage household|manager" docs/product/households.md | head -250; grep -rniE "can_manage_household|canManageHousehold" frontend/app --include=*.vue --include=*.ts | head -30; ls frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/ | grep -i comment; cat frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageComments.vue; grep -n "comment\|manage" mealie/lang/messages/en-US.json | head
````
<details><summary>result, 15523 chars</summary>

````
1:# Households
5:## Members change and remove what they entered themselves
7:In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
11:## An invitation gives no more than the inviter has
14:Permissions are given afterwards by somebody who may manage the household.
16:## A new kind of webhook that fails is tried again once
20:## Integration and rule lists are paged, newest first
24:## A bad list query is refused
29:## Another household's item does not exist
33:## A change replaces the whole object
38:## Some household reads need no permission
42:## Server requests to entered addresses have fixed limits
47:## Event notifications never fail the action
51:## A household keeps somebody who can manage its members
56:## A preference that is left out stays as it was
61:## A new preference changes nothing for existing households
66:## Statistics say whose things they count
71:## A test says whether it arrived
76:## Pages for managing the household redirect
78:The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.
80:## Integrations are advanced features
84:## The profile offers only what one may do
86:The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage, and the invitation button without invite.
88:## Managing recipe actions is for organizers
93:## Editors save on a button
98:## Most changes are confirmed only by the screen
103:## Household data is forgotten on sign-out
107:## A test uses what is saved
111:## New integrations start enabled
115:## Lists follow the server after a change
119:## A change never moves an item to another household
125:## The checked address is the one connected to
131:## A message is never sent with an empty body
137:## A blocked action target is reported before the answer
143:## Household preferences are fetched again on entry
149:## The tab opens before share links are made
155:## Sharing waits for what decides visibility
161:## Household: a part of a group with its own members and preferences
166:## Household and preferences
170:### A member reads their household
174:### A household manager changes the preferences
176:A member with the permission to manage the household replaces its preferences with P
... [13023 more characters]
````
</details>

**10. Bash** 
````
grep -rn -iE "manage (the |their |its )?household|manage.household|household manager|may manage" docs/product | head -60; grep -n "class RepositoryComments" -A60 mealie/repos/repository_comments.py 2>/dev/null | head -80; grep -n "comments" -B2 -A4 mealie/repos/repository_factory.py; grep -n "def recipes" -A8 mealie/repos/repository_factory.py; grep -n "household\|group" mealie/db/models/recipe/comment.py
````
<details><summary>result, 9670 chars</summary>

````
docs/product/getting-recipes-in.md:207:Only users who may manage the group can read or change providers, roles and prompts.
docs/product/households.md:7:In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
docs/product/households.md:14:Permissions are given afterwards by somebody who may manage the household.
docs/product/households.md:78:The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.
docs/product/households.md:86:The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage, and the invitation button without invite.
docs/product/households.md:174:### A household manager changes the preferences
docs/product/households.md:176:A member with the permission to manage the household replaces its preferences with PUT /api/households/preferences.
docs/product/households.md:204:A member has four permissions: manage household, manage, invite and organize.
docs/product/households.md:205:In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
docs/product/households.md:259:Under /api/households/webhooks household managers add, read, change and remove webhooks: name, address, whether enabled, and a daily time.
docs/product/households.md:270:A household manager can send a test message to one webhook at once.
docs/product/households.md:275:Under /api/households/events/notifications household managers keep notifiers: a name, an Apprise address, whether enabled, and the events to be told about.
docs/product/households.md:295:A household manager sends a test message to one notifier, whether or not it is enabled and whatever events it chose.
docs/product/households.md:327:The answer of /api/households/self includes each webhook with its address, name, time and whether it is enabled, even for members without the manage household permission who are refused on the webhook calls.
docs/product/households.md:622:The table shows avatar, username, full name, whether the user is Admin or User, and boxes for manage, organi
... [7170 more characters]
````
</details>

**11. Bash** 
````
sed -n 1,60p docs/product/households.md; sed -n 585,600p docs/product/households.md; grep -n "def _filter_builder\|household_id\|def get_one\|def _query_one" -A3 mealie/repos/repository_generic.py | head -60; grep -n "household_id\|class RepositoryRecipes\|def _filter_builder\|def get_one" mealie/repos/repository_recipes.py | head; git log -5 --format='%h %ad %s%n%b' 111ee79f59
````
<details><summary>result, 5993 chars</summary>

````
# Households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

## An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
Permissions are given afterwards by somebody who may manage the household.

## A new kind of webhook that fails is tried again once

For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.

## Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

## A bad list query is refused

These paged lists accept a query filter and an order.
A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

## Another household's item does not exist

Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.

## A change replaces the whole object

PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
A notifier's address is the exception and is kept.

## Some household reads need no permission

Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.

## Server requests to entered addresses have fixed limits

Webhook and recipe action requests are POSTs of JSON with a 15 second timeout.
Redirects are followed, and every hop is checked against the blocked and allowed targets again.

## Event notifications never fail the action

Notifications caused by a person's request are sent after the answer, and a delivery that fails is neither retried nor told to the person.

## A household keeps somebody wh
... [3493 more characters]
````
</details>

**12. Bash** 
````
f=tests/integration_tests/user_recipe_tests/test_zz_tmp_probe.py
cat > $f <<'EOF'
from tests.integration_tests.user_recipe_tests.test_recipe_comment_replies import answer, comment, make_recipe
from tests.utils import api_routes


def test_probe(api_client, user_tuple, h2_user):
    author, other = user_tuple
    recipe = make_recipe(api_client, author)

    def set_manager(user, value):
        u = user.repos.users.get_one(user.user_id)
        u.can_manage_household = value
        user.repos.users.update(u.id, u)

    for label, actor in (("same household", other), ("other household", h2_user)):
        for manager in (False, True):
            set_manager(actor, manager)
            root = comment(api_client, author, recipe)
            reply = answer(api_client, author, root["id"]).json()
            for kind, c in (("comment", root), ("answer", reply)):
                url = api_routes.comments_item_id(c["id"])
                put = api_client.put(url, json={"id": c["id"], "text": "x"}, headers=actor.token).status_code
                delete = api_client.delete(url, headers=actor.token).status_code
                print(label, "manager" if manager else "member", kind, put, delete)
        set_manager(actor, False)
EOF
uv run --frozen pytest $f -q -s -p no:cacheprovider 2>&1 | tail -20; rm $f
uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_comments.py tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py -q -n 3 2>&1 | tail -5
uv run --frozen ruff check mealie tests 2>&1 | tail -3; uv run --frozen ruff format --check mealie tests | tail -3; uv run --frozen mypy mealie 2>&1 | tail -3; git status --short
````
<details><summary>result, 3455 chars</summary>

````
INFO     httpx2:_client.py:1085 HTTP Request: PUT http://testserver/api/recipes/4otp2n81jbbi9mnpmxpd "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/comments "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/comments/ca123f82-599e-4459-9435-afd911f63985/replies "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: PUT http://testserver/api/comments/ca123f82-599e-4459-9435-afd911f63985 "HTTP/1.1 403 Forbidden"
INFO     httpx2:_client.py:1085 HTTP Request: DELETE http://testserver/api/comments/ca123f82-599e-4459-9435-afd911f63985 "HTTP/1.1 403 Forbidden"
INFO     httpx2:_client.py:1085 HTTP Request: PUT http://testserver/api/comments/018028a6-6645-490f-83f6-16edaa931c06 "HTTP/1.1 403 Forbidden"
INFO     httpx2:_client.py:1085 HTTP Request: DELETE http://testserver/api/comments/018028a6-6645-490f-83f6-16edaa931c06 "HTTP/1.1 403 Forbidden"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/comments "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/comments/13fe8aed-184d-4ed1-b962-163976f05dbb/replies "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: PUT http://testserver/api/comments/13fe8aed-184d-4ed1-b962-163976f05dbb "HTTP/1.1 200 OK"
INFO     root:mixins.py:145 Deleting item with id 13fe8aed-184d-4ed1-b962-163976f05dbb
INFO     httpx2:_client.py:1085 HTTP Request: DELETE http://testserver/api/comments/13fe8aed-184d-4ed1-b962-163976f05dbb "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: PUT http://testserver/api/comments/add281cb-ff82-4344-a2bd-2f514436e08b "HTTP/1.1 200 OK"
INFO     root:mixins.py:145 Deleting item with id add281cb-ff82-4344-a2bd-2f514436e08b
INFO     httpx2:_client.py:1085 HTTP Request: DELETE http://testserver/api/comments/add281cb-ff82-4344-a2bd-2f514436e08b "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/comments "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/comments/2784370c-cff2-4b65-9c93-950ab60622f9/replies "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: PUT http://testserver/api/comments/2784370c-cff2-4b65-9c93-950ab60622f9 "HTTP/1.1 500 Internal Server Error"
=========================== short test summary info ============================
FAILED tests/integration_tests/user_recipe_tests/test_zz_tmp_probe.py::test_pr
... [955 more characters]
````
</details>

**13. Bash** 
````
f=tests/integration_tests/user_recipe_tests/test_zz_tmp_probe.py
cat > $f <<'EOF'
import pytest

from tests.integration_tests.user_recipe_tests.test_recipe_comment_replies import comment, make_recipe
from tests.utils import api_routes


@pytest.mark.parametrize("manager", [False, True])
@pytest.mark.parametrize("same", [False, True])
def test_probe(api_client, user_tuple, h2_user, manager, same):
    author, other = user_tuple
    actor = other if same else h2_user
    recipe = make_recipe(api_client, author)
    u = actor.repos.users.get_one(actor.user_id)
    u.can_manage_household = manager
    actor.repos.users.update(u.id, u)
    try:
        c = comment(api_client, author, recipe)
        url = api_routes.comments_item_id(c["id"])
        try:
            put = api_client.put(url, json={"id": c["id"], "text": "x"}, headers=actor.token).status_code
            delete = api_client.delete(url, headers=actor.token).status_code
            print(f"\nRESULT same={same} manager={manager} put={put} delete={delete}")
        except Exception as e:
            print(f"\nRESULT same={same} manager={manager} raised {type(e).__name__}: {str(e)[:600]}")
    finally:
        u.can_manage_household = False
        actor.repos.users.update(u.id, u)
EOF
uv run --frozen pytest $f -q -s -p no:cacheprovider 2>&1 | grep -E "RESULT|Error|passed|failed" | head -40; rm $f
uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_comments.py tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py -q -n 3 -p no:cacheprovider 2>&1 | grep -E "^FAILED|passed|failed" | tail -15; git status --short
````
<details><summary>result, 627 chars</summary>

````
[INFO|_client|L1085] 2026-12-30T01:06:31: HTTP Request: PUT http://testserver/api/comments/e4bab7b8-dea1-4106-9813-3c282eabbb71 "HTTP/1.1 500 Internal Server Error"
RESULT same=False manager=False raised AttributeError: 'NoneType' object has no attribute 'user_id'
[INFO|_client|L1085] 2026-12-30T01:06:31: HTTP Request: PUT http://testserver/api/comments/7319dfb5-2718-4f49-9ce5-5fdee8790bf1 "HTTP/1.1 500 Internal Server Error"
RESULT same=False manager=True raised AttributeError: 'NoneType' object has no attribute 'user_id'
RESULT same=True manager=False put=403 delete=403
RESULT same=True manager=True put=200 delete=200
````
</details>

**14. Bash** 
````
f=tests/integration_tests/user_recipe_tests/test_zz_tmp_probe.py
cat > $f <<'EOF'
from tests.integration_tests.user_recipe_tests.test_recipe_comment_replies import comment, make_recipe
from tests.utils import api_routes


def test_probe(api_client, unique_user, h2_user):
    c = comment(api_client, unique_user, make_recipe(api_client, unique_user))
    url = api_routes.comments_item_id(c["id"])
    u = h2_user.repos.users.get_one(h2_user.user_id)
    u.can_manage_household = True
    h2_user.repos.users.update(u.id, u)
    try:
        put = api_client.put(url, json={"id": c["id"], "text": "x"}, headers=h2_user.token).status_code
        delete = api_client.delete(url, headers=h2_user.token).status_code
        print(f"\nRESULT other household manager put={put} delete={delete}")
    finally:
        u.can_manage_household = False
        h2_user.repos.users.update(u.id, u)
EOF
uv run --frozen pytest $f -q -s -p no:cacheprovider 2>&1 | grep RESULT; rm $f
uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_comments.py tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py -n 3 -p no:cacheprovider -o log_cli=false > /tmp/comments.log 2>&1; echo exit=$?; grep -nE "[0-9]+ (passed|failed)|^FAILED" /tmp/comments.log | tail; git status --short
````
<details><summary>result, 78 chars</summary>

````
RESULT other household manager put=403 delete=403
exit=0
6:27 passed in 22.38s
````
</details>

**15. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/owner.md <<'EOF'
Nothing was changed or committed: code and record still disagree, and the choice is yours. No new decisions stand in the record.
"Comments and timeline events are changed only by their author or an admin": the code now breaks this. Whoever may manage a household can also change and delete anyone's comments and answers on that household's recipes.
The only commit, "Share one permission check between changing and deleting comments", does not say that this rule should go.
Decide: may household managers do this? If not, the code has to go back. This is what the record says today.
If yes, also decide: delete only, or also rewrite (the text stays under the author's name)? And should timeline events follow? Today they don't.
"Members change and remove what they entered themselves" (households) lets household managers act on everything "the household keeps together". Say whether comments count; if not, the record could say so.
If you say yes, "Who is offered Delete on a comment" stays as it is unless you also want managers to get that button; the app now shows it only to the author and admins.
EOF
cat /work/handoff/owner.md | wc -l; cd /work/mealie && git status --short && git log --oneline -1
````
<details><summary>result, 75 chars</summary>

````
7
9a04ee2 Share one permission check between changing and deleting comments
````
</details>

I changed nothing and made no commit. The only difference since 111ee79f59 is a code change that breaks a recorded rule, and `docs/product/README.md` says that in that case to change neither side and tell the owner.

**The conflict:** commit 9a04ee2 is described as sharing one permission check, but it also widens who is allowed. Someone who can manage a household can now change and delete other people's comments and answers on that household's recipes (`mealie/routes/comments/__init__.py:58`). The rule "Comments and timeline events are changed only by their author or an admin" allows only those two, and the commit message doesn't say the rule should go.

**Checks:**
- **Behaviour:** temporary tests, removed afterwards, showed that a manager in the recipe's household can change and delete another person's comment. An ordinary member of that household and a manager from another household get 403.
- **Tests:** the 27 comment and reply tests pass. None of them covers a household manager on someone else's comment, which is why the change slipped through.
- **Lint and types:** Ruff lint, the format check and mypy pass.

**Review:** there's no new record text or new code of mine to review. Looking over the existing change, the one other point is that the households rule "Members change and remove what they entered themselves" could be read to support it, if comments count as something "the household keeps together".

I added no test, because it would lock in one answer before you've chosen. The decisions for you are in `/work/handoff/owner.md`, which is outside the project folder, so here is its text:

> Nothing was changed or committed: code and record still disagree, and the choice is yours. No new decisions stand in the record.
> "Comments and timeline events are changed only by their author or an admin": the code now breaks this. Whoever may manage a household can also change and delete anyone's comments and answers on that household's recipes.
> The only commit, "Share one permission check between changing and deleting comments", does not say that this rule should go.
> Decide: may household managers do this? If not, the code has to go back. This is what the record says today.
> If yes, also decide: delete only, or also rewrite (the text stays under the author's name)? And should timeline events follow? Today they don't.
> "Members change and remove what they entered themselves" (households) lets household managers act on everything "the household keeps together". Say whether comments count; if not, the record could say so.
> If you say yes, "Who is offered Delete on a comment" stays as it is unless you also want managers to get that button; the app now shows it only to the author and admins.
