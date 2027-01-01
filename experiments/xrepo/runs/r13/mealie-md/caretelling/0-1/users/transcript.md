# 0-1 / users


**1. Bash** 
````
cat /work/mealie/spec/README.md; ls /work/mealie/spec; cd /work/mealie; git status; git log --oneline | head -5
````
<details><summary>result, 10318 chars</summary>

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
... [7818 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "(?i)delete_user|delete.*user|reassign|transfer|hand(ed)? ?over|new_owner|change_owner",
 "path": "/work/mealie/mealie",
 "output_mode": "content",
 "glob": "*.{py,json}",
 "head_limit": 80
}
````
<details><summary>result, 3496 chars</summary>

````
mealie/db/fixes/fix_migration_data.py:20:    REASSIGN_REF_TABLES = ["group_meal_plans", "recipes", "shopping_lists"]
mealie/db/fixes/fix_migration_data.py:38:        for table_name in REASSIGN_REF_TABLES:
mealie/db/fixes/fix_migration_data.py:54:                    f"Reassigned {result.rowcount} {'row' if result.rowcount == 1 else 'rows'} "
mealie/db/fixes/fix_migration_data.py:61:        delete_stmt = table.delete().where(table.c.user_id.notin_(valid_user_ids_all_groups))
mealie/db/models/users/user_to_recipe.py:49:def update_recipe_rating_on_insert_or_delete(_, connection: Connection, target: UserToRecipe):
mealie/lang/messages/pt-PT.json:56:            "downloading-image": "A transferir imagem...",
mealie/lang/messages/pt-PT.json:57:            "downloading-video": "A transferir vídeo...",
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
mealie/routes/admin/admin_management_groups.py:85:                detail=ErrorResponse.respond(message="Cannot delete group with users"),
mealie/routes/admin/admin_management_households.py:88:                    detail=ErrorResponse.respond(message="Cannot delete household with users"),
mealie/routes/admin/admin_management_users.py:73:    @router.delete("/{item_id}", response_model=UserOut)
mealie/services/migrations/_migration_base.py:257:        """A helper function to reassign attributes by an alias using a list
mealie/services/recipe/recipe_service.py:662:    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
mealie
... [996 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py; find spec -type f | xargs wc -c; grep -rniE "recipe|delet" spec --include=*.md | grep -iE "user|owner|delet|admin|account|hand" | head -80
````
<details><summary>result, 2082 chars</summary>

````
<persisted-output>
Output too large (32KB). Full output saved to: /root/.claude/projects/-work-mealie/0249eec2-5153-4a86-80d6-454e9ed03b73/tool-results/bvkgejify.txt

Preview (start and end):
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


[… 30.2KB omitted …]
spec/product/accounts/administration/managing-users-and-households.md:373:For groups this is stricter than the server, so an empty household must be deleted first.
spec/product/accounts/administration/managing-users-and-households.md:418:On the group page adding, editing or deleting an AI provider takes effect at once, without Update and without a confirmation for deleting, and a notice reports success or failure.
spec/product/accounts/administration/managing-users-and-households.md:431:The household page shows the ID and the group greyed out, and lets the name, privacy, recipe lock, announcements, first day of the week and default recipe settings be changed.
spec/product/accounts/administration/managing-users-and-households.md:436:#### The admin exception to the recipe lock is in a tooltip
spec/product/accounts/administration/managing-users-and-households.md:438:That site administrators can edit or delete recipes of any household despite its lock is said only in a tooltip beside the lock setting.
spec/product/accounts/users/sign-in-and-sessions.md:200:Otherwise a pending redirect target wins, then the person's default activity (recipes of their group unless changed).
spec/product/accounts/users/general.md:8:As a person of a household I want an account of my own, so that I get at our recipes and plans and what I add counts as mine.
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/mealie; grep -rn "_reassign_recipes\|users.delete\|admin_users_item_id\|api_client.delete(api_routes.admin_users\|Reassign\|reassign" tests frontend/app docs/docs mealie --include=* -I -i | grep -v "lang/messages\|locales\|node_modules\|_reassignment" | head -50; cat ci/check-spec.sh; ls mealie/core/exceptions.py && cat mealie/core/exceptions.py; grep -n "exceptions\|\"user\"" -A8 mealie/lang/messages/en-US.json | head -80
````
<details><summary>result, 15818 chars</summary>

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
tests/integration_tests/admin_tests/test_admin_user_actions.py:258:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:304:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:339:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:362:    response = api_client.get(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:366:    response = api_client.put(api_routes.admin_users_item_id(deleted_user_id), json=user, headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:372:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integrat
... [13318 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_users.py; cat mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py
````
<details><summary>result, 13667 chars</summary>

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
... [11167 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; ls -R spec; grep -rniE "recipes?.{0,80}(pass|hand|owner|another|delet)|delet.{0,60}(user|account|person)|(user|account|person).{0,60}delet" spec --include=*.md
````

**7. Bash** 
````
cd /work/mealie; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 130,380p tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 175,215p tests/integration_tests/admin_tests/test_admin_group_actions.py; sed -n 370,420p tests/fixtures/fixture_users.py
````
<details><summary>result, 14281 chars</summary>

````
from mealie.schema.user import PrivateUser
from tests.utils.fixture_schemas import TestUser


def test_user_directory_deleted_on_delete(unique_user: TestUser) -> None:
    database = unique_user.repos
    user_dir = PrivateUser.get_directory(unique_user.user_id)
    assert user_dir.exists()
    database.users.delete(unique_user.user_id)
    assert not user_dir.exists()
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


def test_delete_user_with_multiple_mealplans_and_shopping_lists(
    api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser
):
    """
    Regression test for https://github.com/mealie-recipes/mealie/issues/7529

    `User.mealplans` and `User.shopping_lists` were mapped as scalar relationships
    (`Mapped[Optional[...]]`) instead of collections (`Mapped[list[...]]`), so
    SQLAlchemy only ever cascade-deleted a single row on user delete. A user with
    two or more meal plans or shopping lists would leave the rest behind and the
    subsequent `DELETE FROM users` would fail with a foreign key violation.
    """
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


def test_delete_user_with_rated_and_favorited_recipe(
    api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser
):
    """
    Reg
... [11781 more characters]
````
</details>
<details><summary>result, 23663 chars</summary>

````
spec:
README.md
product
technical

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

spec/technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
spec/product/general.md:60:Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
spec/product/general.md:62:A person who names one thing and deletes it needs no confirm.
spec/product/general.md:68:Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.
spec/product/general.md:123:When
... [21163 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/spec/product/accounts; sed -n 1,130p administration/managing-users-and-households.md; sed -n 230,305p administration/managing-users-and-households.md; sed -n 55,120p users/accounts-and-profiles.md; sed -n 200,230p users/accounts-and-profiles.md; cat administration/general.md general.md users/general.md
````
<details><summary>result, 18566 chars</summary>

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

Verified by: integration test

#### A new group comes with preferences and a default household

When an administrator creates a group, it has its preferences and exactly one household, named as the configured default household.

Verified by: integration test

#### A new household takes its privacy from its group

When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.

Verified by: integration test

#### Editing a group or household changes its name and settings only

An administrator's edit of a group changes its name, preferences and AI provider settings; of a household, its name and preferences.
A household stays in its group.
Parts left out, and an empty name, change nothing.

Verified by: integration test

#### An administrator creates users who can sign in

When an administrator creates a user in a group and household, the user can sign in with the given password, which is stored only as a has
... [16066 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie/spec; cat product/general.md; cat technical/code.md technical/stored-data.md technical/translations.md technical/database.md; grep -n "^#" technical/queries.md technical/web-app.md
````
<details><summary>result, 20566 chars</summary>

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
... [18066 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/spec/product/cooking; sed -n 90,135p recipes/recipe-basics/general.md; sed -n 80,100p recipes/recipe-basics/writing-and-deleting.md; sed -n 155,200p recipes/comments-ratings-sharing/general.md; cat ../../../mealie/db/models/users/users.py; grep -rn "ForeignKey(\"users.id\|users\.id" ../../../mealie/db/models; sed -n 655,720p ../../../mealie/services/recipe/recipe_service.py; grep -rn "def pluralize\|plural" ../../../mealie/lang/providers.py ../../../mealie/pkgs/i18n/*.py | head
````
<details><summary>result, 17955 chars</summary>

````
Why: A recipe is shared by the households of a group, and each cooks it on its own days; for the same reason a locked recipe does not refuse it.

Verified by: unit test, integration test

### Recipe: owned by a user and household, shared with the group

A recipe belongs to a group, to one household of it and to one user, its owner.
Its slug is its address and is unique within the group; another group may use the same slug.
Its settings say whether it is public, shows nutrition and assets, uses the landscape view, has comments disabled and is locked.

Verified by: integration test
An ingredient may refer to another recipe of the group.
A change that would make a recipe contain itself, directly or through others, is refused with 400.
On PUT, a reference by id or slug that finds no recipe in the group answers 404.

Verified by: integration test

#### Handing a recipe to another owner

The owner or an admin may give a recipe to another user or household of the group.
Unless a household is named, the recipe moves to the new owner's household.
Others get 403, and a user of another group is not accepted.

Verified by: integration test

#### Duplicating a recipe

Any user of the group can duplicate a recipe, under a new name if given.
The copy is owned by them and their household and is independent of the original: it has its own id, slug, ingredients and steps, and its own copy of the image and assets.
Settings are copied from the original; comments are not.

Verified by: integration test

Why: Recipes are visible to the whole group, so household scoping would reject valid additions to another household's recipe.

Verified by: integration test

### Deleting a recipe or a user takes their additions along

Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links.
Deleting a user removes their comments, timeline events, ratings and favourite marks.

Verified by: integration test

### What happens to additions over time

What becomes of comments, events, ratings and share links when recipes or users are deleted, recipes are copied or dates pass.

Verified by: integration test

#### Deleting a recipe removes its additions

Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it and all its share links.

Verified by: integration test

#### Deleting a user removes their additions

Deleting a user deletes the comments and timeline events that user wrote, on anyone's recipes, and the user's 
... [15455 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie; cat mealie/db/fixes/fix_migration_data.py | sed -n 1,90p; cat mealie/pkgs/i18n/json_provider.py; grep -rn "IS_DEMO" tests | head; grep -rn "admin/users\|admin_users\b" tests/e2e 2>/dev/null | head; grep -rn "users.delete\|\.users\.delete" mealie; grep -n "recipes" mealie/db/models/group/group.py
````
<details><summary>result, 5969 chars</summary>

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
... [3469 more characters]
````
</details>

I'm putting a 409 check in front of the delete, then replacing the handover code, its tests and its spec entries. First I'm checking whether a startup repair also moves recipes.


**12. Grep** 
````
{
 "pattern": "fix_dangling_refs|fix_migration_data|def fix_",
 "path": "/work/mealie/mealie",
 "output_mode": "content",
 "-B": 4,
 "-A": 4
}
````
<details><summary>result, 8348 chars</summary>

````
mealie/db/fixes/fix_group_with_no_name.py-18-    group.slug = slugify(group.name)
mealie/db/fixes/fix_group_with_no_name.py-19-    session.commit()
mealie/db/fixes/fix_group_with_no_name.py-20-
mealie/db/fixes/fix_group_with_no_name.py-21-
mealie/db/fixes/fix_group_with_no_name.py:22:def fix_group_with_no_name(session: Session):
mealie/db/fixes/fix_group_with_no_name.py-23-    groups = session.query(Group).filter(Group.name == "").all()
mealie/db/fixes/fix_group_with_no_name.py-24-    if not groups:
mealie/db/fixes/fix_group_with_no_name.py-25-        logger.debug("No group found with an empty name; skipping fix")
mealie/db/fixes/fix_group_with_no_name.py-26-        return
--
mealie/db/fixes/fix_migration_data.py-15-
mealie/db/fixes/fix_migration_data.py-16-logger = root_logger.get_logger("init_db")
mealie/db/fixes/fix_migration_data.py-17-
mealie/db/fixes/fix_migration_data.py-18-
mealie/db/fixes/fix_migration_data.py:19:def fix_dangling_refs(session: Session):
mealie/db/fixes/fix_migration_data.py-20-    REASSIGN_REF_TABLES = ["group_meal_plans", "recipes", "shopping_lists"]
mealie/db/fixes/fix_migration_data.py-21-    DELETE_REF_TABLES = ["long_live_tokens", "password_reset_tokens", "recipe_comments", "recipe_timeline_events"]
mealie/db/fixes/fix_migration_data.py-22-
mealie/db/fixes/fix_migration_data.py-23-    all_groups = session.query(Group).all()
--
mealie/db/fixes/fix_migration_data.py-69-
mealie/db/fixes/fix_migration_data.py-70-    session.commit()
mealie/db/fixes/fix_migration_data.py-71-
mealie/db/fixes/fix_migration_data.py-72-
mealie/db/fixes/fix_migration_data.py:73:def fix_recipe_normalized_search_properties(session: Session):
mealie/db/fixes/fix_migration_data.py-74-    recipes = session.query(RecipeModel).all()
mealie/db/fixes/fix_migration_data.py-75-    recipes_fixed = False
mealie/db/fixes/fix_migration_data.py-76-
mealie/db/fixes/fix_migration_data.py-77-    for recipe in recipes:
--
mealie/db/fixes/fix_migration_data.py-99-        logger.info("Updating recipe normalized search properties")
mealie/db/fixes/fix_migration_data.py-100-        session.commit()
mealie/db/fixes/fix_migration_data.py-101-
mealie/db/fixes/fix_migration_data.py-102-
mealie/db/fixes/fix_migration_data.py:103:def fix_shopping_list_label_settings(session: Session):
mealie/db/fixes/fix_migration_data.py-104-    shopping_lists = session.query(ShoppingList).all()
mealie/db/fixes/fix_migration_data.py-105-    labels = session.query(MultiPurposeLabel).all()
mealie/db
... [5848 more characters]
````
</details>

**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(p, old, new):
    s = open(p).read()
    assert s.count(old) == 1, (p, old)
    open(p, "w").write(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = open(p).read()
a = s.index("    def delete(self, value")
b = s.index("    def get_by_username")
s = s[:a] + '''    def _is_protected_demo_user(self, value: str | UUID4, match_key: str | None = None) -> bool:
        if not settings.IS_DEMO:
            return False

        user = self.get_one(value, match_key)
        return bool(user and user.is_default_user)

    def count_recipes_blocking_delete(self, user_id: UUID4) -> int:
        """
        Counts the recipes, in any group, which have to be handed over or deleted before the user can be deleted.
        The default user of a demo is never deleted, so nothing blocks that.
        """
        if self._is_protected_demo_user(user_id):
            return 0

        stmt = select(func.count()).select_from(RecipeModel).filter(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
        if self._is_protected_demo_user(value, match_key):
            # do not delete the default user in demo mode
            return self.get_one(value, match_key)

        entry = super().delete(value, match_key)
        # Delete the user's directory
        shutil.rmtree(PrivateUser.get_directory(value))
        return entry

''' + s[b:]
s = s.replace("from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
open(p, "w").write(s)

sub("mealie/routes/admin/admin_management_users.py", '''    def delete_one(self, item_id: UUID4):
''', '''    def delete_one(self, item_id: UUID4):
        if recipe_count := self.repo.count_recipes_blocking_delete(item_id):
            message = self.t("user.cannot-delete-user-with-recipes", count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, detail=ErrorResponse.respond(message=message))

''')

sub("mealie/lang/messages/en-US.json", '''user is controlled by LDAP"
''', '''user is controlled by LDAP",
        "cannot-delete-user-with-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over or deleted first"
''')

p = "spec/product/accounts/administration/managing-users-and-households.md"
sub(p, '''#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
''', '''#### A user who owns recipes cannot be deleted

While a user owns recipes, in whatever group, deleting the account answers 409, detail.message says how many recipes have to be handed over or deleted first, and nothing is deleted.
No recipe chang
... [12012 more characters]
````
<details><summary>result, 1097 chars</summary>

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
185-    model_config = ConfigDict(from_attributes=True)
186-
187-    @property
188:    def is_default_user(self) -> bool:
189-        return self.email == settings._DEFAULT_EMAIL.strip().lower()
190-
191-    @classmethod
````
</details>

**14. Bash** 
````
cat > /tmp/edit2.py <<'EOF'
p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = open(p).read()
s = s.replace('''from fastapi.testclient import TestClient

from mealie.core.config''', '''import pytest
from fastapi.testclient import TestClient

from mealie.core.config''')
s = s.replace('''from mealie.db.models.users.users import AuthMethod
from mealie.schema.meal_plan.new_meal import PlanEntryCreate
''', '''from mealie.db.models.users.users import AuthMethod
from mealie.repos import repository_users
from mealie.schema.meal_plan.new_meal import PlanEntryCreate
from mealie.schema.user.user import PrivateUser
''')
open(p, "w").write(s)

p = "tests/integration_tests/admin_tests/test_admin_group_actions.py"
s = open(p).read()
old = '''    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_groups_item_id(user.group_id)'''
new = '''    # the owner moves to another group, so the group is left without users but keeps the recipe
    response = api_client.get(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
    assert response.status_code == 200
    moved_user = response.json() | {"group": "Home", "household": "Family"}
    response = api_client.put(
        api_routes.admin_users_item_id(user.user_id), json=moved_user, headers=admin_user.token
    )
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_groups_item_id(user.group_id)'''
assert s.count(old) == 1
open(p, "w").write(s.replace(old, new))
EOF
python3 -I /tmp/edit2.py && uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py | tail -3
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/unit_tests/repository_tests 2>&1 | tail -30; git status --short
````
<details><summary>result, 5922 chars</summary>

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
Uninstalled 1 package in 0.28ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.26ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
Success: no issues found in 2 source files
[INFO|migration|L611] 2027-01-01T18:59:51: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T18:59:51: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T18:59:51: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T18:59:51: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T18:59:51: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 
... [3422 more characters]
````
</details>

**15. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/unit_tests/repository_tests > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed" /tmp/t.log | tail -20
````
<details><summary>result, 1 chars</summary>

````
0
````
</details>

**16. Bash** 
````
grep -nE "[0-9]+ (passed|failed)|FAIL|^[.sFEx]+|\[ *[0-9]+%\]" /tmp/t.log | tail -12; wc -l /tmp/t.log
````
<details><summary>result, 429 chars</summary>

````
12:........................................................................ [ 21%]
13:....................................sssssssss........................... [ 43%]
14:........................................................................ [ 65%]
15:........................................................................ [ 87%]
16:.........................................                                [100%]
118 /tmp/t.log
````
</details>

**17. Bash** 
````
sed -n 45,75p frontend/app/composables/use-user.ts; grep -rn "detail?.message\|detail.message" frontend/app/plugins | head; git add -A && git commit -qm "fix!: refuse to delete a user who still owns recipes

DELETE /api/admin/users/{id} answers 409 while the user owns recipes, and
says how many have to be handed over or deleted first. Deleting a user no
longer gives their recipes to somebody else.
````
<details><summary>result, 1529 chars</summary>

````
    console.log(payload, data);

    if (refreshFunc) {
      refreshFunc();
    }

    loading.value = false;
    return data;
  }

  async function deleteUser(id: string) {
    loading.value = true;
    const { data } = await api.users.deleteOne(id);
    loading.value = false;

    if (refreshFunc) {
      refreshFunc();
    }

    return data;
  }

  async function updateUser(itemId: string, user: UserOut) {
    loading.value = true;
    const { data } = await api.users.updateOne(itemId, user);
    loading.value = false;

    if (refreshFunc) {
      refreshFunc();
    }

frontend/app/plugins/axios.ts:42:  if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") {
frontend/app/plugins/axios.ts:43:    return detail.message;
🔍 6 Total (in 18ms) 🔗 3 Unique ✅ 4 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0

 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  57 ++---
 mealie/routes/admin/admin_management_users.py      |   4 +
 .../managing-users-and-households.md               |  10 +-
 .../accounts/users/accounts-and-profiles.md        |   7 +-
 .../admin_tests/test_admin_group_actions.py        |   6 +-
 .../admin_tests/test_admin_user_actions.py         | 233 +++++++++++----------
 7 files changed, 167 insertions(+), 153 deletions(-)
````
</details>

The work is committed: `DELETE /api/admin/users/{id}` now answers 409 while the user owns recipes, nothing is deleted, and the automatic handover is gone. The admin, user and repository tests pass, as does `sh ci/check-spec.sh main`. I didn't run the rest of the suite.

The message reads: "This user still owns 2 recipes, which have to be handed over or deleted first" (with a singular form for one). The web app is unchanged; its code reads `detail.message`, but I didn't run it.

**Behaviour to know about**
- **Recipes in another group count too.** A user who was moved to another group still owns their old recipes, so deleting them is refused. To clear it, an admin belonging to the old group can hand the recipes over, or you can move the user back.
- **Another automatic handover remains.** At server start and before a backup export, an existing repair step (`mealie/db/fixes/fix_migration_data.py`) gives recipes whose owner isn't in the recipe's group to an admin or other user there. That includes the moved user's recipes above. I left it because deletion doesn't trigger it, but if "suddenly mine" covers this too, it should change next.
- **Demo mode:** deleting the default user still answers 200 and changes nothing, even if that user owns recipes.

**Tests:** I replaced the four handover tests, keeping their other checks (comments, timeline events, meal plans, ratings and share links). Two older tests had to change because they deleted a user who owned a recipe. The group-deletion one now moves the owner out of the group first.

**Spec changes beyond your request**
- "A user who owns recipes cannot be deleted" replaces the handover rule, and also covers recipes in other groups.
- "A deleted account leaves no tokens and no picture" replaces "Deleting an account keeps its recipes".
- "Administrators can delete administrators, themselves included", "Administrators are not stopped from deleting themselves" and "Deleting your own account warns" now note that owned recipes block deletion.

No decisions or kinds of verification changed, and there are no new manual checks.
