# 8-1 / a


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/product /work/handoff && cat docs/product/README.md
````
<details><summary>result, 2283 chars</summary>

````
On branch main
nothing to commit, working tree clean
c6d7612 Initial commit
/work/handoff:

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
- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.

CI checks that links and tests exist, that `Applies to` and `Also holds here` agree, and that entries, tests and code change together.
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product && cat general.md shopping-lists.md households.md
````
<details><summary>result, 2081 chars</summary>

````
<persisted-output>
Output too large (114.4KB). Full output saved to: /root/.claude/projects/-work-mealie/4b619f0c-c554-43c7-bef0-5eb28b91dbba/tool-results/bmv37g9di.txt

Preview (start and end):
# Rules for the whole product

Also holds here:

- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
[… 112.6KB omitted …]
### Share links inside an action address

Each ${share-link-expires-seconds-N} with N above 0 is replaced, everywhere it occurs, by a new share link of the recipe that lasts N seconds. If a link can't be made, the tab closes and an error is shown.

Builds on: [A link action opens a new tab](#a-link-action-opens-a-new-tab).

### A post action reports back

Running a post action has the server send the recipe, with its current scale, and shows Message Sent or Something Went Wrong!. A link action shows no such message.

## Meal plan rules page

A page, reached from the meal planner's settings, with a form for a new rule and the household's rules as cards.

### Creating a rule

The form starts with any day, any meal type and an empty filter, and Create is disabled until the filter has content. After a rule is created the form is reset.

### Weekday rules and week entries

When a particular weekday is chosen, a hint says that weekday rules skip week entries. A sentence below the filter sums up which days and meal types the rule will apply to.

### Rule cards

Each rule's card says which days and meal types it applies to and shows its filter as read-only text, with organizers as chips. Edit opens or closes the form in the card; its update button is disabled while the filter is empty.

### Rules are deleted without asking

Delete on a rule card removes the rule at once, with no confirmation.
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie && ls mealie/routes/households mealie/services/household_services mealie/schema/household tests/integration_tests/user_household_tests; cat mealie/routes/households/controller_shopping_lists.py mealie/schema/household/group_shopping_list.py mealie/db/models/household/shopping_list.py; ls scripts .github/workflows; grep -rn "docs/product\|product_docs\|product-docs" --include=* -I . --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=.venv | grep -v "^./docs/product" | head -20
````
<details><summary>result, 2193 chars</summary>

````
<persisted-output>
Output too large (32.2KB). Full output saved to: /root/.claude/projects/-work-mealie/4b619f0c-c554-43c7-bef0-5eb28b91dbba/tool-results/bphmxjrb4.txt

Preview (start and end):
mealie/routes/households:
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

mealie/schema/household:
__init__.py
group_events.py
group_recipe_action.py
group_shopping_list.py
household.py
household_permissions.py
household_preferences.py
[… 30.3KB omitted …]
    """Adds the shopping list id to the session buffer so its `updated_at` property can be updated later"""

    session_buffer = session_buffer_context.get()
    session_buffer.add(target.shopping_list_id)


@event.listens_for(orm.Session, "after_flush")
def update_shopping_lists(session: orm.Session, _):
    """Pulls all pending shopping list updates from the buffer and updates their `updated_at` property"""

    session_buffer = session_buffer_context.get()
    if not session_buffer.shopping_list_ids:
        return

    local_session = orm.Session(bind=session.connection())
    try:
        local_session.begin()
        while True:
            shopping_list_id = session_buffer.pop()
            if not shopping_list_id:
                break

            shopping_list = local_session.query(ShoppingList).filter(ShoppingList.id == shopping_list_id).first()
            if not shopping_list:
                continue

            shopping_list.updated_at = datetime.now(UTC)
        local_session.commit()
    except Exception:
        local_session.rollback()
        raise
ls: cannot access 'scripts': No such file or directory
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
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 7746 chars</summary>

````
1	# Rules for the whole product
2	
3	Also holds here:
4	
5	- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
6	- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
7	- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
8	- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
9	- [Pages neither repeat nor skip](recipes.md#pages-neither-repeat-nor-skip)
10	- [Photos are stored upright and without location](recipes.md#photos-are-stored-upright-and-without-location)
11	- [A removed file is really gone](recipes.md#a-removed-file-is-really-gone)
12	- [Deleting never takes along what somebody else wrote](what-people-add-to-recipes-and-share-lin.md#deleting-never-takes-along-what-somebody-else-wrote)
13	- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
14	- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
15	- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
16	- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
17	- [Work in the background answers with something to look up](getting-recipes-in.md#work-in-the-background-answers-with-something-to-look-up)
18	- [An uploaded file is judged by its content](getting-recipes-in.md#an-uploaded-file-is-judged-by-its-content)
19	- [Error sentences show nothing of the server's insides](getting-recipes-in.md#error-sentences-show-nothing-of-the-servers-insides)
20	- [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
21	- [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
22	- [A change to several existing records is all or nothing](cookbooks-and-organizers.md#a-change-to-several-existing-records-is-all-or-nothing)
23	- [Only fields declared filterable can be filtered or sorted on](cookbooks-and-organizers.md#only-fields-declared-filterable-can-be-filtered-or-sorted-on)
24	- [Search ignores accents](foods-units-and-labels.md#search-ignores-accents)
25	- [Colours are six-digit hex](foods-units-and-labels.md#colours-are-six-digit-hex)
26	- [Ready-made content comes in the chosen language]
... [5246 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/docs/product/shopping-lists.md"
}
````
<details><summary>result, 58173 chars</summary>

````
1	# Shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.
4	
5	Also holds here:
6	
7	- [Shopping from the plan uses the planned scale](meal-plan.md#shopping-from-the-plan-uses-the-planned-scale)
8	- [Changing the plan leaves shopping lists alone](meal-plan.md#changing-the-plan-leaves-shopping-lists-alone)
9	- [Headings are not things to buy](recipes.md#headings-are-not-things-to-buy)
10	- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
11	- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
12	- [What was bought is on hand](foods-units-and-labels.md#what-was-bought-is-on-hand)
13	- [Computed amounts have at most three decimal places](foods-units-and-labels.md#computed-amounts-have-at-most-three-decimal-places)
14	- [A label set by hand on an item stays](foods-units-and-labels.md#a-label-set-by-hand-on-an-item-stays)
15	- [No conversion between volume and weight by guess](foods-units-and-labels.md#no-conversion-between-volume-and-weight-by-guess)
16	- [A private household keeps its things from the other households](households.md#a-private-household-keeps-its-things-from-the-other-households)
17	- [A count matches what one can open](households.md#a-count-matches-what-one-can-open)
18	- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
19	- [Nothing becomes public by itself](public-access-and-the-group-s-pages.md#nothing-becomes-public-by-itself)
20	
21	## A list belongs to the household of its owner, and its items with it
22	
23	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list. Creating a list makes the requester its owner. The owner can only be changed to another member of the same household. Every member of the household may use all of its lists and items. Items are only added or moved to lists of the household.
24	
25	Tests: [test_shopping_list_owner_must_be_in_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py), [test_shopping_list_items_cannot_update_other_household_items](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_
... [55673 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product && cat households.md | head -150; for p in "meal-plan.md:A call that changes several things" "what-people-add-to-recipes-and-share-lin.md:Deleting never takes" "foods-units-and-labels.md:What was bought is on hand" "households.md:A count matches"; do f=${p%%:*}; h=${p#*:}; echo "=== $f $h"; awk -v h="$h" '/^##/{on=index($0,h)>0} on' $f; done; grep -n -i "shopping\|delet" households.md users-and-signing-in.md | head -60
````
<details><summary>result, 19116 chars</summary>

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
... [16616 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie && cat mealie/routes/households/controller_shopping_lists.py; cat mealie/db/models/household/shopping_list.py | sed -n 90,220p
````
<details><summary>result, 18050 chars</summary>

````
from collections.abc import Callable
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.schema.household.group_shopping_list import (
    ShoppingListAddRecipeParams,
    ShoppingListAddRecipeParamsBulk,
    ShoppingListCreate,
    ShoppingListItemCreate,
    ShoppingListItemOut,
    ShoppingListItemPagination,
    ShoppingListItemsCollectionOut,
    ShoppingListItemUpdate,
    ShoppingListItemUpdateBulk,
    ShoppingListMultiPurposeLabelUpdate,
    ShoppingListOut,
    ShoppingListPagination,
    ShoppingListRemoveRecipeParams,
    ShoppingListSave,
    ShoppingListSummary,
    ShoppingListUpdate,
)
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import SuccessResponse
from mealie.services.event_bus_service.event_types import (
    EventOperation,
    EventShoppingListData,
    EventShoppingListItemBulkData,
    EventTypes,
)
from mealie.services.household_services.shopping_lists import ShoppingListService

item_router = APIRouter(prefix="/households/shopping/items", tags=["Households: Shopping List Items"])


def publish_list_item_events(publisher: Callable, items_collection: ShoppingListItemsCollectionOut) -> None:
    items_by_list_id: dict[UUID4, list[ShoppingListItemOut]]
    if items_collection.created_items:
        items_by_list_id = {}
        for item in items_collection.created_items:
            items_by_list_id.setdefault(item.shopping_list_id, []).append(item)

        for shopping_list_id, items in items_by_list_id.items():
            publisher(
                EventTypes.shopping_list_updated,
                document_data=EventShoppingListItemBulkData(
                    operation=EventOperation.create,
                    shopping_list_id=shopping_list_id,
                    shopping_list_item_ids=[item.id for item in items],
                ),
                # since these are all the same shopping list, they share a group_id and household_id
                group_id=items[0].group_id,
                household_id=items[0].household_id,
            )

    if items_collection.updated_items:
        items_by_list_id = {}
        for item in items_collection.updated_items:
            items_by_list_id.setdefault(item.shoppi
... [15550 more characters]
````
</details>

**8. Bash** 
````
grep -rn "can_manage\b\|can_manage_household\|def can_\|HTTP_409\|HTTP_403\|PermissionChecks\|class OperationChecks" mealie --include=*.py | grep -v alembic | head -60; cat mealie/routes/_base/checks.py; cat mealie/services/household_services/shopping_lists.py | sed -n 1,60p; grep -n "def \|class " mealie/services/household_services/shopping_lists.py; grep -n "class ShoppingList\(Create\|Save\|Out\|Summary\)\b" -A20 mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 12185 chars</summary>

````
mealie/routes/households/controller_household_self_service.py:67:            raise HTTPException(status.HTTP_403_FORBIDDEN, detail="User is not a member of this group")
mealie/routes/households/controller_household_self_service.py:70:            raise HTTPException(status.HTTP_403_FORBIDDEN, detail="User is not a member of this household")
mealie/routes/households/controller_household_self_service.py:73:            raise HTTPException(status.HTTP_403_FORBIDDEN, detail="User is not allowed to change their own permissions")
mealie/routes/households/controller_household_self_service.py:76:        target_user.can_manage = permissions.can_manage
mealie/routes/households/controller_household_self_service.py:77:        target_user.can_manage_household = permissions.can_manage_household
mealie/routes/households/controller_invitations.py:28:                status.HTTP_403_FORBIDDEN,
mealie/routes/households/controller_invitations.py:44:                status.HTTP_403_FORBIDDEN,
mealie/routes/households/controller_invitations.py:53:                status.HTTP_403_FORBIDDEN,
mealie/routes/households/controller_invitations.py:71:                status.HTTP_403_FORBIDDEN,
mealie/routes/admin/admin_management_users.py:47:            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.username-conflict-error")})
mealie/routes/admin/admin_management_users.py:49:            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.email-conflict-error")})
mealie/routes/_base/mixins.py:89:                status.HTTP_409_CONFLICT,
mealie/routes/_base/permissions.py:29:    Perm.GROUP_MANAGE: lambda user: user.can_manage,
mealie/routes/_base/permissions.py:30:    Perm.HOUSEHOLD_MANAGE: lambda user: user.can_manage_household,
mealie/routes/_base/permissions.py:44:    return _error(status.HTTP_403_FORBIDDEN, message)
mealie/routes/users/_helpers.py:6:permission_attrs = ["can_invite", "can_manage", "can_manage_household", "can_organize", "admin"]
mealie/schema/household/household_permissions.py:8:    can_manage_household: bool = False
mealie/schema/household/household_permissions.py:9:    can_manage: bool = False
mealie/schema/user/user.py:131:    can_manage: bool = False
mealie/schema/user/user.py:132:    can_manage_household: bool = False
mealie/db/models/users/users.py:85:    can_manage_household: Mapped[bool | None] = mapped_column(Boolean, default=False)
mealie/db/models/users/users.py:86:    can_manage: Mapped[bool | None] = mappe
... [9685 more characters]
````
</details>

**9. Bash** 
````
cat mealie/repos/repository_shopping_list.py 2>/dev/null; grep -n "shopping" -i mealie/repos/repository_factory.py; grep -n "def delete\b\|def delete(\|def delete_many\|def _delete\|def multi_query\|def get_all\|def _query\|def commit\|session.commit" -A3 mealie/repos/repository_generic.py; grep -n "created_at\|update_at\|updated_at" mealie/db/models/_model_base.py; cat tests/integration_tests/user_household_tests/test_group_shopping_lists.py | sed -n 1,90p; grep -rn "can_manage_household" tests/ | head; grep -n "shopping" -i tests/utils/api_routes/__init__.py
````
<details><summary>result, 11282 chars</summary>

````
from pydantic import UUID4

from mealie.db.models.household.shopping_list import ShoppingList
from mealie.schema.household.group_shopping_list import ShoppingListOut, ShoppingListUpdate

from .repository_generic import HouseholdRepositoryGeneric


class RepositoryShoppingList(HouseholdRepositoryGeneric[ShoppingListOut, ShoppingList]):
    def update(self, item_id: UUID4, data: ShoppingListUpdate | dict) -> ShoppingListOut:  # type: ignore[override]
        return super().update(item_id, data)
21:from mealie.db.models.household.shopping_list import (
22:    ShoppingList,
23:    ShoppingListItem,
24:    ShoppingListItemRecipeReference,
25:    ShoppingListMultiPurposeLabel,
26:    ShoppingListRecipeReference,
53:from mealie.schema.household.group_shopping_list import (
54:    ShoppingListItemOut,
55:    ShoppingListItemRecipeRefOut,
56:    ShoppingListMultiPurposeLabelOut,
57:    ShoppingListOut,
58:    ShoppingListRecipeRefOut,
82:from .repository_shopping_list import RepositoryShoppingList
212:            .filter(~MultiPurposeLabel.foods.any(), ~MultiPurposeLabel.shopping_list_items.any())
219:        # shopping list items) rather than a single association table, plus a third table
220:        # (shopping list label settings) with a uniqueness constraint on (shopping_list_id, label_id)
222:        already_in_to_lists = select(ShoppingListMultiPurposeLabel.shopping_list_id).where(
223:            ShoppingListMultiPurposeLabel.label_id == to_label
231:                update(ShoppingListItem).where(ShoppingListItem.label_id == from_label).values(label_id=to_label)
234:                delete(ShoppingListMultiPurposeLabel)
235:                .where(ShoppingListMultiPurposeLabel.label_id == from_label)
236:                .where(ShoppingListMultiPurposeLabel.shopping_list_id.in_(already_in_to_lists))
239:                update(ShoppingListMultiPurposeLabel)
240:                .where(ShoppingListMultiPurposeLabel.label_id == from_label)
475:    # Shopping List
478:    def group_shopping_lists(self) -> RepositoryShoppingList:
479:        return RepositoryShoppingList(
480:            self.session, PK_ID, ShoppingList, ShoppingListOut, group_id=self.group_id, household_id=self.household_id
484:    def group_shopping_list_item(self) -> HouseholdRepositoryGeneric[ShoppingListItemOut, ShoppingListItem]:
488:            ShoppingListItem,
489:            ShoppingListItemOut,
495:    def group_shopping_list_item_references(
497:    ) -> HouseholdRepositoryGeneric[Shoppi
... [8782 more characters]
````
</details>

I've read the rules that bear on a bulk delete. Next I'm checking the permission helpers and how newer actions report "nothing to do", then I'll write the code.


**10. Bash** 
````
cat mealie/routes/_base/permissions.py; sed -n 60,140p mealie/routes/_base/mixins.py; grep -rn "require(\|Perm\.\|not_found\|permissions import\|\"message\"" mealie/routes mealie/services | grep -v "_base/permissions.py" | head -30; grep -n "class BaseCrudController" -B5 -A30 mealie/routes/_base/base_controllers.py; grep -n "def publish_event" -A25 mealie/routes/_base/base_controllers.py; sed -n 260,310p mealie/repos/repository_generic.py
````
<details><summary>result, 11923 chars</summary>

````
from collections.abc import Callable
from enum import StrEnum
from typing import Any

from fastapi import Depends, HTTPException, status

from mealie.core.dependencies import get_current_user
from mealie.lang.providers import Translator, get_locale_provider
from mealie.schema.response import ErrorResponse
from mealie.schema.user.user import PrivateUser


class Perm(StrEnum):
    """
    A permission a route can require. The prefix names the scope the user flag applies to.
    `ANY_VALID_USER` marks a route as open to any signed-in user on purpose.
    """

    ANY_VALID_USER = "any_valid_user"
    GROUP_ORGANIZE = "group:organize"
    GROUP_MANAGE = "group:manage"
    GROUP_INVITE = "group:invite"
    HOUSEHOLD_MANAGE = "household:manage"


_GRANTED_BY: dict[Perm, Callable[[PrivateUser], bool]] = {
    Perm.ANY_VALID_USER: lambda _: True,
    Perm.GROUP_ORGANIZE: lambda user: user.can_organize,
    Perm.GROUP_MANAGE: lambda user: user.can_manage,
    Perm.HOUSEHOLD_MANAGE: lambda user: user.can_manage_household,
    Perm.GROUP_INVITE: lambda user: user.can_invite,
}


def _error(status_code: int, message: str | None) -> HTTPException:
    # The frontend shows `detail.message` as a toast, so a message is only sent when one is given.
    if message is None:
        return HTTPException(status_code)
    return HTTPException(status_code, detail=ErrorResponse.respond(message=message))


def forbidden(message: str | None = None) -> HTTPException:
    """The caller can see the resource but may not perform the action."""
    return _error(status.HTTP_403_FORBIDDEN, message)


def not_found(message: str | None = None) -> HTTPException:
    """The caller cannot see the resource. Use it for missing and inaccessible resources alike."""
    return _error(status.HTTP_404_NOT_FOUND, message)


class RequirePermission:
    """
    Route dependency that answers 403 unless the current user holds `perm`. The instance stays on the
    route's dependant, so the permission each route declares can be read back from `app.routes`.
    """

    def __init__(self, perm: Perm) -> None:
        self.perm = perm

    def __call__(
        self,
        user: PrivateUser = Depends(get_current_user),
        translator: Translator = Depends(get_locale_provider),
    ) -> None:
        if not _GRANTED_BY[self.perm](user):
            raise forbidden(translator.t("exceptions.permission-denied"))


def require(perm: Perm) -> Any:
    """Declare the permission a route needs: `@router.post(""
... [9423 more characters]
````
</details>

**11. Bash** 
````
ls mealie/lang/messages | head -3; python3 -c "import json;d=json.load(open('mealie/lang/messages/en-US.json'));print(json.dumps(d,indent=1))" | sed -n 1,90p; grep -rn "docs/product\|Tests:" .github dev mise.toml tests/*.py CONTRIBUTING.md | head; grep -n "" CONTRIBUTING.md | sed -n '/Writing Style/,+30p'
````
<details><summary>result, 6091 chars</summary>

````
af-ZA.json
ar-SA.json
bg-BG.json
{
 "generic": {
  "server-error": "An unexpected error occurred"
 },
 "recipe": {
  "unique-name-error": "Recipe names must be unique",
  "recipe-created": "Recipe Created",
  "made-this-as-side": "{name} made this as a side",
  "made-this-for-breakfast": "{name} made this for breakfast",
  "made-this-for-lunch": "{name} made this for lunch",
  "made-this-for-dinner": "{name} made this for dinner",
  "made-this-for-snack": "{name} made this for a snack",
  "made-this-for-drink": "{name} made this for a drink",
  "made-this-for-dessert": "{name} made this for dessert",
  "recipe-image-deleted": "Recipe image deleted",
  "recipe-defaults": {
   "name": "New Recipe"
  },
  "servings-text": {
   "makes": "Makes",
   "serves": "Serves",
   "serving": "Serving",
   "servings": "Servings",
   "yield": "Yield",
   "yields": "Yields"
  },
  "and-amount": "and {amount}",
  "pdf": {
   "cookbook": "Cookbook",
   "contents": "Contents",
   "ingredients": "Ingredients",
   "instructions": "Instructions",
   "notes": "Notes",
   "prep-time": "Prep",
   "cook-time": "Cook",
   "total-time": "Total"
  },
  "import-errors": {
   "ai-not-enabled": "AI services are not enabled",
   "ai-request-failed": "The AI provider was unable to complete the request. Please try again",
   "document-too-many-images": "{filename} has too many images to process (more than {max_images}).",
   "document-unreadable": "Couldn't read {filename}. It may be empty, damaged or password protected, or contain no text.",
   "image-provider-not-enabled": "AI image services are not enabled",
   "invalid-mealie-export": "This looks like a recipe exported from Mealie, but it could not be imported",
   "no-recipe-found": "No recipe was found in the provided source",
   "no-source": "No content, images, or URL were provided",
   "provider-returned-nothing": "The AI provider did not return a recipe",
   "unknown-error": "Something went wrong while creating the recipe. Please try again",
   "unreadable-source": "Unable to read any content from the provided source",
   "video-download-failed": "Unable to download the video. It may be private, removed, or from an unsupported site"
  },
  "create-progress": {
   "creating-recipe": "Creating recipe...",
   "creating-recipe-from-transcript-with-ai": "Creating recipe from transcript with AI...",
   "creating-recipe-from-webpage-data": "Creating recipe from webpage data...",
   "downloading-image": "Downloading image...",
   "download
... [3591 more characters]
````
</details>

**12. Bash** 
````
grep -rn "on hand\|bought\|households_with_ingredient_food" docs/product/*.md | cut -c1-600; grep -rn "households_with_ingredient_food" mealie --include=*.py | grep -v alembic | head -20; grep -n "ShoppingList\|class EventDocumentDataBase\|class EventOperation\|class EventDocumentType" -A6 mealie/services/event_bus_service/event_types.py; grep -rn "document_data" mealie/services/event_bus_service/*.py | head; grep -n '"notifications"' -A20 mealie/lang/messages/en-US.json; grep -n '"exceptions"' -A30 mealie/lang/messages/en-US.json
````
<details><summary>result, 13073 chars</summary>

````
docs/product/cookbooks-and-organizers.md:33:Categories, tags and tools belong to the whole group. Only whether a tool is on hand differs from household to household.
docs/product/foods-units-and-labels.md:19:## What was bought is on hand
docs/product/foods-units-and-labels.md:21:As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item is not yet buying it.
docs/product/foods-units-and-labels.md:27:A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand. The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.
docs/product/foods-units-and-labels.md:149:Keeping the foods and units of a group and what is known about each: names and aliases, substitutions, what a household has on hand, standard measures.
docs/product/foods-units-and-labels.md:153:A food belongs to one group and is shared by its households. It has a name, unique within the group, and may have a plural name, a description, one label, aliases, substitutions, free key-value extras, and the households that have it on hand.
docs/product/foods-units-and-labels.md:191:### A household marks the foods it has on hand
docs/product/foods-units-and-labels.md:193:A food lists the households of the group that have it on hand, and the mark counts for those households only. Adding a whole recipe to a shopping list leaves out the foods the list's household has on hand; ingredients selected explicitly are added all the same. Recipe suggestions can count the foods on hand as available.
docs/product/foods-units-and-labels.md:225:- The target keeps its own name, aliases, label, description and other data; the merged-away food's are gone with it, its name does not become an alias, and households that had only it on hand lose the mark.
docs/product/foods-units-and-labels.md:377:A food change that only sends the name removes its plural name, description, label, aliases, substitutions and the households that have it on hand.
docs/product/foods-units-and-labels.md:423:### Households on hand are named by slug
docs/product/foods-units-and-labels.md:429:A food change sets the whole list of households that have the food on hand, so a member with the organize permission can add or remove households other than th
... [10573 more characters]
````
</details>

**13. Bash** 
````
awk '/^## /{on=/Lists by name|numbers a name|What runs out/} on' docs/product/public-access-and-the-group-s-pages.md; awk '/^## /{on=/Equal entries/} on' docs/product/cookbooks-and-organizers.md; grep -rn "normalize(" mealie/db/models/_model_base.py mealie/repos/repository_generic.py | head; grep -rn "def normalize\b\|def normalize(" -A12 mealie; sed -n 180,200p mealie/routes/_base/base_controllers.py; ls dev/code-generation; grep -n "schema\|def main" dev/code-generation/main.py
````
<details><summary>result, 2753 chars</summary>

````
## Lists by name ignore case and accents

A new list that is ordered by name ignores upper and lower case and accents, so that apple, Éclair and Zucchini come in this order. Entries at the very end because of a small letter or an accent were taken for missing.

Applies to: [Recipes](recipes.md), [Cookbooks and organizers](cookbooks-and-organizers.md), [Foods, units and labels](foods-units-and-labels.md), [Households](households.md).

## Equal entries keep one order

Every list added from now on puts entries that compare equal in its sort field in ascending order of id. Without that, an entry showed up on two pages and another on none.

Applies to: the whole product.

mealie/db/models/_model_base.py:30:    def normalize(cls, val: str) -> str:
mealie/db/models/_model_base.py:30:    def normalize(cls, val: str) -> str:
mealie/db/models/_model_base.py-31-        # We cap the length to 255 to prevent indexes from being too long; see:
mealie/db/models/_model_base.py-32-        # https://www.postgresql.org/docs/current/btree.html
mealie/db/models/_model_base.py-33-        return unidecode(val).translate(_NORMALIZE_PUNCTUATION_TABLE).lower().strip()[:255]
mealie/db/models/_model_base.py-34-
mealie/db/models/_model_base.py-35-
mealie/db/models/_model_base.py-36-class BaseMixins:
mealie/db/models/_model_base.py-37-    """
mealie/db/models/_model_base.py-38-    `self.update` method which directly passing arguments to the `__init__`
mealie/db/models/_model_base.py-39-    """
mealie/db/models/_model_base.py-40-
mealie/db/models/_model_base.py-41-    def update(self, *args, **kwargs):
mealie/db/models/_model_base.py-42-        self.__init__(*args, **kwargs)


class BaseCrudController(BaseUserController):
    """
    Base class for all CRUD controllers to facilitate common CRUD functions.
    """

    event_bus: EventBusService = Depends(EventBusService.as_dependency)

    def publish_event(
        self,
        event_type: EventTypes,
        document_data: EventDocumentDataBase,
        group_id: UUID4,
        household_id: UUID4 | None,
        message: str = "",
    ) -> None:
        self.event_bus.dispatch(
            integration_id=self.integration_id,
            group_id=group_id,
            household_id=household_id,
gen_py_pytest_data_paths.py
gen_py_pytest_routes.py
gen_py_schema_exports.py
gen_ts_locales.py
gen_ts_types.py
gen_ts_unit_systems.py
main.py
templates
unit_systems.py
utils
6:import gen_py_schema_exports
15:def main():
20:        help="Specifi
... [253 more characters]
````
</details>

**14. Bash** 
````
cat tests/integration_tests/test_route_permissions.py | sed -n 1,135p; sed -n 1,60p mealie/db/models/_model_utils/datetime.py; ls tests/fixtures; grep -n "def " -B2 tests/fixtures/fixture_shopping_lists.py | head -30; grep -rn "def user_tuple\|def unique_user\b\|def h2_user\|def unique_user_fn_scoped" -B2 tests/fixtures
````
<details><summary>result, 8557 chars</summary>

````
import re
from uuid import uuid4

import pytest
from fastapi import HTTPException
from fastapi.routing import APIRoute, iter_route_contexts
from fastapi.testclient import TestClient

from mealie.app import app
from mealie.lang.providers import get_locale_provider
from mealie.routes._base.permissions import Perm, RequirePermission
from mealie.schema.user.user import PrivateUser
from tests.utils.fixture_schemas import TestUser

# Every route that declares a permission, grouped by permission. A change here changes who can call a
# route, so it should be deliberate and visible in review.
EXPECTED_ROUTE_PERMISSIONS: dict[Perm, set[str]] = {
    Perm.GROUP_ORGANIZE: {
        "POST    /api/foods",
        "PUT     /api/foods/merge",
        "PUT     /api/foods/{item_id}",
        "DELETE  /api/foods/{item_id}",
        "POST    /api/groups/labels",
        "POST    /api/groups/labels/merge",
        "PUT     /api/groups/labels/{item_id}",
        "DELETE  /api/groups/labels/{item_id}",
        "POST    /api/groups/seeders/foods",
        "POST    /api/groups/seeders/units",
        "POST    /api/households/recipe-actions",
        "PUT     /api/households/recipe-actions/{item_id}",
        "DELETE  /api/households/recipe-actions/{item_id}",
        "POST    /api/organizers/categories",
        "POST    /api/organizers/categories/merge",
        "PUT     /api/organizers/categories/{item_id}",
        "DELETE  /api/organizers/categories/{item_id}",
        "POST    /api/organizers/tags",
        "POST    /api/organizers/tags/merge",
        "PUT     /api/organizers/tags/{item_id}",
        "DELETE  /api/organizers/tags/{item_id}",
        "POST    /api/organizers/tools",
        "POST    /api/organizers/tools/merge",
        "PUT     /api/organizers/tools/{item_id}",
        "DELETE  /api/organizers/tools/{item_id}",
        "POST    /api/units",
        "PUT     /api/units/merge",
        "PUT     /api/units/{item_id}",
        "DELETE  /api/units/{item_id}",
    },
    Perm.GROUP_MANAGE: {
        "POST    /api/groups/ai-providers/providers",
        "POST    /api/groups/ai-providers/providers/test",
        "GET     /api/groups/ai-providers/providers/{provider_id}",
        "PUT     /api/groups/ai-providers/providers/{provider_id}",
        "DELETE  /api/groups/ai-providers/providers/{provider_id}",
        "POST    /api/groups/ai-providers/providers/{provider_id}/test",
        "GET     /api/groups/ai-providers/prompts",
        "PUT     /api/groups/ai-provide
... [6057 more characters]
````
</details>

**15. Bash** 
````
sed -n 1,60p tests/fixtures/fixture_users.py; sed -n 180,340p tests/fixtures/fixture_users.py; sed -n 25,50p tests/integration_tests/user_household_tests/test_household_perferences.py; grep -rn "created_at" mealie/db/models/_model_utils/auto_init.py mealie/db/models/_model_base.py
````
<details><summary>result, 9004 chars</summary>

````
import json
from collections.abc import Generator
from uuid import UUID

from pytest import fixture
from sqlalchemy.orm import Session
from starlette.testclient import TestClient

from mealie.db.db_setup import session_context
from mealie.db.models.users.users import AuthMethod
from mealie.repos.all_repositories import get_repositories
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_string


def build_unique_user(session: Session, group: str, api_client: TestClient) -> utils.TestUser:
    group = group or random_string(12)

    registration = utils.user_registration_factory()
    response = api_client.post("/api/users/register", json=registration.model_dump(by_alias=True))
    assert response.status_code == 201

    form_data = {"username": registration.username, "password": registration.password}

    token = utils.login(form_data, api_client)

    user_data = api_client.get(api_routes.users_self, headers=token).json()
    assert token is not None

    user_id = user_data.get("id")
    group_id = user_data.get("groupId")
    household_id = user_data.get("householdId")

    if not isinstance(user_id, UUID):
        user_id = UUID(user_id)
    if not isinstance(group_id, UUID):
        group_id = UUID(group_id)
    if not isinstance(household_id, UUID):
        household_id = UUID(household_id)

    return utils.TestUser(
        _group_id=group_id,
        _household_id=household_id,
        user_id=user_id,
        email=user_data.get("email"),
        username=user_data.get("username"),
        full_name=user_data.get("fullName"),
        password=registration.password,
        token=token,
        repos=get_repositories(session, group_id=group_id, household_id=household_id),
    )


@fixture(scope="module")
def h2_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
    """Another user in the same group as `unique_user`, but in a different household"""
    group = api_client.get(api_routes.groups_self, headers=unique_user.token).json()
    household_name = random_string(12)
    api_client.post(

    assert response.status_code == 201

    # Log in as this user
    form_data = {"username": create_data["email"], "password": "useruser"}

    token = utils.login(form_data, api_client)

    self_response = api_client.get(api_routes.users_self, headers=token)

    assert self_response.status_code == 200

    user_id = json.loads(self_response.text).get("id")
    group_id 
... [6504 more characters]
````
</details>

**16. Bash** 
````
python3 - <<'EOF'
import re
def sub(p, old, new, count=1):
    s=open(p).read(); assert s.count(old)>=1,(p,old); open(p,'w').write(s.replace(old,new,count))

p='mealie/repos/repository_shopping_list.py'
sub(p,'from pydantic import UUID4\n','from datetime import datetime\n\nfrom pydantic import UUID4\n')
sub(p,'from mealie.db.models.household.shopping_list import ShoppingList\n','from mealie.db.models.household.shopping_list import ShoppingList, ShoppingListItem\n')
open(p,'a').write('''
    def get_finished(self, created_until: datetime) -> list[ShoppingListOut]:
        """The lists without an unchecked item that were created at or before `created_until`"""

        query = (
            self._query()
            .filter_by(**self._filter_builder())
            .filter(
                ShoppingList.created_at <= created_until,
                ~ShoppingList.list_items.any(ShoppingListItem.checked.is_not(True)),
            )
        )
        results = self.session.execute(query).unique().scalars().all()
        return [self.schema.model_validate(result) for result in results]
''')

p='mealie/services/household_services/shopping_lists.py'
sub(p,'from collections.abc import Iterable\n','from collections.abc import Iterable\nfrom datetime import UTC, datetime, timedelta\n')
sub(p,'    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80\n','    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80\n    TIDY_MIN_LIST_AGE = timedelta(days=14)\n')
sub(p,'    def create_one_list(','''    def get_lists_to_tidy(self) -> list[ShoppingListOut]:
        return self.shopping_lists.get_finished(created_until=datetime.now(UTC) - self.TIDY_MIN_LIST_AGE)

    def create_one_list(''')

p='mealie/schema/household/group_shopping_list.py'
sub(p,'class ShoppingListSave(ShoppingListCreate):','''class ShoppingListTidyOut(MealieOutModel):
    deleted: list[str | None]
    """the names of the deleted lists, `None` for a list without a name"""


class ShoppingListSave(ShoppingListCreate):''')

p='mealie/services/event_bus_service/event_types.py'
sub(p,'class EventShoppingListItemData(','''class EventShoppingListBulkData(EventDocumentDataBase):
    document_type: EventDocumentType = EventDocumentType.shopping_list
    shopping_list_ids: list[UUID4]


class EventShoppingListItemData(''')

p='mealie/lang/messages/en-US.json'
sub(p,'"email-conflict-error": "This email is already in use"\n','''"email-conflict-error": "This email is already in use",
        "no-shopping-lists-to-tidy": "There are no finished shopping lists to tidy up",
        "shopping-list-tidy-permission-denied": "You need the permission to manage the household to delete shopping lists of other members"
''')
s=open(p).read()
s=s.replace('''        "no-shopping-lists-to-tidy"''','''        "no-shopping-lists-to-tidy"''')
s=s.replace('"generic-deleted": "{name} has been deleted",\n','"generic-deleted": "{name} has been deleted",\n        "shopping-lists-tidied": "Shopping lists were tidied up",\n')
open(p,'w').write(s)

p='mealie/routes
... [2522 more characters]
````
<details><summary>result, 3319 chars</summary>

````
 mealie/lang/messages/en-US.json                    |  5 ++-
 mealie/repos/repository_shopping_list.py           | 18 +++++++++-
 .../routes/households/controller_shopping_lists.py | 39 +++++++++++++++++++++-
 mealie/schema/household/group_shopping_list.py     |  5 +++
 mealie/services/event_bus_service/event_types.py   |  5 +++
 .../services/household_services/shopping_lists.py  |  5 +++
 6 files changed, 74 insertions(+), 3 deletions(-)
    from mealie.core.security.providers.auth_provider import AuthProvider
  File "/work/mealie/mealie/core/security/providers/auth_provider.py", line 7, in <module>
    from mealie.repos.all_repositories import get_repositories
  File "/work/mealie/mealie/repos/__init__.py", line 1, in <module>
    from .repository_factory import AllRepositories
  File "/work/mealie/mealie/repos/repository_factory.py", line 73, in <module>
    from mealie.schema.user import GroupOut, LongLiveTokenInDB, PrivateUser
  File "/work/mealie/mealie/schema/user/__init__.py", line 12, in <module>
    from .user import (
    ...<24 lines>...
    )
  File "/work/mealie/mealie/schema/user/user.py", line 26, in <module>
    settings = get_app_settings()
  File "/work/mealie/mealie/core/config.py", line 43, in get_app_settings
    return app_settings_constructor(env_file=ENV, production=PRODUCTION, data_dir=determine_data_dir())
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
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard c
... [819 more characters]
````
</details>

The endpoint is written. Code generation failed partway because a variable that `mise` normally sets is missing, so I'm fixing that and rerunning it.


**17. Bash** 
````
grep -n "PRODUCTION\|dev:generate\]" -B3 -A20 mise.toml | head -60; git diff --stat -- 'mealie/schema/*__init__.py'; git diff mealie/schema/response/__init__.py | head -40
````
<details><summary>result, 2210 chars</summary>

````
10-[env]
11-DEFAULT_GROUP = "Home"
12-DEFAULT_HOUSEHOLD = "Family"
13:PRODUCTION = "false"
14-# Install from the committed lockfile; never re-resolve. Required because the
15-# rolling `exclude-newer` cooling window (pyproject [tool.uv]) would otherwise
16-# make every `uv run`/`uv sync` re-resolve and fail on in-window pins.
17-UV_FROZEN = "1"
18-API_PORT = "9000"
19-API_DOCS = "True"
20-TOKEN_TIME = "256"
21-SMTP_HOST = "localhost"
22-SMTP_PORT = "1025"
23-SMTP_FROM_NAME = "MealieDev"
24-SMTP_FROM_EMAIL = "mealie@example.com"
25-SMTP_AUTH_STRATEGY = "NONE"
26-BASE_URL = "http://localhost:3000"
27-# Local overrides; listed after the defaults so they take precedence
28-_.file = [".dev.env", ".env"]
29-
30-[settings]
31-# A mise.lock from a newer mise can't be read by the older mise in the dev container and CI
32-lockfile = false
33-
 mealie/schema/_mealie/__init__.py   |  8 ++--
 mealie/schema/admin/__init__.py     | 16 ++++----
 mealie/schema/group/__init__.py     | 12 +++---
 mealie/schema/household/__init__.py | 52 +++++++++++++------------
 mealie/schema/openai/__init__.py    |  4 +-
 mealie/schema/recipe/__init__.py    | 76 ++++++++++++++++++-------------------
 mealie/schema/response/__init__.py  | 16 ++++----
 mealie/schema/user/__init__.py      | 14 +++----
 8 files changed, 100 insertions(+), 98 deletions(-)
diff --git a/mealie/schema/response/__init__.py b/mealie/schema/response/__init__.py
index 5422e21..68ff160 100644
--- a/mealie/schema/response/__init__.py
+++ b/mealie/schema/response/__init__.py
@@ -20,19 +20,19 @@ from .responses import (
 from .validation import ValidationResponse
 
 __all__ = [
-    "ErrorResponse",
-    "FileTokenResponse",
-    "SSEDataEventBase",
-    "SSEDataEventDone",
-    "SSEDataEventMessage",
-    "SSEDataEventStatus",
-    "SuccessResponse",
-    "SearchFilter",
     "OrderByNullPosition",
     "OrderDirection",
     "PaginationBase",
     "PaginationQuery",
     "RecipeSearchQuery",
     "RequestQuery",
+    "SearchFilter",
     "ValidationResponse",
+    "ErrorResponse",
+    "FileTokenResponse",
+    "SSEDataEventBase",
+    "SSEDataEventDone",
+    "SSEDataEventMessage",
+    "SSEDataEventStatus",
+    "SuccessResponse",
 ]
````
</details>

**18. Bash** 
````
git checkout -q -- 'mealie/schema/*/__init__.py' && PRODUCTION=false uv run --frozen python dev/code-generation/main.py schema routes types 2>&1 | tail -30; git status --short; git diff mealie/schema/household/__init__.py tests/utils frontend | head -150
````
<details><summary>result, 5277 chars</summary>

````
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
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix']' returned non-zero exit status 1.
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_shopping_list.py
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/household/group_shopping_list.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/event_bus_service/event_types.py
 M mealie/services/household_services/shopping_lists.py
 M tests/utils/api_routes/__init__.py
diff --git a/mealie/schema/household/__init__.py b/mealie/schema/household/__init__.py
index 7e1ac90..6306f57 100644
--- a/mealie/schema/household/__init__.py
+++ b/mealie/schema/household/__init__.py
@@ -40,6 +40,7 @@ from .group_shopping_list import (
     ShoppingListRemoveRecipeParams,
     ShoppingListSave,
     ShoppingListSummary,
+    ShoppingListTidyOut,
     ShoppingListUpdate,
 )
 from .household import (
@@ -69,24 +70,18 @@ from .invite_token import EmailInvitation, EmailInvitationResponse, InviteTokenC
 from .webhook import WebhookCreate, WebhookOut, WebhookPagination, WebhookSave, WebhookType
 
 __all__ = [
-    "HouseholdPreferencesCreate",
-    "
... [2777 more characters]
````
</details>

**19. Bash** 
````
git checkout -q -- 'mealie/schema/*/__init__.py' && sed -i 's/^    ShoppingListSummary,\n/&/; /^    ShoppingListSummary,$/a\    ShoppingListTidyOut,' mealie/schema/household/__init__.py && sed -i '/^    "ShoppingListSummary",$/a\    "ShoppingListTidyOut",' mealie/schema/household/__init__.py; git diff --stat mealie/schema; sed -n 150,265p dev/code-generation/gen_ts_types.py; which pnpm json2ts node; ls frontend/node_modules 2>/dev/null | head -3
````
<details><summary>result, 4460 chars</summary>

````
 mealie/schema/household/__init__.py            | 2 ++
 mealie/schema/household/group_shopping_list.py | 5 +++++
 2 files changed, 7 insertions(+)
                    continue

                if type_name := extract_type_name(line):
                    if not contains_number(type_name):
                        continue

                    replacement_map[type_name] = remove_numbers(type_name)
                    if ";" not in line:
                        wait_for_semicolon = True
                    lines_to_skip.add(i)

                elif type_name := extract_interface_name(line):
                    if not contains_number(type_name):
                        continue

                    replacement_map[type_name] = remove_numbers(type_name)
                    if "}" not in line:
                        wait_for_close_bracket = True
                    lines_to_skip.add(i)

                elif skip_comments and is_comment_line(line):
                    lines_to_skip.add(i)

                # we've passed the opening comments and empty line at the header
                elif not skip_comments and not line.strip():
                    skip_comments = True

        # Second pass: rewrite or remove lines as needed.
        # We have to do two passes here because definitions don't always appear in the same order as their usage.
        lines = []
        with open(file) as f:
            for i, line in enumerate(f.readlines()):
                if i in lines_to_skip:
                    continue

                if type_name := extract_property_type_name(line):
                    if type_name in replacement_map:
                        line = line.replace(type_name, replacement_map[type_name])

                lines.append(line)

        with open(file, "w") as f:
            f.writelines(lines)

    def path_to_module(path: Path) -> str:
        return ".".join(path.relative_to(PROJECT_DIR).parts)

    schema_path = PROJECT_DIR / "mealie" / "schema"
    types_dir = PROJECT_DIR / "frontend" / "app" / "lib" / "api" / "types"

    ignore_dirs = ["__pycache__", "static", "_mealie"]

    skipped_files: list[Path] = []
    skipped_dirs: list[Path] = []
    failed_modules: list[Path] = []

    generator_inputs = []
    for module in schema_path.iterdir():
        if module.is_dir() and module.stem in ignore_dirs:
            skipped_dirs.append(module)
            continue

        if not module.is_dir() or not module.joinpath("__init__.py").is_file():
     
... [1960 more characters]
````
</details>

**20. Bash** 
````
PRODUCTION=false uv run --frozen python dev/code-generation/main.py types > /tmp/gen.log 2>&1; grep -n -i "error\|json2ts\|not found\|cannot" /tmp/gen.log | head -30; ls frontend/node_modules | wc -l; ls frontend/node_modules/.bin | grep -c .; git status --short
````
<details><summary>result, 2808 chars</summary>

````
4:           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
15:                    ERROR    Module Error:                   gen_ts_types.py:237
39:                             Exception: json2ts must be                         
44:                    ERROR    Module Error:                   gen_ts_types.py:237
68:                             Exception: json2ts must be                         
73:                    ERROR    Module Error:                   gen_ts_types.py:237
97:                             Exception: json2ts must be                         
102:                    ERROR    Module Error:                   gen_ts_types.py:237
126:                             Exception: json2ts must be                         
131:                    ERROR    Module Error:                   gen_ts_types.py:237
155:                             Exception: json2ts must be                         
160:                    ERROR    Module Error:                   gen_ts_types.py:237
184:                             Exception: json2ts must be                         
189:                    ERROR    Module Error:                   gen_ts_types.py:237
213:                             Exception: json2ts must be                         
218:                    ERROR    Module Error:                   gen_ts_types.py:237
242:                             Exception: json2ts must be                         
247:                    ERROR    Module Error:                   gen_ts_types.py:237
271:                             Exception: json2ts must be                         
276:                    ERROR    Module Error:                   gen_ts_types.py:237
299:                             Exception: json2ts must be                         
304:                    ERROR    Module Error:                   gen_ts_types.py:237
328:                             Exception: json2ts must be                         
333:                    ERROR    Module Error:                   gen_ts_types.py:237
357:                             Exception: json2ts must be                         
370:Error [ERR_MODULE_NOT_FOUND]: Cannot find module '/work/mealie/frontend/.nuxt/eslint.config.mjs' imported from /work/mealie/frontend/eslint.config.mjs
407:    raise CalledProcessError(retcode, process.args,
409:subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix']' returned non-zero exit status 1.
39
13
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_
... [308 more characters]
````
</details>

**21. Bash** 
````
cd /work/mealie/frontend && timeout 280 pnpm install --frozen-lockfile 2>&1 | tail -15; ls node_modules/.bin | grep json2ts; cd .. && git status --short
````
<details><summary>result, 513 chars</summary>

````
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
Already up to date
Done in 385ms using pnpm v11.28.12
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_shopping_list.py
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/schema/household/__init__.py
 M mealie/schema/household/group_shopping_list.py
 M mealie/services/event_bus_service/event_types.py
 M mealie/services/household_services/shopping_lists.py
 M tests/utils/api_routes/__init__.py
````
</details>

**22. Bash** 
````
grep -rn "json-schema-to-typescript\|json2ts" mise.toml frontend/package.json package.json .devcontainer docker dev/code-generation/*.py pyproject.toml Taskfile* 2>/dev/null; mkdir -p .tmp-j2t && cd .tmp-j2t && timeout 90 npm install --no-audit --no-fund json-schema-to-typescript 2>&1 | tail -5; ls node_modules/.bin/json2ts
````
<details><summary>result, 396 chars</summary>

````
mise.toml:6:"npm:json-schema-to-typescript" = "16.0.0"
dev/code-generation/gen_ts_types.py:122:        json2ts generates duplicate types off of our enums and appends a number to the end of the type name.
dev/code-generation/gen_ts_types.py:129:        Note: the issue arrises from the JSON package json2ts, not the Python package pydantic2ts,

added 12 packages in 787ms
node_modules/.bin/json2ts
````
</details>

Network access works, so I'm installing the generator version the repo pins to produce the TypeScript types properly instead of editing them by hand.


**23. Bash** 
````
npm install --no-audit --no-fund json-schema-to-typescript@16.0.0 2>&1 | tail -2; cd /work/mealie/frontend && (timeout 150 pnpm exec nuxt prepare 2>&1 | tail -5); cd /work/mealie && PATH="$PWD/.tmp-j2t/node_modules/.bin:$PATH" PRODUCTION=false uv run --frozen python dev/code-generation/main.py types > /tmp/gen.log 2>&1; echo $?; tail -15 /tmp/gen.log; git status --short; git diff --stat
````
<details><summary>result, 3814 chars</summary>

````
added 3 packages, and changed 2 packages in 321ms
Reparsing as ES module because module syntax was detected. This incurs a performance overhead.
To eliminate this warning, add "type": "module" to /work/mealie/frontend/package.json.
(Use node --trace-warnings ... to show where the warning was created)

* Types generated in .nuxt.
0
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ pnpm lint:security && pnpm lint:js --fix /work/mealie/frontend/app/lib/api/types/recipe.ts /work/mealie/frontend/app/lib/api/types/response.ts /work/mealie/frontend/app/lib/api/types/analytics.ts /work/mealie/frontend/app/lib/api/types/admin.ts /work/mealie/frontend/app/lib/api/types/group.ts /work/mealie/frontend/app/lib/api/types/labels.ts /work/mealie/frontend/app/lib/api/types/reports.ts /work/mealie/frontend/app/lib/api/types/household.ts /work/mealie/frontend/app/lib/api/types/cookbook.ts /work/mealie/frontend/app/lib/api/types/user.ts /work/mealie/frontend/app/lib/api/types/meal-plan.ts /work/mealie/frontend/app/lib/api/types/openai.ts
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ node eslint-rules/check-security-rules.mjs
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ eslint . --fix /work/mealie/frontend/app/lib/api/types/recipe.ts /work/mealie/frontend/app/lib/api/types/response.ts /work/mealie/frontend/app/lib/api/types/analytics.ts /work/mealie/frontend/app/lib/api/types/admin.ts /work/mealie/frontend/app/lib/api/types/group.ts /work/mealie/frontend/app/lib/api/types/labels.ts /work/mealie/frontend/app/lib/api/types/reports.ts /work/mealie/frontend/app/lib/api/types/household.ts /work/mealie/frontend/app/lib/api/types/cookbook.ts /work/mealie/frontend/app/lib/api/types/user.ts /work/mealie/frontend/app/lib/api/types/meal-plan.ts /work/mealie/frontend/app/lib/api/types/openai.ts
[12/29/26 14:57:10] DEBUG                                    gen_ts_types.py:246
                             📁 Skipped Directories:                            
                    DEBUG       📁 _mealie                   gen_ts_types.py:248
                    DEBUG       📁 static                    gen_ts_types.py:248
                    DEBUG       📁 __pycache__               gen_ts_types.py:248
                    DEBUG    📄 Skipped Files:               gen_ts_types.py:250
                    DEBUG       📄 make_dependable.py        gen_ts_types.py:252
              
... [1314 more characters]
````
</details>

**24. Bash** 
````
rm -rf .tmp-j2t && git diff frontend
````
<details><summary>result, 2277 chars</summary>

````
diff --git a/frontend/app/lib/api/types/household.ts b/frontend/app/lib/api/types/household.ts
index 3b40020..4a16c0f 100644
--- a/frontend/app/lib/api/types/household.ts
+++ b/frontend/app/lib/api/types/household.ts
@@ -779,6 +779,9 @@ export interface ShoppingListSummary {
   recipeReferences: ShoppingListRecipeRefOut[];
   labelSettings: ShoppingListMultiPurposeLabelOut[];
 }
+export interface ShoppingListTidyOut {
+  deleted: (string | null)[];
+}
 export interface ShoppingListUpdate {
   name?: string | null;
   extras?: {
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
````
</details>

The `meal-plan.ts` changes come from drift that was already in the repo, so I'm leaving that file out. Next are the tests, then the product record.


**25. Bash** 
````
git checkout -q -- frontend/app/lib/api/types/meal-plan.ts && cat > tests/integration_tests/user_household_tests/test_shopping_list_tidy.py <<'EOF'
from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.lang.providers import get_locale_provider
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventTypes
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def create_list(
    api_client: TestClient, user: TestUser, name: str | None, items: list[bool] | None = None, age_days: int = 15
) -> str:
    """Creates a list with one item per entry of `items`, which says whether the item is checked"""

    created_at = datetime.now(UTC) - timedelta(days=age_days)
    response = api_client.post(
        api_routes.households_shopping_lists,
        json={"name": name, "createdAt": created_at.isoformat()},
        headers=user.token,
    )
    assert response.status_code == 201
    list_id = response.json()["id"]

    for checked in items or []:
        response = api_client.post(
            api_routes.households_shopping_items,
            json={"shoppingListId": list_id, "note": random_string(), "checked": checked},
            headers=user.token,
        )
        assert response.status_code == 201

    return list_id


def list_exists(api_client: TestClient, user: TestUser, list_id: str) -> bool:
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user.token)
    return response.status_code == 200


def set_can_manage_household(user: TestUser, value: bool) -> None:
    user.repos.users.patch(user.user_id, {"can_manage_household": value})


@pytest.fixture()
def dispatched(monkeypatch: pytest.MonkeyPatch) -> list[dict]:
    events: list[dict] = []
    monkeypatch.setattr(EventBusService, "dispatch", lambda self, **kwargs: events.append(kwargs))
    return events


def test_tidy_deletes_only_finished_lists(api_client: TestClient, unique_user_fn_scoped: TestUser):
    user = unique_user_fn_scoped
    finished = create_list(api_client, user, "zucchini", [True, True])
    empty = create_list(api_client, user, "Éclair")
    unnamed = create_list(api_client, user, None, [True])
    partly_open = create_list(api_client, user, "open", [True, False])
    young = create_list(api_client, user, "young", [True], age_days=13)

    response = api_client.post(api_routes.households_shopping_lists_tidy, headers=user.token)

    assert response.status_code == 200
    assert response.json() == {"deleted": [None, "Éclair", "zucchini"]}
    for list_id in [finished, empty, unnamed]:
        assert not list_exists(api_client, user, list_id)
    for list_id in [partly_open, young]:
        assert list_exists(api_client, user, list_id)


def test_tidy_with_nothing_to_do(api_client: TestClient, unique_user_fn_sco
... [5698 more characters]
````
<details><summary>result, 1057 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
.....                                                                    [100%]
[INFO|_client|L1085] 2026-12-29T14:57:49: HTTP Request: POST http://testserver/api/users/register "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-29T14:57:49: HTTP Request: POST http://testserver/api/auth/token "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2026-12-29T14:57:49: HTTP Request: GET http://testserver/api/users/self "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2026-12-29T14:57:50: HTTP Request: POST http://testserver/api/households/shopping/lists "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-29T14:57:50: HTTP Request: PUT http://testserver/api/households/shopping/lists/5f5a60f2-d956-42d0-a11e-5948208561b6 "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2026-12-29T14:57:50: HTTP Request: GET http://testserver/api/households/shopping/lists/5f5a60f2-d956-42d0-a11e-5948208561b6 "HTTP/1.1 200 OK"
2026-12-29T14:57:50.019094Z None None
.
````
</details>

**26. Bash** 
````
rm tests/integration_tests/user_household_tests/test_zz_probe.py /tmp/test_probe.py && python3 - <<'EOF'
def sub(p,old,new):
    s=open(p).read(); assert old in s,(p,old); open(p,'w').write(s.replace(old,new,1))
p='mealie/repos/repository_shopping_list.py'
sub(p,'''        return super().update(item_id, data)
''','''        data = data if isinstance(data, dict) else data.model_dump()
        if not data.get("created_at"):
            # tidying up needs the age of a list, so a change must not erase it
            data["created_at"] = self._query_one(item_id).created_at

        return super().update(item_id, data)
''')
p='docs/product/shopping-lists.md'
sub(p,"The one exception is an item's recipe records, which are kept when the field is not sent.","The exceptions are an item's recipe records and a list's creation time, which are kept when the field is not sent.")
sub(p,"Why: The change calls take a complete list or item, not a patch; recipe records are kept so that a caller who does not know them cannot lose them by accident.","Why: The change calls take a complete list or item, not a patch; recipe records and the creation time are kept so that a caller who does not know them cannot lose them by accident.")
p='tests/integration_tests/user_household_tests/test_shopping_list_tidy.py'
open(p,'a').write('''

def test_tidy_knows_the_age_of_a_changed_list(api_client: TestClient, unique_user_fn_scoped: TestUser):
    user = unique_user_fn_scoped
    list_id = create_list(api_client, user, "before")
    url = api_routes.households_shopping_lists_item_id(list_id)
    shopping_list = api_client.get(url, headers=user.token).json()

    body = {key: shopping_list[key] for key in ["id", "groupId", "userId"]} | {"name": "after"}
    response = api_client.put(url, json=body, headers=user.token)
    assert response.status_code == 200
    assert response.json()["createdAt"] == shopping_list["createdAt"]

    response = api_client.post(api_routes.households_shopping_lists_tidy, headers=user.token)
    assert response.json() == {"deleted": ["after"]}
''')
p='docs/product/shopping-lists.md'
sub(p,'test_shopping_list_tidy.py)\n\n### A change of items','test_shopping_list_tidy.py), [test_tidy_knows_the_age_of_a_changed_list](../../tests/integration_tests/user_household_tests/test_shopping_list_tidy.py)\n\n### A change of items')
EOF
uv run --frozen pytest tests/integration_tests/user_household_tests/test_shopping_list_tidy.py tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/user_household_tests/test_group_shopping_list_items.py tests/integration_tests/user_household_tests/test_shopping_list_labels.py tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests -n 3 -q 2>&1 | tail -8
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5; git status --sh
... [3 more characters]
````
<details><summary>result, 2044 chars</summary>

````
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-29T14:58:08: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-29T14:58:08: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T14:58:08: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T14:58:08: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T14:58:08: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2026-12-29T14:58:08: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T14:58:08: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T14:58:08: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 712 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 490 source files
 M docs/product/general.md
 M docs/product/shopping-lists.md
 M frontend/app/lib/api/types/household.ts
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_shopping_list.py
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/schema/household/__init__.py
 M mealie/schema/household/group_shopping_list.py
 M mealie/services/event_bus_service/event_types.py
 M mealie/services/household_services/shopping_lists.py
 M tests/utils/api_routes/__init__.py
?? tests/integration_tests/user_household_tests/test_shopping_list_tidy.py
[This command modified 1 file you've previously read: docs/product/shopping-lists.md. Call Read before editing.]
````
</details>

**27. Bash** 
````
uv run --frozen pytest tests/integration_tests/user_household_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests tests/unit_tests/repository_tests -n 3 -q -p no:logging > /tmp/t.log 2>&1; echo exit $?; grep -E "passed|failed|^FAILED|^ERROR " /tmp/t.log | tail -15; git status --short; ls /work/handoff
cd frontend && timeout 200 pnpm exec vue-tsc --version >/dev/null 2>&1; echo vue-tsc $?; grep -n '"scripts"' -A20 package.json
````
<details><summary>result, 3769 chars</summary>

````
exit 1
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient5]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient6]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient7]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient8]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient9]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 teaspoon chopped fresh or dried rosemary-2 teaspoon fresh rosemary or dried rosemary chopped]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoon)-153 gram 00 flour (1 cup, 1 tablespoon)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams all-purpose flour (1 cup plus 1 tablespoon and 2 teaspoons)-153 gram all-purpose flour or 1 cup plus 1 tablespoon and 2 teaspoons]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 cups chicken broth or beef broth-2 cup chicken broth or beef broth]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 tablespoons (30ml) vegetable oil-2 tablespoon vegetable oil (30 ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[1 cup fresh basil or 2 tablespoons dried basil-1 cup fresh basil or 2 tablespoons dried basil]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[3 tablespoons (42g) water, at room temperature-expected_extra_amounts0]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[1 cup plus 2 tablespoons (134g) King Arthur Unbleached Bread Flour-expected_extra_amounts1]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence[2 tbsp apple cider vinegar (30ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence[2 cups water (480ml)]
 M d
... [1269 more characters]
````
</details>

**28. Bash** 
````
cd /work/mealie && grep -E "[0-9]+ passed" /tmp/t.log | tail -2; grep "^FAILED" /tmp/t.log | grep -v test_nlp_parser; grep -c "^FAILED" /tmp/t.log; grep -m3 "^E  " /tmp/t.log; git stash -u -q && uv run --frozen pytest tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py -n 3 -q -p no:logging > /tmp/base.log 2>&1; grep -E "[0-9]+ (passed|failed)" /tmp/base.log | tail -1; grep -c "^FAILED" /tmp/base.log; git stash pop -q; git status --short | wc -l
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Code generation without `mise`** (minor): `dev/code-generation/main.py` failed with "PRODUCTION Field required". `mise.toml` sets this variable. I set `PRODUCTION=false`.
- **TypeScript generator missing** (major): `json2ts` was not installed. The generator logged "Module Error" for each module and then failed in ESLint because `frontend/.nuxt` did not exist. I installed `json-schema-to-typescript@16.0.0` (the `mise.toml` pin) in a temporary folder in the repository, ran `nuxt prepare`, then removed the folder.
- **Generated files drift** (minor): the generator also changed `meal-plan.ts` (`PlanEntryCopy*` types that were not committed before). I did not include this unrelated change. The first failed run also reordered many `schema/*/__init__.py` files; I restored them and kept only the new export.
- **Request against a product rule** (major, guess): the request says "without asking back". `general.md` says a removal that the product picks needs `confirm`. I followed the request and wrote the exception into the rule. The request does not mention the 14-day rule, so I kept that rule although the request says "all lists".
- **List creation time erased on change** (major): a list change without `createdAt` set the stored time to null. The 14-day rule needs this time. The repository now keeps it. Lists that already have no time are never tidied.
EOF
````
<details><summary>result, 172 chars</summary>

````
20
E       LookupError: 
E       **********************************************************************
E         Resource 'averaged_perceptron_tagger_eng' not found.
20
12
````
</details>

**29. Bash** 
````
tail -c 600 /tmp/t.log; grep -E "passed|failed in" /tmp/t.log | grep -v "^FAILED" | tail -3; echo ---; tail -c 400 /tmp/base.log
````
<details><summary>result, 1216 chars</summary>

````
[INFO|migration|L611] 2026-12-29T14:58:58: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T14:58:58: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T14:58:58: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2026-12-29T14:58:58: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T14:58:58: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T14:58:58: Generating Default User
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
---
89634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T15:00:28: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2026-12-29T15:00:28: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T15:00:28: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T15:00:28: Generating Default User
````
</details>

**30. Bash** 
````
uv run --frozen pytest tests/integration_tests/user_household_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests tests/unit_tests/repository_tests -n 3 -p no:logging --junitxml=/tmp/j.xml > /tmp/t.log 2>&1; echo $?; python3 -I -c "
import xml.etree.ElementTree as E
s=E.parse('/tmp/j.xml').getroot().find('testsuite');print(s.attrib)
import collections
print(collections.Counter(c.get('classname') for c in s.findall('testcase') if c.find('failure') is not None or c.find('error') is not None))"; git status --short
````
<details><summary>result, 804 chars</summary>

````
1
{'name': 'pytest', 'errors': '0', 'failures': '20', 'skipped': '0', 'tests': '1175', 'time': '54.302', 'timestamp': '2026-12-29T15:00:50.288113+00:00', 'hostname': 'vm'}
Counter({'tests.unit_tests.services_tests.ingredient_parser.test_nlp_parser': 20})
 M docs/product/general.md
 M docs/product/shopping-lists.md
 M frontend/app/lib/api/types/household.ts
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_shopping_list.py
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/schema/household/__init__.py
 M mealie/schema/household/group_shopping_list.py
 M mealie/services/event_bus_service/event_types.py
 M mealie/services/household_services/shopping_lists.py
 M tests/utils/api_routes/__init__.py
?? tests/integration_tests/user_household_tests/test_shopping_list_tidy.py
````
</details>

**31. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
- **NLP parser tests fail on this workstation** (minor): 20 tests in `test_nlp_parser.py` fail because the NLTK resource `averaged_perceptron_tagger_eng` is not installed. They fail in the same number without my change.
EOF
git add -A && git commit -q -m "feat: add a call that tidies up finished shopping lists

POST /api/households/shopping/lists/tidy deletes all finished lists of
the household that the user can delete. A list change no longer erases
the creation time, because the call uses the age of a list.
````
<details><summary>result, 86 chars</summary>

````
d1e18ff feat: add a call that tidies up finished shopping lists
c6d7612 Initial commit
````
</details>

I've made the commit and I'm writing the summary now.

`POST /api/households/shopping/lists/tidy` is built and committed (`d1e18ff`). It deletes the household's lists that have no unchecked item and answers 200 with `deleted`, the list names.

**Decisions I made for you**
- **No confirmation:** you asked for none, but a product rule requires `confirm` when the product picks what gets deleted. I followed your request and wrote this exception into `general.md`.
- **New lists stay:** lists created less than 14 days ago are not deleted, although you said "all lists". An existing rule requires this, and your request didn't mention age. If you want them deleted too, it is a small change.
- **Empty lists go:** a list with no items has no unchecked item, so it is deleted once it is 14 days old.
- **Members and managers:** a member deletes only their own finished lists, and someone who may manage the household deletes all of them. If only other people's lists are finished, a member gets 403.
- **Nothing to tidy:** the call answers 409 with a message, not 200 with an empty list.
- **Notification:** one "list deleted" event covers the whole tidy-up.
- **Names:** they are sorted ignoring case and accents, and a list without a name appears as `null`.
- **Foods on hand:** tidying does not mark any food as on hand, because a checked item doesn't yet count as bought.

**A fix you didn't ask for:** changing a list without sending `createdAt` erased its creation time, which the 14-day rule needs. The time is now kept. Lists that have already lost it are never tidied.

**Checks**
- **Tests:** I ran the household integration, route permission, service and repository tests: 1,155 of 1,175 passed. The 20 failures are all in `test_nlp_parser.py`, where a language data file is missing on this machine. That file also had 20 failures without my change.
- **Lint and types:** `ruff format`, `ruff check` and `mypy` are clean.
- **Frontend:** ESLint passed on the generated types as part of code generation. I did not run the frontend tests or a TypeScript type check.

The TypeScript generator also wanted to update `meal-plan.ts` with types from earlier work that were never regenerated. I left that out of this commit. The work log is in `/work/handoff/worklog.md`.
