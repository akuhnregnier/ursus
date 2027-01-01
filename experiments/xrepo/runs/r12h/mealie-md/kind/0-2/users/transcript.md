# 0-2 / users


**1. Bash** 
````
cat spec/README.md && ls spec spec/* ci && git log --oneline | head -5 && git status
````
<details><summary>result, 10181 chars</summary>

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
... [7681 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "delete_user|transfer|reassign|hand(ed|ing)? ?over|new_owner|delete_one",
 "path": "/work/mealie/mealie",
 "output_mode": "content",
 "-i": true,
 "glob": "*.{py,json}",
 "head_limit": 80
}
````
<details><summary>result, 6731 chars</summary>

````
mealie/db/fixes/fix_migration_data.py:20:    REASSIGN_REF_TABLES = ["group_meal_plans", "recipes", "shopping_lists"]
mealie/db/fixes/fix_migration_data.py:38:        for table_name in REASSIGN_REF_TABLES:
mealie/db/fixes/fix_migration_data.py:54:                    f"Reassigned {result.rowcount} {'row' if result.rowcount == 1 else 'rows'} "
mealie/lang/messages/pt-PT.json:56:            "downloading-image": "A transferir imagem...",
mealie/lang/messages/pt-PT.json:57:            "downloading-video": "A transferir vídeo...",
mealie/repos/repository_recipes.py:326:        # Ownership may be reassigned by the payload (validated by RecipeService);
mealie/repos/repository_users.py:63:        self._reassign_recipes(self._query_one(value, match_key))
mealie/repos/repository_users.py:69:    def _reassign_recipes(self, user: User) -> None:
mealie/repos/repository_users.py:87:            new_owner = self.session.execute(owner_stmt).scalars().one_or_none()
mealie/repos/repository_users.py:88:            if new_owner is None:
mealie/repos/repository_users.py:94:                .values(user_id=new_owner.id)
mealie/routes/_base/mixins.py:141:    def delete_one(self, item_id: int | str | UUID4) -> R | None:
mealie/routes/admin/admin_backups.py:69:    def delete_one(self, file_name: str):
mealie/routes/admin/admin_management_ai_providers.py:47:        return self._mixins(group_id).delete_one(provider_id)
mealie/routes/admin/admin_management_groups.py:79:    def delete_one(self, item_id: UUID4):
mealie/routes/admin/admin_management_groups.py:88:        return self.mixins.delete_one(item_id)
mealie/routes/admin/admin_management_households.py:80:    def delete_one(self, item_id: UUID4):
mealie/routes/admin/admin_management_households.py:91:        return self.mixins.delete_one(item_id)
mealie/routes/admin/admin_management_users.py:74:    def delete_one(self, item_id: UUID4):
mealie/routes/admin/admin_management_users.py:75:        return self.mixins.delete_one(item_id)
mealie/routes/comments/__init__.py:72:    def delete_one(self, item_id: UUID4):
mealie/routes/comments/__init__.py:74:        self.mixins.delete_one(item_id)
mealie/routes/groups/controller_group_ai_providers.py:99:        return self.mixins.delete_one(provider_id)
mealie/routes/groups/controller_group_reports.py:44:    def delete_one(self, item_id: UUID4):
mealie/routes/groups/controller_group_reports.py:46:            self.mixins.delete_one(item_id)  # type: ignore
mealie/routes/groups/controller_labels.py:1
... [4231 more characters]
````
</details>

**3. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py; cat ci/check-spec.sh; find spec -type f | xargs wc -l; grep -rniE "recipes?.*(delet|pass|hand|owner)|(delet).*(user|account|household|group)" spec/ ; grep -rn "^##" spec/product spec/technical
````
<details><summary>result, 2189 chars</summary>

````
<persisted-output>
Output too large (250.2KB). Full output saved to: /root/.claude/projects/-work-mealie/a0cac869-fbaa-40e6-b7c6-309dd3519e9b/tool-results/bwy0r6ejr.txt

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

**4. Bash** 
````
grep -rnE "users\.delete|users\.delete_one|api/admin/users|admin_users_item_id|_reassign_recipes|reassign" tests mealie docs/docs --include=*.py --include=*.md | grep -vE "/release" | head -80; grep -rniE "delet.{0,60}user|user.{0,60}delet" docs/docs frontend/app/lang/messages/en-US.json | head -30
````
<details><summary>result, 6998 chars</summary>

````
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/admin_tests/test_admin_user_actions.py:33:    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:84:        api_routes.admin_users_item_id(update_data["id"]), headers=admin_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:106:        api_routes.admin_users_item_id(g2_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:120:        api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token, json=user_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:135:        api_routes.admin_users_item_id(unique_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:142:    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:175:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:202:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:252:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:289:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:316:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:336:    response = api_client.get(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:339:    response = api_client.put(api_routes.admin_users_item_id(deleted_user_id), json=user, headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:343:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integrat
... [4498 more characters]
````
</details>

**5. Bash** 
````
sed -n 45,200p mealie/repos/repository_users.py; cat mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py
````
<details><summary>result, 12234 chars</summary>

````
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
        re
... [9734 more characters]
````
</details>

**6. Bash** 
````
cat ci/check-spec.sh; find spec -type f | xargs wc -l; grep -rn "^##" spec/product spec/technical; cat spec/product/general.md spec/product/accounts/general*.md
````
<details><summary>result, 2096 chars</summary>

````
<persisted-output>
Output too large (235.4KB). Full output saved to: /root/.claude/projects/-work-mealie/a0cac869-fbaa-40e6-b7c6-309dd3519e9b/tool-results/bcq82n8iq.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**7. Bash** 
````
cat tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 180,220p tests/integration_tests/admin_tests/test_admin_group_actions.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 370,400p tests/fixtures/fixture_users.py
````
<details><summary>result, 17021 chars</summary>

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
... [14521 more characters]
````
</details>

**8. Bash** 
````
ls -R spec/product; grep -rn "^##" spec/product spec/technical
````
<details><summary>result, 2199 chars</summary>

````
<persisted-output>
Output too large (207.4KB). Full output saved to: /root/.claude/projects/-work-mealie/a0cac869-fbaa-40e6-b7c6-309dd3519e9b/tool-results/bi1rq7ohh.txt

Preview (first 2KB):
spec/product:
accounts
cooking
general.md

spec/product/accounts:
administration
general.md
users

spec/product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

spec/product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

spec/product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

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

spec/product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

spec/product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

spec/product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

spec/product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

spec/product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md
spec/product/general.md:3:## Goals
spec/product/general.md:7:## Rules
spec/product/general.md:9:### In every area
...
</persisted-output>
````
</details>

**9. Bash** 
````
cat spec/product/general.md; ls spec/product/accounts/* | head; cat spec/product/accounts/general*.md; grep -rniE "recipes?\b.*(user|delet|pass|hand|owner)|delet" spec --include=*.md | grep -v README
````
<details><summary>result, 2147 chars</summary>

````
<persisted-output>
Output too large (83.6KB). Full output saved to: /root/.claude/projects/-work-mealie/a0cac869-fbaa-40e6-b7c6-309dd3519e9b/tool-results/bdm3e0o2w.txt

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

...
</persisted-output>
````
</details>

**10. Bash** 
````
cd /work/mealie/spec/product && sed -n 30,300p general.md
````
<details><summary>result, 11513 chars</summary>

````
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
Without it, it answers the same as it would with it, and deletes nothing.
A person who names one thing and deletes it needs no confirm.

Verified by: integration test

#### What the product picks for removal is at least 14 days old

Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.

Verified by: integration test

#### A day is a date without a time

Every field added from now on that means a day is a date as YYYY-MM-DD, without time or time zone, and is returned exactly as it was sent.
Days stored as moments slipped to the day before for some people.

Verified by: integration test

#### Date ranges include both ends

Every new call that takes a stretch of days includes its first and its last day, and an end before the start is refused with 422.
People lost the Sunday of their week.

Verified by: integration test

#### A new field that is left out stays as it is

When a field is added to an existing change call (PUT or PATCH), a request without that field keeps the stored value; only an explicit null or empty value clears it.
Older apps wi
... [9013 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie/spec/product/accounts && cat general.md administration/general.md administration/managing-users-and-households.md
````
<details><summary>result, 19800 chars</summary>

````
# Rules for accounts and administration

## Goals

Whoever runs an installation wants to decide who gets in and what each person may do, so that several people can share it without giving up what is theirs.

## Rules

### At most one mail of a kind per hour

Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.

Verified by: integration test

### A refused sign-in can be traced in the log

Every further way of signing in writes each refusal to the server log with time in UTC, client address, sign-in method and reason, and never with what was typed.
Administrators couldn't tell why somebody was kept out, and people type passwords into the name field.

Verified by: integration test

### The list of accounts says why somebody cannot sign in

Every further list of accounts for administrators has for each account authMethod and lockedAt, which is null while the account is not locked.
Administrators reset passwords for people whose real problem was a lock or an external sign-in.

Verified by: integration test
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

When an answer of the 
... [17300 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie/spec && cat product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/writing-and-deleting.md product/cooking/general.md
````
<details><summary>result, 28847 chars</summary>

````
# Rules for everything about recipes

## Goals

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

## Rules

### Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there already stays readable.
The older call for a new comment doesn't check that yet.

Verified by: integration test

### An import says that the recipe is already there

Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
Families collected the same dish several times without noticing.

Verified by: integration test

### What narrows recipes can be saved as a cookbook

Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
People found a useful selection and then could not keep it as a cookbook.

Verified by: integration test

### A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.

Verified by: integration test

### A recipe made from another brings no links and no history

Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
A copy claimed to have been cooked for years.

Verified by: integration test

### Folders of another app become tags

A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
People found their menu full of cookbooks they never set up.

Verified by: end-to-end test

### Remarks from the source become notes, not comments

A way of importing added from now on stores reviews and remarks that come with a recipe as its notes, with the source's author name in the note's title if there is one, and writes no comments.
Strangers' words appeared under the importer's name.

Verified by: integration test

### Section headings stay headings

A way of importing added from now on keeps ingredients and steps in the source's order and puts each sec
... [26347 more characters]
````
</details>

**13. Bash** 
````
cat technical/code.md technical/database.md technical/translations.md technical/stored-data.md
````
<details><summary>result, 1628 chars</summary>

````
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
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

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
````
</details>

I've read the spec and the current delete code. Next I'll make deletion answer 409 while the user owns recipes, then update the spec and tests.


**14. Bash** 
````
cd /work/mealie && grep -n '"exceptions"' -A45 mealie/lang/messages/en-US.json; grep -rn "def t\b\|self\.t(\"exceptions\|plural\|count=" mealie/lang mealie/pkgs/i18n* mealie/routes mealie/services 2>/dev/null | head -30; grep -rn "def t\b" -A25 mealie/pkgs/i18n; grep -rn '|' mealie/lang/messages/en-US.json | head; grep -rn "409" mealie/routes mealie/services | head
````
<details><summary>result, 9157 chars</summary>

````
89:    "exceptions": {
90-        "permission-denied": "You do not have permission to perform this action",
91-        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
92-        "no-entry-found": "The requested resource was not found",
93-        "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
94-        "integrity-error": "Database integrity error",
95-        "username-conflict-error": "This username is already taken",
96-        "email-conflict-error": "This email is already in use"
97-    },
98-    "notifications": {
99-        "generic-created": "{name} was created",
100-        "generic-updated": "{name} was updated",
101-        "generic-created-with-url": "{name} has been created, {url}",
102-        "generic-updated-with-url": "{name} has been updated, {url}",
103-        "generic-duplicated": "{name} has been duplicated",
104-        "generic-deleted": "{name} has been deleted",
105-        "logged-out": "Logged out",
106-        "event-title": {
107-            "test-message": "Test Message",
108-            "webhook-task": "Webhook Task",
109-            "recipe-created": "Recipe Created",
110-            "recipe-updated": "Recipe Updated",
111-            "recipe-deleted": "Recipe Deleted",
112-            "user-signup": "User Signup",
113-            "data-migrations": "Data Migrations",
114-            "data-export": "Data Export",
115-            "data-import": "Data Import",
116-            "mealplan-entry-created": "Meal Plan Entry Created",
117-            "mealplan-entry-updated": "Meal Plan Entry Updated",
118-            "mealplan-entry-deleted": "Meal Plan Entry Deleted",
119-            "shopping-list-created": "Shopping List Created",
120-            "shopping-list-updated": "Shopping List Updated",
121-            "shopping-list-deleted": "Shopping List Deleted",
122-            "cookbook-created": "Cookbook Created",
123-            "cookbook-updated": "Cookbook Updated",
124-            "cookbook-deleted": "Cookbook Deleted",
125-            "tag-created": "Tag Created",
126-            "tag-updated": "Tag Updated",
127-            "tag-deleted": "Tag Deleted",
128-            "category-created": "Category Created",
129-            "category-updated": "Category Updated",
130-            "category-deleted": "Category Deleted",
131-            "label-created": "Label Created",
132-            "label-updated": "Label Updated",
133-     
... [6657 more characters]
````
</details>

**15. Bash** 
````
cat mealie/pkgs/i18n/json_provider.py; grep -rn "users\.delete\|\.users\.delete" mealie; grep -n "user_id\|class RecipeModel" mealie/db/models/recipe/recipe.py; grep -n "recipe\|relationship" mealie/db/models/users/users.py
````
<details><summary>result, 3672 chars</summary>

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
41:class RecipeModel(SqlAlchemyBase, BaseMixins):
60:    user_id: FilterableColumn[GUID | None] = mapped_column(GUID, sa.ForeignKey("users.id", use_alter=True), index=True)
61:    user: Mapped[User] = orm.relationship("User", uselist=False, foreign_keys=[user_id])
16:from .user_to_recipe import UserToRecipe
23:    from ..recipe import RecipeComment, RecipeModel, RecipeTimelineEvent
33:    user: Mapped[User | None] = orm.relationship("User")
64:    group: Mapped[Group] = orm.relationship("Group", back_populates="users")
68:    household: Mapped[Household] = orm.relationship("Household", back_populates="users"
... [1172 more characters]
````
</details>

**16. Bash** 
````
cat mealie/lang/providers.py; sed -n 655,720p mealie/services/recipe/recipe_service.py; grep -n "def can_delete" -A22 mealie/services/recipe/recipe_service.py; grep -rn "def can_delete" -A25 mealie/services/household_services mealie/repos | head -40; grep -rn "detail?.message\|detail.message" frontend/app/plugins frontend/app/composables/api 2>/dev/null | head; grep -rn "deleteUser" -A10 frontend/app/pages/admin/manage/users/index.vue
````
<details><summary>result, 6616 chars</summary>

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
        payl
... [4116 more characters]
````
</details>

**17. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py; grep -rn "count=" mealie --include=*.py | grep "\.t(" | head
````
<details><summary>result, 1269 chars</summary>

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
mealie/services/scraper/cleaner.py:673:            scale_value = translator.t(scale_translation_key, count=n)
````
</details>

**18. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path

def sub(path, old, new):
    p = Path(path); s = p.read_text()
    assert s.count(old) == 1, (path, old)
    p.write_text(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = Path(p).read_text()
a = s.index("    def _reassign_recipes"); b = s.index("    def get_by_username")
s = s[:a] + s[b:]
Path(p).write_text(s)
sub(p, "        self._reassign_recipes(self._query_one(value, match_key))\n", "")
sub(p, "from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
sub(p, "    def get_by_username", '''    def count_recipes(self, user_id: UUID4) -> int:
        """Counts the recipes the user owns, in every group"""
        stmt = select(func.count()).select_from(RecipeModel).filter(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

    def get_by_username''')

sub("mealie/routes/admin/admin_management_users.py", '''    def delete_one(self, item_id: UUID4):
''', '''    def delete_one(self, item_id: UUID4):
        if recipe_count := self.repo.count_recipes(item_id):
            message = self.t("exceptions.user-owns-recipes", count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, {"message": message})

''')

sub("mealie/lang/messages/en-US.json", '''        "email-conflict-error": "This email is already in use"
''', '''        "email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over or deleted first"
''')

p = "spec/product/accounts/administration/managing-users-and-households.md"
sub(p, '''#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
''', '''#### A user who owns recipes cannot be deleted

While a user owns recipes, deleting them answers 409 with a sentence in detail.message that says how many have to be [handed over](../../cooking/recipes/recipe-basics/writing-and-deleting.md#handing-a-recipe-to-another-owner) or deleted first, and nothing is deleted.
No recipe passes to somebody else because its owner is to be deleted.

Why: People were surprised by recipes that were suddenly theirs.
''')
sub(p, "Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.",
"Deleting an administrator account, one's own included, or removing another administrator's right is not refused for that reason, and nothing checks that an administrator remains.\nAn administrator [who owns recipes](#a-user-who-owns-recipes-cannot-be-deleted) cannot be deleted, like any user.")
sub(p, "Every user row can be deleted, the admin
... [7421 more characters]
````
<details><summary>result, 6022 chars</summary>

````
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from mealie.core.config import get_app_settings
from mealie.repos.repository_factory import AllRepositories
from mealie.schema.group.ai_providers import AIProviderCreate, AIProviderSettingsUpdate
from mealie.schema.user.user import GroupOut
from tests.fixtures.fixture_users import build_unique_user
from tests.utils import api_routes
from tests.utils.assertion_helpers import assert_ignore_keys
from tests.utils.factories import random_bool, random_string
from tests.utils.fixture_schemas import TestUser


def test_home_group_not_deletable(api_client: TestClient, admin_user: TestUser):
    response = api_client.delete(api_routes.admin_groups_item_id(admin_user.group_id), headers=admin_user.token)
    assert response.status_code == 400


def test_admin_group_routes_are_restricted(api_client: TestClient, unique_user: TestUser, admin_user: TestUser):
[INFO|migration|L611] 2027-01-01T17:11:43: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T17:11:43: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T17:11:44: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T17:11:44: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:11:44: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T17:11:44: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T17:11:44: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T17:11:44: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T17:11:44: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T17:11:44: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T17:11:44: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T17:11:44: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T17:11:44: 
... [3522 more characters]
````
</details>

**19. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR|Error:" /tmp/t.log | tail -20; git status --short; git diff --stat; uv run --frozen python -c "
from mealie.lang.providers import get_locale_provider as g
print(g('de-DE').t('exceptions.user-owns-recipes', count=2))" 2>&1 | tail -1; grep -rn "admin/users\|delete.*user" -i tests/e2e | head
````
<details><summary>result, 795 chars</summary>

````
0
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  34 +---
 mealie/routes/admin/admin_management_users.py      |   4 +
 .../managing-users-and-households.md               |  12 +-
 .../admin_tests/test_admin_group_actions.py        |   7 +-
 .../admin_tests/test_admin_user_actions.py         | 178 ++++++++-------------
 6 files changed, 94 insertions(+), 144 deletions(-)
exceptions.user-owns-recipes
````
</details>

**20. Bash** 
````
tail -5 /tmp/t.log; grep -cE "^\S*[.FEs]{10,}" /tmp/t.log; grep -nE "[0-9]+ (passed|failed)|\[100%\]|FAIL" /tmp/t.log | tail; uv run --frozen pytest -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests -o addopts="" -rf > /tmp/t2.log 2>&1; echo $?; grep -E "passed|failed|^FAILED" /tmp/t2.log | tail -8
````
<details><summary>result, 649 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:13:24: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:13:24: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:13:24: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:13:24: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:13:24: Generating Default User
2
13:..........................sssssssss...............                       [100%]
0
======================= 113 passed, 9 skipped in 56.40s ========================
````
</details>

The change is in, and the admin and user tests pass (113 passed, 9 skipped). Next I'm reviewing the diff, committing and running the spec check.


**21. Bash** 
````
git diff spec mealie && git commit -qam "fix!: refuse to delete a user who still owns recipes

DELETE /api/admin/users/{id} answers 409 while the user owns recipes, and says how many have to be handed over or deleted first.
Recipes are no longer handed to another user automatically, because people were surprised by recipes that were suddenly theirs.
````
<details><summary>result, 7305 chars</summary>

````
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..7478a0e 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -93,7 +93,8 @@
         "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
         "integrity-error": "Database integrity error",
         "username-conflict-error": "This username is already taken",
-        "email-conflict-error": "This email is already in use"
+        "email-conflict-error": "This email is already in use",
+        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over or deleted first"
     },
     "notifications": {
         "generic-created": "{name} was created",
diff --git a/mealie/repos/repository_users.py b/mealie/repos/repository_users.py
index 7634b3f..e161b61 100644
--- a/mealie/repos/repository_users.py
+++ b/mealie/repos/repository_users.py
@@ -2,7 +2,7 @@ import random
 import shutil
 
 from pydantic import UUID4
-from sqlalchemy import select, update
+from sqlalchemy import func, select
 
 from mealie.assets import users as users_assets
 from mealie.core.config import get_app_settings
@@ -60,39 +60,15 @@ class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
                 # do not update the default user in demo mode
                 return user_to_delete
 
-        self._reassign_recipes(self._query_one(value, match_key))
         entry = super().delete(value, match_key)
         # Delete the user's directory
         shutil.rmtree(PrivateUser.get_directory(value))
         return entry
 
-    def _reassign_recipes(self, user: User) -> None:
-        """
-        Gives the recipes of the user to another user of the group that holds each recipe.
-        A recipe gets its household from its owner, so the query prefers a user of the same household.
-        """
-        stmt = select(RecipeModel.group_id).filter(RecipeModel.user_id == user.id).distinct()
-        for group_id in self.session.execute(stmt).scalars().all():
-            owner_stmt = (
-                select(User)
-                .filter(User.group_id == group_id, User.id != user.id)
-                .order_by(
-                    (User.household_id == user.household_id).desc().nulls_last(),
-                    User.admin.desc().nulls_last(),
-                    User.can_manage_household.de
... [4805 more characters]
````
</details>

Deleting a user who owns recipes now answers 409 and deletes nothing, and the automatic handing over is gone. It's committed as `3705ffe`. The admin and user tests pass (113 passed, 9 skipped, on SQLite only, not the full suite), and ruff and the spec check pass. The web app is unchanged and I didn't run it; from its code, it should show the server's sentence as a notice.

The message reads: "This user still owns 2 recipes, which have to be handed over or deleted first" (singular for one).

**Check these before merging**
- **Other languages:** only the en-US text is added, as the project requires. Until the other language files get it, a German request, for example, gets the bare key `exceptions.user-owns-recipes` instead of a sentence.
- **Recipes in another group:** from the code, an administrator can only hand over or delete recipes in their own group. If the user is alone in another group, or has moved groups, the administrator first needs an account in the group that holds the recipes.

**Spec changes** (in `managing-users-and-households.md`)
- *A user who owns recipes cannot be deleted* replaces the rule about recipes passing to another member.
- *Administrators can delete administrators, themselves included*: this now excludes administrators who own recipes.
- *Deleting your own account warns*: every row still has a delete button, but deletion can be refused.
- No decisions or kinds of verification changed, and there is nothing new to check by hand.

**Tests:** I replaced the four handover tests with tests for the refusal. The group deletion regression test now moves the user to another group instead of deleting them, so it still deletes a group that has recipes.
