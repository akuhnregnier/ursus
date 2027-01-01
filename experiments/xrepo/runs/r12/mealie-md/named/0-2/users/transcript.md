# 0-2 / users


**1. Bash** 
````
cat spec/README.md && ls spec ci && git status && git log --oneline | head -5
````
<details><summary>result, 10530 chars</summary>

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
... [8030 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "delete_user|reassign|transfer|hand(ed|ing)? ?over|new_owner|recipe.*owner",
 "-i": true,
 "path": "/work/mealie",
 "glob": "{mealie,tests,spec,docs}/**/*.{py,md,json}",
 "output_mode": "content"
}
````
<details><summary>result, 16646 chars</summary>

````
docs/docs/documentation/getting-started/migrating-to-mealie-v1.md:55:!!! note "Recipe Owners"
docs/docs/documentation/getting-started/migrating-to-mealie-v1.md:56:    When perform any migration, it will automatically assign the owner of the recipe to the user that performed the migration. All group members will still be able to access the recipe; however, the owner has special permissions to lock the recipe from edits from other users.
docs/docs/news/surveys/2024-october/q10.md:195:> I would like a way to be able to check off meals. For example, I often plan out meals but have something come up and don't make them on a given day. It's then rather difficult to go back and see what recipes I had bought ingredients for. Perhaps, if unchecked, the meal automatically shifts to the next available day (dinner remains dinner, lunch as lunch, etc). Or, praise, there is a section to see skipped meals and quickly reassign to a new day.
docs/docs/news/surveys/2024-october/q9.md:231:> Make shopping lists easier to navigate to on mobile PWA, such as allow the shopping list to be opened when the PWA is first launched, so that it opens automatically when I open mealie at the supermarket. Allow the user to move items from one shopping list to another. It looks like there is a "Transfer" function, but it does not work for me. Simplify the UI for adding items, or explain the concept of notes vs. foods better.
docs/docs/news/surveys/2024-october/q9.md:243:> I'm currently on it to obtain the shopping list via N8N in order to transfer it into Microsoft To Do App. Because the ToDo App is our central app to maintain all! shopping activities. Using Shopping List in Mealie would require to start swapping between two Apps/Lists. So, what to improve? Integration/Ingestion (automated) of Shopping Lists into other Services, e.g. Microsoft ToDo. 😉
mealie/db/fixes/fix_migration_data.py:20:    REASSIGN_REF_TABLES = ["group_meal_plans", "recipes", "shopping_lists"]
mealie/db/fixes/fix_migration_data.py:38:        for table_name in REASSIGN_REF_TABLES:
mealie/db/fixes/fix_migration_data.py:54:                    f"Reassigned {result.rowcount} {'row' if result.rowcount == 1 else 'rows'} "
mealie/lang/messages/pt-PT.json:56:            "downloading-image": "A transferir imagem...",
mealie/lang/messages/pt-PT.json:57:            "downloading-video": "A transferir vídeo...",
mealie/repos/repository_recipes.py:326:        # Ownership may be reassigned by the payload (validated by RecipeService);
... [14146 more characters]
````
</details>

**3. Bash** 
````
cat mealie/repos/repository_users.py; ls mealie/routes/admin; cat mealie/routes/admin/admin_management_users.py; cat mealie/routes/_base/mixins.py; cat spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 2188 chars</summary>

````
<persisted-output>
Output too large (30.2KB). Full output saved to: /root/.claude/projects/-work-mealie/15070e31-d4cf-4a21-a55f-c1bf3f0b3e62/tool-results/bmqf479fi.txt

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
sed -n 100,320p tests/integration_tests/admin_tests/test_admin_user_actions.py; cat ci/check-spec.sh
````
<details><summary>result, 17192 chars</summary>

````
        "fullName": "Updated Name",
        "email": settings._DEFAULT_EMAIL,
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

    for _ 
... [14692 more characters]
````
</details>

**5. Bash** 
````
cat spec/product/cooking/recipes/comments-ratings-sharing/general.md | sed -n 130,175p; sed -n 25,50p spec/product/cooking/meal-plan/feed-webhooks-and-history.md; sed -n 80,135p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 90,130p spec/product/cooking/recipes/recipe-basics/general.md; ls -R spec/technical
````
<details><summary>result, 7153 chars</summary>

````
Verified by: integration test

### Quick actions succeed without a message

Posting or deleting a comment, clicking a star or a heart, and making or revoking a share link show no success message; the change on the page is the only sign.

Verified by: end-to-end test

### Longer texts people write are shown as Markdown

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

Verified by: integration test (test_delete_recipe_deletes_ratings, test_delete_user_with_rated_and_favorited_recipe)

### What happens to additions over time

What becomes of comments, events, ratings and share links when recipes or users are deleted, recipes are copied or dates pass.

Verified by: integration test

#### Deleting a recipe removes its additions

Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it and all its share links.

An enabled webhook of a household receives, at its scheduled time of day, the household's day entries for the dates since the previous run up to now.
Without entries nothing is sent.

Verified by: unit test (test_get_scheduled_webhooks_filter_query)

#### Planned recipes enter the recipe history

A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's us
... [4653 more characters]
````
</details>

**6. Grep** 
````
{
 "pattern": "(users|repos\\.users|db\\.users|database\\.users)\\.delete|delete_many|delete_all|/api/users|users/\\{",
 "path": "/work/mealie/mealie",
 "output_mode": "content"
}
````
<details><summary>result, 1428 chars</summary>

````
mealie/repos/repository_generic.py:284:    def delete_many(self, values: Iterable) -> list[Schema]:
mealie/repos/repository_generic.py:302:    def delete_all(self) -> None:
mealie/repos/repository_recipes.py:186:    def delete_many(self, values: Iterable) -> list[RecipeOut]:
mealie/routes/households/controller_shopping_lists.py:148:    def delete_many(self, ids: list[UUID4] = Query(None)):
mealie/routes/households/controller_shopping_lists.py:155:        return self.delete_many([item_id])
mealie/routes/recipe/bulk_actions.py:74:            self.recipe_service.delete_many(delete_recipes.recipes)
mealie/services/household_services/shopping_lists.py:180:            self.list_refs.delete_many(list_refs_to_delete)
mealie/services/household_services/shopping_lists.py:437:            self.list_items.delete_many(delete_items) if delete_items else [],  # type: ignore
mealie/services/household_services/shopping_lists.py:453:            self.list_items.delete_many(set(delete_items)) if delete_items else [],  # type: ignore
mealie/services/recipe/recipe_data_service.py:80:    def delete_all_data(self) -> None:
mealie/services/recipe/recipe_service.py:782:        resp = self.delete_many([recipe.slug])
mealie/services/recipe/recipe_service.py:785:    def delete_many(self, recipe_slugs: list[str]) -> list[RecipeOut]:
mealie/services/recipe/recipe_service.py:793:        data = self.group_recipes.delete_many(recipe_slugs)
````
</details>

**7. Read** 
````
{
 "file_path": "/work/mealie/mealie/repos/repository_users.py"
}
````
<details><summary>result, 6018 chars</summary>

````
1	import random
2	import shutil
3	
4	from pydantic import UUID4
5	from sqlalchemy import select, update
6	
7	from mealie.assets import users as users_assets
8	from mealie.core.config import get_app_settings
9	from mealie.db.models.recipe.recipe import RecipeModel
10	from mealie.db.models.users.user_to_recipe import UserToRecipe
11	from mealie.schema.user.user import PrivateUser, UserRatingOut
12	
13	from ..db.models.users import User
14	from .repository_generic import GroupRepositoryGeneric
15	
16	settings = get_app_settings()
17	
18	
19	class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
20	    def update_password(self, id, password: str):
21	        entry = self._query_one(match_value=id)
22	        if settings.IS_DEMO:
23	            user_to_update = self.schema.model_validate(entry)
24	            if user_to_update.is_default_user:
25	                # do not update the default user in demo mode
26	                return user_to_update
27	
28	        entry.update_password(password)
29	        self.session.commit()
30	
31	        return self.schema.model_validate(entry)
32	
33	    def create(self, user: PrivateUser | dict):  # type: ignore
34	        new_user = super().create(user)
35	
36	        # Select Random Image
37	        all_images = [
38	            users_assets.img_random_1,
39	            users_assets.img_random_2,
40	            users_assets.img_random_3,
41	        ]
42	        random_image = random.choice(all_images)
43	        shutil.copyfile(random_image, new_user.directory() / "profile.webp")
44	
45	        return new_user
46	
47	    def update(self, match_value: str | int | UUID4, new_data: dict | PrivateUser) -> PrivateUser:  # type: ignore[override]
48	        if settings.IS_DEMO:
49	            user_to_update = self.get_one(match_value)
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
64	        entry = supe
... [3518 more characters]
````
</details>

**8. Bash** 
````
cat mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py; cat mealie/schema/response/responses.py; cat spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 26689 chars</summary>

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
... [24189 more characters]
````
</details>

**9. Bash** 
````
sed -n 150,320p mealie/repos/repository_generic.py; sed -n 180,215p mealie/repos/repository_recipes.py; cat mealie/db/models/users/users.py; sed -n 600,670p mealie/services/recipe/recipe_service.py; cat mealie/lang/messages/en-US.json | head -80; grep -rn "ErrorResponse.respond" mealie/routes | head -30; grep -rn "409" mealie/routes | head
````
<details><summary>result, 29988 chars</summary>

````
    def _query_one(self, match_value: str | int | UUID4, match_key: str | None = None) -> Model:
        """
        Query the sql database for one item an return the sql alchemy model
        object. If no match key is provided the primary_key attribute will be used.
        """
        if match_key is None:
            match_key = self.primary_key

        fltr = self._filter_builder(**{match_key: match_value})
        return self.session.execute(self._query().filter_by(**fltr)).unique().scalars().one()

    def get_one(
        self,
        value: str | int | UUID4,
        key: str | None = None,
        any_case=False,
        override_schema=None,
    ) -> Schema | None:
        key = key or self.primary_key
        eff_schema = override_schema or self.schema

        q = self._query(override_schema=eff_schema)

        if any_case:
            search_attr = getattr(self.model, key)
            q = q.where(func.lower(search_attr) == str(value).lower()).filter_by(**self._filter_builder())
        else:
            q = q.filter_by(**self._filter_builder(**{key: value}))

        result = self.session.execute(q).unique().scalars().one_or_none()

        if not result:
            return None

        return eff_schema.model_validate(result)

    def create(self, data: Schema | BaseModel | dict) -> Schema:
        try:
            data = data if isinstance(data, dict) else data.model_dump()
            new_document = self.model(session=self.session, **data)
            self.session.add(new_document)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        self.session.refresh(new_document)

        return self.schema.model_validate(new_document)

    def create_many(self, data: Iterable[Schema | BaseModel | dict]) -> list[Schema]:
        new_documents = []
        try:
            for document in data:
                document = document if isinstance(document, dict) else document.model_dump()
                new_document = self.model(session=self.session, **document)
                new_documents.append(new_document)

            self.session.add_all(new_documents)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        for created_document in new_documents:
            self.session.refresh(created_document)

        return [self.schema.model_validate(x) for x in new_documents]

    def update(self, match_value: str | in
... [27488 more characters]
````
</details>

**10. Bash** 
````
cat spec/technical/{database,stored-data,translations,code}.md spec/product/accounts/general*.md spec/product/general*.md; ls -R spec/product; grep -rniE "(delet|remov).{0,60}(user|account)|(user|account).{0,60}(delet|remov)|owner" spec/product spec/technical spec/glossary.md 2>/dev/null; grep -rniE "delet.{0,40}user|user.{0,40}delet" docs/docs --include=*.md | grep -v news | head -30
````
<details><summary>result, 2200 chars</summary>

````
<persisted-output>
Output too large (40.9KB). Full output saved to: /root/.claude/projects/-work-mealie/15070e31-d4cf-4a21-a55f-c1bf3f0b3e62/tool-results/b5ek7evdv.txt

Preview (start and end):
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

[… 39KB omitted …]
spec/product/cooking/shopping-lists/lists-and-items.md:260:Naming as owner a user who does not exist or is not of the household answers 400 with 'the list owner must be a member of your household'.
spec/product/cooking/meal-plan/general.md:93:Verified by: integration test (test_copy_mealplan_is_household_scoped, test_mealplan_update_keeps_owner)
spec/product/cooking/meal-plan/feed-webhooks-and-history.md:38:#### Deleting a recipe or a user removes their entries
spec/product/cooking/meal-plan/feed-webhooks-and-history.md:41:When a user is deleted, the entries they made are removed with them.
spec/product/cooking/meal-plan/feed-webhooks-and-history.md:43:Verified by: integration test (test_delete_user_with_multiple_mealplans_and_shopping_lists)
spec/product/cooking/meal-plan/entries-and-copies.md:164:#### The server decides owner and position of a new entry
spec/product/cooking/households/webhooks-notifiers-actions.md:389:All have create, update and delete, except users, which has only a new user joining.
spec/product/cooking/households/general.md:32:A household that still has users cannot be deleted.
spec/product/cooking/households/preferences-and-profile.md:132:Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks and open invitations.
spec/product/cooking/households/members-and-invitations.md:86:Verified by: integration test (test_group_invitation_delete_after_uses, test_group_invitation_link, test_register_user)
</persisted-output>
````
</details>

**11. Bash** 
````
cat spec/technical/{translations,code,queries}.md
````
<details><summary>result, 1419 chars</summary>

````
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

Verified by: integration test
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
````
</details>

**12. Bash** 
````
cat mealie/lang/providers.py mealie/pkgs/i18n/json_provider.py; grep -n -A25 '"exceptions"' mealie/lang/messages/en-US.json; grep -n "count=" -r mealie --include=*.py | head; grep -n "user_id\|relationship(\"User\|User\b" mealie/db/models/recipe/recipe.py; grep -n -A30 "def can_update\|def can_delete\|def _can_update\|def can_lock" mealie/services/recipe/recipe_service.py | head -70; grep -n "foreign_keys" -r mealie/db/db_setup.py mealie/db/models/_model_base.py
````
<details><summary>result, 9356 chars</summary>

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
            else
... [6856 more characters]
````
</details>

**13. Bash** 
````
grep -rn "deleteUser\|users.deleteOne\|deleteOne(" frontend/app/pages/admin/manage/users frontend/app/composables/use-user* 2>/dev/null; grep -rn "delete" frontend/app/pages/admin/manage/users/index.vue; grep -rn "alert\|detail" frontend/app/composables/api/api-client.ts frontend/app/plugins/axios.ts 2>/dev/null
````
<details><summary>result, 2254 chars</summary>

````
frontend/app/pages/admin/manage/users/index.vue:11:      @confirm="deleteUser(state.deleteTargetId)"
frontend/app/pages/admin/manage/users/index.vue:146:const { deleteUser: deleteUserMixin } = useUser(refreshAllUsers);
frontend/app/pages/admin/manage/users/index.vue:148:function deleteUser(id: string) {
frontend/app/pages/admin/manage/users/index.vue:149:  deleteUserMixin(id);
frontend/app/composables/use-user.ts:55:  async function deleteUser(id: string) {
frontend/app/composables/use-user.ts:57:    const { data } = await api.users.deleteOne(id);
frontend/app/composables/use-user.ts:79:  return { loading, getUser, deleteUser, updateUser, createUser };
5:      v-model="state.deleteDialog"
11:      @confirm="deleteUser(state.deleteTargetId)"
19:          :text="$t('general.confirm-delete-own-admin-account')"
22:        {{ $t("general.confirm-delete-generic") }}
83:              state.deleteDialog = true;
84:              state.deleteTargetId = item.id;
88:              {{ $globals.icons.delete }}
125:  return state.deleteTargetId === user.value?.id;
137:  deleteDialog: false,
138:  deleteTargetId: "",
146:const { deleteUser: deleteUserMixin } = useUser(refreshAllUsers);
148:function deleteUser(id: string) {
149:  deleteUserMixin(id);
176:  { title: i18n.t("general.delete"), value: "actions", sortable: false, align: "center" },
frontend/app/plugins/axios.ts:3:import { alert } from "~/composables/use-toast";
frontend/app/plugins/axios.ts:41:function getErrorDetailMessage(detail: unknown): string | null {
frontend/app/plugins/axios.ts:42:  if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") {
frontend/app/plugins/axios.ts:43:    return detail.message;
frontend/app/plugins/axios.ts:46:  if (Array.isArray(detail)) {
frontend/app/plugins/axios.ts:47:    const messages = detail
frontend/app/plugins/axios.ts:108:      if (response?.data?.message && !response.config?.suppressAlert) alert.info(response.data.message as string);
frontend/app/plugins/axios.ts:150:      const errorMessage = getErrorDetailMessage(error?.response?.data?.detail);
frontend/app/plugins/axios.ts:152:        alert.error(errorMessage);
frontend/app/plugins/axios.ts:155:        alert.error(error?.response
````
</details>

**14. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py; sed -n 120,140p mealie/repos/seed/resources 2>/dev/null; grep -n "def t\b" -A8 mealie/routes/_base/base_controllers.py; grep -rn "foreign_keys=ON\|PRAGMA" mealie tests | grep -v pyc
````
<details><summary>result, 2291 chars</summary>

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
42:    def t(self):
43-        return self.translator.t if self.translator else get_locale_provider().t
44-
45-    @property
46-    def repos(self):
47-        if not self._repos:
48-            self._repos = AllRepositories(self.session, group_id=self.group_id, household_id=self.household_id)
49-        return self._repos
50-
grep: mealie/services/backups_v2/__pycache__/alchemy_exporter.cpython-314.pyc: binary file matches
grep: mealie/db/__pycache__/db_setup.cpython-314.pyc: binary file matches
mealie/services/backups_v2/alchemy_exporter.py:37:            self._initial_fk_state = self.connection.execute(text("PRAGMA foreign_keys;")).scalar()
mealie/services/backups_v2/alchemy_exporter.py:38:            self.connection.execute(text("PRAGMA foreign_keys = OFF;"))
mealie/services/backups_v2/alchemy_exporter.py:47:                self.connection.execute(text(f"PRAGMA foreign_keys = {initial_state};"))
mealie/db/db_setup.py:29:    cursor.execute("PRAGMA journal_mode=WAL")
mealie/db/db_setup.py:42:    cursor.execute("PRAGMA synchronous=OFF")
mealie/db/db_setup.py:44:        cursor.execute("PRAGMA journal_mode=MEMORY")
````
</details>

I'm adding the recipe-count check to the admin delete route, then updating the tests and spec. The web app already shows `detail.message` as an error, so it needs no change.


**15. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new):
    s = open(path).read()
    assert s.count(old) == 1, (path, old)
    open(path, "w").write(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = open(p).read()
a = s.index("    def _reassign_recipes(")
b = s.index("    def get_by_username(")
s = s[:a] + s[b:]
open(p, "w").write(s)
sub(p, "        self._reassign_recipes(self._query_one(value, match_key))\n", "")
sub(p, "from sqlalchemy import select, update\n", "from sqlalchemy import select\n")
sub(p, "from mealie.db.models.recipe.recipe import RecipeModel\n", "")

p = "mealie/routes/admin/admin_management_users.py"
sub(p, '''    def delete_one(self, item_id: UUID4):
        return''', '''    def delete_one(self, item_id: UUID4):
        # counting is not limited to a group: a user who was moved still owns the recipes of the old one
        recipe_count = self.repos.recipes.count_all("user_id", item_id)
        if recipe_count:
            message = self.t("exceptions.user-owns-recipes", count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message=message))

        return''')

p = "mealie/lang/messages/en-US.json"
sub(p, '"email-conflict-error": "This email is already in use"\n', '"email-conflict-error": "This email is already in use",\n        "user-owns-recipes": "This user still owns {count} recipe. Hand it over to another user or delete it first. | This user still owns {count} recipes. Hand them over to another user or delete them first."\n')
EOF
python3 /tmp/edit.py && git diff --stat
grep -rn "admin_users_item_id\|admin/users/\|users\.delete" tests --include=*.py --include=*.ts | grep -i "delete" ; ls tests/e2e 2>/dev/null; grep -rn "admin/users" tests/e2e frontend/tests 2>/dev/null | head
````
<details><summary>result, 2270 chars</summary>

````
 mealie/lang/messages/en-US.json               |  3 ++-
 mealie/repos/repository_users.py              | 32 +--------------------------
 mealie/routes/admin/admin_management_users.py |  6 +++++
 3 files changed, 9 insertions(+), 32 deletions(-)
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/admin_tests/test_admin_user_actions.py:142:    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:175:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:202:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:242:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:261:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:281:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:301:    response = api_client.get(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:304:    response = api_client.put(api_routes.admin_users_item_id(deleted_user_id), json=user, headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:308:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_group_actions.py:195:    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
tests/unit_tests/repository_tests/test_user_repository.py:9:    database.users.delete(unique_user.user_id)
docker
login.spec.ts
oidc-native.spec.ts
package.json
playwright.config.ts
pnpm-lock.yaml
recipe-card.spec.ts
````
</details>

**16. Bash** 
````
cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 360,400p tests/fixtures/fixture_users.py; sed -n 180,215p tests/integration_tests/admin_tests/test_admin_group_actions.py; sed -n 1,80p tests/integration_tests/admin_tests/test_admin_user_actions.py; grep -rn "postgres\|DB_ENGINE" tests/conftest.py ci .github/workflows/*test* 2>/dev/null | head
````
<details><summary>result, 5887 chars</summary>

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
        "admin": False,
        "tokens": [],
    }

    response = api_client.post(api_routes.admin_users, json=create_data, headers=admin_token)

    assert response.status_code == 201

    # Log in as this user
    form_data = {"username": create_data["email"], "password": "useruser"}
    return utils.login(form_data, api_client)


@fixture(scope="module")
def ldap_user():
    # Create an LDAP user directly instead of using TestClient since we don't have
    # a LDAP service set up
    with session_context() as session:
        db = get_repositories(session, group_id=None, household_id=None)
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
    group = unfiltered_database.groups.create({"name": random_string()})
    response = api_client.delete(api_routes.admin_groups_item_id(group.id), headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.get(api_routes.admin_groups_item_id(group.id), headers=admin_user.token)
    assert response.status_code == 404


def test_admin_delete_group_with_recipes(session: Session, api_client: TestClient, admin_user: TestUser):
    """https://github.com/mealie-recipes/mealie/issues/5007"""
    user = build_unique_user(session, random_string(), api_client)

    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)
    assert response.status_code == 201

    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_groups_item_id(user.group_id), headers=admin_user.token)
    assert 
... [3387 more characters]
````
</details>

Found two things beyond the route. A group test deletes a user who still owns a recipe, and the spec has entries that this change makes wrong. Updating tests and spec next.


**17. Bash** 
````
cat > /tmp/edit2.py <<'EOF'
def sub(path, old, new):
    s = open(path).read()
    assert s.count(old) == 1, (path, old)
    open(path, "w").write(s.replace(old, new))

p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = open(p).read()
s = s[:s.index("def test_delete_user_hands_recipes_to_household_member")]
s += '''def _create_recipe(api_client: TestClient, token: dict) -> str:
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=token)
    assert response.status_code == 201
    return response.json()


def _assert_delete_refused(api_client: TestClient, admin_token, user_id: str, recipe_count: int):
    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 409

    translator = get_locale_provider("en-US")
    expected = translator.t("exceptions.user-owns-recipes", count=recipe_count)
    assert str(recipe_count) in expected
    assert response.json()["detail"]["message"] == expected

    response = api_client.get(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 200


def test_delete_user_with_recipes_is_refused(api_client: TestClient, admin_token):
    group = _create_group(api_client, admin_token, [])
    heir_id, heir_token = _create_household_user(api_client, admin_token, group, "Family")
    user_id, user_token = _create_household_user(api_client, admin_token, group, "Family")
    kept_slug = _create_recipe(api_client, user_token)
    deleted_slug = _create_recipe(api_client, user_token)
    response = api_client.post(
        api_routes.households_shopping_lists, json={"name": random_string()}, headers=user_token
    )
    assert response.status_code == 201
    list_id = response.json()["id"]

    _assert_delete_refused(api_client, admin_token, user_id, 2)

    # nothing was deleted or handed over
    for slug in [kept_slug, deleted_slug]:
        response = api_client.get(api_routes.recipes_slug(slug), headers=heir_token)
        assert response.status_code == 200
        assert response.json()["userId"] == user_id
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user_token)
    assert response.status_code == 200

    response = api_client.delete(api_routes.recipes_slug(deleted_slug), headers=user_token)
    assert response.status_code == 200
    _assert_delete_refused(api_client, admin_token, user_id, 1)

    response = api_client.patch(api_routes.recipes_slug(kept_slug), json={"userId": heir_id}, headers=user_token)
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 200

    response = api_client.get(api_routes.recipes_slug(kept_slug), headers=heir_token)
    assert response.status_code == 200
    assert response.json()["userId"] == heir_id


def test_delete_moved_user_counts_recipes_of_former_group(a
... [5702 more characters]
````
<details><summary>result, 6210 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.24ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
2 files reformatted, 114 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
diff --git a/tests/integration_tests/admin_tests/test_admin_group_actions.py b/tests/integration_tests/admin_tests/test_admin_group_actions.py
index 2afee51..4906ab8 100644
--- a/tests/integration_tests/admin_tests/test_admin_group_actions.py
+++ b/tests/integration_tests/admin_tests/test_admin_group_actions.py
@@ -192,7 +192,12 @@ def test_admin_delete_group_with_recipes(session: Session, api_client: TestClien
     response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)
     assert response.status_code == 201
 
-    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
+    # a user who owns recipes can't be deleted, so they move away and the recipe stays in the group
+    response = api_client.get(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
+    assert response.status_code == 200
+    settings = get_app_settings()
+    moved_user = response.json() | {"group": settings.DEFAULT_GROUP, "household": settings.DEFAULT_HOUSEHOLD}
+    response = api_client.put(api_routes.admin_users_item_id(user.user_id), json=moved_user, headers=admin_user.token)
     assert response.status_code == 200
 
     response = api_client.delete(api_routes.admin_groups_item_id(user.group_id), headers=admin_user.token)
[INFO|migration|L611] 2027-01-01T17:10:41: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T17:10:41: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T17:10:41: Running upgrade 27621d27
... [3710 more characters]
````
</details>

**18. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests tests/integration_tests/user_recipe_tests/test_recipe_owner.py > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR " /tmp/pt.log | tail -20
grep -rniE "delet[a-z]* (a |the )?user|user.{0,20}(is|are) deleted" docs/docs --include=*.md | grep -v news | head
sh ci/check-spec.sh main 2>&1 | tail -15; git status --short
````
<details><summary>result, 504 chars</summary>

````
0
🔍 5 Total (in 146ms) 🔗 5 Unique ✅ 3 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
````
</details>

**19. Bash** 
````
grep -nE "[0-9]+ (passed|failed)|^\.|Error" /tmp/pt.log | grep -E "passed|failed" ; grep -E "^[.FEsx]+ *(\[|$)" /tmp/pt.log | tail -8; tail -3 /tmp/pt.log
````
<details><summary>result, 470 chars</summary>

````
........................................................................ [ 46%]
........................sssssssss....................................... [ 92%]
............                                                             [100%]
[INFO|init_db|L134] 2027-01-01T17:11:39: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:11:39: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:11:40: Generating Default User
````
</details>

**20. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
feat!: refuse to delete a user who owns recipes

DELETE /api/admin/users/{id} now answers 409 while the user owns recipes.
The message gives the number of recipes. The server deletes nothing.
The server no longer gives the recipes to another user.

BREAKING CHANGE: An administrator must first hand over or delete the recipes
of a user. Only then can the administrator delete the user.
EOF
sh ci/check-spec.sh main >/tmp/cs.log 2>&1; echo $?; git status --short; git log --oneline -1
````
<details><summary>result, 57 chars</summary>

````
0
5ded2b5 feat!: refuse to delete a user who owns recipes
````
</details>

Deleting a user who still owns recipes now answers 409, and nothing is deleted. The automatic handing over is gone. It's committed as `5ded2b5`, marked `feat!` as a breaking change.

The message in `detail.message` reads: "This user still owns 2 recipes. Hand them over to another user or delete them first." The web app already shows this field as an error, so I didn't change it.

The admin, user, recipe-owner and user-repository tests I ran pass (some are skipped), and `sh ci/check-spec.sh main` passes. I ran them on SQLite only, not PostgreSQL, and not the full suite.

**Before you merge**
- **Other groups:** recipe calls only reach your own group. An administrator from another group can't hand over or delete the user's recipes, and needs an account in that group to do it.
- **Moved users:** recipes left in a former group count too, although the user can no longer see them.
- **Other languages:** until Crowdin has translated the new text, a request in another language gets the key `exceptions.user-owns-recipes` instead of a sentence. This is how any new text behaves here.

**Spec changes** (all in `managing-users-and-households.md`)
- **A user who owns recipes cannot be deleted:** replaces the handing-over rule. Beyond your request, it says recipes in any group count, and it records your reason (people were surprised).
- **Administrators can delete administrators, themselves included:** now notes that owning recipes still blocks it.
- **Deleting your own account warns:** now says every row has a delete button, not that every user can be deleted.

No decisions or kinds of verification changed, and there is nothing new to check by hand.

**Tests:** I replaced the four handing-over tests with two for the refusal. Two other tests deleted a user who owned a recipe:
- The rating test now rates someone else's recipe.
- The group-deletion test now moves the user to another group instead of deleting them.
