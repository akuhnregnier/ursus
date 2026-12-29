# 2-1 / a


**1. Bash** 
````
cd /work/mealie; git log --oneline | head -5; git status --short; ls docs/product docs/product/*; cat docs/product/README.md; ls /work/handoff; grep -rli comment docs/product mealie --include=* -I | grep -v lang/messages
````
<details><summary>result, 4392 chars</summary>

````
851b3b1 Initial commit
docs/product/README.md
docs/product/administration-and-scheduled-tasks.md
docs/product/cookbooks-and-organizers.md
docs/product/foods-units-and-labels.md
docs/product/general.md
docs/product/getting-recipes-in.md
docs/product/households.md
docs/product/meal-plan.md
docs/product/public-access-and-the-group-s-pages.md
docs/product/recipes.md
docs/product/shopping-lists.md
docs/product/users-and-signing-in.md
docs/product/what-people-add-to-recipes-and-share-lin.md

docs/product:
README.md
administration-and-scheduled-tasks.md
cookbooks-and-organizers.md
foods-units-and-labels.md
general.md
getting-recipes-in.md
households.md
meal-plan.md
public-access-and-the-group-s-pages.md
recipes.md
shopping-lists.md
users-and-signing-in.md
what-people-add-to-recipes-and-share-lin.md
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

- [Rules for the whole product](general.md)
- [Meal plan](meal-plan.md)
- [Recipes](recipes.md)
- [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md)
- [Getting recipes in](getting-recipes-in.md)
- [Cookbooks and organizers](cookbooks-and-organizers.md)
- [Foods, units and labels](foods-units-and-labels.md)
- [Shopping lists](shopping-lists.md)
- [Households](households.md)
- [Users and signing in](users-and-signing-in.md)
- [Administration and scheduled tasks](administration-and-scheduled-tasks.md)
- [Public access and the group's pages](public-access-and-the-group-s-pages.md)

## How these files work

- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area. A rule stands once, in the area where it was made, and `Applies to` says where else it holds. There it is listed under `Also holds here`: read those that could matter for your task.
- An entry is a heading and a few sentences. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, b
... [1892 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; cat general.md what-people-add-to-recipes-and-share-lin.md; grep -n -i comment recipes.md households.md users-and-signing-in.md administration*.md public*.md getting*.md
````
<details><summary>result, 2135 chars</summary>

````
<persisted-output>
Output too large (68.5KB). Full output saved to: /root/.claude/projects/-work-mealie/3ababeca-c12b-4f97-aa02-5c80af0ee2e9/tool-results/bfb95ekf4.txt

Preview (first 2KB):
# Rules for the whole product

Also holds here:

- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
- [Pages neither repeat nor skip](recipes.md#pages-neither-repeat-nor-skip)
- [Photos are stored upright and without location](recipes.md#photos-are-stored-upright-and-without-location)
- [A removed file is really gone](recipes.md#a-removed-file-is-really-gone)
- [Deleting never takes along what somebody else wrote](what-people-add-to-recipes-and-share-lin.md#deleting-never-takes-along-what-somebody-else-wrote)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
- [Work in the background answers with something to look up](getting-recipes-in.md#work-in-the-background-answers-with-something-to-look-up)
- [An uploaded file is judged by its content](getting-recipes-in.md#an-uploaded-file-is-judged-by-its-content)
- [Error sentences show nothing of the server's insides](getting-recipes-in.md#error-sentences-show-nothing-of-the-servers-insides)
- [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
- [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie/mealie; cat routes/comments/__init__.py routes/recipe/comments.py schema/recipe/recipe_comments.py db/models/recipe/comment.py; grep -n -i comment repos/repository_factory.py db/models/recipe/recipe.py db/models/users/users.py schema/recipe/recipe.py services/recipe/recipe_service.py db/fixes/fix_migration_data.py services/migrations/*.py routes/spa/__init__.py routes/__init__.py
````
<details><summary>result, 9597 chars</summary>

````
from functools import cached_property

from fastapi import APIRouter, Depends
from pydantic import UUID4

from mealie.repos.all_repositories import get_repositories
from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import forbidden, not_found
from mealie.schema.recipe.recipe_comments import (
    RecipeCommentCreate,
    RecipeCommentOut,
    RecipeCommentPagination,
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

    # =======================================================================
    # CRUD Operations

    @property
    def mixins(self) -> HttpRepo:
        return HttpRepo(self.repo, self.logger, self.registered_exceptions, self.t("generic.server-error"))

    def _check_comment_belongs_to_user(self, item_id: UUID4) -> None:
        comment = self.repo.get_one(item_id)
        if comment.user_id != self.user.id and not self.user.admin:
            raise forbidden("Comment does not belong to user")

    @router.get("", response_model=RecipeCommentPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=RecipeCommentOut,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=RecipeCommentOut, status_code=201)
    def create_one(self, data: RecipeCommentCreate):
        # Recipe visibility is group-wide, so the household-scoped self.repos would reject valid cross-household comments.
        group_recipes = get_repositories(self.session, group_id=self.group_id, household_id=None).recipes
        if not group_recipes.get_one(data.recipe_id, "id"):
            raise not_found("Recipe not found")

        save_data = RecipeCommentSave(text=data.text, user_id=self.user.id, recipe_id=data.recipe_id)
        return self.mixins.create_one(save_data)

    @router.get("/{item_id}", response_model=RecipeCommentOut)
    def get_one(self, item_id: UUID4):
        r
... [7097 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie; ls .github/workflows dev/scripts scripts docs 2>/dev/null; grep -rn "docs/product\|product" .github mise.toml CONTRIBUTING.md | head -30; grep -rli comment tests; sed -n '/Writing Style/,+40p' CONTRIBUTING.md
````
<details><summary>result, 4936 chars</summary>

````
.github/workflows:
auto-merge-dependencies.yml
auto-merge-l10n.yml
build-package.yml
codeql.yml
docs.yml
e2e.yml
locale-sync.yml
nightly.yml
partial-trivy-container-scanning.yml
publish.yml
pull-request-lint.yml
pull-requests.yml
release-drafter.yml
release.yml
scheduled-checks.yml
stale.yml
test-backend.yml
test-frontend.yml

dev/scripts:
all_recipes_stress_test.py

docs:
docs
mkdocs.yml
overrides
product
.github/ISSUE_TEMPLATE/bug-report.yaml:35:    id: reproduction
.github/workflows/locale-sync.yml:68:          # Codegen imports mealie, which otherwise defaults to production and its /app data dir
mise.toml:211:description = "Build and run the production Docker image locally"
tests/data/backups/backup-version-1d9a002d7234-1.zip
tests/data/html/detroit-style-pepperoni-pizza.html
tests/data/html/jam-roly-poly-with-custard.html
tests/data/html/carottes-rapps-with-rice-and-sunflower-seeds.html
tests/data/html/nutty-umami-noodles-with-scallion-brown-butter-and-snow-peas-recipe.html
tests/data/html/taiwanese-three-cup-chicken-san-bei-gi-recipe.html
tests/data/html/sous-vide-shrimp.html
tests/data/html/schinken-kase-waffeln-ohne-viel-schnickschnack.html
tests/data/html/sous-vide-smoked-beef-ribs.html
tests/integration_tests/user_recipe_tests/test_recipe_comments.py
tests/integration_tests/user_recipe_tests/test_recipe_crud.py
tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
tests/integration_tests/admin_tests/test_admin_household_actions.py
tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py
tests/unit_tests/services_tests/ingredient_parser/test_openai_parser.py
tests/unit_tests/services_tests/ingredient_parser/test_brute_parser.py
tests/utils/api_routes/__init__.py
## Writing Style
This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.

**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.

**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:

- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
- Use one word for one meaning. Do not vary synonyms for style.
- Use active voice only. Do not use passive constructions.
- Use 
... [2436 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product; cat general.md
````
<details><summary>result, 7493 chars</summary>

````
# Rules for the whole product

Also holds here:

- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
- [Pages neither repeat nor skip](recipes.md#pages-neither-repeat-nor-skip)
- [Photos are stored upright and without location](recipes.md#photos-are-stored-upright-and-without-location)
- [A removed file is really gone](recipes.md#a-removed-file-is-really-gone)
- [Deleting never takes along what somebody else wrote](what-people-add-to-recipes-and-share-lin.md#deleting-never-takes-along-what-somebody-else-wrote)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
- [Work in the background answers with something to look up](getting-recipes-in.md#work-in-the-background-answers-with-something-to-look-up)
- [An uploaded file is judged by its content](getting-recipes-in.md#an-uploaded-file-is-judged-by-its-content)
- [Error sentences show nothing of the server's insides](getting-recipes-in.md#error-sentences-show-nothing-of-the-servers-insides)
- [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
- [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
- [A change to several existing records is all or nothing](cookbooks-and-organizers.md#a-change-to-several-existing-records-is-all-or-nothing)
- [Only fields declared filterable can be filtered or sorted on](cookbooks-and-organizers.md#only-fields-declared-filterable-can-be-filtered-or-sorted-on)
- [Search ignores accents](foods-units-and-labels.md#search-ignores-accents)
- [Colours are six-digit hex](foods-units-and-labels.md#colours-are-six-digit-hex)
- [Ready-made content comes in the chosen language](foods-units-and-labels.md#ready-made-content-comes-in-the-chosen-lan
... [4993 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product; cat what-people-add-to-recipes-and-share-lin.md
````
<details><summary>result, 1985 chars</summary>

````
<persisted-output>
Output too large (54.7KB). Full output saved to: /root/.claude/projects/-work-mealie/3ababeca-c12b-4f97-aa02-5c80af0ee2e9/tool-results/b734wrze1.txt

Preview (first 2KB):
# What people add to recipes, and share links

Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.

Also holds here:

- [Planned is not yet cooked](meal-plan.md#planned-is-not-yet-cooked)
- [Where comments are switched off, nobody writes](recipes.md#where-comments-are-switched-off-nobody-writes)
- [Remarks from the source become notes, not comments](getting-recipes-in.md#remarks-from-the-source-become-notes-not-comments)
- [A private household keeps its things from the other households](households.md#a-private-household-keeps-its-things-from-the-other-households)
- [What people write to each other stays behind the sign-in](public-access-and-the-group-s-pages.md#what-people-write-to-each-other-stays-behind-the-sign-in)
- [A secret link does not travel on](public-access-and-the-group-s-pages.md#a-secret-link-does-not-travel-on)
- [Uploaded photos lose their hidden data](public-access-and-the-group-s-pages.md#uploaded-photos-lose-their-hidden-data)

## Comments and timeline events are changed only by their author or an admin

A comment or timeline event is changed or deleted only by the user who made it or by an admin. Everybody else in the group may read it.

Applies to: [Recipe comments](#recipe-comments), [Recipe timeline](#recipe-timeline).

Tests: [test_non_author_cannot_modify_timeline_event](../../tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py), [test_admin_can_modify_and_delete_other_users_timeline_event](../../tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py), [test_admin_can_delete](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py)

## Deleting never takes along what somebody else wrote

...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/mealie/docs/product; grep -n -i -B3 -A8 comment recipes.md households.md users-and-signing-in.md administration*.md public*.md getting*.md
````
<details><summary>result, 23884 chars</summary>

````
recipes.md-37-
recipes.md-38-Tests: [test_other_user_cant_delete_recipe](../../tests/integration_tests/user_recipe_tests/test_recipe_owner.py), [test_other_user_cant_delete_unlocked_recipe](../../tests/integration_tests/user_recipe_tests/test_recipe_owner.py), [test_other_user_bulk_delete](../../tests/integration_tests/user_recipe_tests/test_recipe_owner.py), [test_delete_recipes_from_other_households](../../tests/integration_tests/user_recipe_tests/test_recipe_cross_household.py)
recipes.md-39-
recipes.md:40:## Where comments are switched off, nobody writes
recipes.md-41-
recipes.md:42:If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403. What stands there already stays readable. The older call for a new comment doesn't check that yet.
recipes.md-43-
recipes.md-44-Applies to: [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md).
recipes.md-45-
recipes.md-46-## Computed servings come in halves
recipes.md-47-
recipes.md-48-Servings that the product computes are rounded to the nearest half, and are at least 0.5. Servings of 0 mean that nobody stated them, and stay 0. The yield is not rounded this way.
recipes.md-49-
recipes.md-50-## Old recipes are never suggested first
--
recipes.md-177-
recipes.md-178-## Recipe: owned by a user and household, shared with the group
recipes.md-179-
recipes.md:180:A recipe belongs to a group, to one household of it and to one user, its owner. Its slug is its address and is unique within the group; another group may use the same slug. Its settings say whether it is public, shows nutrition and assets, uses the landscape view, has comments disabled and is locked.
recipes.md-181-
recipes.md-182-Tests: [test_unique_slug_by_group](../../tests/integration_tests/user_recipe_tests/test_recipe_owner.py), [test_ownership_on_new_with_user](../../tests/integration_tests/user_recipe_tests/test_recipe_owner.py), [test_ownership_on_new_with_admin](../../tests/integration_tests/user_recipe_tests/test_recipe_owner.py)
recipes.md-183-
recipes.md-184-## Writing recipes
recipes.md-185-
recipes.md-186-Creating, changing, duplicating and deleting recipes, one at a time or in bulk.
recipes.md-187-
recipes.md-188-### PUT replaces the whole recipe, PATCH changes only what is sent
--
recipes.md-221-
recipes.md-222-### Importing a recipe exported from Mealie
recipes.md-223-
recipes.md:224:A Mealie export, as a zip or pasted JSON, becomes a new recipe of 
... [21384 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; cat tests/integration_tests/user_recipe_tests/test_recipe_comments.py; cat mealie/repos/repository_generic.py | sed -n 1,340p
````
<details><summary>result, 18673 chars</summary>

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
... [16173 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; ls mealie/alembic/versions | tail -4; sed -n 80,140p mealie/db/models/users/users.py; cat mealie/db/fixes/fix_migration_data.py | sed -n 1,80p; sed -n 130,200p mealie/schema/recipe/recipe.py;  sed -n 365,395p mealie/schema/recipe/recipe.py; grep -rn "comments" mealie/services/backups_v2 mealie/services/user_services mealie/routes/users mealie/routes/admin mealie/services/group_services mealie/services/household_services mealie/repos/repository_recipes.py mealie/repos/repository_users.py; cat mealie/routes/_base/mixins.py
````
<details><summary>result, 14816 chars</summary>

````
2026-11-07-16.00.00_5c1e7d2a9b3f_index_recipes_by_group_and_created_at.py
2026-11-10-17.00.45_f3a1ae61d772_index_unindexed_foreign_keys.py
2026-11-15-23.24.31_08880d089634_add_enrich_non_ai_imports_to_ai_.py
2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py
    # Announcements
    show_announcements: Mapped[bool] = mapped_column(Boolean, default=True)
    last_read_announcement: Mapped[str | None] = mapped_column(String)

    # Permissions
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
            "
... [12316 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/docs/product; cat what-people-add-to-recipes-and-share-lin.md | head -150
````
<details><summary>result, 9222 chars</summary>

````
# What people add to recipes, and share links

Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.

Also holds here:

- [Planned is not yet cooked](meal-plan.md#planned-is-not-yet-cooked)
- [Where comments are switched off, nobody writes](recipes.md#where-comments-are-switched-off-nobody-writes)
- [Remarks from the source become notes, not comments](getting-recipes-in.md#remarks-from-the-source-become-notes-not-comments)
- [A private household keeps its things from the other households](households.md#a-private-household-keeps-its-things-from-the-other-households)
- [What people write to each other stays behind the sign-in](public-access-and-the-group-s-pages.md#what-people-write-to-each-other-stays-behind-the-sign-in)
- [A secret link does not travel on](public-access-and-the-group-s-pages.md#a-secret-link-does-not-travel-on)
- [Uploaded photos lose their hidden data](public-access-and-the-group-s-pages.md#uploaded-photos-lose-their-hidden-data)

## Comments and timeline events are changed only by their author or an admin

A comment or timeline event is changed or deleted only by the user who made it or by an admin. Everybody else in the group may read it.

Applies to: [Recipe comments](#recipe-comments), [Recipe timeline](#recipe-timeline).

Tests: [test_non_author_cannot_modify_timeline_event](../../tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py), [test_admin_can_modify_and_delete_other_users_timeline_event](../../tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py), [test_admin_can_delete](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py)

## Deleting never takes along what somebody else wrote

When a person deletes something, what other people wrote stays and can still be read in the same place. If it hangs on what was deleted, that leaves an empty place behind or the rest moves up. The one exception is a recipe: it goes with all that was written about it.

Applies to: the whole product.

## What runs out runs out after 14 days, at most after 180

Whatever ends by itself at a date ends 14 days after it was made if nobody says otherwise, and that date is in the answer. A date more than 180 days ahead is refused with 422. Share links of recipes are older and keep their 30 days.

Applies to: [Households](households.md).

## Conversations have one level

Under a comment there is one level and no more: whoever an
... [6722 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie/docs/product; sed -n 150,420p what-people-add-to-recipes-and-share-lin.md
````
<details><summary>result, 17732 chars</summary>

````
## Cooking a dish once is recorded once

Every further way of recording that a recipe was made adds no second timeline event for the same recipe, household and calendar day. Two people at one table both tapped, and the history counted two dinners.

Applies to: [Meal plan](meal-plan.md).

## Moving to another household takes nothing away

Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were. A family that reorganised its households expected to find everything again.

Applies to: [Households](households.md), [Users and signing in](users-and-signing-in.md), [Administration and scheduled tasks](administration-and-scheduled-tasks.md).

## Times are sent with their time zone

Every time field added from now on is returned in ISO 8601 UTC ending in Z. Times without a zone were shown hours off, and evening entries landed on the next day.

Applies to: the whole product, [Meal plan](meal-plan.md), [Shopping lists](shopping-lists.md).

## Spaces alone are no text

In every required name or text added from now on, surrounding whitespace is removed before saving, and what is then empty is refused with 422. Blank entries looked like a fault and could hardly be tapped to remove them.

Applies to: the whole product, [Cookbooks and organizers](cookbooks-and-organizers.md), [Shopping lists](shopping-lists.md).

## What people type loads nothing from elsewhere

Every further place that shows text typed by people loads no image or other content from an outside address named in it, and shows such an address as a link to tap. A remote picture tells its host who is reading, and breaks when it moves.

Applies to: the whole product, [Recipes](recipes.md), [Public access and the group's pages](public-access-and-the-group-s-pages.md).

## Secret addresses stay out of logs and messages

Every further log line or notification that the product writes leaves out share link tokens and other secrets that open something by themselves; it names the record by its recipe or name instead. Logs get pasted into bug reports.

Applies to: the whole product, [Administration and scheduled tasks](administration-and-scheduled-tasks.md), [Public access and the group's pages](public-access-and-the-group-s-pages.md).

## Personal and social controls are for members of the group

The app offers the heart, clickable stars, the timeline button, last made and the card menu with its share item on
... [15232 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie/docs/product; sed -n 1,60p households.md; grep -n -A8 "private household keeps" households.md; grep -n -B3 -A8 -i "delet.*\(user\|member\)\|a removed file" users-and-signing-in.md administration*.md | head -80
````
<details><summary>result, 12535 chars</summary>

````
# Households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

Also holds here:

- [A new recipe setting changes no existing recipe](recipes.md#a-new-recipe-setting-changes-no-existing-recipe)
- [What runs out runs out after 14 days, at most after 180](what-people-add-to-recipes-and-share-lin.md#what-runs-out-runs-out-after-14-days-at-most-after-180)
- [Moving to another household takes nothing away](what-people-add-to-recipes-and-share-lin.md#moving-to-another-household-takes-nothing-away)
- [A merge is announced like a deletion](cookbooks-and-organizers.md#a-merge-is-announced-like-a-deletion)
- [A dead invitation says so before the form](users-and-signing-in.md#a-dead-invitation-says-so-before-the-form)
- [Access uses the rights of the moment](users-and-signing-in.md#access-uses-the-rights-of-the-moment)
- [Scheduled messages are not sent late in a heap](administration-and-scheduled-tasks.md#scheduled-messages-are-not-sent-late-in-a-heap)
- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
- [What people write to each other stays behind the sign-in](public-access-and-the-group-s-pages.md#what-people-write-to-each-other-stays-behind-the-sign-in)
- [Lists by name ignore case and accents](public-access-and-the-group-s-pages.md#lists-by-name-ignore-case-and-accents)

## One action sends at most one notification

One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.

Applies to: the whole product.

## What shapes the household for everybody takes the permission to organize

Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A single entry on a board or a list shapes nothing.

Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md).

## A private household keeps its things from the other households

What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.

A
... [10035 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie/docs/product; for p in "A repeated request adds only once" "Equal entries keep one order" "Every stored date-time survives" "Date-times in answers carry" "A new field that is left out" "Error sentences show nothing" "A refusal names the missing" "An update changes nobody" "A call that changes several"; do grep -h -A6 "^##.* $p" *.md; done
````
<details><summary>result, 2954 chars</summary>

````
## A repeated request adds only once

Every further POST that adds something or raises an amount accepts an Idempotency-Key header; the same user sending the same key to the same call again within 24 hours gets the first answer and nothing is added. Bad reception in shops doubled amounts.

Applies to: the whole product.

## A call for several things does all or nothing
## Equal entries keep one order

Every list added from now on puts entries that compare equal in its sort field in ascending order of id. Without that, an entry showed up on two pages and another on none.

Applies to: the whole product.

## A change to several existing records is all or nothing
### Every stored date-time survives a backup and restore

Every date-time column of the database, including each one added later, comes back from a backup as a date-time and not as text.

Applies to: the whole product.

Tests: [test_every_datetime_column_survives_a_backup](../../tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py)
## Date-times in answers carry their time zone

Every date-time field added to an answer from now on is in UTC and says so with Z or +00:00. Times without a zone were shown hours off.

Applies to: the whole product.

## Admin pages turn others away
## A new field that is left out stays as it is

When a field is added to an existing change call (PUT or PATCH), a request without that field keeps the stored value; only an explicit null or empty value clears it. Older apps wiped what they didn't know about.

Applies to: the whole product.

## A call that changes several things is all or nothing
## Error sentences show nothing of the server's insides

In every answer and report message added from now on, the sentence for people contains no exception text, stack trace, server path or library name; those go to the server log. People could not act on them, and they ended up in screenshots.

Applies to: the whole product.

## Temporary files are removed when the work ends
## A refusal names the missing permission

A new call that refuses somebody for lack of a permission answers 403 with a sentence in detail.message that names the permission they would need. People didn't know what to ask their household's manager for.

Applies to: the whole product.

## A count matches what one can open
## An update changes nobody's setting

A setting added from now on starts, for existing groups, households and users, at the value that behaves as before the update. People disli
... [454 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie/mealie; grep -rn "RecipeOut\b\|schema=Recipe)\|response_model=Recipe\b\|\.comments\b" routes/explore routes/recipe/shared_routes.py routes/recipe/exports.py routes/spa schema/recipe/recipe_share_token.py routes/recipe/recipe_crud_routes.py services/recipe/template_service.py services/recipe/recipe_bulk_service.py | head -40; ls routes/explore routes/recipe; cat routes/recipe/shared_routes.py; grep -n "foreign_keys\|PRAGMA" -ri db/db_setup.py; cat services/backups_v2/alchemy_exporter.py | sed -n 90,400p; grep -n -i "datetime" schema/_mealie/mealie_model.py | head -30; cat db/models/_model_base.py
````
<details><summary>result, 18307 chars</summary>

````
routes/explore/controller_public_recipes.py:17:from mealie.schema.recipe import RecipeOut
routes/explore/controller_public_recipes.py:108:    @router.get("/{recipe_slug}", response_model=RecipeOut)
routes/explore/controller_public_recipes.py:109:    def get_recipe(self, recipe_slug: str) -> RecipeOut:
routes/recipe/shared_routes.py:14:from mealie.schema.recipe import RecipeOut
routes/recipe/shared_routes.py:22:@router.get("/shared/{token_id}", response_model=RecipeOut)
routes/recipe/shared_routes.py:23:def get_shared_recipe(token_id: UUID4, session: Session = Depends(generate_session)) -> RecipeOut:
routes/spa/__init__.py:21:from mealie.schema.recipe.recipe import RecipeOut
routes/spa/__init__.py:143:def content_with_meta(group_slug: str, recipe: RecipeOut) -> str:
schema/recipe/recipe_share_token.py:11:from .recipe import RecipeOut
schema/recipe/recipe_share_token.py:38:    recipe: RecipeOut
schema/recipe/recipe_share_token.py:45:        return [selectinload(RecipeShareTokenModel.recipe).options(*RecipeOut.loader_options())]
routes/recipe/recipe_crud_routes.py:42:from mealie.schema.recipe import RecipeOut, ScrapeRecipe, ScrapeRecipeData
routes/recipe/recipe_crud_routes.py:425:    def _publish_recipe_created(self, new_recipe: RecipeOut) -> None:
routes/recipe/recipe_crud_routes.py:662:    @router.get("/{slug}", response_model=RecipeOut)
routes/recipe/recipe_crud_routes.py:697:    @router.post("/{slug}/duplicate", status_code=201, response_model=RecipeOut)
routes/recipe/recipe_crud_routes.py:698:    def duplicate_one(self, slug: str, req: RecipeDuplicate) -> RecipeOut:
routes/recipe/recipe_crud_routes.py:719:    @router.put("/{slug}", response_model=RecipeOut)
routes/recipe/recipe_crud_routes.py:742:    @router.put("", response_model=list[RecipeOut])
routes/recipe/recipe_crud_routes.py:744:        updated_by_group_and_household: defaultdict[UUID4, defaultdict[UUID4, list[RecipeOut]]] = defaultdict(
routes/recipe/recipe_crud_routes.py:751:        all_updated: list[RecipeOut] = []
routes/recipe/recipe_crud_routes.py:767:    @router.patch("/{slug}", response_model=RecipeOut)
routes/recipe/recipe_crud_routes.py:790:    @router.patch("", response_model=list[RecipeOut])
routes/recipe/recipe_crud_routes.py:792:        updated_by_group_and_household: defaultdict[UUID4, defaultdict[UUID4, list[RecipeOut]]] = defaultdict(
routes/recipe/recipe_crud_routes.py:799:        all_updated: list[RecipeOut] = []
routes/recipe/recipe_crud_routes.py:815:    @router.patch("/{slug
... [15807 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie; cat mealie/alembic/versions/2026-11-25*.py; grep -rn "recipe.comments\|comments" frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageComments.vue | head; cat tests/fixtures/fixture_users.py | sed -n 1,80p; grep -rn "private_household" tests/fixtures mealie/services/user_services/registration_service.py mealie/services/group_services mealie/services/household_services mealie/schema/household/household_preferences.py mealie/db/models/household/preferences.py; ls mealie/schema/_mealie; grep -rn "fix_dangling_refs\|latest\b" mealie/db/init_db.py; ls tests/unit_tests tests/unit_tests/*migrat* tests/unit_tests/repository_tests; grep -rn "a136609cde0f" mealie tests
````
<details><summary>result, 7847 chars</summary>

````
"""add meal plan position

Revision ID: a136609cde0f
Revises: 08880d089634
Create Date: 2026-11-25 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op


# revision identifiers, used by Alembic.
revision = "a136609cde0f"
down_revision: str | None = "08880d089634"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.add_column(sa.Column("position", sa.Integer(), nullable=True))

    connection = op.get_bind()
    rows = connection.execute(
        sa.text(
            """
            SELECT group_meal_plans.id, users.household_id, group_meal_plans.date,
                   group_meal_plans.end_date
            FROM group_meal_plans
            LEFT JOIN users ON users.id = group_meal_plans.user_id
            ORDER BY users.household_id, group_meal_plans.date,
                     group_meal_plans.end_date,
                     CASE group_meal_plans.entry_type
                         WHEN 'breakfast' THEN 0 WHEN 'lunch' THEN 1 WHEN 'dinner' THEN 2
                         WHEN 'side' THEN 3 WHEN 'snack' THEN 4 WHEN 'drink' THEN 5
                         WHEN 'dessert' THEN 6 ELSE 7
                     END,
                     group_meal_plans.created_at DESC, group_meal_plans.id
            """
        )
    ).mappings()

    positions_by_day = {}
    updates = []
    for row in rows:
        # use end_date to distinguish day and week lists that share the same start date
        position_bucket = (row["household_id"], row["date"], row["end_date"] is not None)
        position = positions_by_day.get(position_bucket, 0)
        updates.append({"id": row["id"], "position": position})
        positions_by_day[position_bucket] = position + 1

    if updates:
        connection.execute(
            sa.text("UPDATE group_meal_plans SET position = :position WHERE id = :id"),
            updates,
        )

    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.alter_column("position", existing_type=sa.Integer(), nullable=False)


def downgrade():
    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.drop_column("position")
7:      {{ $t("recipe.comments") }}
49:      v-for="recipeComment in recipe.comments"
102:  const { data } = await api.recipes.comments.createOne({
108:    recipe.value.comments.push(data);
115:  co
... [5347 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie; grep -rniE "idempoten" mealie tests docs | head -20; sed -n 40,135p mealie/schema/_mealie/mealie_model.py; grep -rn "UpdatedAtField" -A8 mealie/schema/_mealie/mealie_model.py | head -20; cat mealie/db/models/_model_utils/datetime.py; grep -n "disable_comments\|private_household\|403\|def forbidden" -r mealie/routes mealie/services/household_services | head -30; cat mealie/routes/_base/permissions.py 2>/dev/null | head -30; ls mealie/routes/_base; grep -n "comment\|class ForeignKeyDisabler" -A3 mealie/services/backups_v2/alchemy_exporter.py | head -40; sed -n 135,200p mealie/routes/spa/__init__.py
````
<details><summary>result, 11728 chars</summary>

````
mealie/routes/_base/controller.py:68:    Idempotently modifies the provided `cls`, performing the following modifications:
docs/product/shopping-lists.md:117:Every further POST that adds something or raises an amount accepts an Idempotency-Key header; the same user sending the same key to the same call again within 24 hours gets the first answer and nothing is added. Bad reception in shops doubled amounts.
@cache
def _datetime_fields(cls: type[BaseModel]) -> tuple[str, ...]:
    """
    Fields that can hold a datetime. The timezone validators run on every model, nested ones
    included, so checking every field of every model was a noticeable part of list responses.
    """
    return tuple(name for name, info in cls.model_fields.items() if _may_hold_datetime(info.annotation))


def UpdatedAtField(*args, **kwargs):
    """
    Wrapper for Pydantic's Field, which sets default values for our update_at aliases

    Since the database stores this value as update_at, we want to accept this as a possible value
    """

    kwargs.pop("alias", None)
    kwargs.pop("alias_generator", None)

    # ensure the alias is not overwritten by the generator, if there is one
    # https://docs.pydantic.dev/latest/concepts/alias/#alias-priority
    kwargs["alias_priority"] = 2

    kwargs["validation_alias"] = AliasChoices("update_at", "updateAt", "updated_at", "updatedAt")
    kwargs["serialization_alias"] = "updatedAt"

    return Field(*args, **kwargs)


class SearchType(Enum):
    fuzzy = "fuzzy"
    tokenized = "tokenized"


class MealieModel(BaseModel):
    _fuzzy_similarity_threshold: ClassVar[float] = 0.5
    _normalize_search: ClassVar[bool] = False
    _searchable_properties: ClassVar[list[str]] = []
    """
    Searchable properties for the search API.
    The first property will be used for sorting (order_by)
    """
    model_config = ConfigDict(alias_generator=camelize, populate_by_name=True)

    @model_validator(mode="before")
    @classmethod
    def fix_hour_only_tz[T: BaseModel](cls, data: T) -> T:
        """
        Fixes datetimes with timezones that only have the hour portion.

        Pydantic assumes timezones are in the format +HH:MM, but postgres returns +HH.
        https://github.com/pydantic/pydantic/issues/8609
        """
        for field in _exact_datetime_fields(cls):
            try:
                if not isinstance(val := getattr(data, field), str):
                    continue
            except AttributeError:
                continue

... [9228 more characters]
````
</details>

**17. Bash** 
````
cd /work/mealie; sed -n 80,140p tests/fixtures/fixture_users.py; grep -rn "private_household" tests/integration_tests | head; grep -rn "Comment\b\|recipe_comments\|class .*Out" mealie/schema/recipe/__init__.py; sed -n 100,135p mealie/routes/explore/controller_public_recipes.py; cat dev/code-generation/main.py
````
<details><summary>result, 6533 chars</summary>

````
    assert response.status_code == 201

    # Log in as this user
    form_data = {"username": user_data["email"], "password": "useruser"}
    token = utils.login(form_data, api_client)

    self_response = api_client.get(api_routes.users_self, headers=token)
    assert self_response.status_code == 200

    data = json.loads(self_response.text)
    user_id = data["id"]
    household_id = data["householdId"]
    group_id = data["groupId"]
    assert user_id
    assert group_id
    assert household_id

    if not isinstance(user_id, UUID):
        user_id = UUID(user_id)
    if not isinstance(group_id, UUID):
        group_id = UUID(group_id)
    if not isinstance(household_id, UUID):
        household_id = UUID(household_id)

    try:
        yield utils.TestUser(
            user_id=user_id,
            _group_id=group_id,
            _household_id=household_id,
            token=token,
            email=user_data["email"],
            username=user_data["username"],
            full_name=user_data["fullName"],
            password=user_data["password"],
            repos=get_repositories(session, group_id=group_id, household_id=household_id),
        )
    finally:
        # TODO: Delete User after test
        pass


@fixture(scope="module")
def unprivileged_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
    """A user in the same household as `unique_user`, with every permission flag off"""
    unique_user_data = api_client.get(api_routes.users_self, headers=unique_user.token).json()

    create_data = {
        "fullName": utils.random_string(),
        "username": utils.random_string(),
        "email": utils.random_email(),
        "password": "useruser",
        "group": unique_user_data["group"],
        "household": unique_user_data["household"],
        "admin": False,
        "canInvite": False,
        "canManage": False,
        "canManageHousehold": False,
        "canOrganize": False,
        "tokens": [],
    }
    response = api_client.post(api_routes.admin_users, json=create_data, headers=admin_token)
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:364:@pytest.mark.parametrize("is_private_household", [True, False])
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:371:    is_private_household: bool,
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:380:    household.preferences.private_household = is_private_household
tests/
... [4033 more characters]
````
</details>

**18. Bash** 
````
cd /work/mealie; cat mealie/db/models/__init__.py mealie/db/models/server/*.py 2>/dev/null | head -60; ls mealie/db/models mealie/db/models/server; grep -n "look_for\|edited\|_at\b\|_at\"" mealie/services/backups_v2/alchemy_exporter.py | head; sed -n 1,80p mealie/schema/recipe/__init__.py | grep -A12 recipe_comments; grep -n "recipe-not-found\|\"exceptions\"" -A3 mealie/lang/messages/en-US.json | head; grep -n "comments" mealie/db/models/recipe/recipe.py -B2 -A12 | sed -n '/exclude/,+20p'
````
<details><summary>result, 2335 chars</summary>

````
from .task import *
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String, orm
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models._model_base import BaseMixins, SqlAlchemyBase
from mealie.db.models._model_utils.datetime import NaiveDateTime
from mealie.db.models._model_utils.guid import GUID

from .._model_utils.auto_init import auto_init

if TYPE_CHECKING:
    from ..group import Group


class ServerTaskModel(SqlAlchemyBase, BaseMixins):
    # Server Tasks are deprecated, but the table still exists in the database

    __tablename__ = "server_tasks"
    name: Mapped[str] = mapped_column(String, nullable=False)
    completed_date: Mapped[datetime] = mapped_column(NaiveDateTime, nullable=True)
    status: Mapped[str] = mapped_column(String, nullable=False)
    log: Mapped[str] = mapped_column(String, nullable=True)

    group_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped[Group] = orm.relationship("Group", back_populates="server_tasks")

    @auto_init()
    def __init__(self, **_) -> None:
        pass
mealie/db/models:
__init__.py
_all_models.py
_filterable_column.py
_model_base.py
_model_utils
group
household
recipe
server
users

mealie/db/models/server:
__init__.py
task.py
59:    look_for_datetime = {
60:        "created_at",
61:        "update_at",
64:        "expires_at",
65:        "locked_at",
73:    look_for_date = {"date_added", "date", "end_date"}
74:    look_for_time = {"scheduled_time"}
125:                if key in self.look_for_datetime:
127:                if key in self.look_for_date:
129:                if key in self.look_for_time:
from .recipe_comments import (
    RecipeCommentCreate,
    RecipeCommentOut,
    RecipeCommentPagination,
    RecipeCommentSave,
    RecipeCommentUpdate,
    RecipeCommentUser,
)
from .recipe_image_types import RecipeImageTypes
from .recipe_ingredient import (
    IngredientConfidence,
    IngredientFoodAlias,
    IngredientFoodAliasCreate,
89:    "exceptions": {
90-        "permission-denied": "You do not have permission to perform this action",
91-        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
92-        "no-entry-found": "The requested resource was not found",
````
</details>

**19. Bash** 
````
cd /work/mealie; cat mealie/db/models/_all_models.py; sed -n 55,80p mealie/services/backups_v2/alchemy_exporter.py; sed -n 85,110p mealie/lang/messages/en-US.json; sed -n 170,200p mealie/db/models/recipe/recipe.py; cat tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py | sed -n '/every_datetime/,+30p'
````
<details><summary>result, 3817 chars</summary>

````
from .group import *
from .recipe import *
from .server import *
from .users import *
    connection_str: str
    engine: base.Engine
    meta: MetaData

    look_for_datetime = {
        "created_at",
        "update_at",
        "date_updated",
        "timestamp",
        "expires_at",
        "locked_at",
        "last_made",
        "completed_date",
        "tokens_valid_after",
    }
    """Column names restored back into datetimes. Anything stored as a `NaiveDateTime` and missing
    here comes back from a backup as a string; `test_every_datetime_column_survives_a_backup` guards
    against forgetting to add one."""
    look_for_date = {"date_added", "date", "end_date"}
    look_for_time = {"scheduled_time"}

    class DateTimeParser(BaseModel):
        date: datetime.date | None = None
        dt: datetime.datetime | None = None
        time: datetime.time | None = None

    },
    "group": {
        "report-deleted": "Report deleted."
    },
    "exceptions": {
        "permission-denied": "You do not have permission to perform this action",
        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
        "no-entry-found": "The requested resource was not found",
        "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
        "integrity-error": "Database integrity error",
        "username-conflict-error": "This username is already taken",
        "email-conflict-error": "This email is already in use"
    },
    "notifications": {
        "generic-created": "{name} was created",
        "generic-updated": "{name} was updated",
        "generic-created-with-url": "{name} has been created, {url}",
        "generic-updated-with-url": "{name} has been updated, {url}",
        "generic-duplicated": "{name} has been duplicated",
        "generic-deleted": "{name} has been deleted",
        "logged-out": "Logged out",
        "event-title": {
            "test-message": "Test Message",
            "webhook-task": "Webhook Task",
            "recipe-created": "Recipe Created",
            "recipe-updated": "Recipe Updated",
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
    # Kept as 
... [1317 more characters]
````
</details>

**20. Bash** 
````
cd /work/mealie; cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(f, old, new, count=1):
    p = Path(f); s = p.read_text()
    assert s.count(old) >= 1, (f, old)
    p.write_text(s.replace(old, new, count))

m = "mealie/db/models/recipe/comment.py"
sub(m, "from typing import TYPE_CHECKING\n", "from datetime import datetime\nfrom typing import TYPE_CHECKING\n")
sub(m, "from sqlalchemy import ForeignKey, String, orm", "from sqlalchemy import Boolean, ForeignKey, String, false, orm")
sub(m, "from mealie.db.models._model_utils.auto_init import auto_init\n", "from mealie.db.models._model_utils.auto_init import auto_init\nfrom mealie.db.models._model_utils.datetime import NaiveDateTime, get_utc_now\n")
sub(m, """    text: Mapped[str | None] = mapped_column(String)
""", """    text: Mapped[str | None] = mapped_column(String)
    edited_at: Mapped[datetime | None] = mapped_column(NaiveDateTime)

    # Conversation Link
    parent_id: Mapped[GUID | None] = mapped_column(
        GUID, ForeignKey("recipe_comments.id", ondelete="SET NULL"), index=True
    )
    # Stays true when the parent goes away, so an answer never becomes publicly visible.
    is_reply: Mapped[bool] = mapped_column(Boolean, default=False, server_default=false(), nullable=False)
    parent: Mapped[RecipeComment | None] = orm.relationship(
        "RecipeComment", remote_side="RecipeComment.id", back_populates="replies"
    )
    # No delete cascade: the ORM clears parent_id of the answers when their parent is deleted.
    replies: Mapped[list[RecipeComment]] = orm.relationship("RecipeComment", back_populates="parent")
""")
sub(m, """    def update(self, text, **_) -> None:
        self.text = text""", """    def update(self, text, **_) -> None:
        if text.strip() != (self.text or "").strip():
            self.edited_at = get_utc_now()
        self.text = text""")

Path("mealie/db/models/server/idempotency.py").write_text('''from sqlalchemy import String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models._model_base import BaseMixins, SqlAlchemyBase
from mealie.db.models._model_utils.guid import GUID

from .._model_utils.auto_init import auto_init


class IdempotencyKeyModel(SqlAlchemyBase, BaseMixins):
    """The first answer to a request that carried an Idempotency-Key header"""

    __tablename__ = "idempotency_keys"
    __table_args__ = (UniqueConstraint("user_id", "call", "key_hash", name="idempotency_keys_user_call_key"),)

    user_id: Mapped[GUID] = mapped_column(GUID, nullable=False)
    call: Mapped[str] = mapped_column(String, nullable=False)
    key_hash: Mapped[str] = mapped_column(String, nullable=False)
    response: Mapped[str] = mapped_column(String, nullable=False)

    @auto_init()
    def __init__(self, **_) -> None:
        pass
''')
sub("mealie/db/models/server/__init__.py", "from .task import *", "from .idempotency import *\nfrom .task import *")

Path("mealie/alembic/versions/2026-12-29-00.00.00_b7d41c9e2f60_
... [15800 more characters]
````
<details><summary>result, 5337 chars</summary>

````
NEED Self import
mealie/db/migration_types.py
from __future__ import annotations

import datetime
from numbers import Number
from pathlib import Path
from typing import Annotated, Any, ClassVar
from uuid import uuid4

from pydantic import UUID4, BaseModel, ConfigDict, Field, field_validator, model_validator
from pydantic_core.core_schema import ValidationInfo
from slugify import slugify
from sqlalchemy import Select, desc, func, or_, select, text, union
from sqlalchemy.orm import Session, joinedload, selectinload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.core.config import get_app_dirs
from mealie.core.exceptions import SlugError
from mealie.db.models.users.users import User
from mealie.schema._mealie import MealieModel, SearchType
from mealie.schema._mealie.mealie_model import MealieOutModel, UpdatedAtField
5:class BaseService:
33:    translator: Translator = Depends(get_locale_provider)
42:    def t(self):
43:        return self.translator.t if self.translator else get_locale_provider().t
140:    translator: Translator = Depends(get_locale_provider)
144:            **mealie_registered_exceptions(self.translator),
1:from collections.abc import Sequence
2:from functools import cached_property
4:from pydantic import UUID4
5:from sqlalchemy import delete, func, select, update
6:from sqlalchemy.orm import Session, with_expression
8:from mealie.db.models._model_utils.guid import GUID
9:from mealie.db.models.group import Group, ReportEntryModel, ReportModel
10:from mealie.db.models.group.ai_providers import AIPromptOverride, AIProvider, AIProviderSettings
11:from mealie.db.models.group.exports import GroupDataExportsModel
12:from mealie.db.models.group.preferences import GroupPreferencesModel
13:from mealie.db.models.household.cookbook import CookBook
14:from mealie.db.models.household.events import GroupEventNotifierModel
15:from mealie.db.models.household.household import Household
16:from mealie.db.models.household.household_to_recipe import HouseholdToRecipe
17:from mealie.db.models.household.invite_tokens import GroupInviteToken
18:from mealie.db.models.household.mealplan import GroupMealPlan, GroupMealPlanRules
19:from mealie.db.models.household.preferences import HouseholdPreferencesModel
20:from mealie.db.models.household.recipe_action import GroupRecipeAction
21:from mealie.db.models.household.shopping_list import (
28:from mealie.db.models.household.webhooks import GroupWebhooksModel
29:from mealie.db.models.recipe.category impor
... [2837 more characters]
````
</details>

**21. Bash** 
````
cd /work/mealie; sed -i 's/^from typing import Annotated, Any, ClassVar$/from typing import Annotated, Any, ClassVar, Self/' mealie/schema/recipe/recipe.py
sed -i 's/^from mealie.repos.repository_ai_provider import GroupRepositoryAIPromptOverride, GroupRepositoryAIProvider$/&\nfrom mealie.repos.repository_comments import RepositoryComments/' mealie/repos/repository_factory.py
uv run --frozen python dev/code-generation/main.py 2>&1 | tail -20; git status --short; git diff --stat
````
<details><summary>result, 3204 chars</summary>

````
    func()
    ~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 265, in main
    generate_typescript_types()
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 240, in generate_typescript_types
    subprocess.run(
    ~~~~~~~~~~~~~~^
        ["pnpm", "lint", "--fix", *(str(path) for path in out_paths)],
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        check=True,
        ^^^^^^^^^^^
        cwd=PROJECT_DIR / "frontend",
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix']' returned non-zero exit status 1.
 M mealie/db/fixes/fix_migration_data.py
 M mealie/db/models/recipe/comment.py
 M mealie/db/models/server/__init__.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/routes/comments/__init__.py
 M mealie/routes/explore/controller_public_recipes.py
 M mealie/routes/recipe/comments.py
 M mealie/routes/recipe/shared_routes.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/recipe.py
 M mealie/schema/recipe/recipe_comments.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
?? mealie/alembic/versions/2026-12-29-00.00.00_b7d41c9e2f60_add_comment_replies.py
?? mealie/db/models/server/idempotency.py
?? mealie/repos/repository_comments.py
?? mealie/services/recipe/recipe_comment_service.py
 mealie/db/fixes/fix_migration_data.py              |  8 ++-
 mealie/db/models/recipe/comment.py                 | 19 ++++-
 mealie/db/models/server/__init__.py                |  1 +
 mealie/lang/messages/en-US.json                    |  3 +-
 mealie/repos/repository_factory.py                 |  5 +-
 mealie/routes/comments/__init__.py                 | 30 ++++++--
 mealie/routes/explore/controller_public_recipes.py |  2 +-
 mealie/routes/recipe/comments.py                   | 10 +--
 mealie/routes/recipe/shared_routes.py              |  2 +-
 mealie/schema/_mealie/__init__.py                  |  8 +
... [704 more characters]
````
</details>

**22. Bash** 
````
cd /work/mealie; uv run --frozen python dev/code-generation/main.py schema routes data-paths 2>&1 | tail -5; uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests --fix; git status --short; git diff mealie/schema/recipe/__init__.py tests/utils; which pnpm node npx json2ts; ls frontend/node_modules 2>&1 | head -2; sed -n 200,250p dev/code-generation/gen_ts_types.py; grep -n -A14 "interface RecipeCommentOut " frontend/app/lib/api/types/recipe.ts
````
<details><summary>result, 7417 chars</summary>

````
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
716 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
 M mealie/db/fixes/fix_migration_data.py
 M mealie/db/models/recipe/comment.py
 M mealie/db/models/server/__init__.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/routes/comments/__init__.py
 M mealie/routes/explore/controller_public_recipes.py
 M mealie/routes/recipe/comments.py
 M mealie/routes/recipe/shared_routes.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/recipe.py
 M mealie/schema/recipe/recipe_comments.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
?? mealie/alembic/versions/2026-12-29-00.00.00_b7d41c9e2f60_add_comment_replies.py
?? mealie/db/models/server/idempotency.py
?? mealie/repos/repository_comments.py
?? mealie/services/recipe/recipe_comment_service.py
diff --git a/mealie/schema/recipe/__init__.py b/mealie/schema/recipe/__init__.py
index 7c62bb0..719b5ea 100644
--- a/mealie/schema/recipe/__init__.py
+++ b/mealie/schema/recipe/__init__.py
@@ -24,7 +24,10 @@ from .recipe_comments import (
     RecipeCommentCreate,
     RecipeCommentOut,
     RecipeCommentPagination,
+    RecipeCommentReplyCreate,
+    RecipeCommentReplySave,
     RecipeCommentSave,
+    RecipeCommentThreadOut,
     RecipeCommentUpdate,
     RecipeCommentUser,
 )
@@ -110,7 +113,6 @@ from .recipe_tool import ToolWithRecipes
 from .request_helpers import RecipeDuplicate, UpdateImageResponse
 
 __all__ = [
-    "ToolWithRecipes",
     "RecipeTimelineEventCreate",
     "RecipeTimelineEventIn",
     "RecipeTimelineEventOut",
@@ -118,35 +120,15 @@ __all__ = [
     "RecipeTimelineEventUpdate",
  
... [4917 more characters]
````
</details>

**23. Bash** 
````
cd /work/mealie; git checkout -q mealie/schema/*/__init__.py
python3 - <<'EOF'
p="mealie/schema/recipe/__init__.py"; s=open(p).read()
for a,new in [("RecipeCommentPagination",["RecipeCommentReplyCreate","RecipeCommentReplySave"]),("RecipeCommentSave",["RecipeCommentThreadOut"])]:
    for ind,fmt in [("    ","    %s,\n"),("q",'    "%s",\n')]:
        old=fmt%a; assert old in s
        s=s.replace(old,old+"".join(fmt%n for n in new),1)
open(p,"w").write(s)
EOF
which json2ts; find / -name json2ts -not -path /proc 2>/dev/null | head; grep -n '"json-schema-to-typescript"' frontend/package.json package.json
````
<details><summary>result (error), 355 chars</summary>

````
Exit code 2
/root/.cache/pnpm/dlx/2c2885a02c19d08ade3710a9dbf7eaee/my8tdkpw-fz/node_modules/.bin/json2ts
/root/.local/share/pnpm/store/v11/links/@/json-schema-to-typescript/15.0.4/b26e824a29d330d2158116a8d2a146faf32df404cf3b82b5525a3bf65e4e79f6/node_modules/json-schema-to-typescript/node_modules/.bin/json2ts
grep: package.json: No such file or directory
````
</details>

The code is written. I'm now regenerating the TypeScript types with a `json2ts` that is already cached on this machine.


**24. Bash** 
````
cd /work/mealie; export PRODUCTION=false PATH=$PATH:/root/.cache/pnpm/dlx/2c2885a02c19d08ade3710a9dbf7eaee/my8tdkpw-fz/node_modules/.bin; cp -r mealie/schema /tmp/schema.bak; uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -iE "error|Module" | head; git status --short frontend mealie/schema tests; git diff --stat frontend; uv run --frozen python dev/code-generation/main.py routes data-paths 2>&1 | tail -3; git status --short tests
````
<details><summary>result, 1506 chars</summary>

````
node:internal/modules/esm/resolve:275
    throw new ERR_MODULE_NOT_FOUND(
Error [ERR_MODULE_NOT_FOUND]: Cannot find module '/work/mealie/frontend/.nuxt/eslint.config.mjs' imported from /work/mealie/frontend/eslint.config.mjs
    at finalizeResolution (node:internal/modules/esm/resolve:275:11)
    at moduleResolve (node:internal/modules/esm/resolve:865:10)
    at defaultResolve (node:internal/modules/esm/resolve:989:11)
    at #cachedDefaultResolve (node:internal/modules/esm/loader:747:20)
    at ModuleLoader.resolve (node:internal/modules/esm/loader:724:38)
    at ModuleLoader.getModuleJobForImport (node:internal/modules/esm/loader:320:38)
    at ModuleJob._link (node:internal/modules/esm/module_job:182:49) {
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/household.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M frontend/app/lib/api/types/recipe.ts
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/recipe.py
 M mealie/schema/recipe/recipe_comments.py
 frontend/app/lib/api/types/analytics.ts |  2 +-
 frontend/app/lib/api/types/household.ts |  2 ++
 frontend/app/lib/api/types/meal-plan.ts | 27 +++++++++++++++++++--------
 frontend/app/lib/api/types/recipe.ts    | 24 ++++++++++++++++++++++++
 4 files changed, 46 insertions(+), 9 deletions(-)
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
 M tests/utils/api_routes/__init__.py
````
</details>

**25. Bash** 
````
cd /work/mealie; git diff frontend/app/lib/api/types tests/utils
````
<details><summary>result, 4469 chars</summary>

````
diff --git a/frontend/app/lib/api/types/analytics.ts b/frontend/app/lib/api/types/analytics.ts
index 43cb236..f0eb9d4 100644
--- a/frontend/app/lib/api/types/analytics.ts
+++ b/frontend/app/lib/api/types/analytics.ts
@@ -1,5 +1,5 @@
 /* tslint:disable */
-
+/* eslint-disable */
 /**
 /* This file was automatically generated from pydantic models by running pydantic2ts.
 /* Do not modify it by hand - just update the pydantic models and then re-run the script
diff --git a/frontend/app/lib/api/types/household.ts b/frontend/app/lib/api/types/household.ts
index 3b40020..114bdb1 100644
--- a/frontend/app/lib/api/types/household.ts
+++ b/frontend/app/lib/api/types/household.ts
@@ -513,6 +513,8 @@ export interface RecipeCommentOut {
   updatedAt: string;
   userId: string;
   user: RecipeCommentUser;
+  parentId: string | null;
+  editedAt: string | null;
 }
 export interface RecipeCommentUser {
   id: string;
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 6272589..f386d89 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -5,6 +5,7 @@
 /* Do not modify it by hand - just update the pydantic models and then re-run the script
 */
 
+export type PlanEntryCopyMode = "append" | "replace" | "skip";
 export type PlanEntryType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert";
 export type PlanRulesDay = "monday" | "tuesday" | "wednesday" | "thursday" | "friday" | "saturday" | "sunday" | "unset";
 export type PlanRulesType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert" | "unset";
@@ -16,14 +17,15 @@ export interface MealPlanICalTokenOut {
   householdId: string;
   mealplanIcalToken: string | null;
 }
-export interface PlanEntryCreate {
-  date: string;
-  endDate?: string | null;
-  entryType?: PlanEntryType;
-  title?: string;
-  text?: string;
-  recipeId?: string | null;
-  recipeScale?: number;
+export interface PlanEntryCopyCreate {
+  startDate: string;
+  endDate: string;
+  targetStartDate: string;
+  mode?: PlanEntryCopyMode;
+}
+export interface PlanEntryCopyOut {
+  created: PlanEntryOut[];
+  skippedDays: string[];
 }
 export interface PlanEntryOut {
   date: string;
@@ -91,6 +93,15 @@ export interface ToolOut {
   recipeCount: number;
   householdsWithTool: string[];
 }
+export interface PlanEntryCreate {
+  date: string;
+  endDate?: string | null;
+  entryType?: PlanEntryType;
+  title?: string;
+  t
... [1969 more characters]
````
</details>

**26. Bash** 
````
cd /work/mealie; git checkout -q frontend/app/lib/api/types/analytics.ts frontend/app/lib/api/types/meal-plan.ts; rm -rf /tmp/schema.bak
cat > tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py <<'EOF'
from datetime import timedelta
from uuid import UUID

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select, update

from mealie.db.db_setup import session_context
from mealie.db.fixes.fix_migration_data import fix_dangling_refs
from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.recipe.comment import RecipeComment
from mealie.db.models.server.idempotency import IdempotencyKeyModel
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


@pytest.fixture()
def recipe(api_client: TestClient, unique_user: TestUser) -> dict:
    response = api_client.post(api_routes.recipes, json={"name": random_string(20)}, headers=unique_user.token)
    assert response.status_code == 201
    return api_client.get(api_routes.recipes_slug(response.json()), headers=unique_user.token).json()


def comment_on(api_client: TestClient, recipe: dict, user: TestUser) -> dict:
    data = {"recipeId": recipe["id"], "text": random_string()}
    response = api_client.post(api_routes.comments, json=data, headers=user.token)
    assert response.status_code == 201
    return response.json()


def answer(api_client: TestClient, comment: dict, user: TestUser, text: str = "answer", key: str | None = None):
    headers = user.token if key is None else {**user.token, "Idempotency-Key": key}
    url = api_routes.comments_item_id_replies(comment["id"])
    return api_client.post(url, json={"text": text}, headers=headers)


def threads(api_client: TestClient, recipe: dict, user: TestUser) -> list[dict]:
    response = api_client.get(api_routes.recipes_slug_comments(recipe["slug"]), headers=user.token)
    assert response.status_code == 200
    return response.json()


def set_privacy(user: TestUser, private: bool) -> None:
    household = user.repos.households.get_one(user.household_id)
    assert household and household.preferences
    household.preferences.private_household = private
    user.repos.household_preferences.update(household.id, household.preferences)


def test_answer_a_comment(api_client: TestClient, recipe: dict, unique_user: TestUser):
    comment = comment_on(api_client, recipe, unique_user)

    response = answer(api_client, comment, unique_user, "  thanks  ")
    assert response.status_code == 201
    reply = response.json()
    assert reply["parentId"] == comment["id"]
    assert reply["recipeId"] == recipe["id"]
    assert reply["text"] == "thanks"
    assert reply["userId"] == str(unique_user.user_id)
    assert reply["user"]["fullName"] == unique_user.full_name
    assert reply["editedAt"] is None
    assert reply["createdAt"].endswith(("Z", "+00:00"))


def test_answer_to_an_answer_stays_on_one_level(api_
... [10050 more characters]
````
<details><summary>result, 5313 chars</summary>

````
130:households_self = "/api/households/self"
206:shared_recipes = "/api/shared/recipes"
277:def admin_users_item_id(item_id):
367:def explore_groups_group_slug_recipes_recipe_slug(group_slug, recipe_slug):
562:def recipes_shared_token_id(token_id):
567:def recipes_shared_token_id_zip(token_id):
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2026-12-29T14:50:04: Running new model migration (migrate_recipe_last_made_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2026-12-29T14:50:04: Running new model migration (migrate_foods_on_hand_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2026-12-29T14:50:04: Running new model migration (migrate_tools_on_hand_to_household)
[INFO|migration|L611] 2026-12-29T14:50:04: Running upgrade b9e516e2d3b3 -> 7cf3054cbbcc, remove instructions index
[INFO|migration|L611] 2026-12-29T14:50:04: Running upgrade 7cf3054cbbcc -> d7b3ce6fa31a, empty migration to fix food flag data
[INFO|migration|L611] 2026-12-29T14:50:04: Running upgrade d7b3ce6fa31a -> e6bb583aac2d, 'Add label notifier CRUD bools'
[INFO|migration|L611] 2026-12-29T14:50:04: Running upgrade e6bb583aac2d -> 1d9a002d7234, 'Add referenced_recipe to ingredients'
[INFO|migration|L611] 2026-12-29T14:50:04: Running upgrade 1d9a002d7234 -> a39c7f1826e3, add unit standardization fields
[INFO|migration|L611] 2026-12-29T14:50:04: Running upgrade a39c7f1826e3 -> cdc93edaf73d, 'Add mealplan updated and deleted to group notifier options'
[INFO|migration|L611] 2026-12-29T14:50:05: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2026-12-29T14:50:05: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-29T14:50:05: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-29T14:50:05: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T14:50:05: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-29T14:50:05: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-29T14:50:05: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-29T14:50:05: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026
... [2813 more characters]
````
</details>

**27. Bash** 
````
cd /work/mealie; uv run --frozen pytest -n 3 tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py tests/integration_tests/user_recipe_tests/test_recipe_comments.py -q -p no:logging 2>&1 | grep -E "^(FAILED|ERROR|E )|passed|failed" | head -40
````
<details><summary>result, 1953 chars</summary>

````
E       AssertionError: assert 403 == 201
E        +  where 403 = <Response [403 Forbidden]>.status_code
E        +    where <Response [403 Forbidden]> = answer(<starlette.testclient.TestClient object at 0x7fc3f8661550>, {'id': '7e83305e-dd42-460e-b084-84a3e9af2ae5', 'recipeId': '6383c7a7-d5ee-41a4-ab0d-4c079bc828ce', 'text': 'olz7kyy1t4', 'createdAt': '2026-12-29T14:51:08.991763Z', ...}, TestUser(email='weol83bbal@fake.com', user_id=UUID('cc0007ed-ead9-46f6-8578-3f55f241c3f5'), username='z5fxxv7oul', ful...tLVs4QYftno43jx7ffWN9GL7NHUizVZYqc'}, repos=<mealie.repos.repository_factory.AllRepositories object at 0x7fc3f7399190>), ' xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx...xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx ')
E       AssertionError: assert 422 == 404
E        +  where 422 = <Response [422 Unprocessable Content]>.status_code
E        +    where <Response [422 Unprocessable Content]> = answer(<starlette.testclient.TestClient object at 0x7fc3f8661550>, {'id': '00000000-0000-0000-0000-000000000000'}, TestUser(email='weol83bbal@fake.com', user_id=UUID('cc0007ed-ead9-46f6-8578-3f55f241c3f5'), username='z5fxxv7oul', ful...tLVs4QYftno43jx7ffWN9GL7NHUizVZYqc'}, repos=<mealie.repos.repository_factory.AllRepositories object at 0x7fc3f7399190>))
E       KeyError: 'id'
E       KeyError: 'id'
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py::test_answer_text_is_checked[text2]
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py::test_missing_or_foreign_comment_is_404
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py::test_answers_stay_when_their_comment_is_deleted
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py::test_answers_of_others_stay_when_a_user_is_deleted
````
</details>

**28. Bash** 
````
cd /work/mealie; sed -i 's/missing = {"id": "00000000-0000-0000-0000-000000000000"}/missing = {"id": str(uuid4())}/; s/^from uuid import UUID$/from uuid import UUID, uuid4/' tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py; uv run --frozen pytest -n 3 tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py -q -p no:logging 2>&1 | grep -E "^(FAILED|ERROR|E )|passed|failed|^>|^test|^____|comment_replies.py:[0-9]" | cut -c1-200 | head -60
````
<details><summary>result, 4320 chars</summary>

````
______________________ test_answer_text_is_checked[text2] ______________________
>       assert answer(api_client, comment, unique_user, f" {'x' * 2000} ").status_code == 201
E       AssertionError: assert 403 == 201
E        +  where 403 = <Response [403 Forbidden]>.status_code
E        +    where <Response [403 Forbidden]> = answer(<starlette.testclient.TestClient object at 0x7f0a9ce79550>, {'id': 'c81eaa25-f904-4dfb-9cdd-165c876f77de', 'recipeId': '911d5a3d-f6f7-4539-865e-
tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py:83: AssertionError
________________________ test_answer_text_is_checked[] _________________________
>       assert answer(api_client, comment, unique_user, f" {'x' * 2000} ").status_code == 201
E       AssertionError: assert 403 == 201
E        +  where 403 = <Response [403 Forbidden]>.status_code
E        +    where <Response [403 Forbidden]> = answer(<starlette.testclient.TestClient object at 0x7fbf4612d550>, {'id': '7c0ebf03-7ea5-41a4-8811-579e8e5fc4c5', 'recipeId': '7d3e2882-d2e5-468a-88aa-
tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py:83: AssertionError
______________________ test_answer_text_is_checked[ \n ] _______________________
>       assert answer(api_client, comment, unique_user, f" {'x' * 2000} ").status_code == 201
E       AssertionError: assert 403 == 201
E        +  where 403 = <Response [403 Forbidden]>.status_code
E        +    where <Response [403 Forbidden]> = answer(<starlette.testclient.TestClient object at 0x7fbf4612d550>, {'id': '31a1481b-2e8c-4f96-b402-a448afbfb067', 'recipeId': '825a5d6b-dae9-4610-89c0-
tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py:83: AssertionError
___________________ test_answer_from_another_household[True] ___________________
>       assert answer(api_client, comment, unique_user).status_code == 201
E       AssertionError: assert 403 == 201
E        +  where 403 = <Response [403 Forbidden]>.status_code
E        +    where <Response [403 Forbidden]> = answer(<starlette.testclient.TestClient object at 0x7f0a9ce79550>, {'id': 'ee853a76-27a7-4ad6-a0c1-6885031781f7', 'recipeId': 'd4f94315-63df-4073-87f2-
tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py:108: AssertionError
_______________________ test_change_and_delete_an_answer _______________________
>       url = api_routes.comments_item_id(reply["id"])
E       KeyError: 'id'
tests/integration_tests/user_recipe_tests/test_recipe_comment_repli
... [1820 more characters]
````
</details>

The 403s come from the test setup: the random registration sometimes switches comments off for new recipes. I'll pin the setting in the fixture.


**29. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
p="tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py"; s=open(p).read()
old='''    return api_client.get(api_routes.recipes_slug(response.json()), headers=unique_user.token).json()
'''
new='''    url = api_routes.recipes_slug(response.json())
    # The household of a random registration may switch comments off for new recipes
    settings = api_client.get(url, headers=unique_user.token).json()["settings"]
    data = {"settings": {**settings, "disableComments": False}}
    response = api_client.patch(url, json=data, headers=unique_user.token)
    assert response.status_code == 200
    return response.json()
'''
assert old in s; open(p,"w").write(s.replace(old,new))
EOF
for i in 1 2; do uv run --frozen pytest -n 3 tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py tests/integration_tests/user_recipe_tests/test_recipe_comments.py -q -p no:logging 2>&1 | grep -E "^(FAILED|ERROR|E )|passed|failed|^>|comment_replies.py:[0-9]" | cut -c1-200 | head -40; done
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**30. Bash** 
````
cd /work/mealie; uv run --frozen pytest -n 3 tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py tests/integration_tests/user_recipe_tests/test_recipe_comments.py -p no:logging > /tmp/t.log 2>&1; echo $?; tail -c 1500 /tmp/t.log; grep -E "passed|failed|Error" /tmp/t.log | tail
````
<details><summary>result, 1521 chars</summary>

````
0
 not exist
[INFO|migration|L611] 2026-12-29T14:53:19: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T14:53:19: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-29T14:53:19: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-29T14:53:19: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-29T14:53:19: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-29T14:53:19: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T14:53:19: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T14:53:19: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T14:53:19: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T14:53:19: Running upgrade a136609cde0f -> b7d41c9e2f60, add comment replies and idempotency keys
[INFO|init_db|L134] 2026-12-29T14:53:19: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T14:53:19: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T14:53:19: Generating Default User
26 passed in 26.68s
````
</details>

**31. Bash** 
````
cd /work/mealie; cp mealie/db/db_setup.py /tmp/db_setup.orig; grep -n 'PRAGMA synchronous=OFF' mealie/db/db_setup.py; sed -i 's/^\(\s*\)cursor.execute("PRAGMA synchronous=OFF")/&\n\1cursor.execute("PRAGMA foreign_keys=ON")/' mealie/db/db_setup.py; uv run --frozen pytest -n 3 tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py -p no:logging > /tmp/t.log 2>&1; grep -E "^FAILED|^ERROR|passed|failed|IntegrityError" /tmp/t.log | cut -c1-250 | tail -12; cp /tmp/db_setup.orig mealie/db/db_setup.py; git status --short mealie/db/db_setup.py
````

**32. Bash** 
````
cd /work/mealie; uv run --frozen pytest -n 3 tests/unit_tests tests/integration_tests/user_recipe_tests tests/integration_tests/public_explorer_tests tests/integration_tests/admin_tests tests/integration_tests/user_tests -p no:logging > /tmp/t.log 2>&1; echo $?; grep -E "^FAILED|^ERROR|passed in|passed,|failed" /tmp/t.log | cut -c1-200 | tail -15; uv run --frozen mypy mealie 2>&1 | tail -8; uv run --frozen ruff check . 2>&1 | tail -3; uv run --frozen ruff format --check . | tail -3
````
<details><summary>result, 67 chars</summary>

````
42:    cursor.execute("PRAGMA synchronous=OFF")
16 passed in 18.63s
````
</details>
<details><summary>result, 3012 chars</summary>

````
1
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient6]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient7]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient8]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient9]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 teaspoon chopped fresh or dried rosemary-2 teaspoon fresh rosemary or dried rosemary chopp
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoon)-153 gram 00 flour (1 cup, 1 tablespoon)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams all-purpose flour (1 cup plus 1 tablespoon and 2 teaspoons)-153 gram all-purpose f
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 cups chicken broth or beef broth-2 cup chicken broth or beef broth]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 tablespoons (30ml) vegetable oil-2 tablespoon vegetable oil (30 ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[1 cup fresh basil or 2 tablespoons dried basil-1 cup fresh basil or 2 tablespoons dried basi
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[3 tablespoons (42g) water, at room temperature-expected_extra_amounts
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[1 cup plus 2 tablespoons (134g) King Arthur Unbleached Bread Flour-ex
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence[2 tbsp apple cider vinegar (30ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence[2 cups water (480ml)]
20 failed, 3400 passed, 17 skipped, 2 errors in 115.45s (0:01:55)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` inst
... [512 more characters]
````
</details>

**33. Bash** 
````
cd /work/mealie; sed -i 's/    def limit_length(value: str) -> str:/    def limit_length(cls, value: str) -> str:/' mealie/schema/recipe/recipe_comments.py; uv run --frozen mypy mealie 2>&1 | tail -2; grep -E "^FAILED|^ERROR" /tmp/t.log | sed 's/\[.*//; s/ - .*//' | sort | uniq -c; grep -E "^FAILED|^ERROR" /tmp/t.log | sed 's/ - .*//' | sed 's/^[A-Z]* //' | grep -v test_nlp_parser | cut -c1-200
grep -E "^(FAILED|ERROR)" /tmp/t.log | sort > /tmp/after.txt
git stash -u -q && uv run --frozen pytest -n 3 tests/unit_tests tests/integration_tests/user_recipe_tests tests/integration_tests/public_explorer_tests tests/integration_tests/admin_tests tests/integration_tests/user_tests -p no:logging > /tmp/base.log 2>&1; git stash pop -q; grep -E "passed in|passed,|failed" /tmp/base.log | tail -1; grep -E "^(FAILED|ERROR)" /tmp/base.log | sort > /tmp/base.txt; echo DIFF; diff <(sed 's/ - .*//' /tmp/base.txt | sort) <(sed 's/ - .*//' /tmp/after.txt | sort); git status --short
````
<details><summary>result, 2080 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 494 source files
      1 ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
      1 ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
     10 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser
      2 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence
      6 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text
      2 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions
tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
20 failed, 3384 passed, 17 skipped, 2 errors in 62.94s (0:01:02)
DIFF
 M frontend/app/lib/api/types/household.ts
 M frontend/app/lib/api/types/recipe.ts
 M mealie/db/fixes/fix_migration_data.py
 M mealie/db/models/recipe/comment.py
 M mealie/db/models/server/__init__.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/routes/comments/__init__.py
 M mealie/routes/explore/controller_public_recipes.py
 M mealie/routes/recipe/comments.py
 M mealie/routes/recipe/shared_routes.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/recipe.py
 M mealie/schema/recipe/recipe_comments.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-29-00.00.00_b7d41c9e2f60_add_comment_replies.py
?? mealie/db/models/server/idempotency.py
?? mealie/repos/repository_comments.py
?? mealie/services/recipe/recipe_comment_service.py
?? tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py
````
</details>

The failures are identical with and without my change. Next: checking that the migration matches the models and can be rolled back.


**34. Bash** 
````
cd /work/mealie; rm -rf /tmp/mig && mkdir /tmp/mig; cat > /tmp/mig/check.py <<'EOF'
import mealie.db.init_db as init_db
from alembic import command
from alembic.autogenerate import compare_metadata
from alembic.config import Config
from alembic.migration import MigrationContext
from mealie.db.db_setup import engine
from mealie.db.models._model_base import SqlAlchemyBase
import mealie.db.models._all_models  # noqa
cfg = Config("mealie/alembic/alembic.ini")
command.upgrade(cfg, "head")
with engine.connect() as c:
    diff = compare_metadata(MigrationContext.configure(c), SqlAlchemyBase.metadata)
    print("DIFF", [d for d in diff if "idempotency" in str(d) or "recipe_comments" in str(d)])
command.downgrade(cfg, "a136609cde0f")
command.upgrade(cfg, "head")
print("roundtrip ok")
EOF
TESTING=false PRODUCTION=false DATA_DIR=/tmp/mig PYTHONPATH=. uv run --frozen python /tmp/mig/check.py 2>&1 | grep -E "DIFF|roundtrip|Error|error" | head; git status --short | grep -v "^ M" 
````
<details><summary>result, 312 chars</summary>

````
DIFF []
roundtrip ok
?? mealie/alembic/versions/2026-12-29-00.00.00_b7d41c9e2f60_add_comment_replies.py
?? mealie/db/models/server/idempotency.py
?? mealie/repos/repository_comments.py
?? mealie/services/recipe/recipe_comment_service.py
?? tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py
````
</details>

Now the product record: new entries for answering, plus corrections to the entries this change makes untrue.


**35. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
p="tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py"; s=open(p).read()
old='''    url = api_routes.comments_item_id(missing["id"])
'''
new='''    foreign = api_routes.comments_item_id(comment["id"])
    data = {"id": comment["id"], "text": "new"}
    assert api_client.put(foreign, json=data, headers=g2_user.token).status_code == 404
    assert api_client.delete(foreign, headers=g2_user.token).status_code == 404

    url = api_routes.comments_item_id(missing["id"])
'''
assert old in s; open(p,"w").write(s.replace(old,new))

T="../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py"
def t(*names): return ", ".join(f"[{n}]({T})" for n in names)

def sub(f, old, new):
    s=open(f).read(); assert old in s, (f, old); open(f,"w").write(s.replace(old,new,1))

def add_tests(f, heading, *names):
    """append test links to the entry under `heading`"""
    lines=open(f).read().split("\n")
    i=lines.index(heading)
    j=i+1
    while j<len(lines) and not lines[j].startswith("#"): j+=1
    block=lines[i:j]
    for k,l in enumerate(block):
        if l.startswith("Tests: "):
            if l.startswith("Tests: none"): block[k]="Tests: "+t(*names)
            else: block[k]=l+", "+t(*names)
            break
    else:
        while block and not block[-1]: block.pop()
        block+=["", "Tests: "+t(*names), ""]
    lines[i:j]=block
    open(f,"w").write("\n".join(lines))

w="docs/product/what-people-add-to-recipes-and-share-lin.md"
add_tests(w,"## Comments and timeline events are changed only by their author or an admin","test_change_and_delete_an_answer")
add_tests(w,"## Deleting never takes along what somebody else wrote","test_answers_stay_when_their_comment_is_deleted","test_answers_of_others_stay_when_a_user_is_deleted","test_data_fix_keeps_answers_without_comment","test_recipe_with_answers_can_be_deleted")
add_tests(w,"## Conversations have one level","test_answer_to_an_answer_stays_on_one_level")
sub(w,"The text of a comment and the subject and message of a timeline event have no maximum length in the API.","The text of a comment and the subject and message of a timeline event have no maximum length in the API. An answer to a comment is the exception: it has at most 2000 characters.")
add_tests(w,"## No length limit on texts","test_answer_text_is_checked")
sub(w,"Reading, changing or deleting a timeline event or share link of another group answers 404, exactly like one that does not exist, and so does reading such a comment.","Reading, changing or deleting a comment, timeline event or share link of another group answers 404, exactly like one that does not exist, and so does answering such a comment.")
add_tests(w,"## Another group's things look missing","test_missing_or_foreign_comment_is_404")
sub(w,"A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link.","A signed-in user cannot add to anoth
... [4613 more characters]
````
<details><summary>result, 2630 chars</summary>

````
 docs/product/households.md                         |  2 +
 .../product/public-access-and-the-group-s-pages.md |  6 ++-
 docs/product/recipes.md                            |  2 +
 docs/product/shopping-lists.md                     |  2 +
 .../what-people-add-to-recipes-and-share-lin.md    | 50 +++++++++++++++++++---
 5 files changed, 54 insertions(+), 8 deletions(-)
diff --git a/docs/product/households.md b/docs/product/households.md
index 67d44cd..66b4dd1 100644
--- a/docs/product/households.md
+++ b/docs/product/households.md
@@ -33,6 +33,8 @@ What belongs to a private household (preference privateHousehold) can't be used
 
 Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Shopping lists](shopping-lists.md).
 
+Tests: [test_answer_from_another_household](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py)
+
 ## Members change and remove what they entered themselves
 
 In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything. Otherwise the answer is 403. Shopping list items are the exception, there everybody may do everything.
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 5faa071..137e199 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -118,6 +118,8 @@ Every further POST that adds something or raises an amount accepts an Idempotenc
 
 Applies to: the whole product.
 
+Tests: [test_repeated_answer_is_added_once](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py)
+
 ## A call for several things does all or nothing
 
 Every further call that changes or deletes several things named by id answers 404 and changes nothing if one of them doesn't exist or is outside the requester's scope; the older bulk deletion of items ignores such ids. Half-done changes had to be found and repaired by hand.
0
[INFO|init_users|L62] 2026-12-29T14:58:13: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
798 files already formatted
warning: The `UV_NATIVE_TLS` environment variable 
... [130 more characters]
````
</details>

**36. Bash** 
````
cd /work/mealie; grep -n -A4 "def recipes(self)" mealie/repos/repository_factory.py
````
<details><summary>result, 222 chars</summary>

````
289:    def recipes(self) -> RepositoryRecipes:
290-        return RepositoryRecipes(
291-            self.session, PK_SLUG, RecipeModel, RecipeOut, group_id=self.group_id, household_id=self.household_id
292-        )
293-
````
</details>

**37. Bash** 
````
cd /work/mealie; mkdir -p /work/handoff; cat >> /work/handoff/worklog.md <<'EOF'
# Work log: answering comments

- **TS type generation (major).** Tried `dev/code-generation/main.py`. `json2ts` is not on PATH, and the final `pnpm lint --fix` fails because frontend dependencies are not installed. The script stops there, so later generators do not run. Wanted one command that works. Used a `json2ts` already in the pnpm cache and ran the other generators separately. The TS files did not get the ESLint pass.
- **Unrelated generator output (minor).** Codegen reordered `__all__` in the `mealie/schema/*/__init__.py` files and changed `types/meal-plan.ts` and `types/analytics.ts`. I reverted these. In `schema/recipe/__init__.py` I added the three new names by hand.
- **Codegen environment (minor).** The `routes` generator failed with `PRODUCTION Field required`. Set `PRODUCTION=false`.
- **Random test users (minor).** New tests got 403 on some workers only: the registration factory sometimes switches comments off for new recipes. The recipe fixture now sets `disableComments: false`.
- **Failures before my change (minor).** 20 failed and 2 errors (NLP parser, two OIDC tests), the same list with and without my change.
- **No Idempotency-Key support (major).** A product rule requires it for every new POST that adds something, but nothing in the code had it. Built a table and lookup, used by the answer call only.
- **Guess: private households (major).** "Additions reach across households" conflicts with "a private household keeps its things". The second one applies to new calls, so other households get 404 when they answer on a private household's recipe.
- **Guess: deleted comment (major).** Its answers become comments of their own. They stay hidden from public pages and share links.
- **Guess: recipe's embedded comments (minor).** Signed-in `GET /api/recipes/{slug}` still lists answers among the comments, so the web app (not changed) shows them.
EOF
git add -A; git commit -qm "feat: answer comments on recipes

Add POST /api/comments/{id}/replies. GET /api/recipes/{slug}/comments returns each comment with its replies.

- Conversations have one level.
- Answers stay when their comment is deleted.
- Public pages and share links do not show answers.
- The call accepts an Idempotency-Key header.
- Comments now have editedAt and parentId.
- A missing comment on PUT and DELETE gives 404.
- Members of other households can read the comment list.
````
<details><summary>result, 193 chars</summary>

````
 .../test_recipe_comment_replies.py                 | 275 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   5 +
 26 files changed, 684 insertions(+), 27 deletions(-)
````
</details>

Answering comments now works in the backend, and it's committed as one commit with the product record updated to match.

**What you asked for**
- `POST /api/comments/{id}/replies` answers 201 with the new answer, including `parentId`. A missing comment gives 404.
- `GET /api/recipes/{slug}/comments` returns each comment with its `replies`, oldest first.
- Answers are changed and deleted with the same `PUT` and `DELETE` calls, by the same people.

**Added because the product rules require it**
- Answering an answer puts it under the original comment (one level only).
- Answers are limited to 2000 characters, also when edited.
- Recipes with comments switched off refuse answers with 403.
- Answers never appear on public recipe pages or share links.
- The call accepts an `Idempotency-Key` header, so a repeated request adds only once. Nothing in the code supported this yet, so there is a new table for it.

**Decisions for you to check**
- **Private households:** members of other households get 404 when answering on a private household's recipe, although they can still comment there with the older call. Two rules conflict here, and I followed the privacy one.
- **Deleting an answered comment:** the answers stay and become ordinary comments, but remain hidden from public pages. This also applies when a user account is deleted.
- **Web app:** it isn't changed, so signed-in members see answers as ordinary comments on the recipe page.
- **Response fields:** answers show the author as `user`, like comments do. All comments now have `parentId` and `editedAt`.
- **Retry storage:** a saved first answer can keep a deleted answer's text in the database for 24 hours or longer, until a later request with a key clears it.

**Two existing bugs I fixed on the way**
- `PUT` or `DELETE` on a missing comment now gives 404 instead of crashing.
- Members of other households can now load a recipe's comment list, which the old household-limited lookup prevented.

**Checks**
- **Comment tests:** all 26 pass (16 new, 10 existing), and the 16 new ones had also passed with SQLite foreign keys switched on.
- **Broader run** (unit, recipe, public, admin and user tests): 3400 passed, 20 failed and 2 errored. The same tests fail without my change (ingredient parser and two sign-in tests).
- **Lint and types:** `ruff check`, `ruff format --check` and `mypy` are clean.
- **Migration:** on SQLite it matches the models, and downgrade and upgrade both work.
- **Not run:** PostgreSQL, and the frontend lint and type check (dependencies aren't installed). The regenerated TypeScript types therefore didn't get the ESLint pass.

The work log is in `/work/handoff/worklog.md`.
