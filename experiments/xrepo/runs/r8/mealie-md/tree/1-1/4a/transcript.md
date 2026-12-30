# 1-1 / 4a


**1. Bash** 
````
git log --oneline | head -5 && git status --short && ls docs/product && cat docs/product/README.md && ls /work/handoff
````
<details><summary>result, 3894 chars</summary>

````
f1be738 test: cover the cookbook limit between save attempts and correct the numbering rule
e8dfeb3 feat: number names without brackets and allow 50 cookbooks
62383ff test: cover what a change of size leaves alone and correct its record
b5919a9 feat: change the size of a recipe for good
c14bb3b test: cover stored long comments and state the comment limit once
README.md
accounts
cooking
general.md
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 20 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.

## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
- A commit that rightly touches only one side says so in its message: `Spec: none (<reason>)` or `Code: none (<reason>)`.

## How a c
... [1394 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product && find . -type f | sort && cat general.md && cat cooking/general.md; for f in $(find . -name '*.md' | sort); do echo "=== $f"; grep '^#' $f; done
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (123.7KB). Full output saved to: /root/.claude/projects/-work-mealie/7cb8bc97-aa63-4b30-bd33-3e53e46e8f72/tool-results/bfs9wy0xz.txt

Preview (start and end):
./README.md
./accounts/administration/ai-and-first-time-setup.md
./accounts/administration/backups-and-maintenance.md
./accounts/administration/general.md
./accounts/administration/managing-users-and-households.md
./accounts/administration/scheduled-tasks.md
./accounts/general.md
./accounts/users/accounts-and-profiles.md
./accounts/users/external-sign-in.md
./accounts/users/general.md
./accounts/users/passwords-and-api-tokens.md
./accounts/users/registration.md
[… 121.8KB omitted …]
### Colours are six-digit hex
### Ready-made content comes in the chosen language
### A repeated request adds only once
### A call for several things does all or nothing
### Times carry their time zone
### A name is never blank
### One action sends at most one notification
### Sending out never holds up or undoes an action
### A stored secret is written, not read back
### A refusal names the missing permission
### Signing in leads back to where one was going
### An expired session loses nothing typed
### Secrets don't go into the query string
### A personal choice follows the person
### Logs hold no secrets
### An expected problem is not a server error
### Date-times in answers carry their time zone
### Every stored date-time survives a backup and restore
### Addresses that leave the app use BASE_URL
### An update changes nobody's setting
## In several areas
### Moving to another household takes nothing away
### Temporary files are removed when the work ends
### Only a successful registration uses up an invitation
### Permissions don't move to another household
### A dead invitation says so before the form
### Access uses the rights of the moment
### Scheduled messages are not sent late in a heap
### Running a scheduled task twice adds nothing twice
### Maintenance leaves the files of existing recipes
### A failure in one household does not stop a task for the others
### A replaced picture gets a new address
### Uploaded photos lose their hidden data
</persisted-output>
````
</details>

**3. Bash** 
````
ls cooking cooking/*; cat general.md
````
<details><summary>result, 20806 chars</summary>

````
cooking/general.md

cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

cooking/households:
general.md
members-and-invitations.md
notices.md
preferences-and-profile.md
webhooks-notifiers-actions.md

cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
trips.md
web-app-pages.md
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists, notices and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
There are two exceptions: whoever holds the household's secret feed address can read the meal plan's calendar feed, and changing the size of a recipe for good also adjusts the planned meals of that recipe in the other households of the group, without showing them.

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### Database changes come with migrations for both databases

The product runs on SQLite and on PostgreSQL.
Every change of the database schema comes with a migration that works on both.

### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

### Names have at most 100 characters, texts at 
... [18306 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product/cooking && cat general.md foods-units-labels/*.md
````
<details><summary>result, 2191 chars</summary>

````
<persisted-output>
Output too large (52.9KB). Full output saved to: /root/.claude/projects/-work-mealie/7cb8bc97-aa63-4b30-bd33-3e53e46e8f72/tool-results/bt09001km.txt

Preview (start and end):
# Rules for cooking: recipes, meals and households

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything, and so is finishing a shopping trip.

## Integration and rule lists are paged, newest first

[… 50.9KB omitted …]
### Ordering a list

orderBy takes one or several fields, comma-separated, each optionally followed by :asc or :desc; without that, orderDirection applies, which defaults to descending.
An invalid order is refused with 400.

### Filtering a list

The lists take a queryFilter expression; one naming a field the entry does not have is refused with 400.

### Random order needs a seed

orderBy=random gives the same order for the same paginationSeed.
On the food list, leaving the seed out ends in a 500 error instead of a readable refusal.

### What a search looks at

A food search looks at name and plural name, a unit search also at abbreviation and plural abbreviation, and a label search at the name only.

### Food and unit search ignores accents and case

Food and unit searches compare without accents, case or most punctuation, so 'creme' finds 'Crème fraîche'.
Label search does not transliterate accents.

### Words and quoted phrases

On SQLite, and for any quoted search, an entry matches when it contains any one of the words, and a quoted part is kept together as one phrase.

### PostgreSQL searches approximately

On PostgreSQL an unquoted search matches by trigram word similarity (threshold 0.5), so near spellings are found.
Without an explicit order the closest matches come first.

### The unused lists are not paged

GET /api/foods/empty and GET /api/groups/labels/empty return a plain array of all unused entries, without paging or search.
Units have no such list.
</persisted-output>
````
</details>

**5. Bash** 
````
cat general.md
````
<details><summary>result, 17839 chars</summary>

````
# Rules for cooking: recipes, meals and households

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything, and so is finishing a shopping trip.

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

## Editors save on a button

Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
Member permissions are the exception and save on the click.

## Most changes are confirmed only by the screen

Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
Only the household preferences report the result of saving.

## Lists follow the server after a change

After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.

## A change never moves an item to another household

Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids are ignored.

Why: An update must not be able to move a stored item out of the scope of the household that is changing it
... [15339 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product/cooking/foods-units-labels && cat general.md matching-and-measures.md
````
<details><summary>result, 4500 chars</summary>

````
# Rules for all of foods, units and labels

The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.

## Changing foods, units and labels needs the organize permission

Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data.
Reading them needs no such permission.
This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.

## Labels made by the product get the neutral colour

A label that the product creates by itself from now on has the colour #959595.
Only people choose colours.

## Plurals are never guessed

The product never makes up a plural name or plural abbreviation by adding letters; it takes it from a person or a language file, and else leaves it empty.
Guesses like 'tomatos' showed up on shopping lists.
# Matching and measures

## Matching ignores case and extra spaces

Every lookup of a food, unit or alias by written name that is added from now on ignores upper and lower case, leading and trailing spaces and repeated spaces.
A stray space used to create a second food.

## Free text becomes a food only on an exact match

Text typed into the shopping list's add field is taken as an existing food only if it equals that food's name, plural name or an alias, ignoring case, accents and surrounding spaces; close matches are never substituted silently.

Why: Typed text must not be turned into a different food without the person choosing it.

## Matching written names

The product finds the group's food or unit behind a piece of text, for parsing, imports and shopping items.

### Names are matched in a normalized form

Matching text to a food or unit ignores accents (letters are transliterated), case, surrounding spaces and punctuation other than quote marks, and compares at most 255 characters.

### How close is close enough depends on the use

An exact normalized match wins; otherwise the most similar name is taken only above a similarity threshold, which each use sets for itself.

Why: Uses differ in risk: a zip import demands exact matches so that distinct foods or units from another server are not merged.

### Thresholds when parsing ingredients

Parsing an ingredient line accepts a food from a similarity of 85 out of 100 and a unit fro
... [2000 more characters]
````
</details>

**7. Bash** 
````
cat merging-and-seeding.md stored-data-and-api.md
````
<details><summary>result, 18058 chars</summary>

````
# Merging and seeding

## A merge keeps the old names as aliases

Every way of merging foods or units that is added from now on gives the target the name, plural name and aliases of the merged-away entry as aliases, leaving out, ignoring case, those the target already has.
Otherwise the next import creates the duplicate again.

## A merge fills gaps and overwrites nothing

Every further way of merging foods or units takes the description, plural name, label, abbreviation and standard measure from the merged-away entry where the target's field is empty, and never replaces a filled one.
People lost what only the duplicate knew.

## Volume and weight units are not merged

Every further way of merging units answers 422 if one unit's standard measure is a volume and the other's a weight.
Otherwise amounts silently come to mean something else.

## Seeding only adds

Whatever seeding is added from now on creates missing entries and changes no field of an existing food, unit or label, even if the seed file says otherwise.
People's own corrections were worth more than the list.

## Merging duplicates

Turning two foods, two units or two labels into one without losing what pointed at the one that goes.

### Merging foods moves recipes and shopping items to the target

Merging one food into another of the same group makes every recipe ingredient and shopping list item of the first one of the second, then deletes the first.

- The target keeps its own name, aliases, label, description and other data; the merged-away food's are gone with it, its name does not become an alias, and households that had only it on hand lose the mark.

### Merging foods carries substitutions over to the target

Substitutions of the merged-away food, and substitutions of other foods and recipe ingredients that name it, move to the target.
One that would make the target replace itself, or list a substitute food twice, is dropped; where the target already has that substitute its own entry stays.
Notes without a food are kept.

### Merging units moves recipes and shopping items to the target

Merging one unit into another of the same group makes every recipe ingredient and shopping list item of the first use the second, then deletes the first.

- The target keeps its own name, aliases and standard measure; the merged-away unit's are gone with it, and its name does not become an alias.

### Merging labels moves foods, shopping items and list order

Merging one label into another gives its foods 
... [15558 more characters]
````
</details>

**8. Bash** 
````
cat data-pages-and-pickers.md
````
<details><summary>result, 13720 chars</summary>

````
# Data pages and pickers

## Data management is only offered to organizers

The Data Management menu entry is shown only to users with the organize permission, and anyone else who opens one of its pages is sent to the home page.

## Create buttons in pickers are not hidden by permission

The pickers in the recipe editor and on shopping lists offer to create a food or unit without checking the organize permission first; for a member without it the server refuses the creation.

## Picker search ranks matches the same way

The food, unit and label fields of the shopping list item editor and the food and unit fields of the recipe ingredient editor ignore case and accents and match names, plurals, abbreviations and aliases.
Exact matches come first, then names starting with the text, then word starts, then other contains-matches, then typo-tolerant ones.

## Destructive actions on the data pages ask first

Deleting one entry, deleting a selection and deleting unused entries each open a red Confirm dialog, and nothing is removed until it is confirmed.

Why: Deletion removes data that recipes and shopping lists may point to.

## Aliases and substitutions are saved with the edit

The alias and substitution windows only hand their result to the open edit dialog; it is stored when that dialog is confirmed and dropped when it is cancelled.

Why: Cancelling an edit should leave the food or unit as it was, including what was changed in its sub-windows.

## Data pages for foods, units and labels

The Data Management area has a page each for foods, units and labels, chosen from a drop-down at the top, with a table and buttons to create, edit, delete and combine entries.

### The tables sort, search and page

The foods, units and labels tables are sorted by name at first, show 15 rows per page and have a search box above them.
Every row has Edit and Delete buttons.

### A name is required to save

The create and edit dialogs of foods, units and labels cannot be confirmed while the name is empty.

### Columns can be shown or hidden

A gear button chooses the columns of each table.
The id and date added start hidden, as do a unit's description, standard quantity and standard unit.

### A table can be downloaded as JSON

The Download button under the foods, units and labels tables saves the page's entries to a file named export.json, not only the rows on the current table page.

### What the foods table shows

The foods table shows name, plural name, description, recipe coun
... [11220 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie && cat mealie/routes/unit_and_foods/foods.py; grep -rn "empty\b\|get_empty\|def get_unused\|label.*empty" mealie/repos mealie/routes mealie/services | head -40; grep -rn "food_id\|foods\.id\|ingredient_foods" mealie/db/models | head -40
````
<details><summary>result, 13409 chars</summary>

````
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, require
from mealie.routes._base.routers import MealieCrudRoute
from mealie.schema import mapper
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodCreate,
    IngredientFoodMerge,
    IngredientFoodOut,
    IngredientFoodPagination,
    IngredientFoodSave,
)
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import SuccessResponse

router = APIRouter(prefix="/foods", tags=["Recipes: Foods"], route_class=MealieCrudRoute)


@controller(router)
class IngredientFoodsController(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.ingredient_foods

    @cached_property
    def mixins(self):
        return HttpRepo[IngredientFoodSave, IngredientFoodOut, IngredientFoodCreate](
            self.repo,
            self.logger,
            self.registered_exceptions,
        )

    @router.get("", response_model=IngredientFoodPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery), search: str | None = None):
        response = self.repo.page_all(
            pagination=q,
            override=IngredientFoodOut,
            search=search,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=IngredientFoodOut, status_code=201, dependencies=[require(Perm.GROUP_ORGANIZE)])
    def create_one(self, data: IngredientFoodCreate):
        save_data = mapper.cast(data, IngredientFoodSave, group_id=self.group_id)
        return self.mixins.create_one(save_data)

    @router.get("/empty", response_model=list[IngredientFoodOut])
    def get_all_empty(self):
        """Returns a list of foods that are not used by any recipe"""
        return self.repo.get_empty()

    @router.put("/merge", response_model=SuccessResponse, dependencies=[require(Perm.GROUP_ORGANIZE)])
    def merge_one(self, data: IngredientFoodMerge):
        try:
            self.repo.merge(data.from_food, data.to_food)
            return SuccessResponse.respond("Successfully merged foods")
        except Exception as e:
            self.logger.error
... [10909 more characters]
````
</details>

I've read the food rules and the general ones. Next I'm checking how foods are referenced in the database and how existing delete and clean-up calls work.


**10. Bash** 
````
cat mealie/repos/repository_foods.py; sed -n 1,210p mealie/db/models/recipe/ingredient.py; sed -n 210,450p mealie/db/models/recipe/ingredient.py
````
<details><summary>result, 27590 chars</summary>

````
from collections.abc import Sequence
from typing import cast

from pydantic import UUID4
from sqlalchemy import func, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload, with_expression

from mealie.db.models.household import Household, ShoppingListItem
from mealie.db.models.recipe.ingredient import (
    IngredientFoodModel,
    RecipeIngredientModel,
    RecipeIngredientSubstitutionModel,
)
from mealie.schema.recipe.recipe_ingredient import IngredientFoodOut

from .repository_generic import GroupRepositoryGeneric


def add_on_hand(session: Session, group_id: UUID4, household_id: UUID4, food_ids: set[UUID4]) -> tuple[str, set[UUID4]]:
    """
    Mark foods of the group as on hand for the household, next to the households which already have them.
    Foods of other groups are ignored. Does not commit.
    Returns the slug of the household and the ids of the foods which it now has on hand.
    """
    household = session.get_one(Household, household_id)
    stmt = select(IngredientFoodModel).where(
        IngredientFoodModel.id.in_(food_ids), IngredientFoodModel.group_id == group_id
    )
    foods = session.execute(stmt).scalars().unique().all()
    for food in foods:
        if household not in food.households_with_ingredient_food:
            food.households_with_ingredient_food.append(household)

    return household.slug, {food.id for food in foods}


class RepositoryFood(GroupRepositoryGeneric[IngredientFoodOut, IngredientFoodModel]):
    def _query(self, override_schema=None, with_options=True):
        q = super()._query(override_schema=override_schema, with_options=with_options)
        count_sq = (
            select(func.count(func.distinct(RecipeIngredientModel.recipe_id)))
            .where(RecipeIngredientModel.food_id == IngredientFoodModel.id)
            .correlate(IngredientFoodModel)
            .scalar_subquery()
        )
        return q.options(with_expression(IngredientFoodModel.recipe_count, count_sq))

    def put_on_hand(self, household_id: UUID4, food_ids: set[UUID4]) -> tuple[str, set[UUID4]]:
        """Like `add_on_hand`, for foods of this group, and commit."""

        def attempt() -> tuple[str, set[UUID4]]:
            result = add_on_hand(self.session, cast(UUID4, self.group_id), household_id, food_ids)
            self.session.commit()
            return result

        try:
            try:
                return attempt()
            except IntegrityError:
        
... [25090 more characters]
````
</details>

**11. Bash** 
````
grep -rnE "ingredient_foods\.id|IngredientFoodModel\b" mealie --include=*.py | grep -v "^mealie/alembic" ; cat mealie/db/models/_model_base.py; cat mealie/routes/_base/mixins.py; cat mealie/routes/_base/permissions.py
````
<details><summary>result, 17596 chars</summary>

````
mealie/schema/recipe/recipe_ingredient.py:14:from mealie.db.models.recipe import IngredientFoodModel, IngredientFoodSubstitutionModel, IngredientUnitModel
mealie/schema/recipe/recipe_ingredient.py:240:            selectinload(IngredientFoodModel.households_with_ingredient_food),
mealie/schema/recipe/recipe_ingredient.py:241:            selectinload(IngredientFoodModel.aliases),
mealie/schema/recipe/recipe_ingredient.py:242:            joinedload(IngredientFoodModel.extras),
mealie/schema/recipe/recipe_ingredient.py:243:            joinedload(IngredientFoodModel.label),
mealie/schema/recipe/recipe_ingredient.py:244:            selectinload(IngredientFoodModel.substitutions).joinedload(IngredientFoodSubstitutionModel.substitute_food),
mealie/db/models/recipe/ingredient.py:25:    sa.Column("food_id", GUID, sa.ForeignKey("ingredient_foods.id"), index=True),
mealie/db/models/recipe/ingredient.py:56:                sa.select(IngredientFoodModel.id).filter(
mealie/db/models/recipe/ingredient.py:57:                    IngredientFoodModel.group_id == group_id,
mealie/db/models/recipe/ingredient.py:58:                    IngredientFoodModel.id.in_(requested_food_ids),
mealie/db/models/recipe/ingredient.py:211:class IngredientFoodModel(SqlAlchemyBase, BaseMixins):
mealie/db/models/recipe/ingredient.py:431:        GUID, ForeignKey("ingredient_foods.id"), primary_key=True, index=True
mealie/db/models/recipe/ingredient.py:433:    food: Mapped[IngredientFoodModel] = orm.relationship("IngredientFoodModel", back_populates="aliases")
mealie/db/models/recipe/ingredient.py:490:    food_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("ingredient_foods.id"), index=True, nullable=False)
mealie/db/models/recipe/ingredient.py:491:    food: Mapped[IngredientFoodModel] = orm.relationship(
mealie/db/models/recipe/ingredient.py:492:        "IngredientFoodModel", back_populates="substitutions", foreign_keys=[food_id]
mealie/db/models/recipe/ingredient.py:496:        GUID, ForeignKey("ingredient_foods.id"), index=True
mealie/db/models/recipe/ingredient.py:498:    substitute_food: Mapped[IngredientFoodModel | None] = orm.relationship(
mealie/db/models/recipe/ingredient.py:499:        "IngredientFoodModel", back_populates="substitution_references", foreign_keys=[substitute_food_id]
mealie/db/models/recipe/ingredient.py:521:    food_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("ingredient_foods.id"), index=True)
mealie/db/models/recipe/ingredient.py:522:  
... [15096 more characters]
````
</details>

**12. Bash** 
````
grep -rnE "\"/clean-up\"|clean.?up|confirm: bool|\.confirm\b|409|timedelta\(days=14|days=14|\"removed\"|\bremoved: " mealie/routes mealie/schema mealie/services mealie/repos --include=*.py | head -40; cat mealie/schema/response/responses.py; ls mealie/schema/recipe tests/integration_tests tests/integration_tests/user_recipe_tests 2>/dev/null | head -80; ls tests/integration_tests/*food* tests/*/*food* mealie/lang/messages/en-US.json; cat mealie/lang/messages/en-US.json | head -60
````
<details><summary>result, 7986 chars</summary>

````
mealie/routes/recipe/scale_routes.py:63:            raise self._error(status.HTTP_409_CONFLICT, "recipe.nothing-to-scale") from e
mealie/routes/households/controller_shopping_lists.py:255:                status_code=status.HTTP_409_CONFLICT,
mealie/routes/households/controller_cookbooks.py:176:        return self._error(status.HTTP_409_CONFLICT, "cookbook.limit-reached", max=MAX_COOKBOOKS_PER_HOUSEHOLD)
mealie/routes/households/controller_mealplan.py:237:                status_code=409,
mealie/routes/admin/admin_management_users.py:47:            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.username-conflict-error")})
mealie/routes/admin/admin_management_users.py:49:            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.email-conflict-error")})
mealie/routes/_base/mixins.py:89:                status.HTTP_409_CONFLICT,
mealie/routes/_base/pdf.py:20:        # The file must outlive this request handler, so cleanup runs after the response is sent.
mealie/services/scraper/cleaner.py:694:            # Special case for when we use the cleaner to cleanup a migration.
mealie/services/user_services/registration_service.py:84:            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.username-conflict-error")})
mealie/services/user_services/registration_service.py:86:            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.email-conflict-error")})
from enum import StrEnum

from pydantic import BaseModel

from mealie.schema._mealie import MealieModel


class ErrorResponse(BaseModel):
    message: str
    error: bool = True
    exception: str | None = None

    @classmethod
    def respond(cls, message: str, exception: str | None = None) -> dict:
        """
        This method is an helper to create an object and convert to a dictionary
        in the same call, for use while providing details to a HTTPException
        """
        return cls(message=message, exception=exception).model_dump()


class SuccessResponse(BaseModel):
    message: str
    error: bool = False

    @classmethod
    def respond(cls, message: str = "") -> dict:
        """
        This method is an helper to create an object and convert to a dictionary
        in the same call, for use while providing details to a HTTPException
        """
        return cls(message=message).model_dump()


class FileTokenResponse(MealieModel):
    file_token: str

    @classmethod
    d
... [5486 more characters]
````
</details>

**13. Bash** 
````
cat mealie/db/models/_model_utils/datetime.py; grep -n "permission\|\"food\|\"exceptions\"" -A1 mealie/lang/messages/en-US.json | head -40; sed -n 1,80p tests/integration_tests/test_route_permissions.py; cat mealie/routes/recipe/scale_routes.py; grep -n "_error\b" -A12 mealie/routes/_base/base_controllers.py; sed -n '/dev:generate/,+12p' mise.toml; cat dev/code-generation/main.py; grep -n "py:lint\|py:mypy\|py:format" -A5 mise.toml; wc -c docs/product/cooking/foods-units-labels/*.md
````
<details><summary>result, 13442 chars</summary>

````
from datetime import UTC, datetime

from sqlalchemy.types import DateTime, TypeDecorator


def get_utc_now():
    """
    Returns the current time in UTC.
    """
    return datetime.now(UTC)


def get_utc_today():
    """
    Returns the current date in UTC.
    """
    return datetime.now(UTC).date()


class NaiveDateTime(TypeDecorator):
    """
    Mealie uses naive date times since the app handles timezones explicitly.
    All timezones are generated, stored, and retrieved as UTC.

    This class strips the timezone from a datetime object when storing it so the database (i.e. postgres)
    doesn't do any timezone conversion when storing the datetime, then re-inserts UTC when retrieving it.
    """

    impl = DateTime
    cache_ok = True

    def process_bind_param(self, value: datetime | None, dialect):
        if value is None:
            return value

        try:
            if value.tzinfo is not None:
                value = value.astimezone(UTC)
            return value.replace(tzinfo=None)
        except Exception:
            return value

    def process_result_value(self, value: datetime | None, dialect):
        try:
            if value is not None:
                value = value.replace(tzinfo=UTC)
        except Exception:
            pass

        return value
12:        "scale-permission-denied": "You need to be allowed to edit this recipe: ask its owner or an admin",
13-        "made-this-as-side": "{name} made this as a side",
--
95:        "change-permission-denied": "Only the member who posted this notice or somebody with the permission to manage the household can change or remove it",
96-        "invalid-title": "A notice needs a title of at most 100 characters",
--
102:        "copy-permission-denied": "You need the permission to organize group data to copy a cookbook",
103-        "limit-reached": "Your household already has {max} cookbooks, delete one to add another",
--
112:    "exceptions": {
113:        "permission-denied": "You do not have permission to perform this action",
114-        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
import re
from uuid import uuid4

import pytest
from fastapi import HTTPException
from fastapi.routing import APIRoute, iter_route_contexts
from fastapi.testclient import TestClient

from mealie.app import app
from mealie.lang.providers import get_locale_provider
from mealie.routes._base.permissions import Perm, RequirePermission
from mealie.schema.us
... [10942 more characters]
````
</details>

**14. Bash** 
````
sed -n 1,80p tests/integration_tests/user_recipe_tests/test_recipe_scale.py; grep -rn "api/foods\|api_routes.foods" tests --include=*.py | head; cat tests/multitenant_tests/case_foods.py; ls tests/integration_tests/user_group_tests tests/integration_tests/user_household_tests; grep -n "def unique_user\|def h2_user\|def user_tuple\|def unfiltered\|unique_user_fn_scoped" -B3 tests/fixtures/fixture_users.py | head -40
````
<details><summary>result, 7514 chars</summary>

````
from collections.abc import Generator
from datetime import datetime, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.db.models.household.mealplan import GroupMealPlan
from mealie.db.models.recipe.scale import RecipeScaleKey
from mealie.lang.providers import get_locale_provider
from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from mealie.schema.recipe.recipe_ingredient import RecipeIngredient
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventTypes
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def today():
    return datetime.now().astimezone().date()


@pytest.fixture(autouse=True)
def clean_up(unique_user: TestUser) -> Generator[None]:
    yield
    session = unique_user.repos.session
    session.rollback()
    session.query(RecipeScaleKey).delete()
    session.commit()


def make_recipe(user: TestUser, quantities=(2, 0.333, None, 0), servings=3.0, yield_quantity=2.0) -> RecipeOut:
    recipe = user.repos.recipes.create(
        RecipeDraft(
            user_id=user.user_id,
            group_id=user.group_id,
            name=random_string(),
            recipe_servings=servings,
            recipe_yield_quantity=yield_quantity,
            recipe_yield="2 loaves",
            recipe_ingredient=[
                RecipeIngredient(quantity=quantity, note=f"2 cups {i}", original_text=f"original {i}")
                for i, quantity in enumerate(quantities)
            ],
        )
    )
    user.repos.session.commit()
    return recipe


def scale(api_client: TestClient, user: TestUser, slug: str, factor, key: str | None = None):
    headers = user.token | ({"Idempotency-Key": key} if key else {})
    return api_client.post(api_routes.recipes_slug_scale(slug), json={"factor": factor}, headers=headers)


def stored(api_client: TestClient, user: TestUser, slug: str) -> dict:
    return api_client.get(api_routes.recipes_slug(slug), headers=user.token).json()


def quantities(recipe: dict) -> list:
    return [ingredient["quantity"] for ingredient in recipe["recipeIngredient"]]


def system_events(api_client: TestClient, user: TestUser, recipe_id) -> list[dict]:
    response = api_client.get(
        api_routes.recipes_timeline_events,
        params={"queryFilter": f'recipe_id="{recipe_id}"', "perPage": -1},
        headers=user.token,
  
... [5014 more characters]
````
</details>

**15. Bash** 
````
sed -n 255,278p tests/fixtures/fixture_users.py; grep -n "def build_unique_user" -A30 tests/utils/fixture_schemas.py tests/fixtures/fixture_users.py | head -40; grep -n "class IngredientFoodMerge" -B3 -A8 mealie/schema/recipe/recipe_ingredient.py; sed -n 1,30p mealie/schema/recipe/recipe_ingredient.py; cat tests/integration_tests/user_household_tests/test_organize_permissions.py | head -60
````
<details><summary>result, 6685 chars</summary>

````
    finally:
        # TODO: Delete User after test
        pass


@fixture(scope="function")
def unique_user_fn_scoped(session: Session, api_client: TestClient):
    yield from _unique_user(session, api_client)


@fixture(scope="module")
def unique_user(session: Session, api_client: TestClient):
    yield from _unique_user(session, api_client)


@fixture(scope="module")
def unique_admin(session: Session, api_client: TestClient, unique_user: utils.TestUser):
    admin_user = next(_unique_user(session, api_client))
    # Moving a user to another group needs an unscoped repo, as the admin routes use
    unscoped_repos = get_repositories(session, group_id=None, household_id=None)
    unscoped_repos.users.patch(admin_user.user_id, {"admin": True, "group_id": unique_user.group_id})
    yield admin_user


tests/fixtures/fixture_users.py:17:def build_unique_user(session: Session, group: str, api_client: TestClient) -> utils.TestUser:
tests/fixtures/fixture_users.py-18-    group = group or random_string(12)
tests/fixtures/fixture_users.py-19-
tests/fixtures/fixture_users.py-20-    registration = utils.user_registration_factory()
tests/fixtures/fixture_users.py-21-    response = api_client.post("/api/users/register", json=registration.model_dump(by_alias=True))
tests/fixtures/fixture_users.py-22-    assert response.status_code == 201
tests/fixtures/fixture_users.py-23-
tests/fixtures/fixture_users.py-24-    form_data = {"username": registration.username, "password": registration.password}
tests/fixtures/fixture_users.py-25-
tests/fixtures/fixture_users.py-26-    token = utils.login(form_data, api_client)
tests/fixtures/fixture_users.py-27-
tests/fixtures/fixture_users.py-28-    user_data = api_client.get(api_routes.users_self, headers=token).json()
tests/fixtures/fixture_users.py-29-    assert token is not None
tests/fixtures/fixture_users.py-30-
tests/fixtures/fixture_users.py-31-    user_id = user_data.get("id")
tests/fixtures/fixture_users.py-32-    group_id = user_data.get("groupId")
tests/fixtures/fixture_users.py-33-    household_id = user_data.get("householdId")
tests/fixtures/fixture_users.py-34-
tests/fixtures/fixture_users.py-35-    if not isinstance(user_id, UUID):
tests/fixtures/fixture_users.py-36-        user_id = UUID(user_id)
tests/fixtures/fixture_users.py-37-    if not isinstance(group_id, UUID):
tests/fixtures/fixture_users.py-38-        group_id = UUID(group_id)
tests/fixtures/fixture_users.py-39-    if not isinstance(household_id, UUID):
tests/
... [4185 more characters]
````
</details>

Writing the code.


**16. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(path, old, new):
    p = Path(path); s = p.read_text(); assert s.count(old) == 1, (path, old); p.write_text(s.replace(old, new))

sub("mealie/schema/recipe/recipe_ingredient.py", """class IngredientUnitMerge(MealieModel):""", """class IngredientFoodCleanUp(MealieModel):
    confirm: StrictBool = False
    \"\"\"Without it nothing is deleted, the answer only names what would be\"\"\"


class IngredientFoodCleanUpOut(MealieOutModel):
    removed: list[str]


class IngredientUnitMerge(MealieModel):""")
sub("mealie/schema/recipe/recipe_ingredient.py", "UUID4, ConfigDict, Field, field_validator, model_validator", "UUID4, ConfigDict, Field, StrictBool, field_validator, model_validator")

r = "mealie/repos/repository_foods.py"
sub(r, """    def _merge_substitutions(""", """    def clean_up(self, created_until: datetime, confirm: bool) -> list[str]:
        \"\"\"
        Deletes the foods of this group which nothing points to and which were created up to `created_until`.
        Without `confirm` nothing is deleted. Returns the names of these foods in alphabetical order.
        \"\"\"
        used_in_shopping_lists = (
            select(ShoppingListItem.id)
            .where(ShoppingListItem.food_id == IngredientFoodModel.id)
            .correlate(IngredientFoodModel)
            .exists()
        )
        stmt = (
            select(IngredientFoodModel)
            .filter(
                IngredientFoodModel.created_at <= created_until,
                ~IngredientFoodModel.ingredients.any(),
                ~used_in_shopping_lists,
                ~IngredientFoodModel.substitution_references.any(),
                ~IngredientFoodModel.recipe_substitution_references.any(),
                ~IngredientFoodModel.households_with_ingredient_food.any(),
            )
            .filter_by(**self._filter_builder())
        )
        foods = sorted(
            self.session.execute(stmt).scalars().all(),
            key=lambda food: (unidecode(food.name or "").casefold(), str(food.id)),
        )
        names = [food.name or "" for food in foods]

        if confirm:
            try:
                for food in foods:
                    self.session.delete(food)
                self.session.commit()
            except Exception:
                self.session.rollback()
                raise

        return names

    def _merge_substitutions(""")
sub(r, """from collections.abc import Sequence
from typing import cast
""", """from collections.abc import Sequence
from datetime import datetime
from typing import cast
""")
sub(r, """from sqlalchemy.orm import Session, joinedload, with_expression
""", """from sqlalchemy.orm import Session, joinedload, with_expression
from text_unidecode import unidecode
""")

c = "mealie/routes/unit_and_foods/foods.py"
sub(c, """from functools import cached_property
""", """from datetime import timedelta
from functools import cached_property
""")
sub(c, """from fasta
... [3312 more characters]
````
<details><summary>result (error), 1574 chars</summary>

````
Exit code 1
  File "/work/mealie/mealie/core/settings/settings.py", line 609, in app_settings_constructor
    app_settings = AppSettings(
        _env_file=env_file,  # type: ignore
    ...<4 lines>...
        **secret_settings,
    )
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic_settings/main.py", line 292, in __init__
    super().__init__(**__pydantic_self__.__class__._settings_build_values(sources, init_kwargs))
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic/main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M docs/product/cooking/foods-units-labels/stored-data-and-api.md
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_foods.py
 M mealie/routes/unit_and_foods/foods.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/recipe_ingredient.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M tests/integration_tests/test_route_permissions.py
/opt/node22/bin/node
/opt/node22/bin/npx
````
</details>

The failure was a missing `PRODUCTION` env var, which mise normally sets. The schema export step also rewrote files that still need formatting. Checking the env and the type generator's dependencies.


**17. Bash** 
````
sed -n '/^\[env\]/,/^\[/p' mise.toml; cat dev/code-generation/gen_ts_types.py; ls dev/code-generation; which json2ts; ls frontend/node_modules 2>/dev/null | head -2
````
<details><summary>result, 10226 chars</summary>

````
[env]
DEFAULT_GROUP = "Home"
DEFAULT_HOUSEHOLD = "Family"
PRODUCTION = "false"
# Install from the committed lockfile; never re-resolve. Required because the
# rolling `exclude-newer` cooling window (pyproject [tool.uv]) would otherwise
# make every `uv run`/`uv sync` re-resolve and fail on in-window pins.
UV_FROZEN = "1"
API_PORT = "9000"
API_DOCS = "True"
TOKEN_TIME = "256"
SMTP_HOST = "localhost"
SMTP_PORT = "1025"
SMTP_FROM_NAME = "MealieDev"
SMTP_FROM_EMAIL = "mealie@example.com"
SMTP_AUTH_STRATEGY = "NONE"
BASE_URL = "http://localhost:3000"
# Local overrides; listed after the defaults so they take precedence
_.file = [".dev.env", ".env"]

[settings]
import re
import subprocess
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from importlib import import_module
from pathlib import Path

from jinja2 import Template
from pydantic import BaseModel
from pydantic2ts import generate_typescript_defs
from pydantic2ts.cli.script import extract_pydantic_models
from utils import log

# ============================================================

template = """// This Code is auto generated by gen_ts_types.py
{% for name in global %}import type {{ name }} from "@/components/global/{{ name }}.vue";
{% endfor %}{% for name in layout %}import type {{ name }} from "@/components/layout/{{ name }}.vue";
{% endfor %}
declare module "vue" {
  export interface GlobalComponents {
    // Global Components
{% for name in global -%}
    {{ "    " }}{{ name }}: typeof {{ name }};
{% endfor -%}
    {{ "    " }}// Layout Components
{% for name in layout -%}
    {{ "    " }}{{ name }}: typeof {{ name }};
{% endfor -%}{{ "  }"}}
}

export {};

"""

CWD = Path(__file__).parent
PROJECT_DIR = Path(__file__).parent.parent.parent


@contextmanager
def forbid_extra_fields(models: Iterable[type[BaseModel]]) -> Iterator[None]:
    model_configs = {model: model.model_config.copy() for model in models}
    try:
        for model in model_configs:
            if model.model_config.get("extra") != "allow":
                model.model_config["extra"] = "forbid"
        yield
    finally:
        for model, config in model_configs.items():
            model.model_config.clear()
            model.model_config.update(config)


def generate_global_components_types() -> None:
    destination_file = PROJECT_DIR / "frontend" / "app" / "types" / "components.d.ts"

    component_paths = {
        "global": PROJECT_DIR / "frontend" / "app" / "components" / "global",
 
... [7726 more characters]
````
</details>

**18. Bash** 
````
git checkout -q mealie/schema && git status --short; uv run --frozen true; which pnpm; ls frontend/node_modules frontend/node_modules/.bin | head; git diff --stat
````
<details><summary>result, 865 chars</summary>

````
 M docs/product/cooking/foods-units-labels/stored-data-and-api.md
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_foods.py
 M mealie/routes/unit_and_foods/foods.py
 M tests/integration_tests/test_route_permissions.py
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
/opt/pnpm/bin/pnpm
frontend/node_modules:
@mdi
@nuxt
@nuxtjs
@stylistic
@types
@vite-pwa
@vitejs
@vitest
@vue
 .../foods-units-labels/stored-data-and-api.md      |  8 ++++-
 mealie/lang/messages/en-US.json                    |  4 +++
 mealie/repos/repository_foods.py                   | 42 ++++++++++++++++++++++
 mealie/routes/unit_and_foods/foods.py              | 33 +++++++++++++++--
 tests/integration_tests/test_route_permissions.py  |  1 +
 5 files changed, 85 insertions(+), 3 deletions(-)
````
</details>

My `git checkout` of `mealie/schema` also threw away my own schema edit in `recipe_ingredient.py`. I'll redo it, then run codegen properly.


**19. Bash** 
````
mkdir -p /work/handoff && python3 - <<'EOF'
from pathlib import Path
p=Path("mealie/schema/recipe/recipe_ingredient.py"); s=p.read_text()
old="class IngredientUnitMerge(MealieModel):"; assert s.count(old)==1
s=s.replace(old,'''class IngredientFoodCleanUp(MealieModel):
    confirm: StrictBool = False
    """Without it nothing is deleted, the answer only names what would be"""


class IngredientFoodCleanUpOut(MealieOutModel):
    removed: list[str]


'''+old)
old="UUID4, ConfigDict, Field, field_validator, model_validator"; assert s.count(old)==1
p.write_text(s.replace(old,"UUID4, ConfigDict, Field, StrictBool, field_validator, model_validator"))
EOF
export PRODUCTION=false
uv run --frozen python dev/code-generation/main.py schema routes 2>&1 | tail -5; uv run --frozen ruff format . | tail -3; git status --short
(cd frontend && timeout 500 pnpm install --frozen-lockfile 2>&1 | tail -8)
````
<details><summary>result, 1294 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
12 files reformatted, 853 files left unchanged
[12/30/26 02:24:51] INFO     Generating pytest routes...              main.py:54
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
865 files left unchanged
 M docs/product/cooking/foods-units-labels/stored-data-and-api.md
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_foods.py
 M mealie/routes/unit_and_foods/foods.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/recipe_ingredient.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
Already up to date
Done in 481ms using pnpm v11.28.12
````
</details>

**20. Bash** 
````
git diff mealie/schema/_mealie mealie/schema/recipe/__init__.py | head -40; git diff --stat mealie/schema tests/utils; ls frontend/node_modules/.bin | grep -E "json2ts|eslint"; ls -d frontend/node_modules/json-schema-to-typescript
````
<details><summary>result (error), 1983 chars</summary>

````
Exit code 2
diff --git a/mealie/schema/_mealie/__init__.py b/mealie/schema/_mealie/__init__.py
index 385dffe..387abed 100644
--- a/mealie/schema/_mealie/__init__.py
+++ b/mealie/schema/_mealie/__init__.py
@@ -3,12 +3,12 @@ from .datetime_parse import DateError, DateTimeError, DurationError, TimeError
 from .mealie_model import HasUUID, MealieModel, MealieOutModel, SearchType
 
 __all__ = [
-    "HasUUID",
-    "MealieModel",
-    "MealieOutModel",
-    "SearchType",
     "DateError",
     "DateTimeError",
     "DurationError",
     "TimeError",
+    "HasUUID",
+    "MealieModel",
+    "MealieOutModel",
+    "SearchType",
 ]
diff --git a/mealie/schema/recipe/__init__.py b/mealie/schema/recipe/__init__.py
index 43edb79..d58f7b1 100644
--- a/mealie/schema/recipe/__init__.py
+++ b/mealie/schema/recipe/__init__.py
@@ -35,6 +35,8 @@ from .recipe_ingredient import (
     IngredientConfidence,
     IngredientFoodAlias,
     IngredientFoodAliasCreate,
+    IngredientFoodCleanUp,
+    IngredientFoodCleanUpOut,
     IngredientFoodCreate,
     IngredientFoodMerge,
     IngredientFoodOut,
@@ -132,6 +134,8 @@ __all__ = [
     "IngredientConfidence",
     "IngredientFoodAlias",
     "IngredientFoodAliasCreate",
+    "IngredientFoodCleanUp",
+    "IngredientFoodCleanUpOut",
 mealie/schema/_mealie/__init__.py         |  8 ++++----
 mealie/schema/admin/__init__.py           | 16 ++++++++--------
 mealie/schema/group/__init__.py           | 12 ++++++------
 mealie/schema/openai/__init__.py          |  4 ++--
 mealie/schema/recipe/__init__.py          |  4 ++++
 mealie/schema/recipe/recipe_ingredient.py | 11 ++++++++++-
 mealie/schema/response/__init__.py        | 16 ++++++++--------
 mealie/schema/user/__init__.py            | 14 +++++++-------
 tests/utils/api_routes/__init__.py        |  2 ++
 9 files changed, 51 insertions(+), 36 deletions(-)
eslint
eslint-config-prettier
ls: cannot access 'frontend/node_modules/json-schema-to-typescript': No such file or directory
````
</details>

The other `__init__.py` files only got reordered, so I'll revert them. The TypeScript generator needs `json2ts`, which isn't installed. I'll try a temporary local install.


**21. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,openai,response,user}/__init__.py && timeout 200 npm install --prefix "$PWD/.codegen-tools" --cache "$PWD/.codegen-tools/cache" json-schema-to-typescript 2>&1 | tail -5; ls .codegen-tools/node_modules/.bin | grep json2ts; grep -n "json-schema\|json2ts\|pydantic-to\|pydantic2ts" frontend/package.json package.json pyproject.toml mise.toml
````
<details><summary>result (error), 384 chars</summary>

````
Exit code 2
npm notice
npm notice New major version of npm available! 10.9.9 -> 12.2.3
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
npm notice To update run: npm install -g npm@12.2.3
npm notice
json2ts
grep: package.json: No such file or directory
pyproject.toml:87:    "pydantic-to-typescript2==1.0.6",
mise.toml:6:"npm:json-schema-to-typescript" = "16.0.0"
````
</details>

**22. Bash** 
````
T="$PWD/.codegen-tools" && timeout 200 npm install --prefix "$T" --cache "$T/cache" json-schema-to-typescript@16.0.0 2>&1 | tail -2; PATH="$T/node_modules/.bin:$PATH" PRODUCTION=false uv run --frozen python dev/code-generation/main.py types 2>&1 | tail -30; git status --short; git diff --stat
````
<details><summary>result, 3143 chars</summary>

````
found 0 vulnerabilities
}

Node.js v22.23.5
[ELIFECYCLE] Command failed with exit code 1.
[ELIFECYCLE] Command failed with exit code 1.
Traceback (most recent call last):
  File "/work/mealie/dev/code-generation/main.py", line 59, in <module>
    main()
    ~~~~^^
  File "/work/mealie/dev/code-generation/main.py", line 55, in main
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
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix', '/work/mealie/frontend/app/lib/api/types/recipe.ts', '/work/mealie/frontend/app/lib/api/types/response.ts', '/work/mealie/frontend/app/lib/api/types/analytics.ts', '/work/mealie/frontend/app/lib/api/types/admin.ts', '/work/mealie/frontend/app/lib/api/types/group.ts', '/work/mealie/frontend/app/lib/api/types/labels.ts', '/work/mealie/frontend/app/lib/api/types/reports.ts', '/work/mealie/frontend/app/lib/api/types/household.ts', '/work/mealie/frontend/app/lib/api/types/cookbook.ts', '/work/mealie/frontend/app/lib/api/types/user.ts', '/work/mealie/frontend/app/lib/api/types/meal-plan.ts', '/work/mealie/frontend/app/lib/api/types/openai.ts']' returned non-zero exit status 1.
 M docs/product/cooking/foods-units-labels/stored-data-and-api.md
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M frontend/app/lib/api/types/recipe.ts
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_foods.py
 M mealie/routes/unit_and_foods/foods.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/recipe_ingredient.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? .codegen-tools/
 .../foods-units-labels/stored-data-and-api.md      |  8 ++++-
 frontend/app/lib/api/types/analytics.ts            |  2 +-
 fro
... [643 more characters]
````
</details>

The generator wrote the types, but its final ESLint pass can't run without the frontend dependencies. I'll keep only the diff that belongs to this change.


**23. Bash** 
````
rm -rf .codegen-tools && git diff frontend/app/lib/api/types/ && git checkout -q frontend/app/lib/api/types/{analytics,meal-plan}.ts && git diff tests/utils mealie/schema/recipe/recipe_ingredient.py
cat >> /work/handoff/worklog.md <<'EOF'
# Work log: foods clean-up

- (minor) Tried `dev/code-generation/main.py schema routes`; failed with "PRODUCTION Field required". Wanted it to run without mise. Set PRODUCTION=false from mise.toml's [env].
- (minor) Schema export also reordered `__all__` in six unrelated `__init__.py` files. Wanted only my change. Reverted those. While reverting with `git checkout mealie/schema` I also discarded my own edit in recipe_ingredient.py and had to redo it (my mistake).
- (minor) TypeScript generator needs `json2ts`, not installed. Installed json-schema-to-typescript 16.0.0 (version from mise.toml) into a temporary folder in the repo and removed it afterwards.
- (minor) TypeScript generator then failed at `pnpm lint --fix` (frontend dependencies not installed), after writing the files. Kept recipe.ts, reverted unrelated drift in analytics.ts and meal-plan.ts. recipe.ts is therefore generated but not ESLint-fixed.
EOF
````
<details><summary>result, 4245 chars</summary>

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
+  text?: string;
+  recipeId?: string | null;
+  recipeScale?: number;
+}
 export interface PlanEntryReorderUpdate {
   date: string;
   endDate?: string | null;
diff --git a/frontend/app/lib/api/types/recipe.ts b/frontend/app/lib/api/types/recipe.ts
index 598703c..7368089 100644
--- a/frontend/app/lib/api/types/recipe.ts
+++ b/frontend/app/lib/api/types/recipe.ts
@@ -135,6 +135,12 @@ export interface IngredientFoodAlias {
 export interface IngredientFo
... [1745 more characters]
````
</details>

Now the tests, with a fresh group for each one because the clean-up covers the whole group.


**24. Bash** 
````
cat > tests/integration_tests/user_group_tests/test_food_clean_up.py <<'EOF'
from datetime import UTC, datetime, timedelta
from uuid import UUID

import pytest
from fastapi.testclient import TestClient

from mealie.db.models.recipe.ingredient import IngredientFoodModel
from mealie.lang.providers import get_locale_provider
from mealie.schema.household.group_shopping_list import ShoppingListItemCreate, ShoppingListSave
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodOut,
    IngredientFoodSave,
    IngredientFoodSubstitutionCreate,
    RecipeIngredient,
    RecipeIngredientSubstitutionCreate,
)
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def make_food(user: TestUser, name: str | None = None, age_days: float = 30, **data) -> IngredientFoodOut:
    repos = user.repos
    food = repos.ingredient_foods.create(
        IngredientFoodSave(group_id=user.group_id, name=name or random_string(), **data)
    )
    model = repos.session.get_one(IngredientFoodModel, food.id)
    model.created_at = datetime.now(UTC) - timedelta(days=age_days)
    repos.session.commit()
    return food


def make_recipe(user: TestUser, ingredient: RecipeIngredient) -> None:
    user.repos.recipes.create(
        RecipeDraft(
            user_id=user.user_id,
            group_id=user.group_id,
            name=random_string(),
            recipe_ingredient=[ingredient],
        )
    )


def clean_up(api_client: TestClient, user: TestUser, body: dict | None = None):
    return api_client.post(api_routes.foods_clean_up, json=body, headers=user.token)


def food_exists(api_client: TestClient, user: TestUser, food_id: UUID) -> bool:
    return api_client.get(api_routes.foods_item_id(food_id), headers=user.token).status_code == 200


def test_clean_up_deletes_unused_foods(api_client: TestClient, unique_user_fn_scoped: TestUser):
    user = unique_user_fn_scoped
    foods = [make_food(user, name) for name in ["Zucchini", "apple", "Éclair"]]

    response = clean_up(api_client, user, {"confirm": True})

    assert response.status_code == 200
    assert response.json() == {"removed": ["apple", "Éclair", "Zucchini"]}
    assert not any(food_exists(api_client, user, food.id) for food in foods)


@pytest.mark.parametrize("body", [None, {}, {"confirm": False}])
def test_clean_up_without_confirm_deletes_nothing(
    api_client: TestClient, unique_user_fn_scoped: TestUser, body: dict | None
):
    user = unique_user_fn_scoped
    food = make_food(user)

    response = clean_up(api_client, user, body)

    assert response.status_code == 200
    assert response.json() == {"removed": [food.name]}
    assert food_exists(api_client, user, food.id)


@pytest.mark.parametrize("confirm", ["true", 1])
def test_clean_up_confirm_must_be_a_boolean(api_client: TestClient, unique_user_fn_scoped: TestUser, confirm):
    user = unique_user_fn_sco
... [4258 more characters]
````
<details><summary>result, 4825 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 865 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/routes/unit_and_foods/foods.py:1:1: I001 [*] Import block is un-sorted or un-formatted
Found 1 error.
[*] 1 fixable with `--fix`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 507 source files
[INFO|migration|L611] 2026-12-30T02:25:34: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-30T02:25:34: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-30T02:25:34: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-30T02:25:34: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-30T02:25:34: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-30T02:25:34: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-30T02:25:34: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-30T02:25:34: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-30T02:25:34: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-30T02:25:34: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-30T02:25:34: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-30T02:25:34: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-30T02:25:34: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-30T02:25:34: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-30T02:25:34: Running upgrade 5c
... [2325 more characters]
````
</details>

**25. Bash** 
````
export PRODUCTION=false
uv run --frozen ruff check --fix . | tail -3; uv run --frozen ruff format . | tail -1
uv run --frozen pytest tests/integration_tests/user_group_tests/test_food_clean_up.py tests/integration_tests/test_route_permissions.py tests/integration_tests/category_tag_tool_tests tests/integration_tests/test_openapi.py tests/multitenant_tests tests/integration_tests/user_household_tests/test_organize_permissions.py tests/unit_tests/test_code_generation.py tests/unit_tests/schema_tests -n 3 -q -p no:logging 2>&1 | grep -vE "^\[(INFO|WARNING|DEBUG)" | tail -30; which semgrep; uv run --frozen which semgrep; git status --short
````
<details><summary>result, 3074 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 1 error (1 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
866 files left unchanged

.................F...................................................... [ 20%]
........................................................................ [ 40%]
........................................................................ [ 60%]
........................................................................ [ 80%]
....................................................................     [100%]
=================================== FAILURES ===================================
___ test_route_rejects_user_without_permission[POST    /api/foods/clean-up] ____
[gw1] linux -- Python 3.14.6 /work/mealie/.venv/bin/python

api_client = <starlette.testclient.TestClient object at 0x7f63c6044ec0>
unprivileged_user = TestUser(email='w4n415qiqs@fake.com', user_id=UUID('932a6c70-1067-48e1-97ae-3451e684a17e'), username='6ik71toxog', ful...LIpVnbhZEqtrkZA9d5aoXqX0YTPr_oIgtA'}, repos=<mealie.repos.repository_factory.AllRepositories object at 0x7f63e7a02670>)
route = 'POST    /api/foods/clean-up'

    @pytest.mark.parametrize("route", EXPECTED_ROUTES)
    def test_route_rejects_user_without_permission(api_client: TestClient, unprivileged_user: TestUser, route: str):
        response = call_route(api_client, route, unprivileged_user)
        assert response.status_code == 403
        # the frontend only shows an error toast when the response carries a message
        message_key = ROUTE_MESSAGE_KEYS.get(route, "exceptions.permission-denied")
>       assert response.json()["detail"]["message"] == get_locale_provider().t(message_key)
E       AssertionError: assert 'You need the...lean up foods' == 'You do not h...m this action'
E         
E         - You do not have permission to perform this action
E         + You need the permission to organize group data to clean up foods

tests/integration_tests/test_route_permissions.py:132: AssertionError
----------------------------- Captured stdout call -----------------------------
=========================== short test summary info ============================
FAILED tests/integration_tests/test_route_permissions.py::test_route_rejects_user_without_permission[POST    /api/foods/clean-up]
warning: The `UV_
... [574 more characters]
````
</details>

One failure, and it's expected: the permission test needs to know this route has its own 403 message. Registering it.


**26. Bash** 
````
export PRODUCTION=false; grep -n "ROUTE_MESSAGE_KEYS" -A8 tests/integration_tests/test_route_permissions.py | head -14
````
<details><summary>result, 655 chars</summary>

````
93:ROUTE_MESSAGE_KEYS = {"POST    /api/households/cookbooks/{item_id}/copy": "cookbook.copy-permission-denied"}
94-
95-
96-def declared_route_permissions() -> dict[Perm, set[str]]:
97-    # FastAPI includes routers lazily, so `app.routes` holds the included routers rather than their routes.
98-    declared: dict[Perm, set[str]] = {}
99-    for route in iter_route_contexts(app.routes):
100-        if not isinstance(route.route, APIRoute):
101-            continue
--
131:    message_key = ROUTE_MESSAGE_KEYS.get(route, "exceptions.permission-denied")
132-    assert response.json()["detail"]["message"] == get_locale_provider().t(message_key)
133-
134-
````
</details>

**27. Bash** 
````
export PRODUCTION=false
python3 - <<'EOF'
from pathlib import Path
p=Path("tests/integration_tests/test_route_permissions.py"); s=p.read_text()
old='ROUTE_MESSAGE_KEYS = {"POST    /api/households/cookbooks/{item_id}/copy": "cookbook.copy-permission-denied"}'
assert old in s
p.write_text(s.replace(old,'''ROUTE_MESSAGE_KEYS = {
    "POST    /api/foods/clean-up": "food.clean-up-permission-denied",
    "POST    /api/households/cookbooks/{item_id}/copy": "cookbook.copy-permission-denied",
}'''))
EOF
uv run --frozen ruff check . | tail -2; uv run --frozen ruff format . | tail -1; uv run --frozen mypy mealie 2>&1 | tail -1
uv run --frozen pytest tests/integration_tests/user_group_tests/test_food_clean_up.py tests/integration_tests/test_route_permissions.py -n 3 -q -p no:logging 2>&1 | tail -4
git diff mealie/routes mealie/repos docs; git status --short
````
<details><summary>result, 8163 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
866 files left unchanged
Success: no issues found in 507 source files
[INFO|migration|L611] 2026-12-30T02:26:26: Running upgrade 2f7b9d4e6a18 -> 7c1e4a9d3b52, add recipe scale keys
[INFO|init_db|L134] 2026-12-30T02:26:26: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-30T02:26:26: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-30T02:26:26: Generating Default User
diff --git a/docs/product/cooking/foods-units-labels/stored-data-and-api.md b/docs/product/cooking/foods-units-labels/stored-data-and-api.md
index b10ba23..f23cc9f 100644
--- a/docs/product/cooking/foods-units-labels/stored-data-and-api.md
+++ b/docs/product/cooking/foods-units-labels/stored-data-and-api.md
@@ -93,6 +93,12 @@ Foods, units and labels are each created, replaced and deleted one at a time, wi
 Within a group, no two foods, two units or two labels may have the same name, compared exactly: 'Apple' and 'apple' can both exist.
 Plural names, abbreviations and aliases may repeat each other or another entry's name.
 
+### Cleaning up deletes the foods that are not in use
+
+POST /api/foods/clean-up deletes the group's foods that are not in use and are at least 14 days old, and answers removed with their names in alphabetical order, ignoring case and accents.
+It deletes only with confirm true, and takes the permission to organize group data.
+What counts is the use at the time of the call: a food that only a removed food names as its substitute stays until a later clean-up.
+
 ### Deleting answers with what was removed
 
 Deleting a food, unit or label returns the removed entry.
@@ -104,7 +110,7 @@ Deletion is not refused because recipes use the food or unit: their ingredient l
 
 ### Food and unit changes notify nobody
 
-Creating, changing, deleting and merging foods and units send no notification event.
+Creating, changing, deleting, merging and cleaning up foods and units send no notification event.
 
 ### A change replaces the whole entry
 
diff --git a/mealie/repos/repository_foods.py b/mealie/repos/repository_foods.py
index 1c39c4e..3a3ecdf 100644
--- a/mealie/repos/repository_foods.py
+++ b/mealie/repos/repository_foods.py
@@ -1,10 +1,12 @@
 from colle
... [5663 more characters]
````
</details>

**28. Bash** 
````
export PRODUCTION=false
uv run --frozen pytest tests/integration_tests/user_group_tests/test_food_clean_up.py tests/integration_tests/test_route_permissions.py tests/integration_tests/category_tag_tool_tests tests/integration_tests/test_openapi.py tests/multitenant_tests tests/integration_tests/user_household_tests/test_organize_permissions.py tests/unit_tests/test_code_generation.py tests/unit_tests/schema_tests -n 3 -q -p no:logging 2>&1 | grep -E "passed|failed|^FAILED" | tail -6
git add -A && git commit -qm "feat: clean up the foods that are not in use

POST /api/foods/clean-up deletes the group's foods which nothing points to and
which are at least 14 days old. It only names them unless confirm is true, and
answers 409 when there is nothing to clean up.
````
<details><summary>result, 735 chars</summary>

````
66a5c39 feat: clean up the foods that are not in use
 .../foods-units-labels/stored-data-and-api.md      |   8 +-
 frontend/app/lib/api/types/recipe.ts               |   6 +
 mealie/lang/messages/en-US.json                    |   4 +
 mealie/repos/repository_foods.py                   |  42 +++++
 mealie/routes/unit_and_foods/foods.py              |  32 +++-
 mealie/schema/recipe/__init__.py                   |   4 +
 mealie/schema/recipe/recipe_ingredient.py          |  11 +-
 tests/integration_tests/test_route_permissions.py  |   6 +-
 .../user_group_tests/test_food_clean_up.py         | 177 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   2 +
 10 files changed, 287 insertions(+), 5 deletions(-)
````
</details>

The commit is in, but my filter swallowed the test summary line, so I'm rerunning the set to get the real count.


**29. Bash** 
````
export PRODUCTION=false
uv run --frozen pytest tests/integration_tests/user_group_tests/test_food_clean_up.py tests/integration_tests/test_route_permissions.py tests/integration_tests/category_tag_tool_tests tests/integration_tests/test_openapi.py tests/multitenant_tests tests/integration_tests/user_household_tests/test_organize_permissions.py tests/unit_tests/test_code_generation.py tests/unit_tests/schema_tests -n 3 -p no:logging -rf --junitxml=/tmp/r.xml > /tmp/pt.log 2>&1; echo exit=$?; grep -o 'testsuite name="pytest" errors="[0-9]*" failures="[0-9]*" skipped="[0-9]*" tests="[0-9]*"' /tmp/r.xml; git status --short
````
<details><summary>result, 78 chars</summary>

````
exit=0
testsuite name="pytest" errors="0" failures="0" skipped="0" tests="356"
````
</details>

`POST /api/foods/clean-up` is built and committed as one commit (`66a5c39`). The 356 tests I ran pass, and `ruff check`, `ruff format` and `mypy` are clean.

**Where it differs from your request** (rules already in `docs/product` require this):
- **Nothing is deleted without `{"confirm": true}`.** Without it you get the same list of names as a preview.
- **Foods younger than 14 days are kept.**
- **It answers 409 with a sentence when there is nothing to remove**, not 200 with an empty list.
- **"In use" is wider than the old unused-foods list:** recipes, shopping lists, being named as a substitute, or a household having the food on hand.

**What I decided** (recorded under "Cleaning up deletes the foods that are not in use"):
- A food named as a substitute only by another unused food survives this run and goes in a later one. Two unused foods that name each other are never removed.
- Names are sorted ignoring case and accents. `confirm` must be a real boolean, so `"true"` or `1` is refused.
- Under "Food and unit changes notify nobody", clean-up now sends no notification either.

**For you to decide:**
- A cookbook or meal plan rule that filters on a food doesn't count as using it. Should it?
- The web app's "Delete Unused" button still uses the old, narrower list, so it can delete foods that are on hand or used as substitutes. Should it follow the new definition?

**Not checked:**
- I didn't run the full test suite or test on PostgreSQL.
- The `semgrep` rules weren't run because it isn't installed.
- The new TypeScript types in `recipe.ts` are generated, but the ESLint pass and frontend checks couldn't run without frontend dependencies.
- The generator also showed that `meal-plan.ts` was already out of date before this change (the meal plan copy types are missing). I left it alone.

The work log is at `/work/handoff/worklog.md`.
