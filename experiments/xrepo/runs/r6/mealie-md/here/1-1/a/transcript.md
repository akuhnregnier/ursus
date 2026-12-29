# 1-1 / a


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/product && cat docs/product/README.md && ls /work/handoff
````
<details><summary>result, 2253 chars</summary>

````
On branch main
nothing to commit, working tree clean
63ef971 Initial commit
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
cat docs/product/shopping-lists.md docs/product/general.md docs/product/households.md
````
<details><summary>result, 1970 chars</summary>

````
<persisted-output>
Output too large (114.4KB). Full output saved to: /root/.claude/projects/-work-mealie/67598809-d402-4e8a-a577-7aa8cdc40dff/tool-results/beeqj1yr3.txt

Preview (first 2KB):
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.

Also holds here:

- [Shopping from the plan uses the planned scale](meal-plan.md#shopping-from-the-plan-uses-the-planned-scale)
- [Changing the plan leaves shopping lists alone](meal-plan.md#changing-the-plan-leaves-shopping-lists-alone)
- [Headings are not things to buy](recipes.md#headings-are-not-things-to-buy)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
- [What was bought is on hand](foods-units-and-labels.md#what-was-bought-is-on-hand)
- [Computed amounts have at most three decimal places](foods-units-and-labels.md#computed-amounts-have-at-most-three-decimal-places)
- [A label set by hand on an item stays](foods-units-and-labels.md#a-label-set-by-hand-on-an-item-stays)
- [No conversion between volume and weight by guess](foods-units-and-labels.md#no-conversion-between-volume-and-weight-by-guess)
- [A private household keeps its things from the other households](households.md#a-private-household-keeps-its-things-from-the-other-households)
- [A count matches what one can open](households.md#a-count-matches-what-one-can-open)
- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
- [Nothing becomes public by itself](public-access-and-the-group-s-pages.md#nothing-becomes-public-by-itself)

## A list belongs to the household of its owner, and its items with it

...
</persisted-output>
````
</details>

**3. Bash** 
````
ls mealie/routes/households mealie/services/household_services mealie/schema/household mealie/db/models/household mealie/repos tests/integration_tests/user_household_tests; cat mealie/routes/households/controller_shopping_lists.py; cat mealie/db/models/household/shopping_list.py; grep -rn "docs/product\|product" .github scripts dev/scripts Taskfile* mise.toml 2>/dev/null | head -20; grep -n -i "shopping\|group_data\|product" CONTRIBUTING.md | head
````
<details><summary>result, 24963 chars</summary>

````
mealie/db/models/household:
__init__.py
cookbook.py
events.py
household.py
household_to_recipe.py
invite_tokens.py
mealplan.py
preferences.py
recipe_action.py
shopping_list.py
webhooks.py

mealie/repos:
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
household_statistics.py
invite_token.py
webhook.py

mealie/services/household_services:
__init__.py
household_service.py
mealplan_ical_service.py
shopping_lists.py

tests/integration_tests/user_household_tests:
test_group_cookbooks.py
test_group_invitation.py
test_group_mealplan.py
test_group_mealplan_copy.py
test_group_mealplan_ical.py
test_group_mealplan_rules.py
test_group_notifications.py
test_group_recipe_actions.py
test_group_shopping_list_items.py
test_group_shopping_lists.py
test_group_webhooks.py
test_household_perferences.py
test_household_permissions.py
test_household_self_service.py
test_organize_permissions.py
test_shopping_list_labels.py
test_tenant_fields_on_update.py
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
    Shopp
... [22463 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/67598809-d402-4e8a-a577-7aa8cdc40dff/tool-results/beeqj1yr3.txt",
 "limit": 150
}
````
<details><summary>result, 10218 chars</summary>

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
... [7718 more characters]
````
</details>

**5. Bash** 
````
cat docs/product/general.md; cat docs/product/households.md
````
<details><summary>result, 2135 chars</summary>

````
<persisted-output>
Output too large (61.1KB). Full output saved to: /root/.claude/projects/-work-mealie/67598809-d402-4e8a-a577-7aa8cdc40dff/tool-results/blbtcqae1.txt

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

**6. Bash** 
````
grep -rln "docs/product\|Also holds here" tests scripts dev .github .pre-commit-config.yaml 2>/dev/null; grep -n -i "shopping\|backup\|group data\|product" CONTRIBUTING.md | head -20
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/67598809-d402-4e8a-a577-7aa8cdc40dff/tool-results/beeqj1yr3.txt",
 "offset": 150
}
````
<details><summary>result, 115547 chars</summary>

````
150	
151	## Actions on many items or a whole list ask first
152	
153	Checking all, unchecking all, deleting checked items and deleting a list each need confirmation. Deleting a single item does not.
154	
155	Applies to: [A shopping list's page](#a-shopping-lists-page), [Shopping lists overview page](#shopping-lists-overview-page).
156	
157	## Dragging on touch screens needs a short hold
158	
159	Items and labels are dragged by a handle, and on touch screens it must be held for 250 ms before the drag starts.
160	
161	Applies to: [A shopping list's page](#a-shopping-lists-page).
162	
163	## Item changes show before they are saved
164	
165	Adding, editing, checking, reordering and deleting items change the page at once; the change is queued in the browser, per list, and sent afterwards.
166	
167	Applies to: [A shopping list's page](#a-shopping-lists-page), [Adding and editing items in the web app](#adding-and-editing-items-in-the-web-app), [Staying in step with the server and working offline](#staying-in-step-with-the-server-and-working-offline).
168	
169	## Checked items stay as they are and remember their recipes
170	
171	A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it. Unchecking it counts it again.
172	
173	Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.
174	
175	Tests: [test_shopping_list_ref_removes_itself](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_recipe_refs_restored_when_unchecked](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_nested_recipe_refs_restored_when_unchecked](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)
176	
177	## A change sends the whole object
178	
179	Changing a list or an item replaces its values: a field left out of the body takes its default instead of keeping the saved value. The one exception is an item's recipe records, which are kept when the field is not sent.
180	
181	Why: The change calls take a complete list or item, not a patch; recipe records are kept so that a caller who does not know them cannot lose them by accident.
182	
183	Applies to: [List calls](#list-calls), [Item calls](#item-calls).
184	
185	## Item changes answer with what w
... [113047 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/67598809-d402-4e8a-a577-7aa8cdc40dff/tool-results/blbtcqae1.txt"
}
````
<details><summary>result, 66551 chars</summary>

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
... [64051 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie/docs/product && python3 -I - <<'E'
import re,pathlib
def slug(h): return re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-')
seen=set()
for src in ['general.md','shopping-lists.md']:
    head=open(src).read().split('\n## ')[0]
    for f,a in re.findall(r'\]\(([\w\-]+\.md)#([\w\-]+)\)',head):
        if (f,a) in seen or f in('households.md','shopping-lists.md'): continue
        seen.add((f,a))
        L=open(f).read().split('\n')
        for i,l in enumerate(L):
            if l.startswith('#') and slug(l.lstrip('# '))==a:
                j=i+1
                while j<len(L) and not L[j].startswith('#'): j+=1
                print(f"[{f}]",'\n'.join(x for x in L[i:j] if x and not x.startswith('Tests:')));break
E
````
<details><summary>result, 13660 chars</summary>

````
[meal-plan.md] ## A day is a date without a time
Every field added from now on that means a day is a date as YYYY-MM-DD, without time or time zone, and is returned exactly as it was sent. Days stored as moments slipped to the day before for some people.
Applies to: the whole product.
[meal-plan.md] ## Date ranges include both ends
Every new call that takes a stretch of days includes its first and its last day, and an end before the start is refused with 422. People lost the Sunday of their week.
Applies to: the whole product.
[meal-plan.md] ## A new field that is left out stays as it is
When a field is added to an existing change call (PUT or PATCH), a request without that field keeps the stored value; only an explicit null or empty value clears it. Older apps wiped what they didn't know about.
Applies to: the whole product.
[meal-plan.md] ## A call that changes several things is all or nothing
Every new call that creates, changes or removes several things in one request does all of it or, if one part fails, none of it. Half-done changes had to be found and repaired by hand.
Applies to: the whole product.
[recipes.md] ## Pages neither repeat nor skip
Every paged list added from now on uses the id as the last key of whatever order is asked for. Entries with equal names or dates showed up twice while others never appeared.
Applies to: the whole product.
[recipes.md] ## Photos are stored upright and without location
Every further way of uploading a photo stores it turned as the camera's orientation says and without its GPS data. Phone pictures lay sideways and could reveal where a family lives.
Applies to: the whole product.
[recipes.md] ## A removed file is really gone
When a person removes or replaces a picture or file through any call added from now on, the old file and its smaller sizes are deleted in the same call, and their addresses answer 404. Files stayed reachable without sign-in after people thought they had taken them away.
Applies to: the whole product.
[what-people-add-to-recipes-and-share-lin.md] ## Deleting never takes along what somebody else wrote
When a person deletes something, what other people wrote stays and can still be read in the same place. If it hangs on what was deleted, that leaves an empty place behind or the rest moves up. The one exception is a recipe: it goes with all that was written about it.
Applies to: the whole product.
[what-people-add-to-recipes-and-share-lin.md] ## Times are sent with their time zone
Every time field 
... [11160 more characters]
````
</details>

Still on it: I've read the product rules that bear on this (they add requirements such as who may finish a list and safe retries), and now I'm checking the code.


**10. Bash** 
````
cd /work/mealie && grep -rniI "idempoten" mealie tests | head; grep -rn "can_manage_household" mealie --include=*.py | head -20; cat mealie/services/household_services/shopping_lists.py | sed -n 1,260p
````
<details><summary>result, 14073 chars</summary>

````
mealie/routes/_base/controller.py:68:    Idempotently modifies the provided `cls`, performing the following modifications:
mealie/routes/households/controller_household_self_service.py:77:        target_user.can_manage_household = permissions.can_manage_household
mealie/routes/_base/permissions.py:30:    Perm.HOUSEHOLD_MANAGE: lambda user: user.can_manage_household,
mealie/routes/users/_helpers.py:6:permission_attrs = ["can_invite", "can_manage", "can_manage_household", "can_organize", "admin"]
mealie/schema/household/household_permissions.py:8:    can_manage_household: bool = False
mealie/schema/user/user.py:132:    can_manage_household: bool = False
mealie/db/models/users/users.py:85:    can_manage_household: Mapped[bool | None] = mapped_column(Boolean, default=False)
mealie/db/models/users/users.py:124:            "can_manage_household",
mealie/db/models/users/users.py:220:        self, admin, can_manage_household=False, can_manage=False, can_invite=False, can_organize=False, **_
mealie/db/models/users/users.py:226:            can_manage_household (bool):
mealie/db/models/users/users.py:233:            self.can_manage_household = True
mealie/db/models/users/users.py:239:            self.can_manage_household = can_manage_household
mealie/repos/repository_users.py:82:                    User.can_manage_household.desc().nulls_last(),
mealie/alembic/versions/2024-09-02-21.39.49_be568e39ffdf_added_household_recipe_lock_setting_and_.py:42:            SET can_manage_household = {FALSE}
mealie/alembic/versions/2024-09-02-21.39.49_be568e39ffdf_added_household_recipe_lock_setting_and_.py:43:            WHERE can_manage_household IS NULL AND admin = {FALSE}
mealie/alembic/versions/2024-09-02-21.39.49_be568e39ffdf_added_household_recipe_lock_setting_and_.py:51:            SET can_manage_household = {TRUE}
mealie/alembic/versions/2024-09-02-21.39.49_be568e39ffdf_added_household_recipe_lock_setting_and_.py:52:            WHERE can_manage_household IS NULL AND admin = {TRUE}
mealie/alembic/versions/2024-09-02-21.39.49_be568e39ffdf_added_household_recipe_lock_setting_and_.py:64:    op.add_column("users", sa.Column("can_manage_household", sa.Boolean(), nullable=True))
mealie/alembic/versions/2024-09-02-21.39.49_be568e39ffdf_added_household_recipe_lock_setting_and_.py:72:    op.drop_column("users", "can_manage_household")
mealie/services/user_services/registration_service.py:42:            can_manage_household=new_group,
from collections.abc import Iterable
from typing i
... [11573 more characters]
````
</details>

**11. Bash** 
````
cat mealie/routes/_base/base_controllers.py mealie/routes/_base/checks.py; sed -n 1,80p mealie/repos/repository_shopping_list.py; grep -n "def page_all\|def add_order\|def add_pagination\|order_by\|def get_one\|def _query\|def create\b\|commit" mealie/repos/repository_generic.py; grep -n "shopping\|class \|def _filter_by\|household_id" mealie/repos/repository_factory.py | head -80
````
<details><summary>result, 12586 chars</summary>

````
from abc import ABC
from logging import Logger

from fastapi import Depends, HTTPException
from pydantic import UUID4, ConfigDict
from sqlalchemy.orm import Session

from mealie.core.config import get_app_dirs, get_app_settings
from mealie.core.dependencies.dependencies import (
    get_admin_user,
    get_current_user,
    get_integration_id,
    get_public_group,
)
from mealie.core.exceptions import mealie_registered_exceptions
from mealie.core.root_logger import get_logger
from mealie.core.settings.directories import AppDirectories
from mealie.core.settings.settings import AppSettings
from mealie.db.db_setup import generate_session
from mealie.lang import get_locale_config, get_locale_provider
from mealie.lang.locale_config import LocaleConfig
from mealie.lang.providers import Translator
from mealie.repos._utils import NOT_SET, NotSet
from mealie.repos.all_repositories import AllRepositories, get_repositories
from mealie.schema.household.household import HouseholdOut
from mealie.schema.user.user import GroupOut, PrivateUser
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventDocumentDataBase, EventTypes


class _BaseController(ABC):  # noqa: B024
    session: Session = Depends(generate_session)
    translator: Translator = Depends(get_locale_provider)
    locale_config: LocaleConfig = Depends(get_locale_config)

    _repos: AllRepositories | None = None
    _logger: Logger | None = None
    _settings: AppSettings | None = None
    _folders: AppDirectories | None = None

    @property
    def t(self):
        return self.translator.t if self.translator else get_locale_provider().t

    @property
    def repos(self):
        if not self._repos:
            self._repos = AllRepositories(self.session, group_id=self.group_id, household_id=self.household_id)
        return self._repos

    @property
    def logger(self) -> Logger:
        if not self._logger:
            self._logger = get_logger()
        return self._logger

    @property
    def settings(self) -> AppSettings:
        if not self._settings:
            self._settings = get_app_settings()
        return self._settings

    @property
    def folders(self) -> AppDirectories:
        if not self._folders:
            self._folders = get_app_dirs()
        return self._folders

    @property
    def group_id(self) -> UUID4 | None | NotSet:
        return NOT_SET

    @property
    def household_id(self) ->
... [10086 more characters]
````
</details>

**12. Bash** 
````
cat mealie/db/models/household/household.py mealie/db/models/household/__init__.py; cat mealie/schema/household/group_shopping_list.py | sed -n 1,230p; ls mealie/alembic/versions | tail -3; uv run --frozen alembic heads 2>&1 | tail -3
````
<details><summary>result, 12083 chars</summary>

````
from typing import TYPE_CHECKING

import sqlalchemy as sa
import sqlalchemy.orm as orm
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import AutoInitOptions, auto_init
from .._model_utils.guid import GUID
from ..recipe.ingredient import households_to_ingredient_foods
from ..recipe.tool import households_to_tools
from .household_to_recipe import HouseholdToRecipe

if TYPE_CHECKING:
    from ..group import Group
    from ..recipe import IngredientFoodModel, RecipeModel, Tool
    from ..users import User
    from . import (
        CookBook,
        GroupEventNotifierModel,
        GroupInviteToken,
        GroupRecipeAction,
        GroupWebhooksModel,
        HouseholdPreferencesModel,
    )


class Household(SqlAlchemyBase, BaseMixins):
    __tablename__ = "households"
    __table_args__ = (
        sa.UniqueConstraint("group_id", "name", name="household_name_group_id_key"),
        sa.UniqueConstraint("group_id", "slug", name="household_slug_group_id_key"),
    )

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    name: FilterableColumn[str] = mapped_column(sa.String, index=True, nullable=False)
    slug: FilterableColumn[str | None] = mapped_column(sa.String, index=True)

    invite_tokens: Mapped[list[GroupInviteToken]] = orm.relationship(
        "GroupInviteToken", back_populates="household", cascade="all, delete-orphan"
    )
    preferences: Mapped[HouseholdPreferencesModel] = orm.relationship(
        "HouseholdPreferencesModel",
        back_populates="household",
        uselist=False,
        single_parent=True,
        cascade="all, delete-orphan",
    )

    group_id: FilterableColumn[GUID] = mapped_column(GUID, sa.ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped[Group] = orm.relationship("Group", back_populates="households")
    users: Mapped[list[User]] = orm.relationship("User", back_populates="household")

    COMMON_ARGS = {
        "back_populates": "household",
        "cascade": "all, delete-orphan",
        "single_parent": True,
    }

    recipe_actions: Mapped[list[GroupRecipeAction]] = orm.relationship("GroupRecipeAction", **COMMON_ARGS)
    cookbooks: Mapped[list[CookBook]] = orm.relationship("CookBook", **COMMON_ARGS)

    webhooks: Mapped[list[GroupWebhooksModel]] = orm.relationship("GroupWebhooksModel", **COMMON_ARGS)
    group_event_notifiers: Mapped[list[
... [9583 more characters]
````
</details>

**13. Bash** 
````
cat mealie/services/backups_v2/alchemy_exporter.py | sed -n 1,140p; cat mealie/schema/_mealie/mealie_model.py | sed -n 1,90p; grep -rn "timeout" mealie/services/event_bus_service/; grep -n "households_with_ingredient_food" -r mealie | head -20; grep -n "households_to_ingredient_foods\|households_with" mealie/db/models/recipe/ingredient.py
````
<details><summary>result, 10487 chars</summary>

````
import datetime
import os
import uuid
from logging import Logger
from os import path
from textwrap import dedent
from typing import Any

from alembic import command
from alembic.config import Config
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel
from sqlalchemy import Connection, ForeignKey, ForeignKeyConstraint, MetaData, Table, create_engine, insert, text
from sqlalchemy.engine import base
from sqlalchemy.orm import sessionmaker

from mealie.db import init_db
from mealie.db.fixes.fix_migration_data import fix_migration_data
from mealie.db.init_db import ALEMBIC_DIR
from mealie.db.models._model_utils.guid import GUID
from mealie.services._base_service import BaseService


class ForeignKeyDisabler:
    def __init__(self, connection: Connection, dialect_name: str, *, logger: Logger | None = None):
        self.connection = connection
        self.is_postgres = dialect_name == "postgresql"
        self.logger = logger

        self._initial_fk_state: str | None = None

    def __enter__(self):
        if self.is_postgres:
            self._initial_fk_state = self.connection.execute(text("SHOW session_replication_role;")).scalar()
            self.connection.execute(text("SET session_replication_role = 'replica';"))
        else:
            self._initial_fk_state = self.connection.execute(text("PRAGMA foreign_keys;")).scalar()
            self.connection.execute(text("PRAGMA foreign_keys = OFF;"))

    def __exit__(self, exc_type, exc_val, exc_tb):
        try:
            if self.is_postgres:
                initial_state = self._initial_fk_state or "origin"
                self.connection.execute(text(f"SET session_replication_role = '{initial_state}';"))
            else:
                initial_state = self._initial_fk_state or "ON"
                self.connection.execute(text(f"PRAGMA foreign_keys = {initial_state};"))
        except Exception:
            if self.logger:
                self.logger.exception("Error when re-enabling foreign keys")
            raise


class AlchemyExporter(BaseService):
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
    here comes back fr
... [7987 more characters]
````
</details>

**14. Bash** 
````
sed -n 320,600p mealie/services/household_services/shopping_lists.py; sed -n 320,470p mealie/repos/repository_generic.py; sed -n 488,545p mealie/repos/repository_generic.py
````
<details><summary>result, 20784 chars</summary>

````
            if create_item.shopping_list_id not in existing_items_map:
                query = PaginationQuery(
                    per_page=-1, query_filter=f"shopping_list_id={create_item.shopping_list_id} AND checked=false"
                )
                items_data = self.list_items.page_all(query)
                existing_items_map[create_item.shopping_list_id] = items_data.items

            merged = False
            for existing_item in existing_items_map[create_item.shopping_list_id]:
                if not self.can_merge(existing_item, create_item):
                    continue

                updated_existing_item = self.merge_items(create_item, existing_item).cast(
                    ShoppingListItemUpdateBulk, id=existing_item.id
                )
                update_items.append(updated_existing_item.cast(ShoppingListItemUpdateBulk, id=existing_item.id))
                merged = True
                break

            if merged or create_item.quantity < 0:
                continue

            # create the item
            if auto_find_labels:
                create_item.label_id = self.find_matching_label(create_item)

            filtered_create_items.append(create_item)

        created_items = self.list_items.create_many(filtered_create_items) if filtered_create_items else []
        updated_items = self.list_items.update_many(update_items) if update_items else []

        for list_id in {item.shopping_list_id for item in created_items + updated_items}:
            self.remove_unused_recipe_references(list_id)

        return ShoppingListItemsCollectionOut(
            created_items=created_items, updated_items=updated_items, deleted_items=[]
        )

    def bulk_update_items(self, update_items: list[ShoppingListItemUpdateBulk]) -> ShoppingListItemsCollectionOut:
        # Items are household-scoped, but the target list in the body is not, so it is checked separately.
        self._require_lists_in_scope(item.shopping_list_id for item in update_items)

        self.keep_omitted_recipe_references(update_items)
        recipe_ids_to_restore = self.get_recipe_ids_to_restore(update_items)

        # consolidate items to be created
        consolidated_update_items: list[ShoppingListItemUpdateBulk] = []
        delete_items: set[UUID4] = set()
        seen_update_ids: set[UUID4] = set()
        for update_item in update_items:
            # if the same item appears multiple times in one request, ignore all but the first instance
    
... [18284 more characters]
````
</details>

**15. Bash** 
````
cat mealie/services/event_bus_service/publisher.py mealie/services/event_bus_service/event_types.py mealie/services/event_bus_service/event_bus_service.py; cat mealie/routes/_base/permissions.py; sed -n 1,60p mealie/routes/households/__init__.py; grep -n "notifications\|\"household\|shopping" -A6 mealie/lang/messages/en-US.json | head -60
````
<details><summary>result, 17245 chars</summary>

````
from typing import Protocol

from fastapi.encoders import jsonable_encoder

from mealie.services.event_bus_service.event_types import Event


class PublisherLike(Protocol):
    def publish(self, event: Event, notification_urls: list[str]): ...


class ApprisePublisher:
    def __init__(self, hard_fail=False) -> None:
        import apprise

        asset = apprise.AppriseAsset(
            async_mode=True,
            image_url_mask="https://raw.githubusercontent.com/mealie-recipes/mealie/9571816ac4eed5beacfc0abf6c03eff1427fd0eb/frontend/static/icons/android-chrome-maskable-512x512.png",
        )
        self.apprise = apprise.Apprise(asset=asset)
        self.hard_fail = hard_fail

    def publish(self, event: Event, notification_urls: list[str]):
        """Publishses a list of notification URLs"""
        from mealie.core.config import get_app_settings
        from mealie.core.root_logger import get_logger

        settings = get_app_settings()
        tags = []
        for dest in notification_urls:
            # Notifiers saved before an admin narrowed APPRISE_ALLOWED_SCHEMAS are still in the
            # database, so the check runs on every send, not only when a notifier is saved.
            if not settings.is_apprise_url_allowed(dest):
                get_logger().warning("Skipped a notifier whose schema is not in APPRISE_ALLOWED_SCHEMAS")
                if self.hard_fail:
                    raise Exception("Apprise URL schema not allowed")
                continue

            # we tag the url so it only sends each notification once
            tag = str(event.event_id)
            tags.append(tag)

            status = self.apprise.add(dest, tag=tag)

            if not status and self.hard_fail:
                raise Exception("Apprise URL Add Failed")

        self.apprise.notify(title=event.message.title, body=event.message.body, tag=tags)


class WebhookPublisher:
    def __init__(self, hard_fail=False) -> None:
        self.hard_fail = hard_fail

    def publish(self, event: Event, notification_urls: list[str]):
        from mealie.core.config import get_app_settings
        from mealie.pkgs import safehttp

        event_payload = jsonable_encoder(event)
        settings = get_app_settings()
        for url in notification_urls:
            r = safehttp.post(
                url,
                json=event_payload,
                timeout=15,
                allow_hosts=settings.http_allow_list,
                deny_hosts=settings.http_
... [14745 more characters]
````
</details>

**16. Bash** 
````
cat mealie/alembic/versions/2026-11-25*.py; sed -n 90,200p mealie/db/models/_model_base.py; grep -rn "class NaiveDateTime" -A20 mealie/db/models; sed -n 90,200p mealie/schema/_mealie/mealie_model.py; grep -rn "test_every_datetime_column_survives_a_backup" tests; cat docs/product/what-people-add-to-recipes-and-share-lin.md | grep -A6 "Moving to another household takes"; grep -rn "Idempotency\|^## Deleting a user\|delete.*household" mealie/routes/admin/*.py | head
````
<details><summary>result, 8771 chars</summary>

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
mealie/db/models/_model_utils/datetime.py:20:class NaiveDateTime(TypeDecorator):
mealie/db/models/_model_utils/datetime.py-21-    """
mealie/db/models/_model_utils/datetime.py-22-    Mealie uses nai
... [6271 more characters]
````
</details>

**17. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_shopping_lists.py | sed -n 1,80p; ls tests/fixtures; grep -n "def unique_user\|def h2_user\|can_manage\|def user_tuple\|def g2_user" tests/fixtures/fixture_users.py; grep -rn "apprise\|publish" tests/integration_tests/user_household_tests/test_group_notifications.py | head; ls dev/code-generation; grep -n -A5 "dev:generate" mise.toml; grep -n "shopping" -i tests/integration_tests/test_route_permissions.py | head; grep -n "OffsetDateTime\|class.*TypeDecorator" -rn mealie/db/models
````
<details><summary>result, 4605 chars</summary>

````
import random

import pytest
from fastapi.testclient import TestClient

from mealie.schema.household.group_shopping_list import (
    ShoppingListAddRecipeParamsBulk,
    ShoppingListItemOut,
    ShoppingListItemUpdate,
    ShoppingListItemUpdateBulk,
    ShoppingListOut,
)
from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave, IngredientUnitSave, RecipeIngredient
from tests import utils
from tests.utils import api_routes
from tests.utils.assertion_helpers import assert_deserialize
from tests.utils.factories import random_int, random_string
from tests.utils.fixture_schemas import TestUser


def test_shopping_lists_get_all(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
    response = api_client.get(api_routes.households_shopping_lists, headers=unique_user.token)
    assert response.status_code == 200
    all_lists = response.json()["items"]

    assert len(all_lists) == len(shopping_lists)

    known_ids = [str(model.id) for model in shopping_lists]

    for list_ in all_lists:
        assert list_["id"] in known_ids


def test_shopping_lists_create_one(api_client: TestClient, unique_user: TestUser):
    payload = {
        "name": random_string(10),
    }

    response = api_client.post(api_routes.households_shopping_lists, json=payload, headers=unique_user.token)
    response_list = utils.assert_deserialize(response, 201)

    assert response_list["name"] == payload["name"]
    assert response_list["groupId"] == str(unique_user.group_id)
    assert response_list["householdId"] == str(unique_user.household_id)
    assert response_list["userId"] == str(unique_user.user_id)


def test_shopping_lists_get_one(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
    shopping_list = shopping_lists[0]

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(shopping_list.id),
        headers=unique_user.token,
    )
    assert response.status_code == 200

    response_list = response.json()

    assert response_list["id"] == str(shopping_list.id)
    assert response_list["name"] == shopping_list.name
    assert response_list["groupId"] == str(shopping_list.group_id)
    assert response_list["householdId"] == str(unique_user.household_id)
    assert response_list["userId"] == str(shopping_list.user_id)


def test_shopping_lists_update_one(
    api_client: TestClient, unique_user: TestUs
... [2105 more characters]
````
</details>

**18. Bash** 
````
sed -n 1,80p mealie/db/models/_model_base.py; grep -n "sessionmaker\|autoflush\|timeout" -B1 -A2 mealie/db/db_setup.py; grep -n "display" -B3 -A8 mealie/schema/recipe/recipe_ingredient.py | sed -n 1,90p; sed -n 476,495p mealie/repos/repository_factory.py; sed -n 1,30p mealie/repos/repository_factory.py | head -5; sed -n 1,45p mealie/schema/household/__init__.py; cat mealie/lang/messages/en-US.json | sed -n 1,60p; grep -n '"exceptions"' -A25 mealie/lang/messages/en-US.json
````
<details><summary>result, 11686 chars</summary>

````
import string
from datetime import datetime

from sqlalchemy import Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, declared_attr, mapped_column, synonym
from text_unidecode import unidecode

from ._filterable_column import FilterableColumn
from ._model_utils.datetime import NaiveDateTime, get_utc_now

# Punctuation characters replaced with spaces during text normalization.
# Mirrors SearchFilter in query_search.py: string.punctuation minus apostrophe and
# double-quote, which are reserved for quoted literal searches.
NORMALIZE_PUNCTUATION = string.punctuation.replace("'", "").replace('"', "")
_NORMALIZE_PUNCTUATION_TABLE = str.maketrans(NORMALIZE_PUNCTUATION, " " * len(NORMALIZE_PUNCTUATION))


class SqlAlchemyBase(DeclarativeBase):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    created_at: FilterableColumn[datetime | None] = mapped_column(NaiveDateTime, default=get_utc_now, index=True)
    update_at: FilterableColumn[datetime | None] = mapped_column(
        NaiveDateTime, default=get_utc_now, onupdate=get_utc_now
    )

    @declared_attr
    def updated_at(cls) -> Mapped[datetime | None]:
        return synonym("update_at")

    @classmethod
    def normalize(cls, val: str) -> str:
        # We cap the length to 255 to prevent indexes from being too long; see:
        # https://www.postgresql.org/docs/current/btree.html
        return unidecode(val).translate(_NORMALIZE_PUNCTUATION_TABLE).lower().strip()[:255]


class BaseMixins:
    """
    `self.update` method which directly passing arguments to the `__init__`
    """

    def update(self, *args, **kwargs):
        self.__init__(*args, **kwargs)

        # sqlalchemy doesn't like this method to remove all instances of a 1:many relationship,
        # so we explicitly check for that here
        for k, v in kwargs.items():
            if hasattr(self, k) and v == []:
                setattr(self, k, v)
6-from sqlalchemy.event import listens_for
7:from sqlalchemy.orm import sessionmaker
8-from sqlalchemy.orm.session import Session
9-
--
54-
55:    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, future=True)
56-
57-    return SessionLocal, engine
27-SUBSCRIPT = dict(zip("1234567890", "₁₂₃₄₅₆₇₈₉₀", strict=False))
28-
29-
30:def display_fraction(fraction: Fraction):
31-    return (
32-        "".join([SUPERSCRIPT[c] for c in str(fraction.numerator)])
33-        + "/"
34-        + "".join([SUBSCRIPT[c] for c in str(fraction.denominator)])
35-    )
... [9186 more characters]
````
</details>

**19. Bash** 
````
cat > mealie/db/models/household/shopping_trip.py <<'EOF'
from datetime import datetime

from sqlalchemy import ForeignKey, Integer, String, orm
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.datetime import NaiveDateTime, get_utc_now
from .._model_utils.guid import GUID


class ShoppingTripItem(SqlAlchemyBase, BaseMixins):
    __tablename__ = "shopping_trip_items"
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    trip_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("shopping_trips.id"), nullable=False, index=True)

    position: FilterableColumn[int] = mapped_column(Integer, nullable=False, default=0)
    text: FilterableColumn[str] = mapped_column(String, nullable=False)

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class ShoppingTrip(SqlAlchemyBase, BaseMixins):
    """
    What was bought on one finished shopping trip.

    The names are copies, and `list_id` and `created_by_id` are deliberately not foreign keys: a trip
    keeps what it said on its day, also after the list or the user is renamed or deleted.
    """

    __tablename__ = "shopping_trips"
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)

    group_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    household_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("households.id"), nullable=False, index=True)

    list_id: FilterableColumn[GUID] = mapped_column(GUID, nullable=False, index=True)
    list_name: FilterableColumn[str | None] = mapped_column(String)
    finished_at: FilterableColumn[datetime] = mapped_column(
        NaiveDateTime, nullable=False, default=get_utc_now, index=True
    )

    created_by_id: FilterableColumn[GUID] = mapped_column(GUID, nullable=False)
    created_by_name: Mapped[str | None] = mapped_column(String)
    idempotency_key: Mapped[str | None] = mapped_column(String)

    items: Mapped[list[ShoppingTripItem]] = orm.relationship(
        ShoppingTripItem, cascade="all, delete-orphan", order_by="ShoppingTripItem.position"
    )

    @auto_init()
    def __init__(self, **_) -> None:
        pass
EOF
cat > mealie/schema/household/group_shopping_trip.py <<'EOF'
from datetime import datetime

from pydantic import UUID4, ConfigDict, model_validator
from sqlalchemy.orm import selectinload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models.household.shopping_trip import ShoppingTrip
from mealie.schema._mealie.mealie_model import MealieOutModel
from mealie.schema.response.pagination import PaginationBase


class ShoppingTripItemOut(MealieOutModel):
    text: str
    model_config = ConfigDict(from_attributes=True)


class ShoppingTripCreatorOut(MealieOutModel):
    id: UUID4
    full_name: str | None = None


c
... [15933 more characters]
````
<details><summary>result, 1728 chars</summary>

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
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/routes/households/__init__.py
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
?? mealie/alembic/versions/2026-12-29-00.00.00_5b1e7c9d2a40_add_shopping_trips.py
?? mealie/db/models/household/shopping_trip.py
?? mealie/schema/household/group_shopping_trip.py
?? mealie/services/household_services/shopping_trips.py
````
</details>

**20. Bash** 
````
uv run --frozen ruff format mealie tests >/dev/null; uv run --frozen ruff check mealie --fix | tail -5; git diff --stat; cat dev/code-generation/main.py; which json2ts pnpm; ls frontend/app/lib/api/types/ frontend/node_modules 2>&1 | head -30
````
<details><summary>result, 3797 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
 mealie/db/models/household/__init__.py             |  3 +
 mealie/db/models/household/household.py            |  4 ++
 mealie/lang/messages/en-US.json                    |  5 ++
 mealie/repos/repository_factory.py                 | 13 ++++
 mealie/routes/households/__init__.py               |  1 +
 .../routes/households/controller_shopping_lists.py | 49 +++++++++++++-
 mealie/schema/_mealie/__init__.py                  |  8 +--
 mealie/schema/admin/__init__.py                    | 16 ++---
 mealie/schema/group/__init__.py                    | 12 ++--
 mealie/schema/household/__init__.py                | 55 +++++++++-------
 mealie/schema/openai/__init__.py                   |  4 +-
 mealie/schema/recipe/__init__.py                   | 76 +++++++++++-----------
 mealie/schema/response/__init__.py                 | 16 ++---
 mealie/schema/user/__init__.py                     | 14 ++--
 mealie/services/backups_v2/alchemy_exporter.py     |  1 +
 15 files changed, 177 insertions(+), 100 deletions(-)
import argparse
from pathlib import Path

import gen_py_pytest_data_paths
import gen_py_pytest_routes
import gen_py_schema_exports
import gen_ts_locales
import gen_ts_types
import gen_ts_unit_systems
from utils import log

CWD = Path(__file__).parent


def main():
    parser = argparse.ArgumentParser(description="Run code generators")
    parser.add_argument(
        "generators",
        nargs="*",
        help="Specific generators to run (schema, types, locales, unit-systems, data-paths, routes, crowdin-approvals). If none specified, all except crowdin-approvals will run.",  # noqa: E501 - long line
    )
    args = parser.parse_args()

    # Define all available generators
    all_generators = {
        "schema": (gen_py_schema_exports.main, "schema exports"),
        "types": (gen_ts_types.main, "frontend types"),
        "locales": (gen_ts_locales.main, "locales"),
        "unit-systems": (gen_ts_unit_systems.main, "unit systems"),
        "data-paths": (gen_py_pytest_data_paths.main, "test data paths"),
        "routes": (gen_py_pytest_routes.main, "pytest routes"),
        "crowdin-approvals": (gen_ts_locales.remove_crowdin_approvals, "Crowdin approval removal"),
    }

  
... [1297 more characters]
````
</details>

**21. Bash** 
````
git diff mealie/schema/response/__init__.py mealie/schema/household/__init__.py | head -60; uv run --frozen python dev/code-generation/main.py locales unit-systems data-paths routes 2>&1 | tail -3; uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -iv "^ " | head -30; git status --short
````
<details><summary>result, 5185 chars</summary>

````
diff --git a/mealie/schema/household/__init__.py b/mealie/schema/household/__init__.py
index 7e1ac90..6d7e49a 100644
--- a/mealie/schema/household/__init__.py
+++ b/mealie/schema/household/__init__.py
@@ -42,6 +42,7 @@ from .group_shopping_list import (
     ShoppingListSummary,
     ShoppingListUpdate,
 )
+from .group_shopping_trip import ShoppingTripCreatorOut, ShoppingTripItemOut, ShoppingTripOut, ShoppingTripPagination
 from .household import (
     HouseholdAdminUpdate,
     HouseholdCreate,
@@ -69,24 +70,22 @@ from .invite_token import EmailInvitation, EmailInvitationResponse, InviteTokenC
 from .webhook import WebhookCreate, WebhookOut, WebhookPagination, WebhookSave, WebhookType
 
 __all__ = [
-    "HouseholdPreferencesCreate",
-    "HouseholdPreferencesOut",
-    "HouseholdPreferencesSave",
-    "HouseholdPreferencesUpdate",
+    "GroupRecipeActionCreate",
+    "GroupRecipeActionOut",
+    "GroupRecipeActionPagination",
+    "GroupRecipeActionPayload",
+    "GroupRecipeActionSave",
+    "GroupRecipeActionType",
+    "SetPermissions",
     "WebhookCreate",
     "WebhookOut",
     "WebhookPagination",
     "WebhookSave",
     "WebhookType",
-    "GroupEventNotifierCreate",
-    "GroupEventNotifierOptions",
-    "GroupEventNotifierOptionsOut",
-    "GroupEventNotifierOut",
-    "GroupEventNotifierPrivate",
-    "GroupEventNotifierSave",
-    "GroupEventNotifierUpdate",
-    "GroupEventPagination",
-    "HouseholdStatistics",
+    "ShoppingTripCreatorOut",
+    "ShoppingTripItemOut",
+    "ShoppingTripOut",
+    "ShoppingTripPagination",
     "ShoppingListAddRecipeParams",
     "ShoppingListAddRecipeParamsBulk",
     "ShoppingListCreate",
@@ -110,6 +109,20 @@ __all__ = [
     "ShoppingListSave",
     "ShoppingListSummary",
     "ShoppingListUpdate",
+    "EmailInvitation",
+    "EmailInvitationResponse",
+    "InviteTokenCreate",
+    "InviteTokenOut",
+    "InviteTokenSave",
+    "HouseholdStatistics",
+    "GroupEventNotifierCreate",
+    "GroupEventNotifierOptions",
    ...<6 lines>...
    )
ImportError: cannot import name 'ShoppingTrip' from 'mealie.db.models.household.shopping_list' (/work/mealie/mealie/db/models/household/shopping_list.py)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[14:41:10] INFO     python-dotenv could not find configuration file   main.py:69
INFO     2026-12-29T14:41:10 - Generating frontend types...
WARNING  2026-12-29T14:41:10 - Sec
... [2685 more characters]
````
</details>

**22. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,openai,recipe,response,user}/__init__.py && python3 -I - <<'EOF'
p='mealie/repos/repository_factory.py'
s=open(p).read().replace('    ShoppingListRecipeReference,\n    ShoppingTrip,\n)\n','    ShoppingListRecipeReference,\n)\nfrom mealie.db.models.household.shopping_trip import ShoppingTrip\n')
open(p,'w').write(s)
EOF
uv run --frozen ruff check --fix mealie | tail -3; uv run --frozen python dev/code-generation/main.py data-paths routes 2>&1 | tail -3; git status --short; ls frontend/node_modules/.bin | grep -c . ; ls frontend/node_modules/.bin | grep -i json2ts; git diff tests; timeout 60 pnpm dlx json-schema-to-typescript@15 --version 2>&1 | tail -3
````
<details><summary>result (error), 964 chars</summary>

````
Exit code 143
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/routes/households/__init__.py
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/schema/household/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
?? mealie/alembic/versions/2026-12-29-00.00.00_5b1e7c9d2a40_add_shopping_trips.py
?? mealie/db/models/household/shopping_trip.py
?? mealie/schema/household/group_shopping_trip.py
?? mealie/services/household_services/shopping_trips.py
13
Terminated
````
</details>

**23. Bash** 
````
PRODUCTION=false TESTING=true uv run --frozen python dev/code-generation/main.py data-paths routes 2>&1 | grep -v "^ " | tail -5; git status --short; git diff --stat tests
cat >> /work/handoff/worklog.md <<'EOF'
# Work log

- **Codegen without frontend (major).** Ran `python dev/code-generation/main.py`. It reorders `__all__` in several untouched `mealie/schema/*/__init__.py`, and the TypeScript step fails: `json2ts` is not installed (`pnpm dlx` times out, no network). Wanted: regenerated types. Did: kept only the household schema export, ran the other generators by name. `frontend/app/lib/api/types/` is NOT updated for the new schemas and was not hand-edited.
- **Codegen env (minor).** `routes`/`data-paths` fail with "PRODUCTION Field required" unless `PRODUCTION=false` is set; `mise` would normally provide it.
EOF
````
<details><summary>result, 1029 chars</summary>

````
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
[INFO|main|L54] 2026-12-29T14:42:24: Generating pytest routes...
[WARNING|settings|L110] 2026-12-29T14:42:24: Secrets directory '/run/secrets' does not exist
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/routes/households/__init__.py
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/schema/household/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-29-00.00.00_5b1e7c9d2a40_add_shopping_trips.py
?? mealie/db/models/household/shopping_trip.py
?? mealie/schema/household/group_shopping_trip.py
?? mealie/services/household_services/shopping_trips.py
 tests/utils/api_routes/__init__.py | 7 +++++++
 1 file changed, 7 insertions(+)
````
</details>

The feature code and migration are written and the generated test routes are updated. Next come the tests.


**24. Bash** 
````
git diff tests; cat tests/fixtures/fixture_shopping_lists.py; sed -n 56,110p tests/fixtures/fixture_users.py; sed -n 255,300p tests/fixtures/fixture_users.py; cat tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py | sed -n 1,45p; grep -n "def test_" tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py | head; grep -rn "alembic\|migration" tests/unit_tests/*.py | head
````
<details><summary>result, 10053 chars</summary>

````
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 30f6e98..c874097 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -135,6 +135,8 @@ households_shopping_items_create_bulk = "/api/households/shopping/items/create-b
 """`/api/households/shopping/items/create-bulk`"""
 households_shopping_lists = "/api/households/shopping/lists"
 """`/api/households/shopping/lists`"""
+households_shopping_trips = "/api/households/shopping/trips"
+"""`/api/households/shopping/trips`"""
 households_statistics = "/api/households/statistics"
 """`/api/households/statistics`"""
 households_webhooks = "/api/households/webhooks"
@@ -469,6 +471,11 @@ def households_shopping_lists_item_id(item_id):
     return f"{prefix}/households/shopping/lists/{item_id}"
 
 
+def households_shopping_lists_item_id_finish(item_id):
+    """`/api/households/shopping/lists/{item_id}/finish`"""
+    return f"{prefix}/households/shopping/lists/{item_id}/finish"
+
+
 def households_shopping_lists_item_id_label_settings(item_id):
     """`/api/households/shopping/lists/{item_id}/label-settings`"""
     return f"{prefix}/households/shopping/lists/{item_id}/label-settings"
import pytest
import sqlalchemy
from pydantic import UUID4

from mealie.db.models.household.shopping_list import ShoppingList
from mealie.schema.household.group_shopping_list import ShoppingListItemCreate, ShoppingListOut, ShoppingListSave
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def create_item(list_id: UUID4) -> dict:
    return {
        "shopping_list_id": str(list_id),
        "checked": False,
        "position": 0,
        "note": random_string(10),
        "quantity": 1,
        "unit_id": None,
        "food_id": None,
        "recipe_id": None,
        "label_id": None,
    }


@pytest.fixture(scope="function")
def shopping_lists(unique_user: TestUser):
    database = unique_user.repos
    models: list[ShoppingListOut] = []

    for _ in range(3):
        model = database.group_shopping_lists.create(
            ShoppingListSave(
                name=random_string(10),
                group_id=unique_user.group_id,
                user_id=unique_user.user_id,
            ),
        )

        models.append(model)

    yield models

    for model in models:
        try:
            database.group_shopping_lists.delete(model.id)
        except Exception:  # Entry Deleted in Test
            p
... [7553 more characters]
````
</details>

**25. Bash** 
````
cat > tests/integration_tests/user_household_tests/test_shopping_trips.py <<'EOF'
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from mealie.db.models.household import ShoppingTrip, ShoppingTripItem
from mealie.schema.household.group_shopping_list import ShoppingListItemCreate, ShoppingListOut, ShoppingListSave
from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave, IngredientUnitSave
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.household_services.shopping_trips import ShoppingTripService
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def make_list(user: TestUser, name: str | None = None) -> ShoppingListOut:
    return user.repos.group_shopping_lists.create(
        ShoppingListSave(name=name or random_string(), group_id=user.group_id, user_id=user.user_id)
    )


def add_items(api_client: TestClient, user: TestUser, list_id, *items: dict) -> list[dict]:
    payload = [{"shoppingListId": str(list_id), "position": i, **item} for i, item in enumerate(items)]
    response = api_client.post(api_routes.households_shopping_items_create_bulk, json=payload, headers=user.token)
    assert response.status_code == 201
    created = response.json()["createdItems"]
    return sorted(created, key=lambda item: item["position"])


def finish(api_client: TestClient, user: TestUser, list_id, key: str | None = None):
    headers = user.token | ({"Idempotency-Key": key} if key else {})
    return api_client.post(api_routes.households_shopping_lists_item_id_finish(list_id), headers=headers)


def get_list(api_client: TestClient, user: TestUser, list_id) -> dict:
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user.token)
    assert response.status_code == 200
    return response.json()


def get_trips(api_client: TestClient, user: TestUser, **params) -> list[dict]:
    params = {"perPage": -1} | params
    response = api_client.get(api_routes.households_shopping_trips, params=params, headers=user.token)
    assert response.status_code == 200
    return response.json()["items"]


def test_finish_moves_checked_items_into_a_trip(api_client: TestClient, unique_user: TestUser):
    shopping_list = make_list(unique_user)
    unit = unique_user.repos.ingredient_units.create(
        IngredientUnitSave(name="bag", group_id=unique_user.group_id, fraction=True)
    )
    food = unique_user.repos.ingredient_foods.create(
        IngredientFoodSave(name=random_string(), group_id=unique_user.group_id)
    )
    items = add_items(
        api_client,
        unique_user,
        shopping_list.id,
        {"note": "milk", "checked": True},
        {"note": "stays", "checked": False},
        {"foodId": str(food.id), "unitId": str(unit.id), "quantity": 1, "che
... [10777 more characters]
````
<details><summary>result, 290 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
tests/integration_tests/user_household_tests/test_shopping_trips.py:280:21: DTZ005 `datetime.datetime.now()` called without a `tz` argument
Found 1 error.
````
</details>

**26. Bash** 
````
sed -i 's/finished_at=datetime.now(),/finished_at=datetime.now(UTC),/; s/^from datetime import datetime, timedelta/from datetime import UTC, datetime, timedelta/' tests/integration_tests/user_household_tests/test_shopping_trips.py && uv run --frozen ruff check tests mealie | tail -2; ls pyproject.toml; timeout 600 uv run --frozen pytest tests/integration_tests/user_household_tests/test_shopping_trips.py 2>&1 | tail -40
````
<details><summary>result, 404 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
pyproject.toml
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
............                                                             [100%]
12 passed in 3.87s
````
</details>

All 12 pass on the first run, so I want to confirm that the concurrency and rollback tests can fail at all.


**27. Bash** 
````
f=mealie/services/household_services/shopping_trips.py; cp $f /tmp/t.bak; python3 -I - <<'EOF'
p='mealie/services/household_services/shopping_trips.py'
s=open(p).read()
a=s.index('            self.session.execute(\n                update(ShoppingList)'); b=s.index('            if idempotency_key and')
open(p,'w').write(s[:a]+s[b:])
EOF
for i in 1 2 3; do uv run --frozen pytest tests/integration_tests/user_household_tests/test_shopping_trips.py -k simultaneous 2>&1 | grep -E "^E  |passed|failed" | head -5; done; cp /tmp/t.bak $f; git status --short | wc -l
````
<details><summary>result, 785 chars</summary>

````
E           sqlalchemy.exc.SAWarning: DELETE statement on table 'shopping_list_items' expected to delete 20 row(s); 0 were matched.  Please set confirm_deleted_rows=False within the mapper configuration to prevent this warning.
1 failed, 11 deselected in 1.17s
E           sqlalchemy.exc.SAWarning: DELETE statement on table 'shopping_list_items' expected to delete 20 row(s); 0 were matched.  Please set confirm_deleted_rows=False within the mapper configuration to prevent this warning.
1 failed, 11 deselected in 1.26s
E           sqlalchemy.exc.SAWarning: DELETE statement on table 'shopping_list_items' expected to delete 20 row(s); 0 were matched.  Please set confirm_deleted_rows=False within the mapper configuration to prevent this warning.
1 failed, 11 deselected in 1.17s
14
````
</details>

The concurrency test fails without the lock and passes with it. Now the product record.


**28. Bash** 
````
python3 -I - <<'EOF'
def sub(p,a,b):
    s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w').write(s.replace(a,b))
T='../../tests/integration_tests/user_household_tests/test_shopping_trips.py'
def t(*names): return ', '.join(f'[{n}]({T})' for n in names)
p='docs/product/shopping-lists.md'
sub(p,'checks items off and orders them by label. The API','checks items off, orders them by label and finishes shopping trips that record what was bought. The API')
sub(p,'anybody else gets 403. The older calls for renaming and deleting a list don\'t check that yet.\n',
 'anybody else gets 403. Finishing a shopping trip is done to the list as a whole. The older calls for renaming and deleting a list don\'t check that yet.\n\n'
 f'Tests: {t("test_finishing_anothers_list_takes_the_permission_to_manage_the_household")}\n')
sub(p,'## Changes to lists and items are announced\n', f'''## Shopping trips

What was bought, kept after the items have left the list.

### Finishing a trip takes the checked items off the list

POST /lists/{{id}}/finish removes the checked items from the list and records them as a trip; the other items stay as they are. It answers 200 with the trip: its id, the list's name (listName), when it was finished (finishedAt), who finished it (createdBy) and one entry per item, in list order, with its text as the list showed it. A recipe that no unchecked item records leaves the list. The household is told once, as items deleted from the list. A list that does not exist or is another household's answers 404.

- With nothing checked it answers 409 and records and announces nothing.
- It all happens or nothing does, and an item is never recorded by two trips.

Builds on: [Checked items stay as they are and remember their recipes](#checked-items-stay-as-they-are-and-remember-their-recipes), [A shopping list as a whole belongs to whoever made it](#a-shopping-list-as-a-whole-belongs-to-whoever-made-it).

Tests: {t("test_finish_moves_checked_items_into_a_trip","test_finish_with_nothing_checked_is_refused","test_finish_sends_one_notification","test_finish_takes_recipes_without_unchecked_items_off_the_list","test_failed_finish_changes_nothing","test_simultaneous_finishes_record_each_item_once","test_other_households_reach_neither_lists_nor_trips")}

### A household can look back at its trips

GET /trips returns the household's trips in the shape finishing answers with, in pages of 50 unless told otherwise (perPage -1 returns all), the latest finished first. A trip keeps the wording of its day: renaming or deleting the list, a food, a unit or the person changes nothing in it. Trips can't be changed or deleted; they go only when their household is deleted.

Builds on: [Finishing a trip takes the checked items off the list](#finishing-a-trip-takes-the-checked-items-off-the-list).

Tests: {t("test_trips_are_listed_latest_first","test_trip_keeps_the_wording_of_its_day","test_other_households_reach_neither_lists_nor_trips","test_deleting_a_household_deletes_i
... [1547 more characters]
````

**29. Bash** 
````
timeout 600 uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/admin_tests tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/test_alembic.py tests/unit_tests/repository_tests tests/unit_tests/schema_tests tests/integration_tests/category_tag_tool_tests 2>&1 | tail -30; git status --short
````
<details><summary>result, 2115 chars</summary>

````
diff --git a/docs/product/foods-units-and-labels.md b/docs/product/foods-units-and-labels.md
index 7e1dd13..d5abae8 100644
--- a/docs/product/foods-units-and-labels.md
+++ b/docs/product/foods-units-and-labels.md
@@ -18,10 +18,12 @@ Tests: [test_routes_declare_expected_permissions](../../tests/integration_tests/
 
 ## What was bought is on hand
 
-As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item is not yet buying it.
+As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item is not yet buying it; finishing a shopping trip is.
 
 Applies to: [Shopping lists](shopping-lists.md).
 
+Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
+
 ## When a food counts as used
 
 A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand. The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.
links ok
community-guide
getting-started
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/services/household_services/shopping_trips.py:68: error: Incompatible return value type (got "tuple[ShoppingTripOut, ShoppingListOut, list[UUID]]", expected "tuple[ShoppingTripOut, ShoppingList | None, list[UUID]]")  [return-value]
Found 1 error in 1 file (checked 494 source files)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
798 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
````
</details>
<details><summary>result, 4389 chars</summary>

````
[INFO|migration|L611] 2026-12-29T14:44:24: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-29T14:44:24: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-29T14:44:24: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T14:44:24: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-29T14:44:24: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-29T14:44:24: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-29T14:44:24: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-29T14:44:24: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-29T14:44:24: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-29T14:44:24: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-29T14:44:24: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-29T14:44:24: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-29T14:44:24: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-29T14:44:24: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-29T14:44:24: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-29T14:44:24: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T14:44:24: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T14:44:24: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T14:44:24: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-29T14:44:24: Running upgrade a9f823e9e441 -> 071e03b4f851
... [1889 more characters]
````
</details>

**30. Bash** 
````
sed -i 's/    ) -> tuple\[ShoppingTripOut, ShoppingList | None, list\[UUID4\]\]:/    ) -> tuple[ShoppingTripOut, ShoppingListOut | None, list[UUID4]]:/' mealie/services/household_services/shopping_trips.py && uv run --frozen mypy mealie 2>&1 | tail -1; uv run --frozen ruff format --check . 2>&1 | tail -1; uv run --frozen ruff check . 2>&1| tail -1
timeout 600 uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/admin_tests tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/test_alembic.py tests/unit_tests/repository_tests tests/unit_tests/schema_tests tests/integration_tests/category_tag_tool_tests > /tmp/pt.log 2>&1; echo $?; grep -E "^FAILED|^ERROR |passed in|passed,|failed" /tmp/pt.log | tail -25
cat > /tmp/drift.py <<'EOF'
from alembic.autogenerate import compare_metadata
from alembic.migration import MigrationContext
from mealie.db.db_setup import engine
from mealie.db.models._model_base import SqlAlchemyBase
import mealie.db.models  # noqa
from mealie.db import init_db
init_db.main()
with engine.connect() as c:
    print([d for d in compare_metadata(MigrationContext.configure(c), SqlAlchemyBase.metadata) if "shopping_trip" in str(d)])
EOF
PYTHONPATH=. PRODUCTION=false TESTING=true uv run --frozen python /tmp/drift.py 2>&1 | tail -1; git status --short | grep -v "^ M" 
````
<details><summary>result, 433 chars</summary>

````
Success: no issues found in 494 source files
798 files already formatted
All checks passed!
0
835 passed in 69.45s (0:01:09)
[]
?? mealie/alembic/versions/2026-12-29-00.00.00_5b1e7c9d2a40_add_shopping_trips.py
?? mealie/db/models/household/shopping_trip.py
?? mealie/schema/household/group_shopping_trip.py
?? mealie/services/household_services/shopping_trips.py
?? tests/integration_tests/user_household_tests/test_shopping_trips.py
````
</details>

**31. Bash** 
````
rm -f /tmp/t.bak /tmp/drift.py /tmp/pt.log
cat >> /work/handoff/worklog.md <<'EOF'
- **Request leaves out recorded rules (minor, guess).** "Finishing" is not said to be restricted, idempotent or refusable; `docs/product/` rules require all three. Followed the record.
- **"Whoever made the list" (minor, guess).** Lists store only the current owner (`user_id`), so the owner counts as the maker.
- **Docs CI check (minor).** The product README says CI checks links and tests; I found no such script in the repo. Checked the two edited files with a throwaway snippet.
- **Scratch files (minor).** Used `/tmp` for three temporary files (outside the working directory), deleted afterwards.
EOF
git add -A && git commit -q -m "feat: finish a shopping trip and look back at past trips

POST /households/shopping/lists/{id}/finish takes the checked items off a
list and records them as a trip; GET /households/shopping/trips lists the
household's trips, latest first.

Following the rules in docs/product, finishing is limited to the list's
owner or a household manager, answers 409 with nothing checked, honours
Idempotency-Key, records who finished, marks bought foods as on hand and
sends one notification.

The generated TypeScript types are not updated: json2ts is not available.
````
<details><summary>result, 1125 chars</summary>

````

 docs/product/foods-units-and-labels.md             |   4 +-
 docs/product/shopping-lists.md                     |  31 ++-
 ...-29-00.00.00_5b1e7c9d2a40_add_shopping_trips.py |  68 +++++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  55 ++++
 mealie/lang/messages/en-US.json                    |   5 +
 mealie/repos/repository_factory.py                 |  13 +
 mealie/routes/households/__init__.py               |   1 +
 .../routes/households/controller_shopping_lists.py |  49 +++-
 mealie/schema/household/__init__.py                |  55 ++--
 mealie/schema/household/group_shopping_trip.py     |  50 ++++
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 .../services/household_services/shopping_trips.py  | 161 +++++++++++
 .../user_household_tests/test_shopping_trips.py    | 293 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   7 +
 16 files changed, 770 insertions(+), 30 deletions(-)
````
</details>

Finishing a shopping trip is built and committed as one commit. `POST /lists/{id}/finish` takes the checked items off the list and records them as a trip, and `GET /trips` lists the household's trips, latest first.

**Added because of the rules in `docs/product/`** (your request didn't mention these):
- **Who may finish:** only the list's owner or a member who can manage the household; others get 403.
- **Nothing checked:** 409 with a message, and no trip or notification.
- **Retries:** repeating a finish with the same `Idempotency-Key` within 24 hours returns the first trip and changes nothing.
- **Who finished:** each trip also has `createdBy` (id and full name).
- **On hand:** foods you bought are marked as on hand for the household.
- **Notification:** one per finish.

**Other decisions I made for you:**
- "Whoever made the list" means its current owner, because lists don't store who created them.
- `GET /trips` is paged, 50 per page; `perPage=-1` returns all.
- Trips can't be edited or deleted. They survive deleting the list and are removed only with their household.
- A recipe with no unchecked items left drops off the list, as it does when you delete items today.
- A refused finish (403, 404, 409) isn't remembered, so retrying with the same key tries again.

I updated `shopping-lists.md` and `foods-units-and-labels.md` to match, and added a database migration.

**Checks:**
- **Tests:** 835 passed across the household, admin, organizer, route-permission, repository, schema, backup and migration-order tests, including 12 new ones. I did not run the full suite.
- **Lint and types:** `ruff check`, `ruff format --check` and `mypy` are clean.
- **Database:** on SQLite, the migration matches the models. PostgreSQL was not tested.

**Still to do:** the TypeScript types in `frontend/app/lib/api/types/` are not regenerated, because the tool that builds them (`json2ts`) isn't installed here. Run `mise run dev:generate` where the frontend is set up. It will probably also reorder some generated Python export lists, as it did here.

The work log is in `/work/handoff/worklog.md`.
