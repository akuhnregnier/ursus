# 0-2 / adopt


**1. Skill** 
````
{
 "skill": "ursus-adopt"
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**2. Bash** 
````
git status --short | head -20 && git branch -a && git log --oneline -8 && ls docs/spec && wc -l docs/spec/* 2>/dev/null; ls -R docs/spec
````
<details><summary>result, 510 chars</summary>

````
  main
* spec
7008e92 Skills
e599e96 docs: add the first spec for the server's shopping lists
5c808bd chore: set up the ursus spec
8fcf3f6 Start
README.md
open.md
product
technical
     51 docs/spec/README.md
     83 docs/spec/open.md
      0 docs/spec/product
      0 docs/spec/technical
    134 total
docs/spec:
README.md
open.md
product
technical

docs/spec/product:
shopping-lists

docs/spec/product/shopping-lists:
general.md
items.md
lists.md
recipes.md

docs/spec/technical:
general.md
shopping-lists.md
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/spec && cat README.md open.md; for f in product/shopping-lists/*.md technical/*.md; do echo "=================== $f"; cat -n $f; done; ls ../../ci; cat ../../ci/check-spec.sh; git show --stat HEAD HEAD~1 HEAD~2 | cat
````
<details><summary>result, 23972 chars</summary>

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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
- Change an entry wher
... [21472 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/mealie && ls services/household_services repos routes/households; grep -rli "shopping" --include=*.py . | grep -v alembic/ 
````
<details><summary>result, 1919 chars</summary>

````
repos:
__init__.py
_recipe_suggestions.py
_utils.py
all_repositories.py
public_visibility.py
repository_ai_provider.py
repository_cookbooks.py
repository_factory.py
repository_foods.py
repository_generic.py
repository_group.py
repository_household.py
repository_meal_plan_rules.py
repository_meals.py
repository_recipes.py
repository_shopping_list.py
repository_units.py
repository_users.py
seed

routes/households:
__init__.py
controller_cookbooks.py
controller_group_notifications.py
controller_group_recipe_actions.py
controller_household_self_service.py
controller_invitations.py
controller_mealplan.py
controller_mealplan_ical.py
controller_mealplan_rules.py
controller_shopping_lists.py
controller_webhooks.py

services/household_services:
__init__.py
household_service.py
mealplan_ical_service.py
shopping_lists.py
./routes/households/controller_shopping_lists.py
./routes/households/__init__.py
./routes/spa/manifest.py
./routes/groups/controller_labels.py
./schema/recipe/recipe_ingredient.py
./schema/analytics/analytics.py
./schema/household/group_shopping_list.py
./schema/household/group_events.py
./schema/household/__init__.py
./db/models/recipe/api_extras.py
./db/models/recipe/labels.py
./db/models/recipe/recipe.py
./db/models/group/group.py
./db/models/household/shopping_list.py
./db/models/household/__init__.py
./db/models/household/events.py
./db/models/users/users.py
./db/fixes/fix_migration_data.py
./repos/repository_shopping_list.py
./repos/repository_foods.py
./repos/repository_units.py
./repos/repository_factory.py
./app.py
./services/household_services/shopping_lists.py
./services/analytics/service_analytics.py
./services/backups_v2/alchemy_exporter.py
./services/group_services/labels_service.py
./services/scheduler/tasks/delete_old_checked_shopping_list_items.py
./services/scheduler/tasks/__init__.py
./services/urls/url_constructors.py
./services/event_bus_service/event_types.py
````
</details>

**5. Bash** 
````
cat -n services/household_services/shopping_lists.py
````
<details><summary>result, 2154 chars</summary>

````
<persisted-output>
Output too large (35.1KB). Full output saved to: /root/.claude/projects/-work-mealie/8715692e-41d9-4e7b-8e3b-7b56175216c3/tool-results/bwho86lf2.txt

Preview (start and end):
     1	from collections.abc import Iterable
     2	from typing import cast
     3	
     4	from pydantic import UUID4
     5	from sqlalchemy import select
     6	
     7	from mealie.core.exceptions import UnexpectedNone
     8	from mealie.db.models.recipe.ingredient import RecipeIngredientModel
     9	from mealie.repos.all_repositories import get_repositories
    10	from mealie.repos.repository_factory import AllRepositories
    11	from mealie.routes._base.permissions import not_found
[… 33.2KB omitted …]
   691	            if recipe_ref.recipe_id != recipe_id or recipe_ref.recipe_quantity is None:
   692	                continue
   693	
   694	            recipe_ref.recipe_quantity -= recipe_decrement
   695	
   696	            if recipe_ref.recipe_quantity <= 0.0:
   697	                self.list_refs.delete(recipe_ref.id)
   698	
   699	            else:
   700	                self.list_refs.update(recipe_ref.id, recipe_ref)
   701	
   702	            break
   703	
   704	        return self.shopping_lists.get_one(shopping_list.id), items  # type: ignore
   705	
   706	    def create_one_list(self, data: ShoppingListCreate, owner_id: UUID4):
   707	        create_data = data.cast(ShoppingListSave, group_id=self.repos.group_id, user_id=owner_id)
   708	        new_list = self.shopping_lists.create(create_data)  # type: ignore
   709	
   710	        labels = self.repos.group_multi_purpose_labels.page_all(
   711	            PaginationQuery(page=1, per_page=-1, order_by="name", order_direction=OrderDirection.asc)
   712	        )
   713	        label_settings = [
   714	            ShoppingListMultiPurposeLabelCreate(shopping_list_id=new_list.id, label_id=label.id, position=i)
   715	            for i, label in enumerate(labels.items)
   716	        ]
   717	
   718	        self.repos.shopping_list_multi_purpose_labels.create_many(label_settings)
   719	        return self.shopping_lists.get_one(new_list.id)
</persisted-output>
````
</details>

**6. Bash** 
````
cat -n routes/households/controller_shopping_lists.py; cat -n repos/repository_shopping_list.py services/scheduler/tasks/delete_old_checked_shopping_list_items.py
````
<details><summary>result, 18756 chars</summary>

````
     1	from collections.abc import Callable
     2	from functools import cached_property
     3	
     4	from fastapi import APIRouter, Depends, HTTPException, Query, status
     5	from pydantic import UUID4
     6	
     7	from mealie.routes._base.base_controllers import BaseCrudController
     8	from mealie.routes._base.controller import controller
     9	from mealie.routes._base.mixins import HttpRepo
    10	from mealie.schema.household.group_shopping_list import (
    11	    ShoppingListAddRecipeParams,
    12	    ShoppingListAddRecipeParamsBulk,
    13	    ShoppingListCreate,
    14	    ShoppingListItemCreate,
    15	    ShoppingListItemOut,
    16	    ShoppingListItemPagination,
    17	    ShoppingListItemsCollectionOut,
    18	    ShoppingListItemUpdate,
    19	    ShoppingListItemUpdateBulk,
    20	    ShoppingListMultiPurposeLabelUpdate,
    21	    ShoppingListOut,
    22	    ShoppingListPagination,
    23	    ShoppingListRemoveRecipeParams,
    24	    ShoppingListSave,
    25	    ShoppingListSummary,
    26	    ShoppingListUpdate,
    27	)
    28	from mealie.schema.response.pagination import PaginationQuery
    29	from mealie.schema.response.responses import SuccessResponse
    30	from mealie.services.event_bus_service.event_types import (
    31	    EventOperation,
    32	    EventShoppingListData,
    33	    EventShoppingListItemBulkData,
    34	    EventTypes,
    35	)
    36	from mealie.services.household_services.shopping_lists import ShoppingListService
    37	
    38	item_router = APIRouter(prefix="/households/shopping/items", tags=["Households: Shopping List Items"])
    39	
    40	
    41	def publish_list_item_events(publisher: Callable, items_collection: ShoppingListItemsCollectionOut) -> None:
    42	    items_by_list_id: dict[UUID4, list[ShoppingListItemOut]]
    43	    if items_collection.created_items:
    44	        items_by_list_id = {}
    45	        for item in items_collection.created_items:
    46	            items_by_list_id.setdefault(item.shopping_list_id, []).append(item)
    47	
    48	        for shopping_list_id, items in items_by_list_id.items():
    49	            publisher(
    50	                EventTypes.shopping_list_updated,
    51	                document_data=EventShoppingListItemBulkData(
    52	                    operation=EventOperation.create,
    53	                    shopping_list_id=shopping_list_id,
    54	                    shopping_list_item_ids=[item.id for item in items],
    55	                ),
... [16256 more characters]
````
</details>

**7. Bash** 
````
cat -n db/models/household/shopping_list.py schema/household/group_shopping_list.py
````
<details><summary>result, 22474 chars</summary>

````
     1	from contextvars import ContextVar
     2	from datetime import UTC, datetime
     3	from typing import TYPE_CHECKING
     4	
     5	from sqlalchemy import Boolean, Float, ForeignKey, Integer, String, UniqueConstraint, event, orm
     6	from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
     7	from sqlalchemy.ext.orderinglist import ordering_list
     8	from sqlalchemy.orm import Mapped, mapped_column
     9	
    10	from mealie.db.models.recipe.api_extras import ShoppingListExtras, ShoppingListItemExtras, api_extras
    11	from mealie.db.models.recipe.labels import MultiPurposeLabel
    12	
    13	from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
    14	from .._model_utils.auto_init import AutoInitOptions, auto_init
    15	from .._model_utils.guid import GUID
    16	from ..recipe.ingredient import IngredientFoodModel, IngredientUnitModel
    17	
    18	if TYPE_CHECKING:
    19	    from ..group import Group
    20	    from ..recipe import RecipeModel
    21	    from ..users import User
    22	    from .household import Household
    23	
    24	
    25	class ShoppingListItemRecipeReference(BaseMixins, SqlAlchemyBase):
    26	    __tablename__ = "shopping_list_item_recipe_reference"
    27	    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    28	
    29	    shopping_list_item: Mapped[ShoppingListItem] = orm.relationship(
    30	        "ShoppingListItem", back_populates="recipe_references"
    31	    )
    32	    shopping_list_item_id: FilterableColumn[GUID] = mapped_column(
    33	        GUID, ForeignKey("shopping_list_items.id"), primary_key=True, index=True
    34	    )
    35	
    36	    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
    37	    recipe: Mapped[RecipeModel | None] = orm.relationship("RecipeModel", back_populates="shopping_list_item_refs")
    38	    recipe_quantity: FilterableColumn[float] = mapped_column(Float, nullable=False)
    39	    recipe_scale: FilterableColumn[float] = mapped_column(Float, default=1)
    40	    recipe_note: FilterableColumn[str | None] = mapped_column(String)
    41	
    42	    group_id: AssociationProxy[GUID] = association_proxy("shopping_list_item", "group_id")
    43	    household_id: AssociationProxy[GUID] = association_proxy("shopping_list_item", "household_id")
    44	
    45	    @auto_init()
    46	    def __init__(self, **_) -> None:
    47	        pass
 
... [19974 more characters]
````
</details>

**8. Bash** 
````
sed -n 1,260p services/household_services/shopping_lists.py
````
<details><summary>result, 11623 chars</summary>

````
from collections.abc import Iterable
from typing import cast

from pydantic import UUID4
from sqlalchemy import select

from mealie.core.exceptions import UnexpectedNone
from mealie.db.models.recipe.ingredient import RecipeIngredientModel
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
from mealie.routes._base.permissions import not_found
from mealie.schema.household.group_shopping_list import (
    ShoppingListAddRecipeParamsBulk,
    ShoppingListCreate,
    ShoppingListItemBase,
    ShoppingListItemCreate,
    ShoppingListItemOut,
    ShoppingListItemRecipeRefCreate,
    ShoppingListItemRecipeRefOut,
    ShoppingListItemRecipeRefUpdate,
    ShoppingListItemsCollectionOut,
    ShoppingListItemUpdate,
    ShoppingListItemUpdateBulk,
    ShoppingListMultiPurposeLabelCreate,
    ShoppingListOut,
    ShoppingListSave,
)
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodOut,
    IngredientUnitCreate,
    IngredientUnitOut,
    RecipeIngredient,
)
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.services.parser_services._base import DataMatcher
from mealie.services.parser_services.parser_utils import UnitConverter, merge_quantity_and_unit


class ShoppingListService:
    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80

    def __init__(self, repos: AllRepositories):
        self.repos = repos
        self.shopping_lists = repos.group_shopping_lists
        self.list_items = repos.group_shopping_list_item
        self.list_item_refs = repos.group_shopping_list_item_references
        self.list_refs = repos.group_shopping_list_recipe_refs
        self.data_matcher = DataMatcher(self.repos, food_fuzzy_match_threshold=self.DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD)

    def _unit_of(self, item: ShoppingListItemBase) -> IngredientUnitOut | IngredientUnitCreate | None:
        """The item's unit, looked up by id when only the id is set."""
        if item.unit:
            return item.unit
        return self.data_matcher.units_by_id.get(item.unit_id) if item.unit_id else None

    def can_merge(self, item1: ShoppingListItemBase, item2: ShoppingListItemBase) -> bool:
        """Check to see if this item can be merged with another item"""

        if any(
            [
                item1.checked,
                item2.checked,
                item1.food_id != item2.food_id,
            ]
        ):
            return False

        # check if units 
... [9123 more characters]
````
</details>

**9. Bash** 
````
sed -n 260,480p services/household_services/shopping_lists.py
````
<details><summary>result, 9310 chars</summary>

````
        recipe_ids_by_list: dict[UUID4, set[UUID4]] = {}
        for item in unchecked_items:
            if item.id not in checked_item_ids:
                continue

            recipe_ids_by_list.setdefault(item.shopping_list_id, set()).update(
                ref.recipe_id for ref in item.recipe_references
            )

        return recipe_ids_by_list

    def find_matching_label(self, item: ShoppingListItemBase) -> UUID4 | None:
        if item.label_id:
            return item.label_id
        if item.food:
            return item.food.label_id

        food_search = self.data_matcher.find_food_match(item.display)
        return food_search.label_id if food_search else None

    def _require_lists_in_scope(self, list_ids: Iterable[UUID4]) -> None:
        """Raise 404 unless every list is visible to the caller's household."""

        for list_id in set(list_ids):
            if self.shopping_lists.get_one(list_id) is None:
                raise not_found()

    def bulk_create_items(
        self, create_items: list[ShoppingListItemCreate], auto_find_labels=True
    ) -> ShoppingListItemsCollectionOut:
        """
        Create a list of items, merging into existing ones where possible.
        Optionally try to find a label for each item if one isn't provided using the item's food data or display name.
        """

        self._require_lists_in_scope(item.shopping_list_id for item in create_items)

        # consolidate items to be created
        consolidated_create_items: list[ShoppingListItemCreate] = []
        for create_item in create_items:
            merged = False
            for i, filtered_item in enumerate(consolidated_create_items):
                if not self.can_merge(create_item, filtered_item):
                    continue

                consolidated_create_items[i] = self.merge_items(create_item, filtered_item).cast(ShoppingListItemCreate)
                merged = True
                break

            if not merged:
                consolidated_create_items.append(create_item)

        create_items = consolidated_create_items
        filtered_create_items: list[ShoppingListItemCreate] = []

        # check to see if we can merge into any existing items
        update_items: list[ShoppingListItemUpdateBulk] = []
        existing_items_map: dict[UUID4, list[ShoppingListItemOut]] = {}
        for create_item in create_items:
            if create_item.shopping_list_id not in existing_items_map:
                query = Pagin
... [6810 more characters]
````
</details>

**10. Bash** 
````
sed -n 480,725p services/household_services/shopping_lists.py
````
<details><summary>result, 9998 chars</summary>

````
                raise UnexpectedNone("Recipe not found")

            recipe_ingredients = recipe.recipe_ingredient

        list_items: list[ShoppingListItemCreate] = []
        for ingredient in recipe_ingredients:
            sub_recipe = ingredient.referenced_recipe
            if sub_recipe is not None and sub_recipe.id is not None:
                # Recursively process sub-recipe ingredients
                sub_scale = (ingredient.quantity or 1) * scale
                sub_items = self.get_shopping_list_items_from_recipe(
                    list_id,
                    sub_recipe.id,
                    sub_scale,
                    sub_recipe.recipe_ingredient,
                    skip_on_hand,
                )
                list_items.extend(sub_items)
                continue

            if isinstance(ingredient.food, IngredientFoodOut):
                if skip_on_hand and self._is_on_hand(list_id, ingredient.food):
                    continue
                food_id = ingredient.food.id
                label_id = ingredient.food.label_id
            else:
                food_id = None
                label_id = None

            if isinstance(ingredient.unit, IngredientUnitOut):
                unit_id = ingredient.unit.id

            else:
                unit_id = None

            new_item = ShoppingListItemCreate(
                shopping_list_id=list_id,
                note=ingredient.note,
                quantity=ingredient.quantity * scale if ingredient.quantity else 0,
                food_id=food_id,
                label_id=label_id,
                unit_id=unit_id,
                recipe_references=[
                    ShoppingListItemRecipeRefCreate(
                        recipe_id=recipe_id,
                        recipe_quantity=ingredient.quantity,
                        recipe_scale=scale,
                        recipe_note=ingredient.note or None,
                    )
                ],
            )

            # some recipes have the same ingredient multiple times, so we check to see if we can combine them
            merged = False
            for existing_item in list_items:
                if not self.can_merge(existing_item, new_item):
                    continue

                # since this is the same recipe, we combine the quanities, rather than the scales
                # all items will have exactly one recipe reference
                if ingredient.quantity:
                    existing_item.quant
... [7498 more characters]
````
</details>

**11. Bash** 
````
cat -n repos/repository_generic.py | sed -n 30,460p; cat routes/_base/base_controllers.py | sed -n 90,230p; cat routes/_base/mixins.py
````
<details><summary>result, 27693 chars</summary>

````
    30	class RepositoryGeneric[Schema: MealieModel, Model: SqlAlchemyBase]:
    31	    """A Generic BaseAccess Model method to perform common operations on the database
    32	
    33	    Args:
    34	        Schema: Represents the Pydantic Model
    35	        Model: Represents the SqlAlchemyModel Model
    36	
    37	    Subclasses that coerce their own input (to set slugs, owners and so on) narrow the
    38	    accepted input of create, update and patch to their own schema. Those overrides
    39	    carry `# type: ignore[override]` on purpose.
    40	    """
    41	
    42	    session: Session
    43	
    44	    _group_id: UUID4 | None = None
    45	    _household_id: UUID4 | None = None
    46	
    47	    def __init__(
    48	        self,
    49	        session: Session,
    50	        primary_key: str,
    51	        sql_model: type[Model],
    52	        schema: type[Schema],
    53	    ) -> None:
    54	        self.session = session
    55	        self.primary_key = primary_key
    56	        self.model = sql_model
    57	        self.schema = schema
    58	
    59	        self.logger = get_logger()
    60	
    61	    @property
    62	    def group_id(self) -> UUID4 | None:
    63	        return self._group_id
    64	
    65	    @property
    66	    def household_id(self) -> UUID4 | None:
    67	        return self._household_id
    68	
    69	    @property
    70	    def column_aliases(self) -> dict[str, ColumnElement]:
    71	        return {}
    72	
    73	    def _random_seed(self) -> str:
    74	        return str(datetime.now(tz=UTC))
    75	
    76	    def _log_exception(self, e: Exception) -> None:
    77	        self.logger.error(f"Error processing query for Repo model={self.model.__name__} schema={self.schema.__name__}")
    78	        self.logger.error(e)
    79	
    80	    def _query(self, override_schema: type[MealieModel] | None = None, with_options=True):
    81	        q = select(self.model)
    82	        if with_options:
    83	            schema = override_schema or self.schema
    84	            return q.options(*schema.loader_options())
    85	        else:
    86	            return q
    87	
    88	    def _filter_builder(self, **kwargs) -> dict[str, Any]:
    89	        dct = {}
    90	        if self.group_id:
    91	            dct["group_id"] = self.group_id
    92	
    93	        if self.household_id:
    94	            dct["household_id"] = self.household_id
    95	
    96	        return {**dct, **kwargs}
    97	
   
... [25193 more characters]
````
</details>

I'm reading the code behind each spec sentence: the list service and repositories are done, and the event, scheduler, merge and on-hand paths are next.


**12. Bash** 
````
sed -n '/def merge_quantity_and_unit/,+60p' services/parser_services/parser_utils/unit_utils.py 2>/dev/null; ls services/parser_services/parser_utils*; grep -n "class UnitConverter" -A75 services/parser_services/parser_utils/unit_utils.py; grep -rn "def merge\b\|def merge(" -A45 repos/repository_foods.py repos/repository_units.py; cat services/group_services/labels_service.py routes/groups/controller_labels.py
````
<details><summary>result, 15191 chars</summary>

````
def merge_quantity_and_unit[T: IngredientUnitCreate](
    qty_1: float, unit_1: T, qty_2: float, unit_2: T
) -> tuple[float, T]:
    """
    Merge a quantity and unit.

    Returns tuple[quantity, unit]
    """

    if not (unit_1.standard_quantity and unit_1.standard_unit and unit_2.standard_quantity and unit_2.standard_unit):
        raise ValueError("Both units must contain standardized unit data")

    PINT_UNIT_1_TXT = "_mealie_unit_1"
    PINT_UNIT_2_TXT = "_mealie_unit_2"

    uc = UnitConverter(private_registry=True)

    # pre-process units to account for ounce -> fluid_ounce conversion
    unit_1_standard = uc.parse(unit_1.standard_unit, strict=True)
    unit_2_standard = uc.parse(unit_2.standard_unit, strict=True)
    unit_1_standard, unit_2_standard = uc._resolve_ounce(unit_1_standard, unit_2_standard)

    # create custon unit definition so pint can handle them natively
    uc.ureg.define(f"{PINT_UNIT_1_TXT} = {unit_1.standard_quantity} * {unit_1_standard}")
    uc.ureg.define(f"{PINT_UNIT_2_TXT} = {unit_2.standard_quantity} * {unit_2_standard}")

    pint_unit_1 = uc.parse(PINT_UNIT_1_TXT)
    pint_unit_2 = uc.parse(PINT_UNIT_2_TXT)

    merged_q, merged_u = uc.merge(qty_1, pint_unit_1, qty_2, pint_unit_2)

    # Convert to the bigger unit if quantity >= 1, else the smaller unit
    merged_q, merged_u = uc.convert(merged_q, merged_u, max(pint_unit_1, pint_unit_2))
    if abs(merged_q) < 1:
        merged_q, merged_u = uc.convert(merged_q, merged_u, min(pint_unit_1, pint_unit_2))

    if str(merged_u) == PINT_UNIT_1_TXT:
        return merged_q, unit_1
    else:
        return merged_q, unit_2
__init__.py
string_utils.py
unit_utils.py
30:class UnitConverter:
31-    def __init__(self, *, private_registry: bool = False):
32-        """Converters share one registry, since building one is expensive.
33-
34-        Pass `private_registry` before calling `define` on `ureg`, so the definition does not
35-        reach every other converter.
36-        """
37-
38-        if private_registry:
39-            from pint import UnitRegistry
40-
41-            self.ureg = UnitRegistry()
42-        else:
43-            self.ureg = _shared_unit_registry()
44-
45-    def _resolve_ounce(self, unit_1: Unit, unit_2: Unit) -> tuple[Unit, Unit]:
46-        """
47-        Often times "ounce" is used in place of "fluid ounce" in recipes.
48-        When trying to convert/combine ounces with a volume, we can assume it should have been a fluid ounce.
49-        This fu
... [12691 more characters]
````
</details>

**13. Bash** 
````
cat services/event_bus_service/event_bus_listeners.py | sed -n 1,110p; grep -n "def dispatch" -A45 services/event_bus_service/event_bus_service.py; grep -n "trim\|delete_old_checked\|daily\|register" app.py; cat services/scheduler/scheduler_service.py | sed -n 1,120p
````
<details><summary>result, 9081 chars</summary>

````
import contextlib
import json
from abc import ABC, abstractmethod
from collections.abc import Generator
from datetime import UTC, datetime
from typing import cast
from urllib.parse import parse_qs, urlencode, urlsplit, urlunsplit

from fastapi.encoders import jsonable_encoder
from pydantic import UUID4
from sqlalchemy import and_, or_, select
from sqlalchemy.orm.session import Session
from sqlalchemy.sql.elements import ColumnElement

from mealie.db.db_setup import session_context
from mealie.db.models.household.webhooks import GroupWebhooksModel
from mealie.repos.repository_factory import AllRepositories
from mealie.schema.household.group_events import GroupEventNotifierPrivate
from mealie.schema.household.webhook import WebhookOut

from .event_types import Event, EventDocumentType, EventTypes, EventWebhookData
from .publisher import ApprisePublisher, PublisherLike, WebhookPublisher


class EventListenerBase(ABC):
    _session: Session | None = None
    _repos: AllRepositories | None = None

    def __init__(self, group_id: UUID4, household_id: UUID4, publisher: PublisherLike) -> None:
        self.group_id = group_id
        self.household_id = household_id
        self.publisher = publisher
        self._session = None
        self._repos = None

    @abstractmethod
    def get_subscribers(self, event: Event) -> list:
        """Get a list of all subscribers to this event"""
        ...

    @abstractmethod
    def publish_to_subscribers(self, event: Event, subscribers: list) -> None:
        """Publishes the event to all subscribers"""
        ...

    @contextlib.contextmanager
    def ensure_session(self) -> Generator[Session]:
        """
        ensure_session ensures that a session is available for the caller by checking if a session
        was provided during construction, and if not, creating a new session with the `with_session`
        function and closing it when the context manager exits.

        This is _required_ when working with sessions inside an event bus listener where the listener
        may be constructed during a request where the session is provided by the request, but the when
        run as a scheduled task, the session is not provided and must be created.
        """
        if self._session is None:
            with session_context() as session:
                self._session = session
                yield self._session
        else:
            yield self._session

    @contextlib.contextmanager
    def ensure_repos(self, 
... [6581 more characters]
````
</details>

**14. Bash** 
````
cat routes/households/__init__.py; grep -rn "def get_current_user\b" -A50 core/dependencies/dependencies.py; grep -rn "shopping" routes/users routes/admin routes/households/controller_household_self_service.py services/user_services db/models/users services/group_services 2>/dev/null; grep -rn "households_with_ingredient_food" db/models schema/recipe/recipe_ingredient.py repos/repository_foods.py | head -20
````
<details><summary>result, 6164 chars</summary>

````
from fastapi import APIRouter

from . import (
    controller_cookbooks,
    controller_group_notifications,
    controller_group_recipe_actions,
    controller_household_self_service,
    controller_invitations,
    controller_mealplan,
    controller_mealplan_ical,
    controller_mealplan_rules,
    controller_shopping_lists,
    controller_webhooks,
)

router = APIRouter()

router.include_router(controller_cookbooks.router)
router.include_router(controller_group_notifications.router)
router.include_router(controller_group_recipe_actions.router)
router.include_router(controller_household_self_service.router)
router.include_router(controller_invitations.router)
router.include_router(controller_shopping_lists.router)
router.include_router(controller_shopping_lists.item_router)
router.include_router(controller_webhooks.router)

# mealplan_rules and mealplan_ical must be added before mealplan due to the way the routes are defined
router.include_router(controller_mealplan_rules.router)
router.include_router(controller_mealplan_ical.router)
router.include_router(controller_mealplan_ical.public_router)
router.include_router(controller_mealplan.router)
102:def get_current_user(
103-    token: str = Depends(get_auth_token),
104-    session=Depends(generate_session),
105-) -> PrivateUser:
106-    try:
107-        payload = jwt.decode(token, settings.SECRET, algorithms=[ALGORITHM])
108-        user_id: str | None = payload.get("sub")
109-        long_token: str | None = payload.get("long_token")
110-
111-        if long_token is not None:
112-            return validate_long_live_token(session, token, payload.get("id"))
113-
114-        if user_id is None:
115-            raise credentials_exception
116-
117-        token_data = TokenData(user_id=user_id)
118-    except PyJWTError as e:
119-        raise credentials_exception from e
120-
121-    repos = get_repositories(session, group_id=None, household_id=None)
122-
123-    user = repos.users.get_one(token_data.user_id, "id", any_case=False)
124-
125-    # If we don't commit here, lazy-loads from user relationships will leave some table lock in postgres
126-    # which can cause quite a bit of pain further down the line
127-    session.commit()
128-    if user is None:
129-        raise credentials_exception
130-
131-    # A password change invalidates everything issued before it. Tokens minted before `iat` existed
132-    # carry no issue time, and since they necessarily predate any password change, they fail clo
... [3664 more characters]
````
</details>

**15. Bash** 
````
grep -n "class DataMatcher" -A130 services/parser_services/_base.py; grep -n "def display\|def _format_display\|def _format\w*\|def format_display\|def validate_quantity\|def calculate_display\|display" schema/recipe/recipe_ingredient.py; sed -n 195,340p schema/recipe/recipe_ingredient.py
````
<details><summary>result, 11314 chars</summary>

````
21:class DataMatcher:
22-    def __init__(
23-        self,
24-        repos: AllRepositories,
25-        food_fuzzy_match_threshold: int = 85,
26-        unit_fuzzy_match_threshold: int = 70,
27-    ) -> None:
28-        self.repos = repos
29-
30-        self._food_fuzzy_match_threshold = food_fuzzy_match_threshold
31-        self._unit_fuzzy_match_threshold = unit_fuzzy_match_threshold
32-
33-        self._foods_by_id: dict[UUID4, IngredientFoodOut] | None = None
34-        self._units_by_id: dict[UUID4, IngredientUnitOut] | None = None
35-
36-        self._foods_by_alias: dict[str, IngredientFoodOut] | None = None
37-        self._units_by_alias: dict[str, IngredientUnitOut] | None = None
38-
39-    @property
40-    def foods_by_id(self) -> dict[UUID4, IngredientFoodOut]:
41-        if self._foods_by_id is None:
42-            foods_repo = self.repos.ingredient_foods
43-            query = PaginationQuery(page=1, per_page=-1)
44-            all_foods = foods_repo.page_all(query).items
45-            self._foods_by_id = {food.id: food for food in all_foods}
46-
47-        return self._foods_by_id
48-
49-    @property
50-    def units_by_id(self) -> dict[UUID4, IngredientUnitOut]:
51-        if self._units_by_id is None:
52-            units_repo = self.repos.ingredient_units
53-            query = PaginationQuery(page=1, per_page=-1)
54-            all_units = units_repo.page_all(query).items
55-            self._units_by_id = {unit.id: unit for unit in all_units}
56-
57-        return self._units_by_id
58-
59-    @property
60-    def foods_by_alias(self) -> dict[str, IngredientFoodOut]:
61-        if self._foods_by_alias is None:
62-            foods_by_alias: dict[str, IngredientFoodOut] = {}
63-            for food in self.foods_by_id.values():
64-                if food.name:
65-                    foods_by_alias[IngredientFoodModel.normalize(food.name)] = food
66-                if food.plural_name:
67-                    foods_by_alias[IngredientFoodModel.normalize(food.plural_name)] = food
68-
69-                for alias in food.aliases or []:
70-                    if alias.name:
71-                        foods_by_alias[IngredientFoodModel.normalize(alias.name)] = food
72-
73-            self._foods_by_alias = foods_by_alias
74-
75-        return self._foods_by_alias
76-
77-    @property
78-    def units_by_alias(self) -> dict[str, IngredientUnitOut]:
79-        if self._units_by_alias is None:
80-            units_by_alias: dict[str, Ingredien
... [8814 more characters]
````
</details>

**16. Bash** 
````
grep -n "class SqlAlchemyBase\|updated_at\|created_at" -A2 db/models/_model_base.py; grep -n "def update\b\|def update(" -A30 db/models/_model_base.py; grep -n "def auto_init\|def handle_one_to\|exclude\|def _default\|for key\|setattr\|def wrapper" -B1 -A4 db/models/_model_utils/auto_init.py; grep -n "def api_extras" -A35 db/models/recipe/api_extras.py
````
<details><summary>result, 6422 chars</summary>

````
18:class SqlAlchemyBase(DeclarativeBase):
19-    id: Mapped[int] = mapped_column(Integer, primary_key=True)
20:    created_at: FilterableColumn[datetime | None] = mapped_column(NaiveDateTime, default=get_utc_now, index=True)
21-    update_at: FilterableColumn[datetime | None] = mapped_column(
22-        NaiveDateTime, default=get_utc_now, onupdate=get_utc_now
--
26:    def updated_at(cls) -> Mapped[datetime | None]:
27-        return synonym("update_at")
28-
41:    def update(self, *args, **kwargs):
42-        self.__init__(*args, **kwargs)
43-
44-        # sqlalchemy doesn't like this method to remove all instances of a 1:many relationship,
45-        # so we explicitly check for that here
46-        for k, v in kwargs.items():
47-            if hasattr(self, k) and v == []:
48-                setattr(self, k, v)
16-
17:def _default_exclusion() -> set[str]:
18-    return {"id"}
19-
20-
21-class AutoInitOptions(TypedDict, total=False):
--
25-    """Attribute to look related rows up by, instead of the primary key."""
26:    exclude: Iterable[str]
27-    """Keyword arguments for `auto_init` to skip, because the model's `__init__` handles them."""
28-
29-
30-class AutoInitConfig(BaseModel):
--
35-    get_attr: str | None = None
36:    exclude: set = Field(default_factory=_default_exclusion)
37-    # auto_create: bool = False
38-
39-
40-def _get_config(relation_cls: type[SqlAlchemyBase], *, protect_primary_key: bool = True) -> AutoInitConfig:
--
43-
44:    `protect_primary_key` merges the default `{"id"}` exclusion into the model's own `exclude`.
45-    """
46-    cfg = AutoInitConfig()
47-    options: AutoInitOptions | None = getattr(relation_cls, "model_config", None)
48-    if not options:
--
53-
54:    if "exclude" in options:
55:        exclude = set(options["exclude"])
56:        cfg.exclude = cfg.exclude | exclude if protect_primary_key else exclude
57-
58-    return cfg
59-
60-
--
110-
111:def handle_one_to_many_list(
112-    session: Session,
113-    get_attr,
114-    relation_cls: type[SqlAlchemyBase],
115-    all_elements: list[dict] | list[str],
--
142-        elif isinstance(elem, dict):
143:            for key, value in elem.items():
144:                if key not in cfg.exclude and key not in _OWNERSHIP_COLUMNS:
145:                    setattr(existing_elem, key, value)
146-
147-        updated_elems.append(existing_elem)
148-
149-    new_elems = [safe_call(relation_cls, elem.copy(), session=session) for elem in elems_to_create]
--
152-
153:def 
... [3922 more characters]
````
</details>

**17. Bash** 
````
grep -n "shopping" -B3 -A8 db/models/recipe/recipe.py db/models/recipe/labels.py db/models/group/group.py; sed -n 95,125p db/models/users/users.py; grep -rn "def delete_one\|def delete(\|reassign\|\.user_id = \|def update_one" -A8 routes/admin/admin_management_users.py routes/users/crud.py repos/repository_users.py routes/admin/admin_management_households.py | head -90; grep -rn "def delete\b\|def delete(" -A30 repos/repository_recipes.py | head -50
````
<details><summary>result, 13742 chars</summary>

````
db/models/recipe/recipe.py-153-    )
db/models/recipe/recipe.py-154-
db/models/recipe/recipe.py-155-    # Shopping List Refs
db/models/recipe/recipe.py:156:    shopping_list_refs: Mapped[list[ShoppingListRecipeReference]] = orm.relationship(
db/models/recipe/recipe.py-157-        "ShoppingListRecipeReference",
db/models/recipe/recipe.py-158-        back_populates="recipe",
db/models/recipe/recipe.py-159-        cascade="all, delete-orphan",
db/models/recipe/recipe.py-160-    )
db/models/recipe/recipe.py:161:    shopping_list_item_refs: Mapped[list[ShoppingListItemRecipeReference]] = orm.relationship(
db/models/recipe/recipe.py-162-        "ShoppingListItemRecipeReference",
db/models/recipe/recipe.py-163-        back_populates="recipe",
db/models/recipe/recipe.py-164-        cascade="all, delete-orphan",
db/models/recipe/recipe.py-165-    )
db/models/recipe/recipe.py-166-
db/models/recipe/recipe.py-167-    # Automatically updated by sqlalchemy event, do not write to this manually
db/models/recipe/recipe.py-168-    name_normalized: FilterableColumn[str] = mapped_column(sa.String, nullable=False, index=True)
db/models/recipe/recipe.py-169-    description_normalized: FilterableColumn[str | None] = mapped_column(sa.String, index=True)
--
db/models/recipe/labels.py-10-
db/models/recipe/labels.py-11-if TYPE_CHECKING:
db/models/recipe/labels.py-12-    from ..group.group import Group
db/models/recipe/labels.py:13:    from ..household.shopping_list import ShoppingListItem, ShoppingListMultiPurposeLabel
db/models/recipe/labels.py-14-    from . import IngredientFoodModel
db/models/recipe/labels.py-15-
db/models/recipe/labels.py-16-
db/models/recipe/labels.py-17-class MultiPurposeLabel(SqlAlchemyBase, BaseMixins):
db/models/recipe/labels.py-18-    __tablename__ = "multi_purpose_labels"
db/models/recipe/labels.py-19-    __table_args__ = (UniqueConstraint("name", "group_id", name="multi_purpose_labels_name_group_id_key"),)
db/models/recipe/labels.py-20-
db/models/recipe/labels.py-21-    id: FilterableColumn[GUID] = mapped_column(GUID, default=GUID.generate, primary_key=True)
--
db/models/recipe/labels.py-25-    group_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
db/models/recipe/labels.py-26-    group: Mapped[Group] = orm.relationship("Group", back_populates="labels")
db/models/recipe/labels.py-27-
db/models/recipe/labels.py:28:    shopping_list_items: Mapped[list[ShoppingListItem]] = orm.relationship("ShoppingListI
... [11242 more characters]
````
</details>

**18. Bash** 
````
sed -n 62,152p db/models/_model_utils/auto_init.py; sed -n 186,218p db/models/_model_utils/auto_init.py; grep -n "UpdatedAtField" -A8 schema/_mealie/mealie_model.py | head -30; sed -n 70,100p repos/repository_users.py; grep -n "def _delete_recipe" -A20 repos/repository_recipes.py
````
<details><summary>result, 7481 chars</summary>

````
    """Returns the primary key attribute of the related class as a string.

    Args:
        relation_cls (DeclarativeMeta): The SQLAlchemy class to get the primary_key from

    Returns:
        Any: [description]
    """

    cfg = _get_config(relation_cls)

    try:
        get_attr = cfg.get_attr
        if get_attr is None:
            get_attr = relation_cls.__table__.primary_key.columns.keys()[0]
    except Exception:
        get_attr = "id"
    return get_attr


# Ownership columns of a related row never come from a nested payload. Moving a row between
# groups or households is not something a payload may do.
_OWNERSHIP_COLUMNS = frozenset({"group_id", "household_id"})


def _is_group_scoped(relation_cls: type[SqlAlchemyBase], group_id) -> bool:
    # Only a real `group_id` column counts. Models such as LongLiveToken proxy `group_id` through
    # their owner; scoping them to the parent's group misses existing rows when that group changes.
    return group_id is not None and "group_id" in inspect(relation_cls).columns


def _lookup_stmt(relation_cls: type[SqlAlchemyBase], lookup_attr: str, value, group_id):
    """Select the related row by `lookup_attr`, limited to `group_id` when the model is group-scoped.

    Without `group_id` (the parent carries no group) the lookup stays unscoped.
    """
    stmt = select(relation_cls).filter_by(**{lookup_attr: value})
    if _is_group_scoped(relation_cls, group_id):
        stmt = stmt.where(relation_cls.group_id == group_id)
    return stmt


def handle_many_to_many(session, get_attr, relation_cls, all_elements: list[dict], group_id=None):
    """
    Proxy call to `handle_one_to_many_list` for many-to-many relationships. Because functionally, they do the same
    """
    return handle_one_to_many_list(session, get_attr, relation_cls, all_elements, group_id)


def handle_one_to_many_list(
    session: Session,
    get_attr,
    relation_cls: type[SqlAlchemyBase],
    all_elements: list[dict] | list[str],
    group_id=None,
):
    elems_to_create: list[dict] = []
    updated_elems: list[dict] = []

    cfg = _get_config(relation_cls)
    scoped = _is_group_scoped(relation_cls, group_id)

    for elem in all_elements:
        elem_id = elem.get(get_attr, None) if isinstance(elem, dict) else elem
        stmt = _lookup_stmt(relation_cls, get_attr, elem_id, group_id)
        existing_elem = session.execute(stmt).scalars().one_or_none()

        if existing_elem is None and isinstance(elem, dict):
            
... [4981 more characters]
````
</details>

**19. Bash** 
````
cd /work/mealie && ls tests/integration_tests/user_household_tests/ | grep -i shop; grep -rn "def test.*\(extra\|omit\|unit\|on_hand\|merge\|label\|owner\|household\)" tests/integration_tests/user_household_tests/test_group_shopping_list*.py | head -60
````
<details><summary>result, 2404 chars</summary>

````
test_group_shopping_list_items.py
test_group_shopping_lists.py
test_shopping_list_labels.py
tests/integration_tests/user_household_tests/test_group_shopping_list_items.py:113:def test_shopping_list_items_auto_assign_label_with_food_without_label(
tests/integration_tests/user_household_tests/test_group_shopping_list_items.py:129:def test_shopping_list_items_auto_assign_label_with_food_with_label(
tests/integration_tests/user_household_tests/test_group_shopping_list_items.py:150:def test_shopping_list_items_auto_assign_label_with_food_search(
tests/integration_tests/user_household_tests/test_group_shopping_list_items.py:374:def test_shopping_list_items_add_mergeable(
tests/integration_tests/user_household_tests/test_group_shopping_list_items.py:649:def test_shopping_list_merge_standard_unit(
tests/integration_tests/user_household_tests/test_group_shopping_list_items.py:679:def test_shopping_list_merge_standard_unit_different_foods(
tests/integration_tests/user_household_tests/test_group_shopping_list_items.py:709:def test_shopping_list_merge_standard_unit_incompatible_units(
tests/integration_tests/user_household_tests/test_group_shopping_list_items.py:739:def test_shopping_list_item_extras(
tests/integration_tests/user_household_tests/test_group_shopping_list_items.py:796:def test_shopping_list_items_cannot_update_other_household_items(
tests/integration_tests/user_household_tests/test_group_shopping_list_items.py:831:def test_shopping_list_items_cannot_delete_other_household_items(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:366:def test_shopping_lists_add_cross_household_recipe(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:832:def test_shopping_list_remove_recipe_merged_across_units(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:890:def test_shopping_lists_add_recipe_with_merge(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:972:def test_shopping_lists_add_recipes_with_merge(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1117:def test_shopping_list_add_recipe_scale_merges_duplicate_foods(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1543:def test_shopping_list_extras(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1709:def test_shopping_lists_add_recipe_on_hand_food(
````
</details>

**20. Bash** 
````
cd /work/mealie/mealie && grep -rn "def merge" -A40 repos/_utils.py repos/repository_labels* repos/repository_generic.py 2>/dev/null | head; grep -n "group_multi_purpose_labels\b" -A6 repos/repository_factory.py; grep -rn "class .*Label.*Repository\|class RepositoryLabel\|class RepositoryMultiPurpose" -A60 repos/*.py; grep -rn "group_multi_purpose_labels\|MultiPurposeLabelService\|MultiPurposeLabelSave\|MultiPurposeLabel(" --include=*.py . | grep -v "^./alembic\|^./schema" 
````
<details><summary>result, 7186 chars</summary>

````
534:    def group_multi_purpose_labels(self) -> RepositoryMultiPurposeLabels:
535-        return RepositoryMultiPurposeLabels(
536-            self.session, PK_ID, MultiPurposeLabel, MultiPurposeLabelOut, group_id=self.group_id
537-        )
538-
539-    # ================================================================
540-    # Events
repos/repository_factory.py:208:class RepositoryMultiPurposeLabels(GroupRepositoryGeneric[MultiPurposeLabelOut, MultiPurposeLabel]):
repos/repository_factory.py-209-    def get_empty(self) -> Sequence[MultiPurposeLabel]:
repos/repository_factory.py-210-        stmt = (
repos/repository_factory.py-211-            select(MultiPurposeLabel)
repos/repository_factory.py-212-            .filter(~MultiPurposeLabel.foods.any(), ~MultiPurposeLabel.shopping_list_items.any())
repos/repository_factory.py-213-            .filter_by(**self._filter_builder())
repos/repository_factory.py-214-        )
repos/repository_factory.py-215-        return self.session.execute(stmt).scalars().all()
repos/repository_factory.py-216-
repos/repository_factory.py-217-    def merge(self, from_label: UUID4, to_label: UUID4) -> MultiPurposeLabelOut | None:
repos/repository_factory.py-218-        # Unlike tags/categories, labels are referenced from two independent tables (foods and
repos/repository_factory.py-219-        # shopping list items) rather than a single association table, plus a third table
repos/repository_factory.py-220-        # (shopping list label settings) with a uniqueness constraint on (shopping_list_id, label_id)
repos/repository_factory.py-221-        # that needs the same overlap de-duplication as the tag/category association-table merge.
repos/repository_factory.py-222-        already_in_to_lists = select(ShoppingListMultiPurposeLabel.shopping_list_id).where(
repos/repository_factory.py-223-            ShoppingListMultiPurposeLabel.label_id == to_label
repos/repository_factory.py-224-        )
repos/repository_factory.py-225-
repos/repository_factory.py-226-        try:
repos/repository_factory.py-227-            self.session.execute(
repos/repository_factory.py-228-                update(IngredientFoodModel).where(IngredientFoodModel.label_id == from_label).values(label_id=to_label)
repos/repository_factory.py-229-            )
repos/repository_factory.py-230-            self.session.execute(
repos/repository_factory.py-231-                update(ShoppingListItem).where(ShoppingListItem.label_id == from_label).values(label_id=to_labe
... [4686 more characters]
````
</details>

**21. Bash** 
````
grep -n "class MultiPurposeLabel" -A15 schema/labels/multi_purpose_label.py; sed -n 340,500p schema/recipe/recipe_ingredient.py; grep -n "def validate_quantity" -B4 -A14 schema/recipe/recipe_ingredient.py; grep -n "class RecipeSummary\b" -A20 schema/recipe/recipe.py; grep -n "recipe_ingredient\b\|referenced_recipe" schema/recipe/recipe.py db/models/recipe/ingredient.py | head -30
````
<details><summary>result, 9902 chars</summary>

````
12:class MultiPurposeLabelCreate(MealieModel):
13-    name: str
14-    color: str = "#959595"
15-
16-
17:class MultiPurposeLabelSave(MultiPurposeLabelCreate):
18-    group_id: UUID4
19-
20-
21:class MultiPurposeLabelUpdate(MultiPurposeLabelSave):
22-    id: UUID4
23-
24-
25:class MultiPurposeLabelSummary(MultiPurposeLabelUpdate, MealieOutModel):
26-    _searchable_properties: ClassVar[list[str]] = ["name"]
27-    model_config = ConfigDict(from_attributes=True)
28-
29-
30:class MultiPurposeLabelPagination(PaginationBase):
31-    items: list[MultiPurposeLabelSummary]
32-
33-
34:class MultiPurposeLabelOut(MultiPurposeLabelUpdate, MealieOutModel):
35-    model_config = ConfigDict(from_attributes=True)
36-
37-
38:class MultiPurposeLabelMerge(MealieModel):
39-    from_id: UUID4
40-    to_id: UUID4
    def validate_unit(cls, v):
        if isinstance(v, str):
            return IngredientUnitCreate(name=v)
        else:
            return v

    @field_validator("food", mode="before")
    @classmethod
    def validate_food(cls, v):
        if isinstance(v, str):
            return IngredientFoodCreate(name=v)
        else:
            return v

    def _format_quantity_for_display(self) -> str:
        """How the quantity should be displayed"""

        qty: float | Fraction

        # decimal
        if self.unit and not self.unit.fraction:
            qty = round(self.quantity or 0, INGREDIENT_QTY_PRECISION)
            if qty.is_integer():
                return str(int(qty))

            else:
                return str(qty)

        # fraction
        qty = Fraction(self.quantity or 0).limit_denominator(MAX_INGREDIENT_DENOMINATOR)
        if qty.denominator == 1:
            return str(qty.numerator)

        if qty.numerator <= qty.denominator:
            return display_fraction(qty)

        # convert an improper fraction into a mixed fraction (e.g. 11/4 --> 2 3/4)
        whole_number = 0
        while qty.numerator > qty.denominator:
            whole_number += 1
            qty -= 1

        return f"{whole_number} {display_fraction(qty)}"

    def _format_unit_for_display(self) -> str:
        if not self.unit:
            return ""

        use_plural = self.quantity and self.quantity > 1
        unit_val = ""
        if self.unit.use_abbreviation:
            if use_plural:
                unit_val = self.unit.plural_abbreviation or self.unit.abbreviation
            else:
                unit_val = self.unit.abbreviation

        if not unit_val:
 
... [7402 more characters]
````
</details>

**22. Bash** 
````
cd /work/mealie && grep -rn "getOne\|removeRecipe\|addRecipes\|recipeReferences\|checkedItems\|position" frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-{crud,recipes,sorting,state}.ts 2>/dev/null | head -30; ls frontend/app/composables/shopping-list-page/sub-composables/; grep -rn "createMany\|createBulk\|create-bulk" frontend/app --include=*.vue --include=*.ts | grep -iv "label\|food\|unit" | head; grep -rn -i "shopping" docs/docs/documentation/getting-started/features.md | head -20
````
<details><summary>result, 6923 chars</summary>

````
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-crud.ts:29:      position: shoppingList.value?.listItems?.length || 1,
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-crud.ts:41:      recipeReferences: [],
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-crud.ts:162:    createListItemData.value.position = shoppingList.value?.listItems?.length
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-crud.ts:164:          .map(({ position }) => position || 0)
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-crud.ts:190:    // Set position for unchecked items
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-crud.ts:192:      item.position = idx;
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-crud.ts:206:      labelSetting.position = index;
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-recipes.ts:22:    const { data } = await userApi.shopping.lists.addRecipes(shoppingList.value.id, [{ recipeId }]);
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-recipes.ts:31:  async function removeRecipeReferenceToList(recipeId: string) {
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-recipes.ts:38:    const { data } = await userApi.shopping.lists.removeRecipe(shoppingList.value.id, recipeId);
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-recipes.ts:49:    removeRecipeReferenceToList,
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-sorting.ts:4:  position: number;
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-sorting.ts:16:    // Sort by position ASC, then by createdAt ASC
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-sorting.ts:17:    const posA = a.position ?? 0;
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-sorting.ts:18:    const posB = b.position ?? 0;
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-sorting.ts:37:    listItemGroupsMap.set(checkedItemKey, { position: Number.MAX_SAFE_INTEGER, createdAt: "", items: [] });
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-sorting.ts:49:        listItemGroupsMap.set(key, { position: item.position || 0, createdAt: item.createdAt
... [4423 more characters]
````
</details>

**23. Bash** 
````
cd /work/mealie/frontend/app && f=$(grep -rl "recipeIngredients" components/Domain | head -5); echo $f; grep -n "recipeIngredients\|referencedRecipe\|recipeIncrementQuantity\|recipeScale\|onHand\|householdsWith\|addRecipes" $f | head -60; grep -n "sp_args = " -A8 ../../mealie/db/models/users/users.py; grep -n "def __init__" -A20 ../../mealie/services/event_bus_service/event_bus_service.py | head -40
````
<details><summary>result, 3665 chars</summary>

````
components/Domain/Recipe/RecipeDialogAddToShoppingList.vue
105:      @submit="addRecipesToList()"
151:                v-if="recipeSection.recipeScale > 1"
161:                  ({{ $t("recipe.quantity") }}: {{ recipeSection.recipeScale }})
197:                        :aria-label="parseIngredientText(ingredientData.ingredient, recipeSection.recipeScale, false)"
205:                          :scale="recipeSection.recipeScale"
268:  recipeScale: number;
335:  const onHandIngs: ShoppingListIngredient[] = [];
343:        acc[acc.length - 1].ingredients.push(...onHandIngs);
344:        onHandIngs.length = 0;
349:    const householdsWithFood = ing.ingredient?.food?.householdsWithIngredientFood || [];
350:    if (householdsWithFood.includes(currentHouseholdSlug.value)) {
351:      onHandIngs.push(ing);
360:    sections[sections.length - 1].ingredients.push(...onHandIngs);
369:    const subRecipe = ing.referencedRecipe!;
375:      if (subIng.referencedRecipe) {
379:        const householdsWithFood = subIng.food?.householdsWithIngredientFood || [];
381:          checked: !householdsWithFood.includes(currentHouseholdSlug.value),
390:      recipeScale: parentQuantity * parentScale,
406:        existingSection.recipeScale += recipe.scale;
428:      if (ing.referencedRecipe) {
432:        const householdsWithFood = ing.food?.householdsWithIngredientFood || [];
434:          checked: !householdsWithFood.includes(currentHouseholdSlug.value),
443:      recipeScale: recipe.scale,
502:async function addRecipesToList() {
525:        recipeIncrementQuantity: section.recipeScale,
526:        recipeIngredients: ingredients,
531:  const { error } = await api.shopping.lists.addRecipes(listId, recipeData);
90:    sp_args = {
91-        "back_populates": "user",
92-        "cascade": "all, delete, delete-orphan",
93-        "single_parent": True,
94-    }
95-
96-    tokens: Mapped[list[LongLiveToken]] = orm.relationship(LongLiveToken, **sp_args)
97-    comments: Mapped[list[RecipeComment]] = orm.relationship("RecipeComment", **sp_args)
98-    recipe_timeline_events: Mapped[list[RecipeTimelineEvent]] = orm.relationship("RecipeTimelineEvent", **sp_args)
28:    def __init__(self, event_type: str, item_type: str, item_id: UUID4 | int, **kwargs) -> None:
29-        self.event_type = event_type
30-        self.item_type = item_type
31-        self.item_id = item_id
32-        self.kwargs = kwargs
33-
34-    def dict(self) -> dict:
35-        return {
36-            "event_type": self.even
... [1165 more characters]
````
</details>

**24. Bash** 
````
cd /work/mealie; grep -n "def from_type" -A22 mealie/services/event_bus_service/event_types.py; sed -n 320,540p frontend/app/components/Domain/Recipe/RecipeDialogAddToShoppingList.vue; grep -n "class WebhookEventListener" -A20 mealie/services/event_bus_service/event_bus_listeners.py
````
<details><summary>result, 8426 chars</summary>

````
191:    def from_type(
192-        cls,
193-        event_type: EventTypes,
194-        body: str = "",
195-        translator: Translator | None = None,
196-    ) -> EventBusMessage:
197-        fallback_title = event_type.name.replace("_", " ").title()
198-
199-        if translator:
200-            event_name = event_type.name.replace("_", "-")
201-            title = translator.t(f"notifications.event-title.{event_name}", default=fallback_title)
202-        else:
203-            title = fallback_title
204-
205-        return cls(title=title, body=body)
206-
207-    @field_validator("body")
208-    def populate_body(v):
209-        # if the body is empty, apprise won't send the notification
210-        return v or "generic"
211-
212-
213-class Event(MealieModel):
      selectedShoppingList.value = filteredShoppingLists.value[0];
      openShoppingListIngredientDialog(selectedShoppingList.value);
    }
    else {
      state.shoppingListDialog = true;
      ready.value = true;
    }
  }
  else if (!dialog.value) {
    initState();
  }
});

function buildIngredientSections(ingredients: ShoppingListIngredient[]): ShoppingListIngredientSection[] {
  let currentTitle = "";
  const onHandIngs: ShoppingListIngredient[] = [];
  const sections = ingredients.reduce((acc, ing) => {
    if (ing.ingredient.title) {
      currentTitle = ing.ingredient.title;
    }

    if (!acc.length || currentTitle !== acc[acc.length - 1].sectionName) {
      if (acc.length) {
        acc[acc.length - 1].ingredients.push(...onHandIngs);
        onHandIngs.length = 0;
      }
      acc.push({ sectionName: currentTitle, ingredients: [] });
    }

    const householdsWithFood = ing.ingredient?.food?.householdsWithIngredientFood || [];
    if (householdsWithFood.includes(currentHouseholdSlug.value)) {
      onHandIngs.push(ing);
      return acc;
    }

    acc[acc.length - 1].ingredients.push(ing);
    return acc;
  }, [] as ShoppingListIngredientSection[]);

  if (sections.length) {
    sections[sections.length - 1].ingredients.push(...onHandIngs);
  }
  return sections;
}

async function consolidateRecipesIntoSections(recipes: RecipeWithScale[]) {
  const recipeSectionMap = new Map<string, ShoppingListRecipeIngredientSection>();

  function addSubRecipeToMap(ing: RecipeIngredient, parentQuantity: number, parentScale: number, parentRecipe: Pick<RecipeDraft, "name">) {
    const subRecipe = ing.referencedRecipe!;
    const key = subRecipe.id || subRecipe.slug || "";
    const ownIngs:
... [5926 more characters]
````
</details>

**25. Bash** 
````
cd /work/mealie; sed -n 20,80p frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-crud.ts; grep -rn "foodId\|labelId\|\.food = \|\.label = " frontend/app/components/Domain/ShoppingList/ShoppingListItem*.vue | head; grep -rn "create_many\|shopping" mealie/services/recipe/recipe_bulk_service.py mealie/services/group_services/group_service.py mealie/services/household_services/household_service.py | head
````
<details><summary>result, 2231 chars</summary>

````
  const localLabels = ref<ShoppingListMultiPurposeLabelOut[]>();

  function listItemFactory(): ShoppingListItemOut {
    return {
      id: uuid4(),
      shoppingListId: shoppingList.value?.id || "",
      groupId: shoppingList.value?.groupId || "",
      householdId: shoppingList.value?.householdId || "",
      checked: false,
      position: shoppingList.value?.listItems?.length || 1,
      quantity: 0,
      unit: null,
      food: null,
      label: null,
      referencedRecipe: null,
      note: "",
      display: "",
      labelId: null,
      unitId: null,
      foodId: null,
      extras: {},
      recipeReferences: [],
      createdAt: null,
      updatedAt: null,
    };
  }

  // Check/Uncheck All operations
  function checkAllItems() {
    let hasChanged = false;
    shoppingList.value?.listItems?.forEach((item) => {
      if (!item.checked) {
        hasChanged = true;
        item.checked = true;
      }
    });
    if (hasChanged) {
      updateUncheckedListItems();
    }
  }

  function uncheckAllItems() {
    let hasChanged = false;
    shoppingList.value?.listItems?.forEach((item) => {
      if (item.checked) {
        hasChanged = true;
        item.checked = false;
      }
    });
    if (hasChanged) {
      listItems.unchecked = [...listItems.unchecked, ...listItems.checked];
      listItems.checked = [];
      updateUncheckedListItems();
    }
  }

  function deleteCheckedItems() {
    const checked = shoppingList.value?.listItems?.filter(item => item.checked);

    if (!checked || checked?.length === 0) {
      return;
frontend/app/components/Domain/ShoppingList/ShoppingListItemDetails.vue:38:      v-model:item-id="listItem.labelId!"
frontend/app/components/Domain/ShoppingList/ShoppingListItemDetails.vue:45:      v-if="listItem.labelId && listItem.food && listItem.labelId !== listItem.food.labelId"
frontend/app/components/Domain/ShoppingList/ShoppingListItemEditor.vue:6:        v-model:item-id="listItem.foodId!"
frontend/app/components/Domain/ShoppingList/ShoppingListItemEditor.vue:92:    listItem.value.label = newFood?.label || null;
frontend/app/components/Domain/ShoppingList/ShoppingListItemEditor.vue:93:    listItem.value.labelId = listItem.value.label?.id || null;
````
</details>

Still verifying: the web app's "add to list" dialog handles recipes inside recipes differently from the server, so I'm pinning down line numbers before editing the spec.


**26. Bash** 
````
cd /work/mealie; s=mealie/services/household_services/shopping_lists.py; grep -n "def \|for create_item in create_items\|consolidated_create_items\[i\]\|if not self.can_merge(create_item\|to_item.quantity\|sub_scale =\|quantity=ingredient.quantity\|existing_item.quantity +=\|recipe_decrement\b\|item.quantity < 0\|is_on_hand\|recipe_scales\[\|nested_recipe_ids\|create_item.quantity < 0\|update_item.quantity < 0" $s; grep -n "addSubRecipeToMap\|recipeSectionMap.set\|existingSection.recipeScale\|continue;" frontend/app/components/Domain/Recipe/RecipeDialogAddToShoppingList.vue; grep -n "DB_ENGINE\|def db_provider_factory\|sqlite\b\|postgres" mealie/core/settings/db_providers.py | head; grep -n "delete_old_checked\|register_daily" mealie/app.py
````
<details><summary>result, 4747 chars</summary>

````
42:    def __init__(self, repos: AllRepositories):
50:    def _unit_of(self, item: ShoppingListItemBase) -> IngredientUnitOut | IngredientUnitCreate | None:
56:    def can_merge(self, item1: ShoppingListItemBase, item2: ShoppingListItemBase) -> bool:
85:    def _convert_recipe_quantities(
103:    def merge_items(
118:                from_item.quantity or 0, from_item_unit, to_item.quantity or 0, to_item_unit
122:            to_item.quantity = merged_qty
128:            to_item.quantity += from_item.quantity
162:    def remove_unused_recipe_references(self, shopping_list_id: UUID4) -> None:
182:    def get_nested_recipe_ids(self, recipe_ids: set[UUID4], parent_recipe_ids: set[UUID4]) -> set[UUID4]:
193:    def restore_recipe_references(self, shopping_list_id: UUID4, recipe_ids: set[UUID4]) -> None:
214:                    recipe_scales[ref.recipe_id] = max(recipe_scales.get(ref.recipe_id, 0), recipe_scale)
217:        nested_recipe_ids = self.get_nested_recipe_ids(
226:                if recipe_id not in nested_recipe_ids:
238:    def keep_omitted_recipe_references(self, update_items: list[ShoppingListItemUpdateBulk]) -> None:
251:    def get_recipe_ids_to_restore(self, update_items: list[ShoppingListItemUpdateBulk]) -> dict[UUID4, set[UUID4]]:
272:    def find_matching_label(self, item: ShoppingListItemBase) -> UUID4 | None:
281:    def _require_lists_in_scope(self, list_ids: Iterable[UUID4]) -> None:
288:    def bulk_create_items(
300:        for create_item in create_items:
303:                if not self.can_merge(create_item, filtered_item):
306:                consolidated_create_items[i] = self.merge_items(create_item, filtered_item).cast(ShoppingListItemCreate)
319:        for create_item in create_items:
339:            if merged or create_item.quantity < 0:
358:    def bulk_update_items(self, update_items: list[ShoppingListItemUpdateBulk]) -> ShoppingListItemsCollectionOut:
424:            if update_item.quantity < 0:
450:    def bulk_delete_items(self, delete_items: list[UUID4]) -> ShoppingListItemsCollectionOut:
461:    def get_shopping_list_items_from_recipe(
489:                sub_scale = (ingredient.quantity or 1) * scale
501:                if skip_on_hand and self._is_on_hand(list_id, ingredient.food):
518:                quantity=ingredient.quantity * scale if ingredient.quantity else 0,
525:                        recipe_quantity=ingredient.quantity,
541:                    existing_item.quantity += ingredient.quantity * scale
558:    de
... [2247 more characters]
````
</details>

**27. Bash** 
````
cd /work/mealie/frontend/app; grep -rn -B1 -A3 "RecipeDialogAddToShoppingList$\|<RecipeDialogAddToShoppingList\|<LazyRecipeDialogAddToShoppingList" --include=*.vue . | grep -n "recipes=\|\.vue" ; grep -rn "scale:" pages/household/mealplan* components/Domain/Household/*Mealplan* 2>/dev/null | head; grep -rn "recipesWithScales\|mealplanRecipes\|shoppingListRecipes\|weekRecipes" --include=*.vue --include=*.ts . | grep -v __tests__ | head
````
<details><summary>result, 1576 chars</summary>

````
1:./pages/household/mealplan/planner.vue-2-  <v-container>
2:./pages/household/mealplan/planner.vue:3:    <RecipeDialogAddToShoppingList
3:./pages/household/mealplan/planner.vue-4-      v-if="shoppingLists"
4:./pages/household/mealplan/planner.vue-5-      v-model="shoppingListDialog"
5:./pages/household/mealplan/planner.vue-6-      :recipes="weekRecipesWithScales"
7:./components/Domain/Recipe/RecipeContextMenu/RecipeContextMenuContent.vue-40-  <MealPlanAddRecipeDialog v-model="mealplannerDialog" :recipe-id="recipeId" :recipe-scale="recipeScale" />
8:./components/Domain/Recipe/RecipeContextMenu/RecipeContextMenuContent.vue:41:  <RecipeDialogAddToShoppingList
9:./components/Domain/Recipe/RecipeContextMenu/RecipeContextMenuContent.vue-42-    v-if="shoppingLists && recipeRefWithScale"
10:./components/Domain/Recipe/RecipeContextMenu/RecipeContextMenuContent.vue-43-    v-model="shoppingListDialog"
11:./components/Domain/Recipe/RecipeContextMenu/RecipeContextMenuContent.vue-44-    :recipes="[recipeRefWithScale]"
13:./components/Domain/Mealplan/MealPlanDay.vue-1-<template>
14:./components/Domain/Mealplan/MealPlanDay.vue:2:  <RecipeDialogAddToShoppingList
15:./components/Domain/Mealplan/MealPlanDay.vue-3-    v-model="shoppingListDialog"
16:./components/Domain/Mealplan/MealPlanDay.vue-4-    :recipes="recipes"
17:./components/Domain/Mealplan/MealPlanDay.vue-5-    :shopping-lists="shoppingLists"
./pages/household/mealplan/planner.vue:6:      :recipes="weekRecipesWithScales"
./pages/household/mealplan/planner.vue:415:const weekRecipesWithScales = computed(() => {
````
</details>

**28. Bash** 
````
cd /work/mealie && python3 -I - <<'EOF'
def sub(f, old, new):
    p='docs/spec/'+f; s=open(p).read()
    assert s.count(old)==1, (f, old)
    open(p,'w').write(s.replace(old,new))
g='product/shopping-lists/general.md'; i='product/shopping-lists/items.md'; r='product/shopping-lists/recipes.md'
sub(g,'Creating, renaming and deleting a list is announced to the notifiers of the list\'s household that subscribe to it.',
      'A list that a member creates, renames or deletes is announced to the notifiers of the list\'s household that subscribe to it.')
sub(i,'An item that is added or changed is merged with an unchecked item of the same list that matches it, if it is unchecked itself.',
      'In a request for one list, an item that is added or changed is merged with an unchecked item of that list that matches it, if it is unchecked itself.')
sub(i,'A new item with neither food nor label may get','A new item that has no label, from itself or its food, may get')
sub(r,'A recipe of another group is refused.','Adding a recipe of another group to a list is refused.')
sub(r,'An ingredient whose food, or note if it has no food,','An ingredient line of the recipe itself whose food, or note if it has no food,')
sub(r,'A recipe that is used as an ingredient adds its own ingredients instead, at any depth.\nThey are multiplied by the amount it is used in, or taken once if it has none.',
      'When one recipe is added by itself, a recipe that is used as an ingredient in it adds its own ingredients instead, at any depth.\nUp to two levels down, they are multiplied by the amount it is used in, or taken once if it has none.')
sub(r,'This gives back what was brought if','For that food, this gives back what was brought if')
sub(r,'An item is removed when this leaves it with no amount and no recipe.','An item is removed when this leaves it below zero, or with no amount and no recipe.')

o='open.md'
sub(o,'## Items: the same food twice in one recipe in different units',
'''## Items: one request for several lists

The spec would say: items are merged only within their own list.
Matching items that one request adds or changes for different lists are merged with each other. The amount lands on the first list, and a changed item disappears from the other.

- Fault: "Matching items are merged" says for every request that an item is merged within its own list.
- Intended: it says "Matching items in one request are merged even across lists".

## Recipes: inner recipes added in the web app

The spec would say: inner recipes are multiplied like all other ingredients, however many recipes are added.
The web app's dialog loses amounts. An inner recipe shared by two chosen recipes counts for only one of them, one recipe planned twice brings its inner recipes once, and three levels down a multiplier is missed.

- Fault: "Recipes inside a recipe are broken up" covers every addition, at any depth.
- Intended: it says "Of several recipes, a shared inner recipe counts once".

## Items: 
... [1794 more characters]
````
<details><summary>result, 7367 chars</summary>

````
 docs/spec/open.md                           | 29 +++++++++++++++++++----------
 docs/spec/product/shopping-lists/general.md |  2 +-
 docs/spec/product/shopping-lists/items.md   |  4 ++--
 docs/spec/product/shopping-lists/recipes.md | 12 ++++++------
 4 files changed, 28 insertions(+), 19 deletions(-)
12
1 | product/shopping-lists/general.md | Every signed-in member of a household can see, create, change and delete its lists and their items, also through apps that act for them.
2 | product/shopping-lists/general.md | No extra permission is needed.
3 | product/shopping-lists/general.md | Members of another household, also of the same group, cannot read, rename or delete a list.
4 | product/shopping-lists/general.md | They cannot read, add, change or delete its items through the list.
5 | product/shopping-lists/general.md | The group's shared foods, units and labels still reach into every list.
6 | product/shopping-lists/general.md | When two foods, units or labels are merged, items on all lists of the group move to the one that stays.
7 | product/shopping-lists/general.md | Deleting a label takes it off the items.
8 | product/shopping-lists/general.md | A list that a member creates, renames or deletes is announced to the notifiers of the list's household that subscribe to it.
9 | product/shopping-lists/general.md | Items that are added, changed or removed on a list, by hand, by a recipe or by the daily clean-up, are announced to them as updates of that list.
10 | product/shopping-lists/items.md | In a request for one list, an item that is added or changed is merged with an unchecked item of that list that matches it, if it is unchecked itself.
11 | product/shopping-lists/items.md | Two items match if they have the same food, or both have no food and the same note.
12 | product/shopping-lists/items.md | Their units have to be the same, or both have a standard measure and the two measures can be converted into each other.
13 | product/shopping-lists/items.md | When an added item is merged, the amounts are added up and different notes are all kept.
14 | product/shopping-lists/items.md | The same holds for a changed item, if the request doesn't also change the item it is merged into.
15 | product/shopping-lists/items.md | An item that was on the list already stays, with its label and place.
16 | product/shopping-lists/items.md | Where units with a standard measure differ, the sum is given in the larger one if it reaches 1 there, else in the smaller one.
17 | pr
... [4867 more characters]
````
</details>

**29. Bash** 
````
python3 -I - <<'EOF'
p='docs/spec/open.md'; s=open(p).read()
a=s.index('## Recipes: amounts that changed since a recipe was added'); b=s.index('## Goals and reasons')
open(p,'w').write(s[:a]+s[b:])
EOF
grep -n '^## ' docs/spec/open.md; grep -n "def merge_quantity_and_unit" mealie/services/parser_services/parser_utils/unit_utils.py
cat > /tmp/v.py <<'EOF'
S='services/shopping_lists.py'
v="""1 controller:98,161 no permission dependency|2 controller:98-295 no require()|3 controller:206-239, repository_generic:88-96,269-272|4 controller:131-155, S:281-286, repository_generic:243-248,285|5 repository_factory group-scoped foods/units/labels; S:46,710
6 repository_foods:143, repository_units:133, repository_factory:230|7 db/models/recipe/labels:28 (ORM nulls the key)|8 controller:190-238 (NARROWED: users.py:90-106 deletes lists with no event)|9 controller:41-95,270,292; task:61-62|10 S:300-310 has no list check, S:319-336 has one (WRONG for several lists: narrowed, asked)
11 S:59-83|12 S:66-81|13 S:126-138|14 S:390-418|15 S:326-333,405-414|16 unit_utils merge_quantity_and_unit (convert to max, min if <1)|17 S:273-274|18 schema group_shopping_list:358-365|19 S:272-279,343 (WRONG: food by id without label is guessed too: narrowed)
20 schema:296-341, controller:142-145, auto_init:186-214|21 S:238-249|22 S:377-381|23 db/models/household/shopping_list:160-165|24 task:25,48-61, app.py:135-141|25 shopping_list model:205-239|26 S:706-708, model:154|27 controller:208-214
28 model:154 (household proxied through owner)|29 controller:206-216, repository_generic:219-235|30 schema:414-426, auto_init:209-214|31 model:160-175 cascade|32 S:710-718|33 labels_service:17-47, seeders:96|34 controller:244-253|35 schema:309-314,421-426; model:69,176|36 S:140-141
37 S:579-605|38 S:580-585 (NARROWED: item refs accept foreign ids)|39 S:518,540-541; dialog:404-408 (NARROWED to own lines)|40 S:518|41 S:596|42 S:486-497; dialog:368-395,404-408 (WRONG in web dialog: narrowed, asked)|43 S:489; dialog:395 (third level misses a factor)
44 S:474-475,501-502,558-565; dialog:377-381,434|45 S:474-475; dialog:511-527|46 S:599-608,694-700|47 S:162-180,354,445|48 S:193-236,251-270|49 S:211-214|50 S:630-662|51 S:634 (WRONG for chosen on-hand food: narrowed)
52 S:630-632|53 S:671 (WRONG: below zero removes despite other recipes: corrected)|54 S:649-655|55 db/models/recipe/recipe:156-165 (only references cascade)|56 core/settings/db_providers:83; CLAUDE.md"""
rows=dict(x.split(' ',1) for x in v.replace('\n','|').split('|'))
for l in open('/tmp/sentences.txt'):
    n=l.split(' | ')[0]; print(l.rstrip(),'->',rows[n])
print(len(rows))
EOF
python3 -I /tmp/v.py > /tmp/verdicts.txt; tail -3 /tmp/verdicts.txt; git diff
````
<details><summary>result, 9863 chars</summary>

````
3:## Items: one request for several lists
11:## Recipes: inner recipes added in the web app
19:## Items: the same food twice in one recipe in different units
27:## Recipes: taking off a recipe that contains recipes
35:## Lists: deleting the owner's account
43:## Recipes: taking off food that is marked as on hand
50:## Other households stay out: ids from another group
57:## Items: two changes in one request
64:## Items: changing an item that is gone
72:## Items: amounts below zero
79:## Goals and reasons: are these guesses right?
131:def merge_quantity_and_unit[T: IngredientUnitCreate](
55 | product/shopping-lists/recipes.md | The items that a deleted recipe brought stay on the list. -> db/models/recipe/recipe:156-165 (only references cascade)
56 | technical/general.md | The server works with either database, and a change of the stored data works on both. -> core/settings/db_providers:83; CLAUDE.md
56
diff --git a/docs/spec/open.md b/docs/spec/open.md
index 7aad1c0..6a1737b 100644
--- a/docs/spec/open.md
+++ b/docs/spec/open.md
@@ -1,5 +1,21 @@
 # Open questions
 
+## Items: one request for several lists
+
+The spec would say: items are merged only within their own list.
+Matching items that one request adds or changes for different lists are merged with each other. The amount lands on the first list, and a changed item disappears from the other.
+
+- Fault: "Matching items are merged" says for every request that an item is merged within its own list.
+- Intended: it says "Matching items in one request are merged even across lists".
+
+## Recipes: inner recipes added in the web app
+
+The spec would say: inner recipes are multiplied like all other ingredients, however many recipes are added.
+The web app's dialog loses amounts. An inner recipe shared by two chosen recipes counts for only one of them, one recipe planned twice brings its inner recipes once, and three levels down a multiplier is missed.
+
+- Fault: "Recipes inside a recipe are broken up" covers every addition, at any depth.
+- Intended: it says "Of several recipes, a shared inner recipe counts once".
+
 ## Items: the same food twice in one recipe in different units
 
 The spec would say: amounts in different units are converted before they are added.
@@ -11,15 +27,15 @@ The code does so on the list, but not between the lines of one recipe: 1 cup and
 ## Recipes: taking off a recipe that contains recipes
 
 The spec would say: taking a recipe off removes what it brought.
-The ingredients of rec
... [7363 more characters]
````
</details>

**30. Bash** 
````
git add docs/spec && git commit -q -m "docs: check the first shopping list spec against the code

Code: none (check of the first spec)
````
<details><summary>result, 65 chars</summary>

````
418e4f8 docs: check the first shopping list spec against the code
````
</details>

I checked all 56 sentences under Rules and Constraints against the code, and 9 were wrong or claimed too much. I corrected them and committed the change as `418e4f8`. I only read the code, so nothing was run, including `ci/check-spec.sh`.

**Most consequential**, both now questions in `docs/spec/open.md`:
- **Recipes inside a recipe (web app):** if two chosen recipes share an inner recipe, such as the same dough, its ingredients are added for only one of them. A recipe planned twice also brings its inner recipes only once, so people would buy too little.
- **One request for several lists:** matching items are merged across lists. An integration adding milk to two lists would find it all on the first.

**Other corrections:**
- **Notifiers:** deleting an account deletes its shopping lists without telling them.
- **Removing recipes:** an item that drops below zero is removed, even if another recipe still needs it.
- **Food on hand:** if it was added by choosing ingredients one by one, taking the recipe off doesn't give it back.
- **Guessed labels:** a food without a label can also get one guessed from how the item reads.

**Questions removed:** to keep to ten fault questions (plus the one about goals and reasons), I dropped two from `open.md`:
- **Changed amounts:** taking off a recipe can leave too much or too little if its amounts or the item's unit changed in between. The spec already only promises the case where neither changed.
- **Label order:** a label setting can be moved onto another list only with ids from another group. The spec makes no promise about this.

**Noticed but left out of the spec:**
- An integration that adds a food by id only can get a label guessed from the note, which replaces the food's own label.
- Changing a list without sending its creation date appears to clear that date.

The spec check in CI will stay red until you answer the questions in `open.md`.
