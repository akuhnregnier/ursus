# 0-1 / users


**1. Bash** 
````
cat spec/README.md && ls spec spec/* && git log --oneline | head -5 && git status && grep -rniE "delete.{0,20}user|user.{0,20}delet|hand(ed)? ?over|transfer|reassign" spec mealie --include=*.py --include=*.md --include=en-US.json | head -80
````
<details><summary>result, 18943 chars</summary>

````
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
  - the goals of the other parts of the product too, since a change can go against a need that stands elsewhere.
- Follow the links that lead to something 
... [16443 more characters]
````
</details>

**2. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py; cat spec/product/accounts/administration/managing-users-and-households.md; cat spec/product/general.md spec/product/accounts/general*.md spec/technical/code.md spec/technical/database.md spec/technical/translations.md
````
<details><summary>result, 2188 chars</summary>

````
<persisted-output>
Output too large (50.3KB). Full output saved to: /root/.claude/projects/-work-mealie/861975c9-e61f-4a95-8368-e9cc562b83e1/tool-results/b7x8viz7j.txt

Preview (first 2KB):
import random
import shutil

from pydantic import UUID4
from sqlalchemy import select, update

from mealie.assets import users as users_assets
from mealie.core.config import get_app_settings
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.user_to_recipe import UserToRecipe
from mealie.schema.user.user import PrivateUser, UserRatingOut

from ..db.models.users import User
from .repository_generic import GroupRepositoryGeneric

settings = get_app_settings()


class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
    def update_password(self, id, password: str):
        entry = self._query_one(match_value=id)
        if settings.IS_DEMO:
            user_to_update = self.schema.model_validate(entry)
            if user_to_update.is_default_user:
                # do not update the default user in demo mode
                return user_to_update

        entry.update_password(password)
        self.session.commit()

        return self.schema.model_validate(entry)

    def create(self, user: PrivateUser | dict):  # type: ignore
        new_user = super().create(user)

        # Select Random Image
        all_images = [
            users_assets.img_random_1,
            users_assets.img_random_2,
            users_assets.img_random_3,
        ]
        random_image = random.choice(all_images)
        shutil.copyfile(random_image, new_user.directory() / "profile.webp")

        return new_user

    def update(self, match_value: str | int | UUID4, new_data: dict | PrivateUser) -> PrivateUser:  # type: ignore[override]
        if settings.IS_DEMO:
            user_to_update = self.get_one(match_value)
            if user_to_update and user_to_update.is_default_user:
                # do not update the default user in demo mode
                return user_to_update

        return super().update(match_value, new_data)

    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
...
</persisted-output>
````
</details>

**3. Bash** 
````
cat spec/product/cooking/recipes/comments-ratings-sharing/general.md | sed -n 140,240p; ls spec/product/*/ spec/product/*/*/ spec/product/cooking/recipes/*/; grep -rnE "reassign_recipes|hands_recipes|prefers_admin|delete_user|users\.delete\(|\.users\.delete|api_admin_users_item_id|admin_users_item_id|users_item_id" tests mealie dev; grep -rniE "recipes? (pass|move|belong|stay|are kept)|whose (owner|user)|deleted user|user is deleted|deleting a user|owner of a recipe|recipe.s owner" spec
````
<details><summary>result, 14960 chars</summary>

````
Comments and timeline event messages are rendered as Markdown with unsafe content removed.

Verified by: end-to-end test

### People pick days, not times

The made-this date, the corrected last-made date and a share link's expiry are chosen as a day in a calendar; the app offers no time of day.

Verified by: end-to-end test

### What is added to a recipe reaches across the households of its group

Comments, timeline events, ratings and share links are scoped to the group, not the household: a member of any household of the group can add them to any recipe of the group.
A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link.

Why: Recipes are visible to the whole group, so household scoping would reject valid additions to another household's recipe.

Verified by: integration test (test_create_comment_on_recipe_in_other_group, test_create_timeline_event, test_user_can_comment_on_other_household, test_user_can_rate_recipes_in_other_households)

### Deleting a recipe or a user takes their additions along

Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links.
Deleting a user removes their comments, timeline events, ratings and favourite marks.

Verified by: integration test (test_delete_user_hands_recipes_to_household_member, test_delete_user_prefers_admin, test_delete_user_with_rated_and_favorited_recipe)

### What happens to additions over time

What becomes of comments, events, ratings and share links when recipes or users are deleted, recipes are copied or dates pass.

Verified by: integration test

#### Deleting a recipe removes its additions

Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it and all its share links.

Verified by: integration test

#### Deleting a user removes their additions

Deleting a user deletes the comments and timeline events that user wrote, on anyone's recipes, and the user's ratings and favourites.
Share links remain, since they record no creator.

Verified by: integration test

#### Averages are not recalculated on user deletion

After a user is deleted, the recipes they rated keep the old average until another rating record of the recipe is added or changed.

Verified by: integration test

#### A copy starts without history

Duplicating a recipe gives the copy no timeline events, not even one for its creation, no share links and no favourite marks.

Verified by: 
... [12460 more characters]
````
</details>

**4. Bash** 
````
sed -n 55,130p mealie/repos/repository_users.py; cat mealie/routes/admin/admin_management_users.py; cat mealie/routes/_base/mixins.py
````
<details><summary>result, 11701 chars</summary>

````
    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
        if settings.IS_DEMO:
            user_to_delete = self.get_one(value, match_key)
            if user_to_delete and user_to_delete.is_default_user:
                # do not update the default user in demo mode
                return user_to_delete

        self._reassign_recipes(self._query_one(value, match_key))
        entry = super().delete(value, match_key)
        # Delete the user's directory
        shutil.rmtree(PrivateUser.get_directory(value))
        return entry

    def _reassign_recipes(self, user: User) -> None:
        """
        Gives the recipes of the user to another user of the group that holds each recipe.
        A recipe gets its household from its owner, so the query prefers a user of the same household.
        """
        stmt = select(RecipeModel.group_id).filter(RecipeModel.user_id == user.id).distinct()
        for group_id in self.session.execute(stmt).scalars().all():
            owner_stmt = (
                select(User)
                .filter(User.group_id == group_id, User.id != user.id)
                .order_by(
                    (User.household_id == user.household_id).desc().nulls_last(),
                    User.admin.desc().nulls_last(),
                    User.can_manage_household.desc().nulls_last(),
                    User.created_at.asc().nulls_last(),
                )
                .limit(1)
            )
            new_owner = self.session.execute(owner_stmt).scalars().one_or_none()
            if new_owner is None:
                continue

            self.session.execute(
                update(RecipeModel)
                .where(RecipeModel.user_id == user.id, RecipeModel.group_id == group_id)
                .values(user_id=new_owner.id)
            )

    def get_by_username(self, username: str) -> PrivateUser | None:
        stmt = select(User).filter(User.username == username)
        dbuser = self.session.execute(stmt).scalars().one_or_none()
        return None if dbuser is None else self.schema.model_validate(dbuser)

    def get_locked_users(self) -> list[PrivateUser]:
        stmt = select(User).filter(User.locked_at != None)  # noqa E711
        results = self.session.execute(stmt).scalars().all()
        return [self.schema.model_validate(x) for x in results]


class RepositoryUserRatings(GroupRepositoryGeneric[UserRatingOut, UserToRecipe]):
    # Since users can post events on recipes that be
... [9201 more characters]
````
</details>

**5. Bash** 
````
cat spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 17073 chars</summary>

````
# Managing users and households

## Rules

### What an administrator does to a household is visible there

With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.

Verified by: integration test

### The last administrator stays

Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
An installation without one could only be repaired in the database.

Verified by: integration test

### A missing entry is reported as a missing user

Opening the edit page of a user, group or household that does not exist shows the notice "User not found", also for groups and households, and no form.

Verified by: end-to-end test

### Field errors do not stop saving

Saving an edited user, group or household, and creating a household, sends the request even when a field shows an error.
What is accepted is decided by the server.

Verified by: integration test

### Manage groups, households and users

Administrators set up and remove the groups, households and users of the installation.

Verified by: integration test

#### Groups hold households, households hold users

The installation has groups; a group has households; every user belongs to one household of one group.
Group and household names are not empty.
A group or household that still has users cannot be deleted: the answer is 400.

Verified by: integration test (test_admin_delete_group, test_admin_delete_group_with_recipes, test_home_group_not_deletable, test_home_household_not_deletable)

#### A new group comes with preferences and a default household

When an administrator creates a group, it has its preferences and exactly one household, named as the configured default household.

Verified by: integration test (test_admin_create_group)

#### A new household takes its privacy from its group

When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.

Verified by: integration test (test_admin_create_household)

#### Editing a group or household changes its name and settings only

An administrator's edit of a group changes its name, preferences and AI provider settings; of a household, its name and preferences.
A household stays in its group.
Parts left out, and an empty name, change nothing.

Verified by: integration test (test_
... [14573 more characters]
````
</details>

**6. Bash** 
````
cat tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 140,240p tests/integration_tests/admin_tests/test_admin_group_actions.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 340,420p tests/fixtures/fixture_users.py
````
<details><summary>result, 19234 chars</summary>

````
from datetime import UTC, datetime

from fastapi.testclient import TestClient

from mealie.core.config import get_app_settings
from mealie.db.models.users.users import AuthMethod
from mealie.schema.meal_plan.new_meal import PlanEntryCreate
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_email, random_string
from tests.utils.fixture_schemas import TestUser


def generate_create_data() -> dict:
    return {
        "username": random_string(),
        "fullName": random_string(),
        "email": random_email(),
        "admin": False,
        "group": "Home",
        "advanced": False,
        "favoriteRecipes": [],
        "canInvite": False,
        "canManage": False,
        "canOrganize": False,
        "password": random_string(),
    }


def test_init_superuser(api_client: TestClient, admin_user: TestUser):
    settings = get_app_settings()

    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
    assert response.status_code == 200

    admin_data = response.json()

    assert admin_data["id"] == str(admin_user.user_id)
    assert admin_data["groupId"] == admin_user.group_id

    assert admin_data["fullName"] == "Change Me"
    assert admin_data["email"] == settings._DEFAULT_EMAIL


def test_create_user(api_client: TestClient, admin_token):
    create_data = generate_create_data()
    response = api_client.post(api_routes.admin_users, json=create_data, headers=admin_token)
    assert response.status_code == 201

    form_data = {"username": create_data["email"], "password": create_data["password"]}
    header = utils.login(form_data, api_client)

    response = api_client.get(api_routes.users_self, headers=header)
    assert response.status_code == 200

    user_data = response.json()

    assert user_data["fullName"] == create_data["fullName"]
    assert user_data["email"] == create_data["email"]
    assert user_data["group"] == create_data["group"]
    assert user_data["admin"] == create_data["admin"]
    assert user_data["authMethod"] == AuthMethod.MEALIE.value


def test_create_user_as_non_admin(api_client: TestClient, user_token):
    create_data = generate_create_data()
    response = api_client.post(api_routes.admin_users, json=create_data, headers=user_token)
    assert response.status_code == 403


def test_update_user(api_client: TestClient, admin_user: TestUser):
    # Create a new user
    create_data = generate_create_data()
    res
... [16734 more characters]
````
</details>

**7. Bash** 
````
sed -n 55,100p spec/product/accounts/users/accounts-and-profiles.md; sed -n 80,140p spec/product/cooking/recipes/recipe-basics/general.md; sed -n 60,110p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; cat spec/product/general.md spec/product/accounts/general.md spec/product/accounts/administration/general.md spec/technical/code.md spec/technical/translations.md spec/technical/database.md; cat ci/check-spec.sh; grep -rn "ErrorResponse.respond" mealie/routes/admin | head; grep -rn "user_id" mealie/db/models/recipe/recipe.py; grep -rn "users.delete\|\.delete(" mealie/routes/users mealie/routes/households mealie/routes/groups mealie/services | grep -i user
````
<details><summary>result, 2162 chars</summary>

````
<persisted-output>
Output too large (38.2KB). Full output saved to: /root/.claude/projects/-work-mealie/861975c9-e61f-4a95-8368-e9cc562b83e1/tool-results/bvowfyhte.txt

Preview (first 2KB):
#### Users have a profile picture

A new account gets one of the default pictures.
A user can upload a picture for their own account only; it is stored as WebP.
Profile pictures are served at /api/media/users/{id}/profile.webp to anyone, without signing in.

Verified by: integration test (test_user_get_image)

#### Administrators manage the accounts of all groups

Only administrators use /api/admin/users.
They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknown or LDAP accounts).

Verified by: integration test (test_create_user, test_create_user_as_non_admin, test_get_all_users_admin, test_update_user)

#### Deleting an account keeps its recipes

When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
Its API tokens, reset tokens and picture are removed.

Verified by: integration test

### Profile and account calls

Reading, replacing, creating and deleting accounts, and their pictures.

Verified by: integration test

#### A profile update replaces the whole profile

PUT /api/users/{id} requires email, and omitted fields fall back to defaults, among them advanced off, announcements shown and sign-in method Mealie.
A non-administrator who omits a permission, group or household they have is refused with 403.

Verified by: end-to-end test

#### Users can change their own sign-in method

The profile update stores the sign-in method sent, so a user can move their own account for instance from OIDC to Mealie; it is not treated as a permission.

Verified by: integration test

#### A taken name in a profile update

Changing one's username or email to one already stored answers 400 Failed to update user, not the 409 that creating an account gives.
...
</persisted-output>
````
</details>

**8. Bash** 
````
sed -n 80,140p spec/product/cooking/recipes/recipe-basics/general.md; sed -n 60,110p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
````
<details><summary>result, 4565 chars</summary>

````
Deleting a recipe from its page, menu or in bulk, deleting its picture and purging exports each open a confirmation dialog.

Verified by: end-to-end test

### Last made is kept per household, not on the recipe

When a recipe was last made is recorded for each household separately.
Recording, moving back or clearing it affects the household of the requester only.
Sorting and filtering a list by last made uses the requester's household.

Why: A recipe is shared by the households of a group, and each cooks it on its own days; for the same reason a locked recipe does not refuse it.

Verified by: unit test (test_pagination_filter_by_custom_last_made), integration test (test_user_can_update_last_made_on_other_household, test_user_clear_last_made, test_user_update_last_made)

### Recipe: owned by a user and household, shared with the group

A recipe belongs to a group, to one household of it and to one user, its owner.
Its slug is its address and is unique within the group; another group may use the same slug.
Its settings say whether it is public, shows nutrition and assets, uses the landscape view, has comments disabled and is locked.

Verified by: integration test (test_ownership_on_new_with_admin, test_ownership_on_new_with_user, test_unique_slug_by_group)
A zip over 100 MiB unpacked or over 100 files is refused with 413.

Verified by: integration test (test_create_recipe_from_zip, test_create_recipe_from_zip_id_taken_in_another_group, test_create_recipe_from_zip_reimport_into_same_instance, test_create_recipe_from_zip_reimport_preserves_contents, test_create_recipe_from_zip_rejects_archive_over_size_limit, test_paste_mealie_export_drops_files_and_comments, test_paste_mealie_export_follows_household_visibility, test_paste_mealie_export_from_another_group, test_paste_mealie_export_honours_organizer_options, test_paste_mealie_export_keeps_contents, test_paste_mealie_export_skips_the_scraper, test_paste_mealie_export_streams_done, test_zip_import_applies_household_public_preference)

#### Saving changes to a recipe

An update, of one recipe or of a list of them, stores the new content and answers with it.
On PUT, references from steps to ingredients or notes that the recipe no longer has are dropped.

Verified by: integration test (test_read_update, test_update_many, test_update_with_empty_relationship, test_update_with_non_existent_ingredient_references)

#### Tags, categories and tools come from the recipe's group

A tag, category or tool sent with a recipe ch
... [2065 more characters]
````
</details>

**9. Bash** 
````
cat spec/technical/code.md spec/technical/translations.md; cat ci/check-spec.sh
````
<details><summary>result, 8267 chars</summary>

````
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

Verified by: integration test
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
#   KB    the largest size of a file                                    (30)
set -uf
SPEC=${SPEC:-spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-30}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git diff --name-only "$(git hash-object -t tree /dev/null)" HEAD -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress
... [5767 more characters]
````
</details>

**10. Bash** 
````
cat spec/product/general.md spec/product/accounts/general.md spec/product/accounts/administration/general.md
````
<details><summary>result, 22335 chars</summary>

````
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

Verified by: integration test (test_copy_mealplan_is_household_scoped, test_notifier_update_cannot_move_household)

#### The product runs on SQLite and on PostgreSQL

The product runs on SQLite and on PostgreSQL.

Verified by: integration test

#### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

Verified by: integration test

#### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

Verified by: integration test

#### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

Verified by: end-to-end test

#### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

Verified by: integration test

#### What the product picks for removal, it shows first

Where the product and not a person picks what is deleted, the call deletes only with confirm set to
... [19835 more characters]
````
</details>

**11. Bash** 
````
cat mealie/db/models/users/users.py; grep -n "user_id\|class " mealie/db/models/recipe/recipe.py; grep -rn "self\.t(" mealie/routes/admin; grep -n "conflict\|\"exceptions\"" -A0 mealie/lang/messages/en-US.json; cat mealie/lang/providers.py; cat mealie/schema/response/responses.py | head -30; grep -rn "plural\|{count}" mealie/lang/messages/en-US.json mealie/pkgs/i18n/*.py | head -20; grep -rn "users.delete" mealie
````
<details><summary>result, 13850 chars</summary>

````
import enum
from datetime import UTC, datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Enum, ForeignKey, Integer, String, orm, select
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.orm import Mapped, Session, mapped_column

from mealie.core.config import get_app_settings
from mealie.db.models._model_utils.auto_init import AutoInitOptions, auto_init
from mealie.db.models._model_utils.datetime import NaiveDateTime
from mealie.db.models._model_utils.guid import GUID

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .user_to_recipe import UserToRecipe

if TYPE_CHECKING:
    from ..group import Group
    from ..household import Household
    from ..household.mealplan import GroupMealPlan
    from ..household.shopping_list import ShoppingList
    from ..recipe import RecipeComment, RecipeModel, RecipeTimelineEvent
    from .password_reset import PasswordResetModel


class LongLiveToken(SqlAlchemyBase, BaseMixins):
    __tablename__ = "long_live_tokens"
    name: Mapped[str] = mapped_column(String, nullable=False)
    token: Mapped[str] = mapped_column(String, nullable=False, index=True)

    user_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("users.id"), index=True)
    user: Mapped[User | None] = orm.relationship("User")

    group_id: AssociationProxy[GUID] = association_proxy("user", "group_id")
    household_id: AssociationProxy[GUID] = association_proxy("user", "household_id")

    def __init__(self, name, token, user_id, **_) -> None:
        self.name = name
        self.token = token
        self.user_id = user_id


class AuthMethod(enum.Enum):
    MEALIE = "Mealie"
    LDAP = "LDAP"
    OIDC = "OIDC"
    REVERSE_PROXY = "ReverseProxy"


class User(SqlAlchemyBase, BaseMixins):
    __tablename__ = "users"

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    full_name: FilterableColumn[str | None] = mapped_column(String, index=True)
    username: FilterableColumn[str | None] = mapped_column(String, index=True, unique=True)
    email: Mapped[str | None] = mapped_column(String, unique=True, index=True)
    password: Mapped[str | None] = mapped_column(String)
    auth_method: Mapped[Enum[AuthMethod]] = mapped_column(Enum(AuthMethod), default=AuthMethod.MEALIE)
    admin: Mapped[bool | None] = mapped_column(Boolean, default=False)
    advanced: Mapped[boo
... [11350 more characters]
````
</details>

**12. Bash** 
````
sed -n 640,700p mealie/services/recipe/recipe_service.py; grep -n "def can_update\|def _can\|admin" -B2 -A6 mealie/services/recipe/recipe_service.py | head -60; grep -rn "class BaseAdminController" -A20 mealie/routes/_base/base_controllers.py; sed -n 1,80p mealie/pkgs/i18n/json_provider.py; sed -n 85,100p mealie/lang/messages/en-US.json; grep -rniE "delet.{0,30}user|user.{0,30}delet" docs/docs tests/e2e | head -20; grep -rn "foreign_keys" mealie/db/db_setup.py; grep -rn "admin_users_item_id\|api/admin/users" tests --include=*.ts --include=*.py -l
````
<details><summary>result, 8560 chars</summary>

````
        Args:
            slug_or_id (str | UUID): recipe slug or id
            new_data (RecipeDraft): the new recipe data

        Raises:
            exceptions.PermissionDenied (403)
        """

        recipe = self.get_one(slug_or_id)

        if not self.can_update([recipe.slug]):
            raise exceptions.PermissionDenied("You do not have permission to edit this recipe.")

        setting_lock = new_data.settings is not None and recipe.settings.locked != new_data.settings.locked
        if setting_lock and not self.can_lock_unlock(recipe):
            raise exceptions.PermissionDenied("You do not have permission to lock/unlock this recipe.")

        if self.has_recursive_recipe_link(new_data):
            raise exceptions.RecursiveRecipe("Recursive recipe link detected. Update aborted.")

        return recipe

    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
        """Validates an ownership change, keeping every other field as-is.

        Updates normally leave ownership alone: the repository keeps the stored owner
        whenever the payload doesn't name one. When the payload does name a different
        owner or household, that request may only come from the recipe owner or an
        admin, and the new owner and household must belong to this group. Unless the
        payload explicitly moves the recipe to another household, its household
        becomes the new owner's household, so the new owner finds the recipe in
        their own household.
        """
        new_user_id = (
            new_data.user_id if new_data.user_id is not None and str(new_data.user_id) != str(recipe.user_id) else None
        )
        new_household_id = (
            new_data.household_id
            if new_data.household_id is not None and str(new_data.household_id) != str(recipe.household_id)
            else None
        )

        if new_user_id is None and new_household_id is None:
            return new_data

        if not self.user.admin and str(recipe.user_id) != str(self.user.id):
            raise exceptions.PermissionDenied(
                "Only the recipe owner or an admin can change the recipe's owner or household."
            )

        if new_user_id is not None:
            new_owner = self.repos.users.get_one(new_user_id)
            if new_owner is None:
                raise exceptions.NoEntryFound(f"User with id '{new_user_id}' not found in this group")

            # the UI sends only 
... [6060 more characters]
````
</details>

**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(path, old, new):
    p = Path(path); s = p.read_text()
    assert s.count(old) == 1, (path, old)
    p.write_text(s.replace(old, new))

repo = "mealie/repos/repository_users.py"
s = Path(repo).read_text()
a = s.index("    def _reassign_recipes"); b = s.index("    def get_by_username")
s = s[:a] + '''    def count_owned_recipes(self, user_id: UUID4) -> int:
        """Counts in every group: a user who was moved to another group still owns the recipes in the old one"""
        stmt = select(func.count()).select_from(RecipeModel).filter(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

''' + s[b:]
Path(repo).write_text(s)
sub(repo, "        self._reassign_recipes(self._query_one(value, match_key))\n", "")
sub(repo, "from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")

sub("mealie/routes/admin/admin_management_users.py", '''    def delete_one(self, item_id: UUID4):
''', '''    def delete_one(self, item_id: UUID4):
        if recipe_count := self.repo.count_owned_recipes(item_id):
            message = self.t("exceptions.user-owns-recipes", count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message))

''')
sub("mealie/lang/messages/en-US.json", '''"This email is already in use"
''', '''"This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe. Hand it over or delete it before deleting the user. | This user still owns {count} recipes. Hand them over or delete them before deleting the user."
''')

t = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
# a rating on the user's own recipe would now block the deletion
sub(t, '''    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user_fn_scoped.token)
    assert response.status_code == 201
    slug = response.json()
''', '''    group = _create_group(api_client, admin_token, [])
    _, owner_token = _create_household_user(api_client, admin_token, group, "Family")
    deleted_user_id, deleted_user_token = _create_household_user(api_client, admin_token, group, "Family")

    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=owner_token)
    assert response.status_code == 201
    slug = response.json()
''')
sub(t, '''        api_routes.users_id_ratings_slug(unique_user_fn_scoped.user_id, slug),
        json={"rating": 5, "isFavorite": True},
        headers=unique_user_fn_scoped.token,''', '''        api_routes.users_id_ratings_slug(deleted_user_id, slug),
        json={"rating": 5, "isFavorite": True},
        headers=deleted_user_token,''')
sub(t, '''    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
    assert response.status_code == 200


def _create_household_user(''', '''    response = api_client.delete(api_routes.admin_users_item_
... [9061 more characters]
````
<details><summary>result, 5241 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 3ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 2ms
1 file reformatted, 711 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.27ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 8ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.29ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
Success: no issues found in 2 source files
[INFO|migration|L611] 2027-01-01T17:11:56: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T17:11:56: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T17:11:56: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T17:11:56: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|m
... [2741 more characters]
````
</details>

The test output was cut off by log lines, so I'm rerunning to get the summary, then the spec check.


**14. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/pt.log | tail -15; git status --short; git commit -qam "fix!: refuse to delete a user who still owns recipes

Deleting a user no longer passes their recipes to somebody else. While the
user owns recipes, DELETE /api/admin/users/{id} answers 409 and says how
many have to be handed over or deleted first.
````
<details><summary>result, 635 chars</summary>

````
0
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M spec/product/cooking/recipes/comments-ratings-sharing/general.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
🔍 5 Total (in 16ms) 🔗 3 Unique ✅ 3 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
check 0
````
</details>

**15. Bash** 
````
tail -c 600 /tmp/pt.log; echo; grep -n -A25 -i "writing style" CONTRIBUTING.md; grep -rn "deleteOne\|delete" frontend/app/pages/admin/manage/users/index.vue | head; grep -rn "detail?.message\|detail\.message" frontend/app/plugins frontend/app/composables | head
````
<details><summary>result, 3413 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:13:37: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:13:37: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:13:37: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:13:37: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:13:37: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:13:37: Generating Default User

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
44-- Match the existing app. Reuse an existing string when one fits, and use the
... [913 more characters]
````
</details>

**16. Bash** 
````
git commit -q --amend -m "fix!: refuse to delete a user who still owns recipes

Mealie does not give the recipes of a deleted user to a different user now.
DELETE /api/admin/users/{id} returns 409 while the user owns recipes.
The message gives the number of recipes. Hand over or delete them first.
````
<details><summary>result, 156 chars</summary>

````
check 0
0
<testsuite name="pytest" errors="0" failures="0" skipped="9" tests="123" time="60.561" timestamp="2027-01-01T17:15:30.109791+00:00" hostname="vm">
````
</details>

Deleting a user who still owns recipes now answers 409 and deletes nothing, and the automatic handover is gone. It's committed on `users-change`.

The message in `detail.message` reads: "This user still owns 2 recipes. Hand them over or delete them before deleting the user." It has a singular form, and only the en-US text is added. The count covers all groups, including recipes left behind in an old group by a user who was moved.

The admin, user and user-repository tests ran on SQLite: 114 passed, 9 skipped, none failed. The spec check passes. I didn't run the full suite.

**Check these before merging**
- **Other groups:** an administrator can't hand over or delete recipes in a group other than their own, as there is no admin call for that. The owner or an administrator of that group has to do it. For a moved user, moving them back may be needed first.
- **Last user of a group:** there is nobody to hand over to, so the recipes must be deleted before the user can be. Moving the user to another group empties the old one, but they still own the recipes.
- **Web app:** I changed nothing there. Its code reads `detail.message`, so the sentence should appear as a notice, but I didn't run it.

**Spec changes you didn't ask for**
- **A user who owns recipes cannot be deleted:** replaces the handover rule. It also covers recipes in any group.
- **Administrators can delete administrators, themselves included:** now notes that owning recipes still blocks it.
- **Deleting your own account warns:** "every user row can be deleted" now says the server refuses users who own recipes.
- **Deleting an account removes its tokens and picture:** renamed from "keeps its recipes", and now links to the new rule.

No decisions or kinds of verification changed, and there is nothing new to check by hand.

**Tests:** I replaced the four handover tests with three covering the refusal and the removal of comments and timeline events. I also adjusted two tests that deleted a user who owned a recipe. The group-deletion one now moves the user out of the group instead.
