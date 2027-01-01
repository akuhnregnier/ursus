# 0-2 / users


**1. Bash** 
````
cat spec/README.md && ls spec ci && cat ci/check-spec.sh && git status && git log --oneline | head -5
````
<details><summary>result, 17416 chars</summary>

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
... [14916 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "(?i)(delete.*user|transfer|reassign|hand.?(ed|ing)?.?over|new_owner|inherit)",
 "path": "/work/mealie/mealie",
 "glob": "*.py",
 "output_mode": "content"
}
````
<details><summary>result, 4216 chars</summary>

````
mealie/db/fixes/fix_migration_data.py:20:    REASSIGN_REF_TABLES = ["group_meal_plans", "recipes", "shopping_lists"]
mealie/db/fixes/fix_migration_data.py:38:        for table_name in REASSIGN_REF_TABLES:
mealie/db/fixes/fix_migration_data.py:54:                    f"Reassigned {result.rowcount} {'row' if result.rowcount == 1 else 'rows'} "
mealie/db/fixes/fix_migration_data.py:61:        delete_stmt = table.delete().where(table.c.user_id.notin_(valid_user_ids_all_groups))
mealie/db/models/group/ai_providers.py:42:    This class is not an actual table, so it does not inherit from SqlAlchemyBase
mealie/db/models/recipe/api_extras.py:28:    This class is not an actual table, so it does not inherit from SqlAlchemyBase
mealie/db/models/users/user_to_recipe.py:49:def update_recipe_rating_on_insert_or_delete(_, connection: Connection, target: UserToRecipe):
mealie/repos/repository_factory.py:258:    can be substantiated from the AccessModel class or through inheritance when
mealie/repos/repository_recipes.py:164:            user_to_recipe_delete_query = sa.delete(UserToRecipe).where(UserToRecipe.recipe_id == recipe.id)
mealie/repos/repository_recipes.py:326:        # Ownership may be reassigned by the payload (validated by RecipeService);
mealie/repos/repository_users.py:56:    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
mealie/repos/repository_users.py:59:            if user_to_delete and user_to_delete.is_default_user:
mealie/repos/repository_users.py:63:        self._reassign_recipes(self._query_one(value, match_key))
mealie/repos/repository_users.py:65:        # Delete the user's directory
mealie/repos/repository_users.py:69:    def _reassign_recipes(self, user: User) -> None:
mealie/repos/repository_users.py:87:            new_owner = self.session.execute(owner_stmt).scalars().one_or_none()
mealie/repos/repository_users.py:88:            if new_owner is None:
mealie/repos/repository_users.py:94:                .values(user_id=new_owner.id)
mealie/routes/_base/routers.py:47:                # StreamingResponse from starlette doesn't have a body attribute, even though it inherits from Response,
mealie/routes/admin/admin_management_groups.py:85:                detail=ErrorResponse.respond(message="Cannot delete group with users"),
mealie/routes/admin/admin_management_households.py:88:                    detail=ErrorResponse.respond(message="Cannot delete household with users"),
mealie/routes/admin/admin_management_users.py
... [1716 more characters]
````
</details>

**3. Grep** 
````
{
 "pattern": "(?i)(delet\\w* (a |the )?user|user.{0,30}delet|handed over|hand over|pass(es)? to)",
 "path": "/work/mealie",
 "glob": "{spec,docs,tests}/**",
 "output_mode": "content"
}
````
<details><summary>result, 14740 chars</summary>

````
docs/docs/documentation/getting-started/api-usage.md:185:The query will be ordered in ascending or descending order, depending on what you pass to the pagination `orderDirection` param. You can either specify "asc" or "desc".
docs/docs/documentation/getting-started/api-usage.md:190:In the above example, whatever you pass to `orderDirection` will be ignored. If, however, you only specify the direction on one attribute, all other attributes will use the `orderDirection` value.
docs/docs/news/surveys/2024-october/q13.md:91:> 1 - Ability for the Admin user to rename or delete wrong "foods" or "units" items. (today the only way I found is to use swagger). 2 - Management of "of" in ingredient list. (like in "1 kg of oranges " vs "4 oranges")
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/managing-users-and-households.md:41:A group or household that still has users cannot be deleted: the answer is 400.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/administration/managing-users-and-households.md:94:When an administrator asks for a reset token for a user's e-mail, the answer is the token itself, so it can be handed over without e-mail.
spec/product/accounts/administration/managing-users-and-households.md:172:A group whose households have no users can be deleted together with those households, and the answer is the deleted group.
spec/product/accounts/administration/managing-users-and-households.md:257:Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.
spec/product/accounts/administration/managing-users-and-households.md:292:The user table shows ID, username, full name, e-mail, group, household, sign-in method, whether the user is an administrator, and a delete button.
spec/product/accounts/administration/managing-users-and-households.md:298:Every user row can be deleted, the administrator's own included.
spec/product/accounts/users/accounts-and-profiles.md:66:They list
... [12240 more characters]
````
</details>

**4. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 150,420p tests/integration_tests/admin_tests/test_admin_user_actions.py
````
<details><summary>result, 23387 chars</summary>

````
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

    def _reassign_recipes(self, user: 
... [20887 more characters]
````
</details>

**5. Bash** 
````
cd spec && ls -R; cat product/accounts/administration/general.md product/accounts/administration/managing-users-and-households.md; sed -n 55,90p product/accounts/users/accounts-and-profiles.md
````
<details><summary>result, 22134 chars</summary>

````
.:
README.md
product
technical

./product:
accounts
cooking
general.md

./product/accounts:
administration
general.md
users

./product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

./product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

./product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

./product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

./product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

./product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

./product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

./product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

./product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

./product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

./product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

./product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

./product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

./technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
# Rules for all of administration

Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
The application also does recurring work on its own.

## Goals

As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.

As an administrator I want to back up and restore the whole installation, so that no data is lost.

## Rules

### A backup is made before the installation is overwr
... [19634 more characters]
````
</details>

**6. Bash** 
````
grep -rniE "recipes? (pass|owner|own)|owner of|recipe's owner|owns|ownership|delet[a-z]* (a |the )?(user|account)|(user|account) is deleted|409|error message|translated|language" --include=*.md . ; ls technical; cat technical/general*.md; grep -h '^##\+ ' -r product technical | head -0
````
<details><summary>result, 19546 chars</summary>

````
./technical/stored-data.md:19:Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.
./technical/stored-data.md:21:Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
./product/general.md:28:An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
./product/general.md:178:#### There is one filter language
./product/general.md:180:A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators.
./product/general.md:221:#### Ready-made content comes in the chosen language
./product/general.md:223:Any further ready-made content that the product puts into a group or household is written in the locale the request names, with en-US where there is no translation, and stays as written when somebody later switches language.
./product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
./product/accounts/administration/ai-and-first-time-setup.md:37:A second provider with the same name in one group is refused with 409 and This item already exists.
./product/accounts/administration/ai-and-first-time-setup.md:89:The first step lets the administrator choose the language, go to the backups page to restore an earlier instance, or skip to the home page.
./product/accounts/administration/ai-and-first-time-setup.md:103:Two switches are offered: public access, off by default, which sets whether the group and household are private and their recipes public; and seed data, on by default, which adds foods and units in the chosen language.
./product/accounts/administration/backups-and-maintenance.md:14:While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued.
./product/accounts/administration/backups-and-maintenance.md:268:The test message is written in the language of the request and has a button linking to the base URL.
./product/accounts/administration/managing-users-and-households.md:68:A username or e-mail already in use answers 409.
./product/accounts/administration/managing-users-and-househo
... [17046 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie && grep -rnE "users\.delete|repos\.users\.delete|\.users\.delete\(" mealie tests dev; grep -rn "delete" mealie/routes/users/crud.py mealie/routes/admin/admin_management_users.py; sed -n 1,80p mealie/routes/admin/admin_management_households.py; ls mealie/lang/messages | head; cat mealie/lang/messages/en-US.json; cat mealie/lang/providers.py; cat mealie/core/exceptions.py; grep -rn "409\|HTTP_409" mealie/routes mealie/core | head -20
````
<details><summary>result, 16544 chars</summary>

````
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/unit_tests/repository_tests/test_user_repository.py:9:    database.users.delete(unique_user.user_id)
mealie/routes/admin/admin_management_users.py:73:    @router.delete("/{item_id}", response_model=UserOut)
mealie/routes/admin/admin_management_users.py:74:    def delete_one(self, item_id: UUID4):
mealie/routes/admin/admin_management_users.py:75:        return self.mixins.delete_one(item_id)
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import UUID4
from sqlalchemy import func, select

from mealie.db.models.users.users import User
from mealie.schema.household.household import (
    HouseholdAdminUpdate,
    HouseholdCreate,
    HouseholdOut,
    HouseholdPagination,
)
from mealie.schema.mapper import mapper
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import ErrorResponse
from mealie.services.household_services.household_service import HouseholdService

from .._base import BaseAdminController, controller
from .._base.mixins import HttpRepo

router = APIRouter(prefix="/households")


@controller(router)
class AdminHouseholdManagementRoutes(BaseAdminController):
    @cached_property
    def repo(self):
        if not self.user:
            raise Exception("No user is logged in.")

        return self.repos.households

    # =======================================================================
    # CRUD Operations

    @property
    def mixins(self):
        return HttpRepo[HouseholdCreate, HouseholdOut, HouseholdAdminUpdate](
            self.repo,
            self.logger,
            self.registered_exceptions,
        )

    @router.get("", response_model=HouseholdPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=HouseholdOut,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=HouseholdOut, status_code=status.HTTP_201_CREATED)
    def create_one(self, data: HouseholdCreate):
        return HouseholdService.create_household(self.repos, data)

    @router.get("/{item_id}", response_model=HouseholdOut)
    def get_one(self, item_id: UUID4):
        return self.mixins.get_one(item_id)

    @router.put("/{item_id}", response_model=HouseholdOu
... [14044 more characters]
````
</details>

**8. Bash** 
````
cat spec/product/general.md spec/technical/translations.md spec/technical/code.md spec/technical/database.md; sed -n 640,720p mealie/services/recipe/recipe_service.py; grep -n "def can_update\|def can_delete\|def can_\|def _can" -A18 mealie/services/recipe/recipe_service.py | head -90
````
<details><summary>result, 25438 chars</summary>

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

Verified by: integration test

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

Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
Without it, it answers the same as it would with it, and deletes n
... [22938 more characters]
````
</details>

**9. Bash** 
````
cat mealie/pkgs/i18n/json_provider.py; sed -n 380,400p tests/fixtures/fixture_users.py; grep -rn "admin_users_item_id" tests --include=*.py | grep delete; cat spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 225,245p mealie/routes/households/controller_mealplan.py; grep -rn "409\|delete.*user\|users/" frontend/app/pages/admin/manage/users/index.vue | head; cat spec/technical/queries.md | head -60
````
<details><summary>result, 18474 chars</summary>

````
import json
from dataclasses import dataclass
from pathlib import Path
from typing import cast


@dataclass(slots=True)
class JsonProvider:
    translations: dict

    def __init__(self, path: Path | dict):
        if isinstance(path, Path):
            self.translations = json.loads(path.read_text())
        else:
            self.translations = path

    def _parse_plurals(self, value: str, count: float):
        # based off of: https://kazupon.github.io/vue-i18n/guide/pluralization.html

        values = [v.strip() for v in value.split("|")]
        if len(values) == 1:
            return value
        elif len(values) == 2:
            return values[0] if count == 1 else values[1]
        elif len(values) == 3:
            if count == 0:
                return values[0]
            else:
                return values[1] if count == 1 else values[2]
        else:
            return values[0]

    def t(self, key: str, default=None, **kwargs) -> str:
        keys = key.split(".")

        translation_value: dict | str = self.translations
        last = len(keys) - 1

        for i, k in enumerate(keys):
            if k not in translation_value:
                break

            try:
                translation_value = translation_value[k]  # type: ignore
            except Exception:
                break

            if i == last:
                for key, value in kwargs.items():
                    translation_value = cast(str, translation_value)
                    if value is None:
                        value = ""
                    if key == "count":
                        translation_value = self._parse_plurals(translation_value, float(value))
                    translation_value = translation_value.replace("{" + key + "}", str(value))  # type: ignore
                return translation_value  # type: ignore

        return default or key
        user = db.users.create(
            {
                "username": utils.random_string(10),
                "password": "LDAP",
                "full_name": utils.random_string(10),
                "email": utils.random_string(10),
                "admin": False,
                "auth_method": AuthMethod.LDAP,
            }
        )
    yield user
    with session_context() as session:
        db = get_repositories(session, group_id=None, household_id=None)
        db.users.delete(user.id)
tests/integration_tests/admin_tests/test_admin_user_actions.py:140:    response = api_client.delete(api_routes.a
... [15974 more characters]
````
</details>

**10. Bash** 
````
sed -n 1,215p tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 160,215p tests/integration_tests/admin_tests/test_admin_group_actions.py; sed -n 160,240p spec/product/cooking/recipes/comments-ratings-sharing/general.md; grep -rniE "delet.*user|user.*delet|owner.*(gone|delet|left)" spec/product/cooking/recipes/comments-ratings-sharing/share-links.md spec/product/cooking/shopping-lists spec/product/cooking/households spec/product/cooking/public-access; sed -n 105,175p frontend/app/pages/admin/manage/users/index.vue
````
<details><summary>result, 14313 chars</summary>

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
    create_data = generate_create_data()
    response = api_client.post(
... [11813 more characters]
````
</details>

**11. Bash** 
````
ls mealie/pkgs/i18n; cat mealie/pkgs/i18n/provider_factory.py
````
<details><summary>result, 1208 chars</summary>

````
__init__.py
json_provider.py
provider_factory.py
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
````
</details>

I've read the code and the spec, and I'm checking how a new message behaves in other languages before writing the change.


**12. Bash** 
````
python3 - <<'E'
import json
def f(d,p=''):
    for k,v in d.items():
        yield from f(v,p+k+'.') if isinstance(v,dict) else [p+k]
m='mealie/lang/messages/'
en=set(f(json.load(open(m+'en-US.json'))))
for l in ['de-DE','fr-FR','nl-NL']:
    print(l,sorted(en-set(f(json.load(open(m+l+'.json')))))[:8])
E
grep -rn "fallback\|raw key\|returns key" tests/unit_tests/*i18n* tests/unit_tests/pkgs 2>/dev/null | head
````
<details><summary>result, 774 chars</summary>

````
de-DE ['notifications.mealplan-entries-copied']
fr-FR ['notifications.mealplan-entries-copied']
nl-NL ['notifications.mealplan-entries-copied']
tests/unit_tests/pkgs/safehttp/test_fetch.py:269:async def test_fallback_mode_direct_first_then_proxy_on_block(monkeypatch):
tests/unit_tests/pkgs/safehttp/test_fetch.py:276:        proxy_mode=fetch.ScraperProxyMode.fallback,
tests/unit_tests/pkgs/safehttp/test_fetch.py:289:async def test_fallback_mode_does_not_escalate_on_hard_error(monkeypatch):
tests/unit_tests/pkgs/safehttp/test_fetch.py:294:        proxy_mode=fetch.ScraperProxyMode.fallback,
tests/unit_tests/pkgs/i18n/test_locale_provider.py:79:    fallback = factory.get("en-US")
tests/unit_tests/pkgs/i18n/test_locale_provider.py:83:        assert provider is fallback
````
</details>

**13. Bash** 
````
cat > /tmp/edit.py <<'E'
import re
def sub(path, old, new):
    s = open(path).read()
    assert s.count(old) == 1, (path, old)
    open(path, "w").write(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = open(p).read()
a = s.index("    def _reassign_recipes"); b = s.index("    def get_by_username")
s = s[:a] + '''    def _count_recipes(self, user_id: UUID4) -> int:
        """Counts the recipes that the user owns, in every group"""
        stmt = select(func.count()).select_from(RecipeModel).filter(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

''' + s[b:]
open(p, "w").write(s)
sub(p, "        self._reassign_recipes(self._query_one(value, match_key))\n        entry",
"""        recipe_count = self._count_recipes(self._query_one(value, match_key).id)
        if recipe_count:
            raise UserOwnsRecipes(recipe_count)

        entry""")
sub(p, "from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
sub(p, "from mealie.core.config import get_app_settings\n", "from mealie.core.config import get_app_settings\nfrom mealie.core.exceptions import UserOwnsRecipes\n")

sub("mealie/core/exceptions.py", "class OpenAIServiceError(Exception):", '''class UserOwnsRecipes(Exception):
    """
    This exception is raised when a user who still owns recipes is about to be deleted.
    """

    def __init__(self, recipe_count: int):
        self.recipe_count = recipe_count
        super().__init__(f"User still owns {recipe_count} recipes")


class OpenAIServiceError(Exception):''')

p = "mealie/routes/admin/admin_management_users.py"
sub(p, '''    def delete_one(self, item_id: UUID4):
        return self.mixins.delete_one(item_id)
''', '''    def delete_one(self, item_id: UUID4):
        try:
            user = self.repo.delete(item_id)
        except UserOwnsRecipes as e:
            message = self._user_owns_recipes_message(e.recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message=message)) from e
        except Exception as ex:
            self.mixins.handle_exception(ex)

        self.logger.info(f"Deleting item with id {item_id}")
        return user

    def _user_owns_recipes_message(self, recipe_count: int) -> str:
        key = "exceptions.user-owns-recipes"
        message = self.t(key, count=recipe_count)
        # a language without this text yet gets the key back
        if message == key:
            message = get_locale_provider("en-US").t(key, count=recipe_count)

        return message
''')
sub(p, "from mealie.core import security\n", "from mealie.core import security\nfrom mealie.core.exceptions import UserOwnsRecipes\nfrom mealie.lang.providers import get_locale_provider\n")

sub("mealie/lang/messages/en-US.json", '"email-conflict-error": "This email is already in use"\n', '''"email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe. Hand it over or del
... [8758 more characters]
````
<details><summary>result, 6774 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.27ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
1 file reformatted, 711 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.23ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
[INFO|migration|L611] 2027-01-01T18:48:43: Running upgrade b1020f328e98 -> b9e516e2d3b3, add household to recipe last made, household to foods, and household to tools
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T18:48:43: Running new model migration (migrate_recipe_last_made_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T18:48:43: Running new model migration (migrate_foods_on_hand_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T18:48:43: Running new model migration (migrate_tools_on_hand_to_household)
[INFO|migration|L611] 2027-01-01T18:48:43: Running upgrade b9e516e2d3b3 -> 7cf3054cbbcc, remove instructions index
[INFO|migration|L611] 2027-01-01T18:48:43: Running upgrade 7cf3054cbbcc -> d7b3ce6fa31a, empty migration to fix food flag data
[INFO|migration|L611] 2027-01-01T18:48:43: Running upgrade d7b3ce6fa31a -> e6bb583aac2d, 'Add label notifier CRUD bools'
[INFO|migration|L611] 2027-01-01T18:48:43: Running upgrade e6bb583aac2d -> 1d9a002d7234, 'Add referenced_recipe to ingredients'
[INFO|migration|L611] 2027-01-01T18:48:44: Running upgrade 1d9a002d7234
... [4274 more characters]
````
</details>

**14. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/unit_tests/pkgs/i18n > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR|^E " /tmp/t.log | tail -30; git status --short
````
<details><summary>result, 283 chars</summary>

````
0
 M mealie/core/exceptions.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
````
</details>

**15. Bash** 
````
uv run --frozen pytest -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/unit_tests/pkgs/i18n $(grep -rlE "ldap_user|admin_users" tests --include=test_*.py | grep -v admin_tests) --junitxml=/tmp/j.xml > /tmp/t.log 2>&1; echo $?; grep -o '<testsuite [^>]*>' /tmp/j.xml
````
<details><summary>result, 148 chars</summary>

````
1
<testsuite name="pytest" errors="1" failures="0" skipped="9" tests="236" time="28.843" timestamp="2027-01-01T18:49:55.077338+00:00" hostname="vm">
````
</details>

**16. Bash** 
````
python3 - <<'E'
import xml.etree.ElementTree as ET
for c in ET.parse('/tmp/j.xml').iter('testcase'):
    for e in c:
        if e.tag in('error','failure'): print(c.get('classname'),c.get('name'),e.get('message')[:1500])
E
````
<details><summary>result, 355 chars</summary>

````
tests.unit_tests.core.security.providers.test_openid_provider test_claims_logging failed on setup with "file /work/mealie/tests/unit_tests/core/security/providers/test_openid_provider.py, line 327
  def test_claims_logging(monkeypatch: MonkeyPatch, caplog, session: Session):
E       fixture 'caplog' not found
[+4 more lines; full report in element text]
````
</details>

**17. Bash** 
````
cat > /tmp/edit2.py <<'E'
def sub(path, old, new):
    s = open(path).read()
    assert s.count(old) == 1, (path, old)
    open(path, "w").write(s.replace(old, new))

p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = open(p).read()
a = s.index("def test_delete_user_6("); b = s.index("def _create_household_user(")
s = s[:a] + s[b:]
a = s.index("def _hand_over(")
s = s[:a] + '''def test_delete_user_6(api_client: TestClient, admin_token):
    group = _create_group(api_client, admin_token, [])
    _, colleague_token = _create_household_user(api_client, admin_token, group, "Family")
    deleted_user_id, deleted_user_token = _create_household_user(api_client, admin_token, group, "Family")

    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=colleague_token)
    assert response.status_code == 201
    slug = response.json()

    response = api_client.post(
        api_routes.users_id_ratings_slug(deleted_user_id, slug),
        json={"rating": 5, "isFavorite": True},
        headers=deleted_user_token,
    )
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
    assert response.status_code == 200


''' + s[a:]
open(p, "w").write(s)

p = "spec/product/accounts/administration/managing-users-and-households.md"
sub(p, """#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
""", """#### A user who owns recipes cannot be deleted

While a user owns recipes, in any group, deleting the account answers 409 with a sentence in detail.message that says how many recipes have to be [handed over](../../cooking/recipes/recipe-basics/writing-and-deleting.md#handing-a-recipe-to-another-owner) or deleted first, and nothing is deleted.
No recipe changes its owner because somebody is deleted: people were surprised by recipes that were suddenly theirs.
""")
sub(p, "Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.",
"""Deleting an administrator account, one's own included, or removing another administrator's right is not refused for that reason, and nothing checks that an administrator remains.
[Owned recipes](#a-user-who-owns-recipes-cannot-be-deleted) keep an administrator from being deleted like anybody else.""")
sub(p, "Every user row can be deleted, the administrator's own included.",
"Every user row has a delete button that works unless the user [owns recipes](#a-user-who-owns-recipes-cannot-be-deleted), the administrator's own included.")

p = "spec/product/accounts/users/accounts-and-profiles.md"
sub(p, """#### Deleting an account keeps its recipes

When an account is deleted, its recipes pass
... [967 more characters]
````
<details><summary>result, 7453 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.31ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 2ms
712 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 2 source files
0
<testsuite name="pytest" errors="0" failures="0" skipped="0" tests="49" time="15.470" timestamp="2027-01-01T18:50:55.254826+00:00" hostname="vm">
diff --git a/mealie/core/exceptions.py b/mealie/core/exceptions.py
index c03e7e2..1c618d2 100644
--- a/mealie/core/exceptions.py
+++ b/mealie/core/exceptions.py
@@ -63,6 +63,16 @@ class MealPlanEntriesChanged(Exception):
     pass
 
 
+class UserOwnsRecipes(Exception):
+    """
+    This exception is raised when a user who still owns recipes is about to be deleted.
+    """
+
+    def __init__(self, recipe_count: int):
+        self.recipe_count = recipe_count
+        super().__init__(f"User still owns {recipe_count} recipes")
+
+
 class OpenAIServiceError(Exception):
     """
     This exception is raised when there is an error communicating with OpenAI services.
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..bdf54bd 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -93,7 +93,8 @@
         "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
         "integrity-error": "Database integrity error",
         "username-conflict-error": "This username is already taken",
-        "email-conflict-error": "This email is already in use"
+        "email-conflict-error": "This email is already in use",
+        "user-owns-recipes": "This user still owns {count} recipe. Hand it over or delete it before deleting the user. | This user still owns {coun
... [4953 more characters]
````
</details>

The route now handles its own errors, so I'll add a check that an unknown user id still answers 404. Then the spec check and the commit.


**18. Bash** 
````
cat >> tests/integration_tests/admin_tests/test_admin_user_actions.py <<'E'


def test_delete_unknown_user(api_client: TestClient, admin_token):
    response = api_client.delete(api_routes.admin_users_item_id(uuid4()), headers=admin_token)
    assert response.status_code == 404
E
sed -i 's/^from datetime import UTC, datetime$/from datetime import UTC, datetime\nfrom uuid import uuid4/' tests/integration_tests/admin_tests/test_admin_user_actions.py
uv run --frozen ruff format tests 2>&1 | tail -1; uv run --frozen ruff check mealie tests 2>&1 | tail -1
uv run --frozen pytest -p no:logging tests/integration_tests/admin_tests/test_admin_user_actions.py --junitxml=/tmp/j.xml > /tmp/t.log 2>&1; echo $?; grep -o '<testsuite [^>]*>' /tmp/j.xml
git add -A && git commit -qm "fix: refuse to delete a user who still owns recipes

Deleting a user no longer hands their recipes to somebody else. While the
user owns recipes, DELETE /api/admin/users/{id} answers 409 and says how
many have to be handed over or deleted first.
````
<details><summary>result, 941 chars</summary>

````
222 files left unchanged
All checks passed!
0
<testsuite name="pytest" errors="0" failures="0" skipped="0" tests="17" time="3.000" timestamp="2027-01-01T18:51:22.823112+00:00" hostname="vm">
🔍 6 Total (in 8ms) 🔗 4 Unique ✅ 4 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
check=0
 mealie/core/exceptions.py                          |  10 ++
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  39 ++-----
 mealie/routes/admin/admin_management_users.py      |  22 +++-
 .../managing-users-and-households.md               |  10 +-
 .../accounts/users/accounts-and-profiles.md        |   6 +-
 .../admin_tests/test_admin_group_actions.py        |  12 ++-
 .../admin_tests/test_admin_user_actions.py         | 114 +++++++++++++++------
 8 files changed, 145 insertions(+), 71 deletions(-)
````
</details>

Deleting a user who still owns recipes now answers 409, with a `detail.message` such as "This user still owns 3 recipes. Hand them over or delete them before deleting the user." Nothing is deleted, and the automatic handing over is gone. The change is committed on this branch.

The admin tests, the user repository tests and the spec check pass. In a wider run that added the i18n tests and other files using these endpoints, the only error was `test_claims_logging`, which you listed as already failing. I didn't run the full suite or try the web app.

**Check this before merging:** some users may be hard to delete, because an administrator can only hand over or delete recipes in their own group.
- **Another group:** if that group has no administrator, the owner has to hand over or delete the recipes themselves.
- **Moved users:** recipes left in their old group still count, and only an administrator of that group can deal with them.

**In the spec, beyond what you asked:**
- **A user who owns recipes cannot be deleted** (replaces the handing-over rule): recipes in every group count.
- **Administrators can delete administrators, themselves included:** not while that administrator owns recipes.
- **Deleting your own account warns:** the delete button is still on every row, but the server refuses while the user owns recipes.

No decisions or kinds of verification changed.

**Other changes**
- **Other languages:** the new message is only in `en-US`. Until Crowdin adds it elsewhere, the server sends the English sentence instead of the raw text key.
- **Existing tests:** those that expected recipes to pass to someone else now hand them over or delete them first. The group-deletion test now leaves its recipe behind by moving the user to another group.
