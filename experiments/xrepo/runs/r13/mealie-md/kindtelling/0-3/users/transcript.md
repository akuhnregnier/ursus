# 0-3 / users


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
 "pattern": "delete.*user|transfer|reassign|hand(ed)? ?over|new_owner|delete_user",
 "path": "/work/mealie/mealie",
 "-i": true,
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
cat mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py ci/check-spec.sh; ls -R spec/product; cat spec/product/general.md spec/product/accounts/*.md
````
<details><summary>result, 2175 chars</summary>

````
<persisted-output>
Output too large (36.7KB). Full output saved to: /root/.claude/projects/-work-mealie/5551b499-fdce-456b-a624-3cd53e8b223b/tool-results/b2syd7yv1.txt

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


[… 34.8KB omitted …]
Verified by: integration test

#### Uploaded photos lose their hidden data

Every new way of storing an uploaded photo removes its EXIF data, the GPS position included, after applying the orientation.
Pictures that are served without sign-in would otherwise tell where the family lives.

Verified by: integration test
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
</persisted-output>
````
</details>

**4. Bash** 
````
cat spec/technical/{code,database,stored-data,queries,translations,web-app}.md; grep -rniE "delet|owner|hand|recipe.*user" spec/product/cooking | head -60
````
<details><summary>result, 13586 chars</summary>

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
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

Verified by: integration test
# Web app

## Decisions

### Household preferences are fetched again on entry

The household settings page and the meal planner fetch the household again each time they are entered, a
... [11086 more characters]
````
</details>

**5. Bash** 
````
grep -rnE "users\.delete\(|_reassign_recipes|reassign|AdminUsers\.item|admin_users_item_id|api_routes\.admin_users_item|repos\.users\.delete" mealie tests docs/docs --include=*.py --include=*.md | head -80; cat mealie/routes/_base/mixins.py; grep -rn "ErrorResponse.respond" mealie/routes/admin | head; cat mealie/lang/messages/en-US.json
````
<details><summary>result, 19483 chars</summary>

````
mealie/services/recipe/recipe_service.py:662:    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
mealie/services/recipe/recipe_service.py:783:        update_data = self._validate_reassignment(recipe, update_data)
mealie/services/recipe/recipe_service.py:813:        patch_data = self._validate_reassignment(recipe, patch_data)
mealie/services/migrations/_migration_base.py:257:        """A helper function to reassign attributes by an alias using a list
mealie/repos/repository_recipes.py:326:        # Ownership may be reassigned by the payload (validated by RecipeService);
mealie/repos/repository_users.py:63:        self._reassign_recipes(self._query_one(value, match_key))
mealie/repos/repository_users.py:69:    def _reassign_recipes(self, user: User) -> None:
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
tests/integration_tests/admin_tests/test_admin_user_actions
... [16983 more characters]
````
</details>

**6. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py; cat ci/check-spec.sh; ls -R spec/product
````
<details><summary>result, 18082 chars</summary>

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
... [15582 more characters]
````
</details>

**7. Bash** 
````
cat spec/product/accounts/general.md spec/product/general.md
````
<details><summary>result, 19450 chars</summary>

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
More is refused with 422, never cut o
... [16950 more characters]
````
</details>

**8. Bash** 
````
sed -n 140,400p tests/integration_tests/admin_tests/test_admin_user_actions.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 370,400p tests/fixtures/fixture_users.py; sed -n 180,200p tests/integration_tests/admin_tests/test_admin_group_actions.py
````
<details><summary>result, 13669 chars</summary>

````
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
    Regression test for https://github.com/mealie-recipes/mealie/issues/8121

    `User.rated_recipes` and `User.favorite_recipes` are two relationships mapped
    onto the same `users_to_recipes` secondary table (favorites filtered to
    `is_favorite == True`). When a recipe is both rated and favorited it belongs
    to both collections, so on user delete SQLAlchemy tried to delete the shared
    secondary row twice and the second delete raised `StaleDataError`.
    """
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user_fn_scoped.token)
    assert response.status_code == 201
    slug = respons
... [11169 more characters]
````
</details>

**9. Bash** 
````
grep -rniE "delet[a-z]* (a |an |the |their )?(user|account|member)|(user|account|member)[a-z]* (is |are |gets? |being )?(deleted|removed)|recipes (pass|go|move)|new owner|hand(ed)? over|pass(es)? to|takes? over|changing the owner|owner of (a|the) recipe|recipe'?s owner" spec; cat spec/product/accounts/administration/general.md spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 22697 chars</summary>

````
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/administration/managing-users-and-households.md:94:When an administrator asks for a reset token for a user's e-mail, the answer is the token itself, so it can be handed over without e-mail.
spec/product/accounts/administration/managing-users-and-households.md:257:Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.
spec/product/accounts/users/general.md:80:### An API token cannot take over the account
spec/product/accounts/users/external-sign-in.md:35:OIDC sign-in takes over a matching existing account whatever its sign-in method.
spec/product/accounts/users/accounts-and-profiles.md:66:They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknown or LDAP accounts).
spec/product/accounts/users/accounts-and-profiles.md:70:#### Deleting an account keeps its recipes
spec/product/accounts/users/accounts-and-profiles.md:72:When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/users/accounts-and-profiles.md:79:Reading, replacing, creating and deleting accounts, and their pictures.
spec/product/accounts/users/accounts-and-profiles.md:215:Deleting an account from the table asks for confirmation, with an extra warning when the administrator is about to delete their own account.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:175:When one tool is merged into another, the households that owned the first are not added to the target; only the recipes move.
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:139:A tag or category that a source names and an import takes over is linked
... [20197 more characters]
````
</details>

**10. Bash** 
````
sed -n 320,345p mealie/repos/repository_recipes.py; sed -n 655,720p mealie/services/recipe/recipe_service.py; cat mealie/db/models/users/users.py; grep -rn "users.delete\|\.delete(item\|RepositoryUsers\|repos.groups.delete\|repos.households.delete" mealie; grep -rniE "delet.{0,40}user|user.{0,40}delet" docs/docs/documentation | head -20; grep -rn "delete" frontend/app/pages/admin/manage/users/index.vue | head -20
````
<details><summary>result, 15830 chars</summary>

````
            new_data["slug"] = entry.slug if new_name == entry.name else create_recipe_slug(new_name)

        # Never let a payload move the row onto another recipe, or out of this group.
        new_data["id"] = entry.id
        new_data["group_id"] = entry.group_id

        # Ownership may be reassigned by the payload (validated by RecipeService);
        # a missing or null owner/household keeps the stored one, so payloads that
        # omit them can't cause integrity errors.
        for field in ("user_id", "household_id"):
            if new_data.get(field) is None:
                new_data[field] = getattr(entry, field)

        # If slug is still missing after name-based recalculation, fall back to existing slug.
        if not new_data.get("slug"):
            new_data["slug"] = entry.slug

        # Resolve organizers by id (validated to belong to this group) or by name, creating them
        # in the group if needed. A client-supplied id from another group is never trusted as-is.
        organizer_models = {"tags": Tag, "recipe_category": Category, "tools": Tool}
        for field, model in organizer_models.items():
            resolved = []
            for organizer in new_data.get(field) or []:
                existing = None
                organizer_id = organizer.get("id")
                if organizer_id:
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
        new_
... [13330 more characters]
````
</details>

**11. Bash** 
````
grep -n "user_id\|relationship(\"User\|User\b" mealie/db/models/recipe/recipe.py; grep -n "def can_delete\|def _can_delete\|def delete_one\|def can_update" -A18 mealie/services/recipe/recipe_service.py; sed -n 150,240p spec/product/cooking/recipes/comments-ratings-sharing/general.md; sed -n 60,80p spec/product/accounts/users/accounts-and-profiles.md; cat mealie/lang/providers.py; grep -rn "count=" mealie --include=*.py | grep "\.t(" | head; grep -rn "def t\b\|def t(" -A25 mealie/pkgs/i18n
````
<details><summary>result, 9338 chars</summary>

````
37:    from ..users import User
60:    user_id: FilterableColumn[GUID | None] = mapped_column(GUID, sa.ForeignKey("users.id", use_alter=True), index=True)
61:    user: Mapped[User] = orm.relationship("User", uselist=False, foreign_keys=[user_id])
64:    rated_by: Mapped[list[User]] = orm.relationship(
65:        "User",
70:    favorited_by: Mapped[list[User]] = orm.relationship(
71:        "User",
83:    def can_delete(self, recipe_slugs: list[str]) -> bool:
84-        if self.user.admin:
85-            return True
86-
87-        # Deletion requires ownership; collaborative editing rules (can_update) do not apply
88-        model = self.group_recipes.model
89-        owned_count = self.group_recipes.session.scalar(
90-            sa.select(sa.func.count())
91-            .select_from(model)
92-            .where(
93-                model.slug.in_(recipe_slugs),
94-                model.group_id == self.user.group_id,
95-                model.user_id == self.user.id,
96-            )
97-        )
98-        return owned_count == len(recipe_slugs)
99-
100:    def can_update(self, recipe_slugs: list[str]) -> bool:
101-        if self.user.admin:
102-            return True
103-
104-        sql = dedent(
105-            """
106-            SELECT
107-                CASE
108-                    WHEN COUNT(*) = SUM(
109-                        CASE
110-                            -- User owns the recipe
111-                            WHEN r.user_id = :user_id THEN 1
112-
113-                            -- Not owner: check if recipe is locked
114-                            WHEN COALESCE(rs.locked, TRUE) = TRUE THEN 0
115-
116-                            -- Different household: check household policy
117-                            WHEN
118-                                u.household_id != :household_id
--
828:    def delete_one(self, slug_or_id: str | UUID) -> RecipeOut:
829-        recipe = self.get_one(slug_or_id)
830-        resp = self.delete_many([recipe.slug])
831-        return resp[0]
832-
833-    def delete_many(self, recipe_slugs: list[str]) -> list[RecipeOut]:
834-        if not self.can_delete(recipe_slugs):
835-            if len(recipe_slugs) == 1:
836-                msg = "You do not have permission to delete this recipe."
837-            else:
838-                msg = "You do not have permission to delete all of these recipes."
839-            raise exceptions.PermissionDenied(msg)
840-
841-        data = self.group_recipes.delete_many(recipe
... [6838 more characters]
````
</details>

The old automatic handover is in `repository_users.py`. I'm now replacing it with a 409 check, then updating the tests and the three places in the spec that describe the handover.


**12. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(path, old, new):
    p = Path(path); s = p.read_text(); assert s.count(old) == 1, (path, old); p.write_text(s.replace(old, new))

f = "mealie/repos/repository_users.py"
s = Path(f).read_text()
a = s.index("        self._reassign_recipes(")
b = s.index("        entry = super().delete(value, match_key)")
s = s[:a] + s[b:]
a = s.index("    def _reassign_recipes(")
b = s.index("    def get_by_username(")
s = s[:a] + '''    def count_owned_recipes(self, user_id: UUID4) -> int:
        """Counts the recipes of the user in every group, also in one the user has since left."""
        stmt = select(func.count()).select_from(RecipeModel).filter(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

''' + s[b:]
s = s.replace("from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
Path(f).write_text(s)

sub("mealie/routes/admin/admin_management_users.py", """    def delete_one(self, item_id: UUID4):
        return""", """    def delete_one(self, item_id: UUID4):
        recipe_count = self.repo.count_owned_recipes(item_id)
        if recipe_count:
            message = self.t("exceptions.user-owns-recipes", count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message=message))

        return""")

sub("mealie/lang/messages/en-US.json", '"email-conflict-error": "This email is already in use"\n', '"email-conflict-error": "This email is already in use",\n        "user-owns-recipes": "{count} recipe has to be handed over or deleted before this user can be deleted | {count} recipes have to be handed over or deleted before this user can be deleted"\n')

# tests
f = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = Path(f).read_text()
a = s.index('    response = api_client.post(\n        api_routes.users_id_ratings_slug(unique_user_fn_scoped.user_id, slug),')
b = s.index("def _create_household_user(")
# the rated and favorited recipe belongs to somebody else, so that the user owns none
s = s.replace('''    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user_fn_scoped.token)
    assert response.status_code == 201
    slug = response.json()

    response = api_client.post(
        api_routes.users_id_ratings_slug(unique_user_fn_scoped.user_id, slug),''', '''    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user_fn_scoped.token)
    assert response.status_code == 201
    slug = response.json()
    recipe = api_client.get(api_routes.recipes_slug(slug), headers=unique_user_fn_scoped.token).json()

    response = api_client.post(
        api_routes.users_id_ratings_slug(unique_user_fn_scoped.user_id, slug),''')
s = s.replace('''        json={"rating": 5, "isFavorite": True},
        headers=unique_user_fn_scoped.token,
    )
    assert response.status_code == 200
''', '''        json={"rating":
... [7362 more characters]
````
<details><summary>result, 7053 chars</summary>

````
from datetime import UTC, datetime

import pytest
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


[INFO|migration|L611] 2027-01-01T19:05:10: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T19:05:10: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T19:05:10: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T19:05:10: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T19:05:10: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T19:05:10: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T19:05:10: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T19:05:10: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T19:05:10: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T19:05:10: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T19:05:10: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T19:05:10: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T19:05:10: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-0
... [4553 more characters]
````
</details>

The lint, format and type checks pass, but the log output hid the test summary, so I'm running the tests again to read it.


**13. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/t.log | tail -20; git status --short
````
<details><summary>result, 383 chars</summary>

````
0
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
````
</details>

**14. Bash** 
````
grep -nE "[0-9]+ (passed|failed)|\[100%\]|^[.FEsx]+" /tmp/t.log | tail; wc -l /tmp/t.log; uv run --frozen pytest -p no:logging -n 2 -o addopts="" --junitxml=/tmp/j.xml tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests >/tmp/t2.log 2>&1; echo $?; grep -o '<testsuite [^>]*>' /tmp/j.xml; git diff spec
````
<details><summary>result, 3421 chars</summary>

````
12:........................................................................ [ 58%]
13:........................sssssssss...................                     [100%]
115 /tmp/t.log
0
<testsuite name="pytest" errors="0" failures="0" skipped="9" tests="124" time="49.799" timestamp="2027-01-01T19:07:37.398452+00:00" hostname="vm">
diff --git a/spec/product/accounts/administration/managing-users-and-households.md b/spec/product/accounts/administration/managing-users-and-households.md
index fe505b7..2f592b2 100644
--- a/spec/product/accounts/administration/managing-users-and-households.md
+++ b/spec/product/accounts/administration/managing-users-and-households.md
@@ -75,9 +75,11 @@ When administrators edit their own account and change whether they are an admini
 
 Verified by: integration test
 
-#### A deleted user's recipes pass to another member of the group
+#### A user who owns recipes cannot be deleted
 
-When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
+While a user owns recipes, in whichever group, deleting the user answers 409 and deletes nothing.
+detail.message says how many recipes have to be handed over or deleted first.
+People were surprised by recipes that were suddenly theirs.
 
 Verified by: integration test
 
@@ -242,7 +244,7 @@ Verified by: integration test
 #### Administrators can delete administrators, themselves included
 
 Only the change of one's own administrator flag is blocked.
-Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.
+Deleting an administrator account, one's own included, or removing another administrator's right is not refused for being an administrator's, and nothing checks that an administrator remains.
 
 Verified by: integration test
 
@@ -295,7 +297,7 @@ Verified by: end-to-end test
 
 #### Deleting your own account warns
 
-Every user row can be deleted, the administrator's own included.
+Every user row offers deletion, the administrator's own included, though [a user who owns recipes is not deleted](#a-user-who-owns-recipes-cannot-be-deleted).
 For the own account the confirmation adds a warning that this permanently deletes it.
 
 Verified by: integration test
diff --git a/spec/product/accounts/users/accounts-and-profiles.md b/spec/product/accounts/us
... [921 more characters]
````
</details>

**15. Bash** 
````
git commit -qam "fix: refuse to delete a user who owns recipes

Deleting a user gave their recipes to another user of the group, which
surprised people with recipes that were suddenly theirs. The admin
delete call now answers 409 with the number of recipes to hand over or
delete first.
````
<details><summary>result, 2400 chars</summary>

````
🔍 4 Total (in 12ms) 🔗 3 Unique ✅ 2 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
import { useAdminApi } from "~/composables/api";
import type { UserIn, UserOut } from "~/lib/api/types/user";

/*
TODO: Potentially combine useAllUsers and useUser by delaying the get all users functionality
Unsure how this could work but still be clear and functional. Perhaps by passing arguments to the useUsers function
to control whether the object is substantiated... but some of the others rely on it being substantiated...Will come back to this.
*/

export const useAllUsers = function () {
  const api = useAdminApi();
  const asyncKey = String(Date.now());
  const { data: users, refresh: refreshAllUsers } = useLazyAsyncData(asyncKey, async () => {
    const { data } = await api.users.getAll();
    if (data) {
      return data.items;
    }
    else {
      return null;
    }
  });

  return { users, refreshAllUsers };
};

export const useUser = function (refreshFunc: CallableFunction | null = null) {
  const api = useAdminApi();
  const loading = ref(false);

  function getUser(id: string) {
    loading.value = true;
    const user = useAsyncData(id, async () => {
      const { data } = await api.users.getOne(id);
      return data;
    });

    loading.value = false;
    return user;
  }

  async function createUser(payload: UserIn) {
    loading.value = true;
    const { data } = await api.users.createOne(payload);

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

    return data;
  }

  return { loading, getUser, deleteUser, updateUser, createUser };
};
frontend/app/plugins/axios.ts:42:  if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") {
frontend/app/plugins/axios.ts:43:    return detail.message;
````
</details>

Deleting a user who owns recipes now answers 409 and deletes nothing, and the automatic handover is gone. The work is committed on this branch. The admin, user and user repository tests pass (115 passed, 9 skipped), as do ruff, mypy on the two changed source files and the spec check.

**The change**
- `detail.message` reads, for example, "2 recipes have to be handed over or deleted before this user can be deleted". I added it to the en-US texts only.
- Recipes count in every group, including one the user has since been moved out of.
- I replaced the four handover tests with tests for the refusal. I also changed two older tests that deleted a user who still owned a recipe.

**Check this before release:** from reading the code, an administrator can only hand over or delete recipes in their own group. For a user in another group, the recipe's owner or someone signed in to that group has to do it. I left this as it is; letting administrators do it across groups would be a separate change.

A user who is alone in their group has nobody to hand over to, so their recipes have to be deleted first.

I didn't touch or run the web app. Its error handling reads `detail.message`, so the sentence should appear as a notice.

**Spec changes** (under `spec/product/accounts/`)
- "A user who owns recipes cannot be deleted" replaces the handover rule, and also says this applies to recipes in any group.
- "Deleting an account removes its tokens and picture" replaces "Deleting an account keeps its recipes" and links to the new rule.
- "Deleting your own account warns" and "Administrators can delete administrators, themselves included" now allow for the refusal.

No decisions or kinds of verification changed, and there are no new manual checks.
