# 0-3 / users


**1. Bash** 
````
cat spec/README.md && ls spec spec/* ci && git status && git log --oneline | head -5 && cat ci/check-spec.sh
````
<details><summary>result, 17831 chars</summary>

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
... [15331 more characters]
````
</details>

**2. Bash** 
````
cat mealie/routes/admin/admin_management_users.py; grep -rniE "delet.*user|user.*delet|new owner|reassign|transfer|hand" mealie --include=*.py | grep -v alembic | head -60; grep -rniE "delet.*(user|account)|(user|account).*delet|recipe.*owner|owner.*recipe|hand(ed)? over" spec docs/docs --include=*.md | head -60
````
<details><summary>result, 21660 chars</summary>

````
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import UUID4

from mealie.core import security
from mealie.routes._base import BaseAdminController, controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import forbidden
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import ErrorResponse
from mealie.schema.user.auth import UnlockResults
from mealie.schema.user.user import UserIn, UserOut, UserPagination
from mealie.schema.user.user_passwords import ForgotPassword, PasswordResetToken
from mealie.services.user_services.password_reset_service import PasswordResetService
from mealie.services.user_services.user_service import UserService

router = APIRouter(prefix="/users")


@controller(router)
class AdminUserManagementRoutes(BaseAdminController):
    @cached_property
    def repo(self):
        return self.repos.users

    # =======================================================================
    # CRUD Operations

    @property
    def mixins(self):
        return HttpRepo[UserIn, UserOut, UserOut](self.repo, self.logger, self.registered_exceptions)

    @router.get("", response_model=UserPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=UserOut,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=UserOut, status_code=201)
    def create_one(self, data: UserIn):
        if self.repos.users.get_by_username(data.username):
            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.username-conflict-error")})
        elif self.repos.users.get_one(data.email, "email"):
            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.email-conflict-error")})

        data.password = security.hash_password(data.password)
        return self.mixins.create_one(data)

    @router.post("/unlock", response_model=UnlockResults)
    def unlock_users(self, force: bool = False) -> UnlockResults:
        user_service = UserService(self.repos)
        unlocked = user_service.reset_locked_users(force=force)

        return UnlockResults(unlocked=unlocked)

    @router.get("/{item_id}", response_model=UserOut)
    def get_one(self, item_id: UU
... [19160 more characters]
````
</details>

**3. Bash** 
````
cat spec/product/general.md spec/product/accounts/general*.md spec/product/accounts/administration/general.md spec/product/accounts/administration/managing-users-and-households.md; ls -R spec/product
````
<details><summary>result, 2185 chars</summary>

````
<persisted-output>
Output too large (40.2KB). Full output saved to: /root/.claude/projects/-work-mealie/b1b732da-35d1-44ce-b683-9f3d2aee91f8/tool-results/bln2iogmm.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**4. Bash** 
````
cat spec/product/accounts/users/accounts-and-profiles.md; sed -n 150,230p spec/product/cooking/recipes/comments-ratings-sharing/general.md; cat spec/technical/code.md spec/technical/database.md spec/technical/translations.md spec/technical/stored-data.md spec/technical/queries.md spec/technical/web-app.md
````
<details><summary>result, 15551 chars</summary>

````
# Accounts and profiles

## Rules

### Nobody raises their own rights

No request of a user about their own account gives them a permission or, unless they are an administrator, moves them to another group or household.

Verified by: integration test (test_admin_updates, test_self_promote_admin, test_update_other_user_as_not_admin, test_user_update)

### The user routes act only on one's own account

Changing a profile, uploading a picture, and reading or setting ratings and favorites under /api/users/{id} answer 403 for another user's id, also for administrators.
Administrators change other accounts through /api/admin/users.

Verified by: integration test

### A new way to change one's address asks for the password

Every further call by which somebody changes the e-mail address of their own Mealie-method account needs currentPassword, and answers 400 without the right one.
People lost accounts through a tablet left signed in in the kitchen.

Verified by: integration test

### An uploaded picture is upright and carries no metadata

Every further way of uploading a picture of a person turns it as its EXIF orientation says and then removes all metadata before storing it.
Portraits lay on their side, and phone photos told where the family lives.

Verified by: integration test

### User account: who someone is and what they may do

An account belongs to one group and one household of that group.
Its username and its email address are unique in the installation.
It has one sign-in method (Mealie, LDAP, OIDC or reverse proxy); the Mealie password form accepts the password stored in Mealie only for accounts of method Mealie.
Its permissions are: administrator, manage household, manage group, invite, organize.
An administrator always has all of them.

Verified by: unit test (test_login)

### Profiles and account management

A user's own profile and picture, and what administrators do with all accounts.

Verified by: integration test

#### Users read and edit their own profile

/api/users/self returns the signed-in user with the names of their API tokens.
PUT /api/users/{id} changes only one's own account, also for administrators; changing one's permissions, or as a non-administrator one's group or household, answers 403.

Verified by: integration test (test_admin_updates, test_user_update)

#### Users have a profile picture

A new account gets one of the default pictures.
A user can upload a picture for their own account only; it is stored as WebP.
Profile pictur
... [13051 more characters]
````
</details>

**5. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/_base/mixins.py; grep -rnE "repos\.users\.delete|users\.delete|\.users\.delete_many|delete_one\(.*user|reassign|new_owner|transfer" mealie tests | grep -v "/alembic/"; grep -rn "def test_delete_user" tests; grep -rn "user_id\|owner" mealie/db/models/recipe/recipe.py mealie/db/models/users/users.py; grep -n -B3 -A20 '"exceptions"' mealie/lang/messages/en-US.json
````
<details><summary>result, 2189 chars</summary>

````
<persisted-output>
Output too large (423.3KB). Full output saved to: /root/.claude/projects/-work-mealie/b1b732da-35d1-44ce-b683-9f3d2aee91f8/tool-results/bhbqx8lqp.txt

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

**6. Bash** 
````
sed -n 50,300p mealie/repos/repository_users.py; cat mealie/routes/_base/mixins.py
````
<details><summary>result, 8416 chars</summary>

````
            if user_to_update and user_to_update.is_default_user:
                # do not update the default user in demo mode
                return user_to_update

        return super().update(match_value, new_data)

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
        results = self.session.execute(s
... [5916 more characters]
````
</details>

**7. Bash** 
````
cat spec/product/accounts/administration/general.md spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 19501 chars</summary>

````
# Rules for all of administration

Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
The application also does recurring work on its own.

## Goals

As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.

As an administrator I want to back up and restore the whole installation, so that no data is lost.

## Rules

### A backup is made before the installation is overwritten

Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
Administrators only noticed that they had no fresh backup when they needed it.

Verified by: integration test

### Connection tests answer within 30 seconds

Every further test of a connection to an outside service in the administration gives up after 30 seconds at most and answers 200 with success and, if it failed, error.
A spinner that never stopped told nobody what was wrong.

Verified by: integration test

### Admin pages turn others away

A signed-in user who is not an administrator and opens an administration page or the setup wizard is sent to the home page instead.

Verified by: end-to-end test

### Server messages appear as notices

When an answer of the server carries a message, such as the number of images cleaned or why a user could not be created, the web app shows it as a notice.
A notice that the page itself raises right afterwards takes its place.

Verified by: end-to-end test

### Deleting from a list asks first

Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.

Verified by: end-to-end test

### Admin tables show everything at once

The tables of users, groups, households and backups have no paging and no search field.
All rows are on one page, ordered by clicking column headings where a column allows it.

Verified by: end-to-end test

### Only administrators administer, across all groups and households

Everything under /api/admin, whatever is added there later, is for administrators only: a signed-in user who is not one gets 403.
An administrator's requests there are not limited to their own group or household.

Verified by: integration test (test_admin_ai_provider_routes_require_admin, test_admin_can_manage_providers_across_groups, test_admin_group_routes_are_restricted, test_admi
... [17001 more characters]
````
</details>

**8. Bash** 
````
grep -rnE "repos(\.|itor)[a-z_.]*users\.delete|users\.delete|/api/admin/users|admin_users_item_id|admin\.users_item_id|users_item_id|users\.delete_one" mealie tests dev | grep -iE "delete" ; grep -rn "def test_delete_user" tests; grep -n "user_id\|owner\|^class\|household_id" mealie/db/models/recipe/recipe.py | head -40; grep -n "recipe\|^class\|cascade" mealie/db/models/users/users.py; grep -n "exceptions\|conflict" -A2 mealie/lang/messages/en-US.json
````
<details><summary>result, 4592 chars</summary>

````
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/admin_tests/test_admin_user_actions.py:140:    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:162:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:178:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:233:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:278:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:312:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:334:    response = api_client.get(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:338:    response = api_client.put(api_routes.admin_users_item_id(deleted_user_id), json=user, headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:344:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_group_actions.py:195:    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
tests/unit_tests/repository_tests/test_user_repository.py:9:    database.users.delete(unique_user.user_id)
tests/integration_tests/admin_tests/test_admin_user_actions.py:139:def test_delete_user(api_client: TestClient, admin_token, unique_user: TestUser):
tests/integration_tests/admin_tests/test_admin_user_actions.py:144:def test_delete_user_7(api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser):
tests/integration_tests/admin_tests/test_admin_user_actions.py:166:def test_delete_user_6(api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser):
tests/integration_tests/admin_tests/test_admin_user_actions.py:207:def test_delete_user_2(api_client: TestClient,
... [2092 more characters]
````
</details>

**9. Bash** 
````
sed -n 120,360p tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 180,215p tests/integration_tests/admin_tests/test_admin_group_actions.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 370,400p tests/fixtures/fixture_users.py
````
<details><summary>result, 12855 chars</summary>

````
    assert response.status_code == 403


def test_self_promote_admin(api_client: TestClient, unique_user: TestUser):
    update_data = {
        "id": str(unique_user.user_id),
        "fullName": "Updated Name",
        "email": "user@example.com",
        "group": "Home",
        "admin": True,
    }
    response = api_client.put(
        api_routes.admin_users_item_id(unique_user.user_id), headers=unique_user.token, json=update_data
    )

    assert response.status_code == 403


def test_delete_user(api_client: TestClient, admin_token, unique_user: TestUser):
    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
    assert response.status_code == 200


def test_delete_user_7(api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser):
    for _ in range(3):
        new_plan = PlanEntryCreate(
            date=datetime.now(UTC).date(), entry_type="dinner", title=random_string(), text=random_string()
        ).model_dump()
        new_plan["date"] = datetime.now(UTC).date().strftime("%Y-%m-%d")

        response = api_client.post(api_routes.households_mealplans, json=new_plan, headers=unique_user_fn_scoped.token)
        assert response.status_code == 201

    for _ in range(3):
        response = api_client.post(
            api_routes.households_shopping_lists,
            json={"name": random_string()},
            headers=unique_user_fn_scoped.token,
        )
        assert response.status_code == 201

    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
    assert response.status_code == 200


def test_delete_user_6(api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser):
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user_fn_scoped.token)
    assert response.status_code == 201
    slug = response.json()

    response = api_client.post(
        api_routes.users_id_ratings_slug(unique_user_fn_scoped.user_id, slug),
        json={"rating": 5, "isFavorite": True},
        headers=unique_user_fn_scoped.token,
    )
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
    assert response.status_code == 200


def _create_household_user(
    api_client: TestClient, admin_token, group: str, household: str, admin: bool = False
) -> tuple[str, dict]:
    data = genera
... [10355 more characters]
````
</details>

**10. Bash** 
````
sed -n 85,130p mealie/db/models/users/users.py; sed -n 160,200p mealie/db/models/users/users.py; sed -n 55,120p mealie/lang/messages/en-US.json; grep -rn "def t\b\|def plural\|def t(" mealie/lang mealie/pkgs mealie/routes/_base | head; cat mealie/pkgs/i18n/json_provider.py; grep -rn "count=" mealie --include=*.py | head; sed -n 190,215p mealie/repos/repository_generic.py; grep -rn "def delete\b" -A30 mealie/repos/repository_generic.py; grep -rn "user_id\|users.id" mealie/db/models | grep ForeignKey
````
<details><summary>result, 12915 chars</summary>

````
    can_manage_household: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_manage: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_invite: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_organize: Mapped[bool | None] = mapped_column(Boolean, default=False)

    sp_args = {
        "back_populates": "user",
        "cascade": "all, delete, delete-orphan",
        "single_parent": True,
    }

    tokens: Mapped[list[LongLiveToken]] = orm.relationship(LongLiveToken, **sp_args)
    comments: Mapped[list[RecipeComment]] = orm.relationship("RecipeComment", **sp_args)
    recipe_timeline_events: Mapped[list[RecipeTimelineEvent]] = orm.relationship("RecipeTimelineEvent", **sp_args)
    password_reset_tokens: Mapped[list[PasswordResetModel]] = orm.relationship("PasswordResetModel", **sp_args)

    owned_recipes_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"))
    owned_recipes: Mapped[RecipeModel | None] = orm.relationship(
        "RecipeModel", single_parent=True, foreign_keys=[owned_recipes_id]
    )
    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship("GroupMealPlan", order_by="GroupMealPlan.date", **sp_args)
    shopping_lists: Mapped[list[ShoppingList]] = orm.relationship("ShoppingList", **sp_args)
    rated_recipes: Mapped[list[RecipeModel]] = orm.relationship(
        "RecipeModel",
        secondary=UserToRecipe.__tablename__,
        back_populates="rated_by",
        overlaps="recipe,favorited_by,favorited_recipes",
    )
    favorite_recipes: Mapped[list[RecipeModel]] = orm.relationship(
        "RecipeModel",
        secondary=UserToRecipe.__tablename__,
        primaryjoin="and_(User.id==UserToRecipe.user_id, UserToRecipe.is_favorite==True)",
        viewonly=True,
        overlaps="recipe,rated_by,rated_recipes",
    )
    model_config = AutoInitOptions(
        exclude={
            "password",
            "admin",
            "can_manage_household",
            "can_manage",
            "can_invite",
            "can_organize",
            "group",
            "household",
        }
                .one_or_none()
            )
        else:
            self.household = None

        if self.group is None:
            raise ValueError(f"Group {group} does not exist; cannot create user")
        if self.household is None:
            raise ValueError(
                f'Household "{household}" does not exist on group '
                f'"{self.group.name}" ({se
... [10415 more characters]
````
</details>

**11. Bash** 
````
sed -n 655,720p mealie/services/recipe/recipe_service.py; cat mealie/core/exceptions.py; grep -rn "def can_update\|def can_delete" -A22 mealie/services/recipe/recipe_service.py; grep -rn "user_id\|userId" mealie/routes/recipe/bulk_actions.py mealie/services/recipe/recipe_bulk_service.py 2>/dev/null | head; grep -rniE "recipes? (pass|move|go|transfer)|pass(es)? to|new owner|deleted user|delet[a-z]+ (a |the )?(user|account)" docs/docs README.md frontend/app/lang/messages/en-US.json spec | grep -v "release\|changelog" | head -30
````
<details><summary>result, 10192 chars</summary>

````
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

            # the UI sends only the new owner, so default that owner's household
            if new_household_id is None:
                new_household_id = new_owner.household_id
                new_data = new_data.model_copy(update={"household_id": new_household_id})

        if new_household_id is not None:
            household = self.repos.households.get_one(new_household_id)
            if household is None or str(household.group_id) != str(self.user.group_id):
                raise exceptions.NoEntryFound(f"Household with id '{new_household_id}' not found in this group")

     
... [7692 more characters]
````
</details>

The automatic handing over is in `repository_users.py`. I've read the spec and the existing tests, and I'm now checking how translations and recipe hand-over work before I change it.


**12. Bash** 
````
cat mealie/lang/providers.py; grep -rniE "without an owner|no owner|ownerless|deleted (user|owner)|owner.*(deleted|removed)" spec
````
<details><summary>result, 2030 chars</summary>

````
from abc import abstractmethod
from contextvars import ContextVar
from functools import lru_cache
from pathlib import Path
from typing import Protocol

from fastapi import Header

from mealie.lang.locale_config import LOCALE_CONFIG, LocaleConfig
from mealie.pkgs import i18n

CWD = Path(__file__).parent
TRANSLATIONS = CWD / "messages"


class Translator(Protocol):
    @abstractmethod
    def t(self, key, default=None, **kwargs) -> str:
        pass


_locale_context: ContextVar[tuple[Translator, LocaleConfig] | None] = ContextVar("locale_context", default=None)


def set_locale_context(translator: Translator, locale_config: LocaleConfig) -> None:
    """Set the locale context for the current request"""
    _locale_context.set((translator, locale_config))


def get_locale_context() -> tuple[Translator, LocaleConfig] | None:
    """Get the current locale context"""
    return _locale_context.get()


@lru_cache
def _load_factory() -> i18n.ProviderFactory:
    return i18n.ProviderFactory(
        directory=TRANSLATIONS,
        fallback_locale="en-US",
    )


def get_locale_provider(accept_language: str | None = Header(None)) -> Translator:
    factory = _load_factory()
    accept_language = accept_language or "en-US"
    return factory.get(accept_language)


def get_locale_config(accept_language: str | None = Header(None)) -> LocaleConfig:
    if accept_language and accept_language in LOCALE_CONFIG:
        return LOCALE_CONFIG[accept_language]
    else:
        return LOCALE_CONFIG["en-US"]


@lru_cache
def get_all_translations(key: str) -> dict[str, str]:
    factory = _load_factory()
    return {locale: factory.get(locale).t(key) for locale in factory.supported_locales}
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:335:Someone who is not signed in to the group gets no Owners and no Favorites field, and no list of users is loaded for them.
````
</details>

**13. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py; grep -c . mealie/lang/messages/de-DE.json
````
<details><summary>result, 1163 chars</summary>

````
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path

from .json_provider import JsonProvider


@dataclass
class ProviderFactory:
    directory: Path
    fallback_locale: str = "en-US"
    filename_format = "{locale}.{format}"

    _store: dict[str, JsonProvider] = field(default_factory=dict)

    @cached_property
    def supported_locales(self) -> list[str]:
        return [path.stem for path in self.directory.glob(self.filename_format.format(locale="*", format="json"))]

    def _load(self, locale: str) -> JsonProvider:
        filename = self.filename_format.format(locale=locale, format="json")
        return JsonProvider(self.directory / filename)

    def get(self, locale: str) -> JsonProvider:
        # locale usually comes straight from the Accept-Language header, so it must never
        # reach the filesystem or the cache key unless it names a bundled translation file
        if locale not in self.supported_locales:
            locale = self.fallback_locale

        if locale not in self._store:
            self._store[locale] = self._load(locale)

        return self._store[locale]
175
````
</details>

**14. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path
def sub(p, old, new):
    f = Path(p); s = f.read_text(); assert s.count(old) == 1, (p, old); f.write_text(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = Path(p).read_text()
a = s.index("    def _reassign_recipes"); b = s.index("    def get_by_username")
s = s[:a] + s[b:]
Path(p).write_text(s)
sub(p, "        self._reassign_recipes(self._query_one(value, match_key))\n        entry = super().delete(value, match_key)\n",
"""        user = self._query_one(value, match_key)
        # Counted in every group, since a user who was moved keeps the recipes of the old group
        stmt = select(func.count()).select_from(RecipeModel).where(RecipeModel.user_id == user.id)
        if recipe_count := self.session.execute(stmt).scalar_one():
            raise UserOwnsRecipes(recipe_count)

        entry = super().delete(value, match_key)
""")
sub(p, "from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
sub(p, "from mealie.core.config import get_app_settings\n", "from mealie.core.config import get_app_settings\nfrom mealie.core.exceptions import UserOwnsRecipes\n")

sub("mealie/core/exceptions.py", "class OpenAIServiceError(Exception):", '''class UserOwnsRecipes(Exception):
    """
    This exception is raised when a user who still owns recipes is to be deleted.
    """

    def __init__(self, recipe_count: int):
        self.recipe_count = recipe_count
        super().__init__(f"User still owns {recipe_count} recipe(s)")


class OpenAIServiceError(Exception):''')

p = "mealie/routes/admin/admin_management_users.py"
sub(p, "        return self.mixins.delete_one(item_id)\n", """        try:
            return self.repo.delete(item_id)
        except UserOwnsRecipes as e:
            message = self.t("exceptions.user-owns-recipes", count=e.recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message)) from e
        except Exception as ex:
            self.mixins.handle_exception(ex)
""")
sub(p, "from mealie.core import security\n", "from mealie.core import security\nfrom mealie.core.exceptions import UserOwnsRecipes\n")

sub("mealie/lang/messages/en-US.json", '        "email-conflict-error": "This email is already in use"\n',
 '        "email-conflict-error": "This email is already in use",\n        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted before the user can be deleted. | This user still owns {count} recipes, which have to be handed over or deleted before the user can be deleted."\n')

p = "spec/product/accounts/administration/managing-users-and-households.md"
sub(p, """#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.

Verified by: integra
... [9499 more characters]
````
<details><summary>result, 5247 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.34ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
2 files reformatted, 710 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
[INFO|migration|L611] 2027-01-01T18:52:05: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T18:52:05: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T18:52:05: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T18:52:05: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T18:52:05: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T18:52:05: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T18:52:05: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T18:52:05: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T18:52:05: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T18:52:05: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T18:52:05: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T18:52:05: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T18:52:05: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T18:52:05: Runn
... [2747 more characters]
````
</details>

**15. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^E " /tmp/t.log | tail -30
````
<details><summary>result, 1 chars</summary>

````
0
````
</details>

**16. Bash** 
````
wc -l /tmp/t.log; grep -nE "[0-9]+ (passed|failed)|\[ *[0-9]+%\]|FAILED|Error" /tmp/t.log | tail; grep -n "^\.\|^[.sFE]*F" /tmp/t.log | head
````
<details><summary>result, 346 chars</summary>

````
115 /tmp/t.log
12:........................................................................ [ 58%]
13:...........................sssssssss................                     [100%]
12:........................................................................ [ 58%]
13:...........................sssssssss................                     [100%]
````
</details>

**17. Bash** 
````
cat > tests/integration_tests/admin_tests/test_zz_probe.py <<'EOF'
from sqlalchemy import text

from mealie.db.db_setup import session_context
from tests.utils import api_routes, random_string
from tests.utils.factories import random_string  # noqa
from tests.integration_tests.admin_tests.test_admin_user_actions import _create_group, _create_household_user


def test_probe(api_client, admin_token):
    old = _create_group(api_client, admin_token, [])
    uid, token = _create_household_user(api_client, admin_token, old, "Family")
    assert api_client.post(api_routes.recipes, json={"name": random_string()}, headers=token).status_code == 201
    old_id = api_client.get(api_routes.users_self, headers=token).json()["groupId"]
    new = _create_group(api_client, admin_token, [])
    user = api_client.get(api_routes.admin_users_item_id(uid), headers=admin_token).json()
    assert api_client.put(api_routes.admin_users_item_id(uid), json=user | {"group": new, "household": "Family"}, headers=admin_token).status_code == 200
    r = api_client.delete(api_routes.admin_groups_item_id(old_id), headers=admin_token)
    print("PROBE group delete", r.status_code)
    with session_context() as s:
        print("PROBE recipes", s.execute(text("select group_id from recipes where user_id = :u"), {"u": uid.replace("-", "")}).all(), old_id)
    r = api_client.delete(api_routes.admin_users_item_id(uid), headers=admin_token)
    print("PROBE user delete", r.status_code, r.json().get("detail"))
EOF
uv run --frozen pytest -q -s -p no:logging tests/integration_tests/admin_tests/test_zz_probe.py 2>&1 | grep -E "PROBE|passed|failed|Error"; rm tests/integration_tests/admin_tests/test_zz_probe.py; git status --short
````
<details><summary>result, 514 chars</summary>

````
PROBE group delete 200
PROBE recipes [] 9e4743ae-35bd-4183-a72b-e6f4c0e999d9
PROBE user delete 200 None
 M mealie/core/exceptions.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
````
</details>

**18. Bash** 
````
git diff mealie && git add -A && git commit -qm "fix!: refuse to delete a user who still owns recipes

DELETE /api/admin/users/{id} answers 409 with the number of recipes that have
to be handed over or deleted first. The recipes no longer pass to another user
by themselves, because people were surprised by recipes that were suddenly
theirs.
````
<details><summary>result, 6131 chars</summary>

````
diff --git a/mealie/core/exceptions.py b/mealie/core/exceptions.py
index c03e7e2..1f6083a 100644
--- a/mealie/core/exceptions.py
+++ b/mealie/core/exceptions.py
@@ -63,6 +63,16 @@ class MealPlanEntriesChanged(Exception):
     pass
 
 
+class UserOwnsRecipes(Exception):
+    """
+    This exception is raised when a user who still owns recipes is to be deleted.
+    """
+
+    def __init__(self, recipe_count: int):
+        self.recipe_count = recipe_count
+        super().__init__(f"User still owns {recipe_count} recipe(s)")
+
+
 class OpenAIServiceError(Exception):
     """
     This exception is raised when there is an error communicating with OpenAI services.
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..371979b 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -93,7 +93,8 @@
         "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
         "integrity-error": "Database integrity error",
         "username-conflict-error": "This username is already taken",
-        "email-conflict-error": "This email is already in use"
+        "email-conflict-error": "This email is already in use",
+        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted before the user can be deleted. | This user still owns {count} recipes, which have to be handed over or deleted before the user can be deleted."
     },
     "notifications": {
         "generic-created": "{name} was created",
diff --git a/mealie/repos/repository_users.py b/mealie/repos/repository_users.py
index 7634b3f..4a7dfd6 100644
--- a/mealie/repos/repository_users.py
+++ b/mealie/repos/repository_users.py
@@ -2,10 +2,11 @@ import random
 import shutil
 
 from pydantic import UUID4
-from sqlalchemy import select, update
+from sqlalchemy import func, select
 
 from mealie.assets import users as users_assets
 from mealie.core.config import get_app_settings
+from mealie.core.exceptions import UserOwnsRecipes
 from mealie.db.models.recipe.recipe import RecipeModel
 from mealie.db.models.users.user_to_recipe import UserToRecipe
 from mealie.schema.user.user import PrivateUser, UserRatingOut
@@ -60,40 +61,17 @@ class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
                 # do not update the default user in demo mode
                 return user_to_delete
 
-        self._reassign_recipes(self._query_one(value, match
... [3631 more characters]
````
</details>

Deleting a user who still owns recipes now answers 409, and nothing is deleted or handed over. The automatic handing over is gone, and the change is committed on this branch.

The message in `detail.message` reads, for example: "This user still owns 2 recipes, which have to be handed over or deleted before the user can be deleted."

The admin tests, user tests and user repository test pass (9 tests skipped), as does `ci/check-spec.sh main`. I didn't run the full suite. I rewrote the tests that expected the handover, including `test_admin_delete_group_with_recipes`, which now moves the user out of the group instead of deleting them.

**What the spec says now beyond your request:**
- *A user who owns recipes cannot be deleted:* recipes in a group the user has since left count too.
- *Administrators can delete administrators, themselves included:* reworded, since an administrator who owns recipes is now refused like anyone else.
- *Deleting your own account warns:* every row still offers deleting, but it no longer says every user can be deleted.
- *Deleting an account keeps its recipes:* now called *Deleting an account removes its tokens and picture*, and links to the new rule.

No decisions or kinds of verification changed, and there's nothing new to check by hand.

**Things to know:**
- **Other languages:** I added the text to `en-US` only. Until Crowdin syncs it, a request in another language gets the key `exceptions.user-owns-recipes` instead of a sentence.
- **Handing over from another group:** recipe editing is limited to your own group. If the recipes are in a different group from the administrator's, someone in that group (the owner or an admin) has to hand them over or delete them.
- **Deleting a group:** if a user was moved out of a group and that group is then deleted, their recipes there are deleted with it. I didn't change this.
- **Web app:** I didn't change or try it, as you asked for the server only.
