# 0-1 / users


**1. Bash** 
````
cat spec/README.md && ls spec spec/* && git status && git log --oneline | head -5 && grep -rniE "delet.*user|user.*delet|hand.?over|reassign|transfer" mealie --include=*.py | grep -v alembic
````
<details><summary>result, 13349 chars</summary>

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
... [10849 more characters]
````
</details>

**2. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py; cat mealie/routes/_base/mixins.py; cat spec/product/general.md; ls spec/product/*; cat spec/product/accounts/*.md; grep -rniE "recipe.*(delet|owner)|(delet|owner).*recipe|owns" spec
````
<details><summary>result, 2188 chars</summary>

````
<persisted-output>
Output too large (49.4KB). Full output saved to: /root/.claude/projects/-work-mealie/348db370-b751-404a-ab8f-d6cc5281834c/tool-results/bu9lkx2ts.txt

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
cat ci/check-spec.sh; grep -rnE "users\.delete\(|_reassign_recipes|reassign|admin_users_item_id|users_item_id\(" mealie tests dev | grep -iE "delete|reassign"; grep -rn "user_id" mealie/db/models --include=*.py | grep -i foreign; cat mealie/db/models/recipe/recipe.py | sed -n 30,200p; ls mealie/lang/messages; grep -n -B3 -A25 '"exceptions"' mealie/lang/messages/en-US.json
````
<details><summary>result, 22172 chars</summary>

````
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
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side, and an appendix at the end (what looks like a heading in a block of code is none)
levels() { find "$SPEC/$1" -name '*.md' -exec awk -v a="$2" -v b="$3" 'FNR == 1 {code = end = 0} /^ *(```|~~~)/ {code = !code}
    !code && /^## / {h = $0; sub(/^## */, "", h); sub(/ *$/, "", h); if (end || (h != a && h 
... [19672 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/mealie/repos/repository_users.py",
 "offset": 50
}
````
<details><summary>result, 4213 chars</summary>

````
50	            if user_to_update and user_to_update.is_default_user:
51	                # do not update the default user in demo mode
52	                return user_to_update
53	
54	        return super().update(match_value, new_data)
55	
56	    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
57	        if settings.IS_DEMO:
58	            user_to_delete = self.get_one(value, match_key)
59	            if user_to_delete and user_to_delete.is_default_user:
60	                # do not update the default user in demo mode
61	                return user_to_delete
62	
63	        self._reassign_recipes(self._query_one(value, match_key))
64	        entry = super().delete(value, match_key)
65	        # Delete the user's directory
66	        shutil.rmtree(PrivateUser.get_directory(value))
67	        return entry
68	
69	    def _reassign_recipes(self, user: User) -> None:
70	        """
71	        Gives the recipes of the user to another user of the group that holds each recipe.
72	        A recipe gets its household from its owner, so the query prefers a user of the same household.
73	        """
74	        stmt = select(RecipeModel.group_id).filter(RecipeModel.user_id == user.id).distinct()
75	        for group_id in self.session.execute(stmt).scalars().all():
76	            owner_stmt = (
77	                select(User)
78	                .filter(User.group_id == group_id, User.id != user.id)
79	                .order_by(
80	                    (User.household_id == user.household_id).desc().nulls_last(),
81	                    User.admin.desc().nulls_last(),
82	                    User.can_manage_household.desc().nulls_last(),
83	                    User.created_at.asc().nulls_last(),
84	                )
85	                .limit(1)
86	            )
87	            new_owner = self.session.execute(owner_stmt).scalars().one_or_none()
88	            if new_owner is None:
89	                continue
90	
91	            self.session.execute(
92	                update(RecipeModel)
93	                .where(RecipeModel.user_id == user.id, RecipeModel.group_id == group_id)
94	                .values(user_id=new_owner.id)
95	            )
96	
97	    def get_by_username(self, username: str) -> PrivateUser | None:
98	        stmt = select(User).filter(User.username == username)
99	        dbuser = self.session.execute(stmt).scalars().one_or_none()
100	        return None if dbuser is None else self.schema.model_validate(dbuser)
101	
102	   
... [1713 more characters]
````
</details>

**5. Bash** 
````
cat mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py
````
<details><summary>result, 8069 chars</summary>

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
... [5569 more characters]
````
</details>

**6. Bash** 
````
ls spec/product/*; cat spec/product/general.md spec/product/accounts/*.md
````
<details><summary>result, 19991 chars</summary>

````
spec/product/general.md

spec/product/accounts:
administration
general.md
users

spec/product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists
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
A name that a person gave is taken as it i
... [17491 more characters]
````
</details>

**7. Bash** 
````
cat spec/technical/{code,database,stored-data,translations,queries}.md; cat spec/product/cooking/{general,recipes}.md 2>/dev/null
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.

Verified by: integration test
# Stored data

## Decisions

### A day of cooking counts as its end

Dates picked for cooking are stored as 23:59:59 local time of that day.

Why: So that the entry comes after the recipe's creation on the same day.

### The household of an entry is not stored on it

An entry stores its group and its user, and counts for whatever household that user is in now.

Why: The plan's household comes from the entry's user.

### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

Verified by: integration test
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
# Rules for cooking: recipes, meals and households

## Goals

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can 
... [7539 more characters]
````
</details>

**8. Bash** 
````
cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 100,350p tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 180,210p tests/integration_tests/admin_tests/test_admin_group_actions.py; sed -n 370,400p tests/fixtures/fixture_users.py
````
<details><summary>result, 13485 chars</summary>

````
from mealie.schema.user import PrivateUser
from tests.utils.fixture_schemas import TestUser


def test_user_directory_deleted_on_delete(unique_user: TestUser) -> None:
    database = unique_user.repos
    user_dir = PrivateUser.get_directory(unique_user.user_id)
    assert user_dir.exists()
    database.users.delete(unique_user.user_id)
    assert not user_dir.exists()
        "group": "Home",
        "admin": True,
    }
    response = api_client.put(
        api_routes.admin_users_item_id(g2_user.user_id), headers=unique_user.token, json=update_data
    )

    assert response.status_code == 403


def test_self_demote_admin(api_client: TestClient, admin_user: TestUser):
    response = api_client.get(api_routes.users_self, headers=admin_user.token)
    assert response.status_code == 200

    user_data = response.json()
    user_data["admin"] = False

    response = api_client.put(
        api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token, json=user_data
    )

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

  
... [10985 more characters]
````
</details>

**9. Bash** 
````
cat spec/product/accounts/users/*.md spec/product/accounts/administration/*.md; ls spec/product/accounts/*/
````
<details><summary>result, 2174 chars</summary>

````
<persisted-output>
Output too large (89.6KB). Full output saved to: /root/.claude/projects/-work-mealie/348db370-b751-404a-ab8f-d6cc5281834c/tool-results/b3k9ef8pt.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**10. Bash** 
````
ls spec/product/cooking/*; grep -rniE "recipe.{0,80}(owner|owns|delet)|owner.{0,60}recipe|(account|user|member).{0,60}(delet|remov)|(delet|remov).{0,40}(account|user|member)|hand(ed)? over" spec
````

**11. Bash** 
````
sed -n 1,160p mealie/repos/repository_generic.py | grep -n -A25 "def delete"; grep -n -A30 "def delete" mealie/repos/repository_generic.py; cat mealie/routes/_base/base_controllers.py; sed -n 1,80p mealie/db/models/users/users.py; sed -n 80,260p mealie/db/models/users/users.py; cat mealie/schema/response/responses.py; grep -rn "409" mealie/routes | head -20; ls mealie/db/fixes
````
<details><summary>result, 21314 chars</summary>

````
269:    def delete(self, value, match_key: str | None = None) -> Schema:
270-        match_key = match_key or self.primary_key
271-
272-        result = self._query_one(value, match_key)
273-        result_as_model = self.schema.model_validate(result)
274-
275-        try:
276-            self.session.delete(result)
277-            self.session.commit()
278-        except Exception as e:
279-            self.session.rollback()
280-            raise e
281-
282-        return result_as_model
283-
284:    def delete_many(self, values: Iterable) -> list[Schema]:
285-        query = self._query().filter(self.model.id.in_(values)).filter_by(**self._filter_builder())
286-        results = self.session.execute(query).unique().scalars().all()
287-        results_as_model = [self.schema.model_validate(result) for result in results]
288-
289-        try:
290-            # we create a delete statement for each row
291-            # we don't delete the whole query in one statement because postgres doesn't cascade correctly
292-            for result in results:
293-                self.session.delete(result)
294-
295-            self.session.commit()
296-        except Exception as e:
297-            self.session.rollback()
298-            raise e
299-
300-        return results_as_model
301-
302:    def delete_all(self) -> None:
303-        delete(self.model)
304-        self.session.commit()
305-
306-    def count_all(self, match_key=None, match_value=None) -> int:
307-        q = select(func.count(self.model.id))
308-        if None not in [match_key, match_value]:
309-            q = q.where(getattr(self.model, match_key) == match_value)
310-        return self.session.scalar(q)
311-
312-    def _count_attribute(
313-        self,
314-        attribute_name: str,
315-        attr_match: str | None = None,
316-        count=True,
317-        override_schema=None,
318-    ) -> int | list[Schema]:  # sourcery skip: assign-if-exp
319-        eff_schema = override_schema or self.schema
320-
321-        if count:
322-            q = select(func.count(self.model.id)).filter(attribute_name == attr_match)
323-            return self.session.scalar(q)
324-        else:
325-            q = self._query(override_schema=eff_schema).filter(attribute_name == attr_match)
326-            return [eff_schema.model_validate(x) for x in self.session.execute(q).scalars().all()]
327-
328-    def page_all(
329-        self,
330-        pagination: PaginationQuery,
331-        override=None
... [18814 more characters]
````
</details>
<details><summary>result, 21313 chars</summary>

````
spec/product/cooking/general.md

spec/product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

spec/product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

spec/product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

spec/product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

spec/product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

spec/product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/backups-and-maintenance.md:200:It looks only at files directly in each recipe's images folder and deletes those not ending in lower-case .webp.
spec/product/accounts/administration/backups-and-maintenance.md:207:Every folder directly in the recipe data folder whose name is not a UUID is deleted with its content; loose files stay.
spec/product/accounts/administration/managing-users-and-households.md:13:Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
spec/product/accounts/administration/managing-users-and-households.md:33:Administrators set up and remove the groups, households and users of the installation.
spec/product/accounts/administration/managing-users-and-households.md:41:A group or household that still has users cannot be deleted: the answer is 400.
spec/product/accounts/administration/managing-users-and-households.md:43:Verified by: integration test (test_admin_delete_group, test_admin_delete_group_with_recipes, test_home_group_not_deletable, test_home_household_not_deletable)
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then 
... [18813 more characters]
````
</details>

**12. Bash** 
````
cd spec/product && sed -n 1,140p accounts/users/accounts-and-profiles.md; echo ------; sed -n 1,130p accounts/administration/managing-users-and-households.md
````
<details><summary>result, 11491 chars</summary>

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
... [8991 more characters]
````
</details>

**13. Bash** 
````
sed -n 160,320p accounts/administration/managing-users-and-households.md; echo ----; sed -n 200,240p accounts/users/accounts-and-profiles.md; cat cooking/general.md | grep -n "^##"; sed -n 150,200p cooking/recipes/comments-ratings-sharing/general.md; sed -n 80,100p cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 90,110p cooking/recipes/recipe-basics/general.md; sed -n 55,66p accounts/users/general.md
````
<details><summary>result, 14580 chars</summary>

````
Verified by: integration test

#### What a new group starts with

A group created by an administrator is private and shows announcements, and its AI provider settings start empty.
Its default household is private with recipes not public.

Verified by: integration test

#### Deleting a group takes its empty households with it

A group whose households have no users can be deleted together with those households, and the answer is the deleted group.
While any user belongs to it the answer is 400 with the message Cannot delete group with users.

Verified by: integration test

#### Defaults of household preferences

An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.

Verified by: end-to-end test

#### AI provider settings are sent complete

In a group edit, a block of AI provider settings must name the default, audio and image provider, each as an id or empty.
Enrichment of non-AI imports is switched off when it is left out.

Verified by: integration test

### Account calls

The calls under /api/admin/users manage accounts, unlock locked ones and hand out password reset tokens.

Verified by: integration test

#### E-mail addresses are stored in lower case

An address given by an administrator for a new or edited user is trimmed and stored in lower case, so the same address in other capitals counts as taken on creation.

Verified by: integration test (test_delete_user_5)

#### Administrators hold every permission

Saving a user as an administrator switches on inviting, managing, managing the household, organizing and the advanced setting, whatever the request says about them.

Verified by: integration test

#### A user created without group or household goes to the default

When an administrator creates a user without naming a group or household, the configured default group and household are used.
A group, or a household within that group, that does not exist answers 400 and no user is created.

Verified by: integration test

#### No password length rule on administrator creation

A password that an administrator sets when creating a user has no minimum length, unlike a password that users set as their new one, which needs at least 8 characters.

Verified by: integration test

#### New users sign in with Mealie unless told otherwise

An account created by an administrat
... [12080 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie && cat mealie/db/fixes/fix_migration_data.py; grep -rn "fix_migration_data\|users\.delete\|users\.delete_many\|delete_all" mealie --include=*.py; grep -n "def t\b\|def t(" -A30 mealie/lang/providers.py mealie/pkgs/i18n/*.py; grep -rn "count=" mealie --include=*.py | grep "\.t(" | head; grep -n "|" mealie/lang/messages/en-US.json | head
````
<details><summary>result, 12551 chars</summary>

````
from uuid import uuid4

from slugify import slugify
from sqlalchemy import and_, update
from sqlalchemy.orm import Session

from mealie.core import root_logger
from mealie.db.models._model_base import SqlAlchemyBase
from mealie.db.models.group.group import Group
from mealie.db.models.household.shopping_list import ShoppingList, ShoppingListMultiPurposeLabel
from mealie.db.models.recipe.ingredient import IngredientFoodModel, IngredientUnitModel
from mealie.db.models.recipe.labels import MultiPurposeLabel
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.users import User

logger = root_logger.get_logger("init_db")


def fix_dangling_refs(session: Session):
    REASSIGN_REF_TABLES = ["group_meal_plans", "recipes", "shopping_lists"]
    DELETE_REF_TABLES = ["long_live_tokens", "password_reset_tokens", "recipe_comments", "recipe_timeline_events"]

    all_groups = session.query(Group).all()
    all_users = session.query(User).all()
    for group in all_groups:
        # Find an arbitrary admin user in the group
        default_user = session.query(User).filter(User.group_id == group.id, User.admin == True).first()  # noqa: E712 - required for SQLAlchemy comparison
        if not default_user:
            # If there is no admin user, just pick the first user
            default_user = session.query(User).filter(User.group_id == group.id).first()

            # If there are no users in the group, we can't do anything
            if not default_user:
                continue

        valid_group_user_ids = {user.id for user in all_users if user.group_id == group.id}

        for table_name in REASSIGN_REF_TABLES:
            table = SqlAlchemyBase.metadata.tables[table_name]
            update_stmt = (
                update(table)
                .where(
                    and_(
                        table.c.user_id.notin_(valid_group_user_ids),
                        table.c.group_id == group.id,
                    )
                )
                .values(user_id=default_user.id)
            )
            result = session.execute(update_stmt)

            if result.rowcount:
                logger.info(
                    f"Reassigned {result.rowcount} {'row' if result.rowcount == 1 else 'rows'} "
                    f'in "{table_name}" table to default user ({default_user.id})'
                )

    valid_user_ids_all_groups = {user.id for user in all_users}
    for table_name in DELETE_REF_TABLES:
        table = Sql
... [10051 more characters]
````
</details>

I've read the spec and the delete code. Next I'll add the 409 refusal, remove the hand-over, then update the spec and tests.


**15. Bash** 
````
grep -n -A25 "def _parse_plurals" mealie/pkgs/i18n/json_provider.py; grep -rn "def count_all" mealie/repos; grep -n "is_default_user" -B3 -A6 mealie/schema/user/user.py; grep -rn -B3 -A20 "deleteUser\b\|function deleteUser\|users.deleteOne" frontend/app/pages/admin/manage/users
````
<details><summary>result, 5123 chars</summary>

````
17:    def _parse_plurals(self, value: str, count: float):
18-        # based off of: https://kazupon.github.io/vue-i18n/guide/pluralization.html
19-
20-        values = [v.strip() for v in value.split("|")]
21-        if len(values) == 1:
22-            return value
23-        elif len(values) == 2:
24-            return values[0] if count == 1 else values[1]
25-        elif len(values) == 3:
26-            if count == 0:
27-                return values[0]
28-            else:
29-                return values[1] if count == 1 else values[2]
30-        else:
31-            return values[0]
32-
33-    def t(self, key: str, default=None, **kwargs) -> str:
34-        keys = key.split(".")
35-
36-        translation_value: dict | str = self.translations
37-        last = len(keys) - 1
38-
39-        for i, k in enumerate(keys):
40-            if k not in translation_value:
41-                break
42-
mealie/repos/repository_generic.py:306:    def count_all(self, match_key=None, match_value=None) -> int:
185-    model_config = ConfigDict(from_attributes=True)
186-
187-    @property
188:    def is_default_user(self) -> bool:
189-        return self.email == settings._DEFAULT_EMAIL.strip().lower()
190-
191-    @classmethod
192-    def loader_options(cls) -> list[LoaderOption]:
193-        return [joinedload(User.group), joinedload(User.household), joinedload(User.tokens)]
194-
frontend/app/pages/admin/manage/users/index.vue-8-      :icon="$globals.icons.alertCircle"
frontend/app/pages/admin/manage/users/index.vue-9-      color="error"
frontend/app/pages/admin/manage/users/index.vue-10-      can-confirm
frontend/app/pages/admin/manage/users/index.vue:11:      @confirm="deleteUser(state.deleteTargetId)"
frontend/app/pages/admin/manage/users/index.vue-12-    >
frontend/app/pages/admin/manage/users/index.vue-13-      <template #activator />
frontend/app/pages/admin/manage/users/index.vue-14-
frontend/app/pages/admin/manage/users/index.vue-15-      <v-card-text>
frontend/app/pages/admin/manage/users/index.vue-16-        <v-alert
frontend/app/pages/admin/manage/users/index.vue-17-          v-if="isUserOwnAccount"
frontend/app/pages/admin/manage/users/index.vue-18-          type="warning"
frontend/app/pages/admin/manage/users/index.vue-19-          :text="$t('general.confirm-delete-own-admin-account')"
frontend/app/pages/admin/manage/users/index.vue-20-          variant="outlined"
frontend/app/pages/admin/manage/users/index.vue-21-        />
frontend/app/pages/admin/m
... [2623 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie/frontend/app && grep -n -A15 "deleteUser" composables/use-user.ts; cat plugins/axios.ts; grep -rn "def _query_one" -A14 ../../mealie/repos/repository_generic.py
````
<details><summary>result, 8264 chars</summary>

````
55:  async function deleteUser(id: string) {
56-    loading.value = true;
57-    const { data } = await api.users.deleteOne(id);
58-    loading.value = false;
59-
60-    if (refreshFunc) {
61-      refreshFunc();
62-    }
63-
64-    return data;
65-  }
66-
67-  async function updateUser(itemId: string, user: UserOut) {
68-    loading.value = true;
69-    const { data } = await api.users.updateOne(itemId, user);
70-    loading.value = false;
--
79:  return { loading, getUser, deleteUser, updateUser, createUser };
80-};
import axios from "axios";
import type { InternalAxiosRequestConfig } from "axios";
import { alert } from "~/composables/use-toast";
import { readTokenCookie } from "~/composables/use-token-cookie";
import { isSafeRedirectTarget } from "~/lib/validators/redirect";

declare module "axios" {
  interface AxiosRequestConfig {
    /** Skips the toasts the interceptor raises on its own: the response message and the generic failure notice. */
    suppressAlert?: boolean;
  }
}

/** Requests that must never trigger a refresh, or a failed login would retry itself forever. */
const NO_REFRESH_PATHS = ["/api/auth/token", "/api/auth/refresh", "/api/auth/logout"];

/** A failed read shows up as missing content, and some are expected to fail, so only writes get the generic notice. */
const READ_METHODS = ["get", "head", "options"];

type RetriableConfig = InternalAxiosRequestConfig & { _retriedAfterRefresh?: boolean };

/**
 * Whether a failed request needs the generic notice because nothing else reports it.
 *
 * Mealie's own errors carry a message the interceptor shows. A write rejected before it reaches Mealie
 * (by a reverse proxy, a dropped connection, a redirect the browser cannot follow) carries none, and the
 * user would otherwise see nothing happen. A 401 is left to the session handling.
 */
function isUnreportedWriteFailure(error: any, config: RetriableConfig | undefined): boolean {
  if (!config || config.suppressAlert || axios.isCancel(error)) {
    return false;
  }

  if (READ_METHODS.includes(config.method?.toLowerCase() ?? "get")) {
    return false;
  }

  return error?.response?.status !== 401;
}

function getErrorDetailMessage(detail: unknown): string | null {
  if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") {
    return detail.message;
  }

  if (Array.isArray(detail)) {
    const messages = detail
      .map((item) => {
        if (!item || typeof item !== "object" || typeof ite
... [5764 more characters]
````
</details>

The web app already shows `detail.message` as an error toast, so a server-only change reaches administrators. Now the code.


**17. Bash** 
````
cd /work/mealie && python3 - <<'EOF'
import re
def sub(path, old, new):
    s = open(path).read()
    assert s.count(old) == 1, (path, old)
    open(path, "w").write(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = open(p).read()
a = s.index("    def _reassign_recipes"); b = s.index("    def get_by_username")
s = s[:a] + s[b:]
s = s.replace("        self._reassign_recipes(self._query_one(value, match_key))\n", "")
s = s.replace("from sqlalchemy import select, update\n", "from sqlalchemy import select\n")
s = s.replace("from mealie.db.models.recipe.recipe import RecipeModel\n", "")
open(p, "w").write(s)

p = "mealie/routes/admin/admin_management_users.py"
sub(p, """    def delete_one(self, item_id: UUID4):
        return""", """    def delete_one(self, item_id: UUID4):
        self._assert_owns_no_recipes(item_id)
        return""")
sub(p, """    @router.post("/password-reset-token\"""", """    def _assert_owns_no_recipes(self, user_id: UUID4) -> None:
        recipe_count = self.repos.recipes.count_all("user_id", user_id)
        if not recipe_count:
            return

        # In demo mode the default user is never deleted, and the request is answered as if it had been
        if self.settings.IS_DEMO and self.mixins.get_one(user_id).is_default_user:
            return

        message = self.t("exceptions.user-owns-recipes", count=recipe_count)
        raise HTTPException(status.HTTP_409_CONFLICT, detail=ErrorResponse.respond(message=message))

    @router.post("/password-reset-token\"""")
# UserOut lacks is_default_user; read the full user from the repo
sub(p, "self.mixins.get_one(user_id).is_default_user", "self.repo.get_one(user_id).is_default_user")

sub("mealie/lang/messages/en-US.json", '''        "email-conflict-error": "This email is already in use"
''', '''        "email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over or deleted first"
''')

p = "spec/product/accounts/administration/managing-users-and-households.md"
sub(p, """#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.

Verified by: integration test (test_delete_user_4, test_delete_user_2, test_delete_user_3, test_delete_user_7)
""", """#### A user who owns recipes cannot be deleted

While a user owns recipes, in any group, deleting them answers 409 and deletes nothing.
A sentence in detail.message says how many recipes have to be handed over or deleted first.
Recipes never pass to somebody else because their owner is deleted: people were surprised by recipes that were suddenly theirs.
[In demo mode the default user](../users/general.md#demo-mode-protects-the-default
... [2222 more characters]
````
<details><summary>result, 4113 chars</summary>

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
    
from .assertion_helpers import *
from .factories import *
from .fixture_schemas import *
from .jsonify import *
from .user_login import *
tests/integration_tests/admin_tests/test_admin_about.py:29:    assert as_dict["demoStatus"] == settings.IS_DEMO
tests/integration_tests/admin_tests/test_admin_about.py:46:    assert as_dict["demoStatus"] == settings.IS_DEMO
tests/integration_tests/user_tests/test_oidc_native.py:55:    monkeypatch.setattr(type(auth_routes.settings), "OIDC_READY", property(lamb
... [1613 more characters]
````
</details>

Now the tests. Several existing ones relied on the hand-over, so they hand recipes over explicitly first and keep checking what they checked before.


**18. Bash** 
````
cat > /tmp/edit.py <<'EOF'
p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = open(p).read()

def between(start, end):
    a = s.index(start); b = s.index(end, a) if end else len(s)
    return a, b

def edit(fn, end, old, new):
    global s
    a, b = between(f"def {fn}(", end)
    body = s[a:b]
    assert body.count(old) == 1, (fn, old)
    s = s[:a] + body.replace(old, new) + s[b:]

DELETE = "    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)\n    assert response.status_code == 200\n"

edit("test_delete_user_6", "def _create_household_user",
     "def test_delete_user_6(api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser):\n",
     "def test_delete_user_6(api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser):\n    new_owner_id, _ = _create_household_user(api_client, admin_token, \"Home\", \"Family\")\n")
edit("test_delete_user_6", "def _create_household_user",
     "    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id)",
     "    _hand_over(api_client, slug, new_owner_id, unique_user_fn_scoped.token)\n\n    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id)")

s = s.replace('''    return group


def test_delete_user_2''', '''    return group


def _hand_over(api_client: TestClient, slug: str, new_owner_id: str, owner_token: dict) -> None:
    response = api_client.patch(api_routes.recipes_slug(slug), json={"userId": new_owner_id}, headers=owner_token)
    assert response.status_code == 200


def test_delete_user_with_recipes_is_refused(api_client: TestClient, admin_token):
    group = _create_group(api_client, admin_token, [])
    _create_household_user(api_client, admin_token, group, "Family", admin=True)
    new_owner_id, new_owner_token = _create_household_user(api_client, admin_token, group, "Family")
    deleted_user_id, deleted_user_token = _create_household_user(api_client, admin_token, group, "Family")

    slugs = []
    for _ in range(2):
        response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=deleted_user_token)
        assert response.status_code == 201
        slugs.append(response.json())

    def assert_refused(expected_message: str) -> None:
        response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
        assert response.status_code == 409
        assert response.json()["detail"]["message"] == expected_message

        response = api_client.get(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
        assert response.status_code == 200
        response = api_client.get(api_routes.users_self, headers=deleted_user_token)
        assert response.status_code == 200
        assert PrivateUser.get_directory(deleted_user_id).exists()

    assert_refused("This user still owns 2 recipes, which have to be handed over or deleted first")
    for sl
... [4581 more characters]
````
<details><summary>result, 6055 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.57ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
1 file reformatted, 711 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.27ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
[INFO|migration|L611] 2027-01-01T18:48:42: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T18:48:42: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T18:48:42: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T18:48:42: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T18:48:42: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T18:48:42: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T18:48:42: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T18:48:42: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T18:48:42: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T18:48:42: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|mig
... [3555 more characters]
````
</details>

**19. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests/test_user_crud.py >/tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR|^E " /tmp/t.log | tail -30
````
<details><summary>result, 180 chars</summary>

````
1
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_6
````
</details>

**20. Bash** 
````
python3 - <<'EOF'
p="tests/integration_tests/admin_tests/test_admin_user_actions.py"
s=open(p).read()
old='    new_owner_id, _ = _create_household_user(api_client, admin_token, "Home", "Family")\n'
new='''    owner = api_client.get(api_routes.users_self, headers=unique_user_fn_scoped.token).json()
    new_owner_id, _ = _create_household_user(api_client, admin_token, owner["group"], owner["household"])
'''
assert s.count(old)==1
open(p,"w").write(s.replace(old,new))
EOF
uv run --frozen ruff format tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py 2>&1 | tail -3
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests/test_user_crud.py >/tmp/t.log 2>&1; echo $?; grep -E "[0-9]+ passed|^FAILED|^ERROR|^E " /tmp/t.log | tail -30
git add -A && git commit -q -m "fix: refuse to delete a user who still owns recipes

Deleting a user no longer passes their recipes to somebody else; people
were surprised by recipes that were suddenly theirs. The admin delete call
answers 409 and deletes nothing until the recipes are handed over or
deleted.
````
<details><summary>result, 2264 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.30ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
222 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.25ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
Success: no issues found in 2 source files
0
🔍 7 Total (in 13ms) 🔗 4 Unique ✅ 5 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
0
 mealie/lang/messages/en-US.json                    |  3 +-
 mealie/repos/repository_users.py                   | 32 +--------
 mealie/routes/admin/admin_management_users.py      | 13 ++++
 .../managing-users-and-households.md               | 14 ++--
 .../accounts/users/accounts-and-profiles.md        |  7 +-
 .../admin_tests/test_admin_group_actions.py        |  6 +-
 .../admin_tests/test_admin_user_actions.py         | 79 +++++++++++++++++++++-
 7 files changed, 111 insertions(+), 43 deletions(-)
[This command modified 1 file you've previously read: tests/integration_tests/admin_tests/test_admin_user_actions.py. Call Read before editing.]
````
</details>

**21. Bash** 
````
grep -rniE "(delet|remov)[a-z]* (a |the )?user.{0,100}recipe|recipes?.{0,60}(reassign|transferred|new owner)" docs/docs frontend/app/lang/messages/en-US.json | head; grep -E "passed|failed" /tmp/t.log | tail -3; git status --short
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**22. Bash** 
````
sed -n 110,140p mealie/db/init_db.py; sed -n 180,190p mealie/services/backups_v2/alchemy_exporter.py
````
<details><summary>result, 1603 chars</summary>

````
        if not os.path.isfile(alembic_cfg_path):
            raise Exception("Provided alembic config path doesn't exist")

        run_fixes = False
        alembic_cfg = Config(alembic_cfg_path)
        if db_is_at_head(alembic_cfg):
            logger.debug("Migration not needed.")
        else:
            logger.info("Migration needed. Performing migration...")
            command.upgrade(alembic_cfg, "head")
            run_fixes = True

        if session.get_bind().name == "postgresql":  # needed for fuzzy search and fast GIN text indices
            session.execute(text("CREATE EXTENSION IF NOT EXISTS pg_trgm;"))

        db = get_repositories(session, group_id=None, household_id=None)

        if db.users.get_all():
            logger.debug("Database exists")
            if run_fixes:
                safe_try(lambda: fix_migration_data(session))
                safe_try(lambda: fix_group_with_no_name(session))

        else:
            logger.info("Database contains no users, initializing...")
            init_db(session)


if __name__ == "__main__":
    main()
        """
        Returns the entire SQLAlchemy database as a python dictionary. This dictionary is wrapped by
        jsonable_encoder to ensure that the object can be converted to a json string.
        """

        # run database fixes first so we aren't backing up bad data
        with self.session_maker() as session:
            try:
                fix_migration_data(session)
            except Exception:
                self.logger.error("Error fixing migration data during export; continuing anyway")
````
</details>

Deleting a user who still owns recipes now answers 409 and deletes nothing, and the automatic hand-over is gone. It's committed on this branch. The admin, user CRUD and user repository tests pass, as does `sh ci/check-spec.sh main`; I didn't run the full suite.

The message reads: "This user still owns 2 recipes, which have to be handed over or deleted first". The web app already shows it as an error, so I changed only the server.

**Two things to check before merging**

- **Some users can't be cleared by an admin from another group.** Recipes can only be handed over or deleted by their owner or an admin of the recipe's own group. This also applies to users who were moved to another group: their old recipes still count, and they can no longer reach them. Someone with admin rights in the old group has to do it.
- **Recipes can still change owner in one other place.** An existing data repair (`mealie/db/fixes/fix_migration_data.py`) gives recipes whose owner is no longer in their group to another user there, usually an admin. It runs when a backup is made and after a database upgrade, so it affects moved users. I left it alone because it isn't part of deleting a user; say if it should go too.

**Spec changes you didn't ask for**
- *A user who owns recipes cannot be deleted* (replaces the hand-over entry): recipes in any group count, including ones left behind by a move.
- Same entry: in demo mode, deleting the default user still answers as if it worked, and nothing is deleted.
- *Administrators can delete administrators* and *Deleting your own account warns*: administrators who own recipes are refused too, themselves included.
- *Deleting an account removes its tokens and picture*: renamed, and no longer mentions passing recipes on.

No decisions or kinds of verification changed, and there is nothing to check by hand.

**Tests:** several existing tests relied on the hand-over, so they now hand recipes over first. The test for deleting a group with recipes now moves the owner out of the group instead of deleting them.
