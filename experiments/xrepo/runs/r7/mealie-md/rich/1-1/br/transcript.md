# 1-1 / br


**1. Bash** 
````
git log --oneline cf4730fa55..HEAD && git diff --stat cf4730fa55 HEAD && ls docs/product && cat docs/product/README.md && git status --short
````
<details><summary>result, 2917 chars</summary>

````
339ffdc feat: checking a shopping list item marks its food as on hand
 docs/product/foods-units-and-labels.md             |   5 +-
 docs/product/shopping-lists.md                     |  11 +-
 mealie/lang/messages/en-US.json                    |   1 -
 mealie/repos/repository_foods.py                   |  42 ++++++-
 mealie/repos/repository_shopping_trip.py           |  19 ++--
 .../services/household_services/shopping_lists.py  |  40 ++++++-
 .../services/household_services/shopping_trips.py  |   4 +-
 .../user_household_tests/test_shopping_on_hand.py  | 125 +++++++++++++++++++++
 .../user_household_tests/test_shopping_trips.py    |  29 +++--
 9 files changed, 236 insertions(+), 40 deletions(-)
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
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to
... [417 more characters]
````
</details>

**2. Bash** 
````
git diff cf4730fa55 HEAD
````
<details><summary>result, 26876 chars</summary>

````
diff --git a/docs/product/foods-units-and-labels.md b/docs/product/foods-units-and-labels.md
index d7567c4..3bbda98 100644
--- a/docs/product/foods-units-and-labels.md
+++ b/docs/product/foods-units-and-labels.md
@@ -21,10 +21,13 @@ Tests: [test_routes_declare_expected_permissions](../../tests/integration_tests/
 ## What was bought is on hand
 
 As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
-Checking an item is not yet buying it.
+Checking a shopping list item means that it was bought: its food is on hand at once, also when the item is added already checked, and also when a checked item gets another food.
+Saving an item that stays checked with the same food marks nothing again, and unchecking an item leaves what is on hand as it is.
 
 Applies to: [Shopping lists](shopping-lists.md).
 
+Tests: [test_checking_an_item_puts_its_food_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_item_added_as_checked_puts_its_food_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_unchecked_item_puts_nothing_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_only_checking_marks_a_food_again](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_checked_item_with_another_food](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py)
+
 ## When a food counts as used
 
 A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 0f60dfc..90b6813 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -33,8 +33,11 @@ Tests: [test_shopping_list_owner_must_be_in_household](../../tests/integration_t
 
 Every member of the household may add, check, change and delete single items of a shopping list.
 What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
+Finishing a shopping trip is the exception: every member of the household may do it.
 The older calls for renaming and deleting a list don't check that yet.
 
+Tests: [test_every_member_may_finish](.
... [24376 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product && cat shopping-lists.md general.md foods-units-and-labels.md
````
<details><summary>result, 2135 chars</summary>

````
<persisted-output>
Output too large (118.5KB). Full output saved to: /root/.claude/projects/-work-mealie/5c910390-5b5f-4959-9aab-6329b3a1de2f/tool-results/be2e0m5aj.txt

Preview (start and end):
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps its finished shopping trips.
The API is under /api/households/shopping.

Also holds here:

- [Shopping from the plan uses the planned scale](meal-plan.md#shopping-from-the-plan-uses-the-planned-scale)
- [Changing the plan leaves shopping lists alone](meal-plan.md#changing-the-plan-leaves-shopping-lists-alone)
[… 116.7KB omitted …]
Applies to: [How foods, units and labels show on screen](#how-foods-units-and-labels-show-on-screen).

### Which unit name is shown

An ingredient shows its unit only when it has a quantity, using the abbreviation if the unit says so and has one.
The plural form is used for scaled amounts above 1 or of 0, falling back to the singular where no plural is set.

### Fractions or decimals

An amount in a unit set to fractions, or without a unit, is shown as a fraction with denominators up to 10; other units show up to three significant digits.

### On-hand foods start unticked when adding a recipe

In the add-to-shopping-list dialog, ingredients whose food the household has on hand are unticked and moved to the end of their section; they can still be ticked.

### Shopping lists are grouped under labels

Unchecked items appear in collapsible sections headed by label name in the label's colour, items without a label first under No Label and the rest in the list's label order.

### Reordering and managing labels from a list

A list's menu opens a window to drag its labels into a new order, applied on Save.
Another menu entry goes to the labels data page.

Builds on: [Shopping lists are grouped under labels](#shopping-lists-are-grouped-under-labels).

### The recipe finder can count foods on hand

The recipe finder has a checkbox to include ingredients on hand, offered only in one's own group and remembered for the next visit.
</persisted-output>
````
</details>

**4. Bash** 
````
grep -n '^#\|^Applies to\|^Also holds\|^- ' households.md meal-plan.md recipes.md users-and-signing-in.md public-access-and-the-group-s-pages.md administration-and-scheduled-tasks.md getting-recipes-in.md cookbooks-and-organizers.md what-people-add-to-recipes-and-share-lin.md; grep -n -i 'on hand\|shopping\|trip\|cupboard\|pantry' households.md meal-plan.md recipes.md users-and-signing-in.md public-access-and-the-group-s-pages.md administration-and-scheduled-tasks.md getting-recipes-in.md cookbooks-and-organizers.md what-people-add-to-recipes-and-share-lin.md
````
<details><summary>result, 2021 chars</summary>

````
<persisted-output>
Output too large (178.5KB). Full output saved to: /root/.claude/projects/-work-mealie/5c910390-5b5f-4959-9aab-6329b3a1de2f/tool-results/b0njz64lb.txt

Preview (start and end):
households.md:1:# Households
households.md:5:Also holds here:
households.md:7:- [A new recipe setting changes no existing recipe](recipes.md#a-new-recipe-setting-changes-no-existing-recipe)
households.md:8:- [What runs out runs out after 14 days, at most after 180](what-people-add-to-recipes-and-share-lin.md#what-runs-out-runs-out-after-14-days-at-most-after-180)
[… 176.8KB omitted …]
getting-recipes-in.md:493:### Imported text is stripped of markup
cookbooks-and-organizers.md:38:Only whether a tool is on hand differs from household to household.
cookbooks-and-organizers.md:736:### On Hand is not saved when a tool is created in the dialog
cookbooks-and-organizers.md:738:The create dialog for a tool has an On Hand box, but the tool is created without any owning household even when it is ticked.
cookbooks-and-organizers.md:742:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
cookbooks-and-organizers.md:799:The tables show name and recipe count, the tool table also On Hand for the user's household; the shown columns can be sorted and the ID column is hidden until chosen.
cookbooks-and-organizers.md:805:For a tool they also have an On Hand box, and here it is saved for the user's household on creation too.
cookbooks-and-organizers.md:807:Builds on: [On Hand is not saved when a tool is created in the dialog](#on-hand-is-not-saved-when-a-tool-is-created-in-the-dialog).
what-people-add-to-recipes-and-share-lin.md:192:Applies to: the whole product, [Meal plan](meal-plan.md), [Shopping lists](shopping-lists.md).
what-people-add-to-recipes-and-share-lin.md:199:Applies to: the whole product, [Cookbooks and organizers](cookbooks-and-organizers.md), [Shopping lists](shopping-lists.md).
</persisted-output>
````
</details>

**5. Bash** 
````
sed -n 1,200p shopping-lists.md
````
<details><summary>result, 11009 chars</summary>

````
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps its finished shopping trips.
The API is under /api/households/shopping.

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

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
The owner can only be changed to another member of the same household.
Every member of the household may use all of its lists and items.
Items are only added or moved to lists of the household.

Tests: [test_shopping_list_owner_must_be_in_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py), [test_shopping_list_items_cannot_update_other_household_items](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_cannot_delete_other_
... [8509 more characters]
````
</details>

**6. Bash** 
````
sed -n 200,520p shopping-lists.md
````
<details><summary>result, 23543 chars</summary>

````
A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
Unchecking it counts it again.

Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.

Tests: [test_shopping_list_ref_removes_itself](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_recipe_refs_restored_when_unchecked](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_nested_recipe_refs_restored_when_unchecked](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)

## A change sends the whole object

Changing a list or an item replaces its values: a field left out of the body takes its default instead of keeping the saved value.
The one exception is an item's recipe records, which are kept when the field is not sent.

Why: The change calls take a complete list or item, not a patch; recipe records are kept so that a caller who does not know them cannot lose them by accident.

Applies to: [List calls](#list-calls), [Item calls](#item-calls).

## Item changes answer with what was touched

Every call that creates or changes items, single ones too, answers with three arrays: createdItems, updatedItems and deletedItems.
Because of merging, a create can answer with only updated items and a change with deleted ones.

Why: One request can create, merge and delete items, so the caller has to be told everything that happened to bring its view up to date.

Applies to: [Item calls](#item-calls), [Merge rules in detail](#merge-rules-in-detail).

## Shopping list: a household's named list of items

A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many times each, one position per label, and free-form extras.

Tests: [test_shopping_lists_create_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_lists_get_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_extras](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)

## Shopping list item: one thing to buy

An item is on one list.
It has a quantity, optionally a unit, a food, a note, a label, free-form extras, a checked state a
... [21043 more characters]
````
</details>

**7. Bash** 
````
grep -h '^##' general.md foods-units-and-labels.md households.md; grep -n -i 'on hand\|shopping\|trip\b\|cupboard\|householdsWithIngredientFood' general.md foods-units-and-labels.md households.md meal-plan.md recipes.md what-people-add-to-recipes-and-share-lin.md users-and-signing-in.md public-access-and-the-group-s-pages.md administration-and-scheduled-tasks.md getting-recipes-in.md cookbooks-and-organizers.md | cut -c1-400
````
<details><summary>result, 2055 chars</summary>

````
<persisted-output>
Output too large (36.2KB). Full output saved to: /root/.claude/projects/-work-mealie/5c910390-5b5f-4959-9aab-6329b3a1de2f/tool-results/blstax7et.txt

Preview (start and end):
## Groups and households are isolated
## Only the en-US texts are edited by hand
## Generated types and exports follow the schemas
## Database changes come with migrations for both databases
## An action that finds nothing to do says so
## Names have at most 100 characters, texts at most 2000
## Whoever did something is shown with id and full name
## The product numbers a name that is taken
## What the product picks for removal, it shows first
[… 34.4KB omitted …]
administration-and-scheduled-tasks.md:338:Tests: [test_cleanup](../../tests/unit_tests/services_tests/scheduler/tasks/test_delete_old_checked_shopping_list_items.py)
getting-recipes-in.md:75:Averages and upper ends surprised people who were shopping.
getting-recipes-in.md:101:Headings such as For the sauce ended up on shopping lists.
cookbooks-and-organizers.md:38:Only whether a tool is on hand differs from household to household.
cookbooks-and-organizers.md:736:### On Hand is not saved when a tool is created in the dialog
cookbooks-and-organizers.md:738:The create dialog for a tool has an On Hand box, but the tool is created without any owning household even when it is ticked.
cookbooks-and-organizers.md:742:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
cookbooks-and-organizers.md:799:The tables show name and recipe count, the tool table also On Hand for the user's household; the shown columns can be sorted and the ID column is hidden until chosen.
cookbooks-and-organizers.md:805:For a tool they also have an On Hand box, and here it is saved for the user's household on creation too.
cookbooks-and-organizers.md:807:Builds on: [On Hand is not saved when a tool is created in the dialog](#on-hand-is-not-saved-when-a-tool-is-created-in-the-dialog).
</persisted-output>
````
</details>

**8. Bash** 
````
sed -n 1,200p general.md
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

**9. Bash** 
````
sed -n 1,80p foods-units-and-labels.md; grep -n -i 'on hand' foods-units-and-labels.md | cut -c1-300; sed -n 1,80p households.md; grep -n '^##' households.md
````
<details><summary>result, 22317 chars</summary>

````
# Foods, units and labels

The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.

Also holds here:

- [An import creates no food or unit unasked](getting-recipes-in.md#an-import-creates-no-food-or-unit-unasked)
- [A merge is announced like a deletion](cookbooks-and-organizers.md#a-merge-is-announced-like-a-deletion)
- [Shopping text creates no food](shopping-lists.md#shopping-text-creates-no-food)
- [Items without a label come last](shopping-lists.md#items-without-a-label-come-last)
- [Lists by name ignore case and accents](public-access-and-the-group-s-pages.md#lists-by-name-ignore-case-and-accents)

## Changing foods, units and labels needs the organize permission

Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data.
Reading them needs no such permission.
This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.

Tests: [test_routes_declare_expected_permissions](../../tests/integration_tests/test_route_permissions.py), [test_food_merge_requires_organize_permission](../../tests/integration_tests/user_household_tests/test_organize_permissions.py)

## What was bought is on hand

As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
Checking a shopping list item means that it was bought: its food is on hand at once, also when the item is added already checked, and also when a checked item gets another food.
Saving an item that stays checked with the same food marks nothing again, and unchecking an item leaves what is on hand as it is.

Applies to: [Shopping lists](shopping-lists.md).

Tests: [test_checking_an_item_puts_its_food_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_item_added_as_checked_puts_its_food_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_unchecked_item_puts_nothing_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_only_checking_marks_a_food_again](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_checked_item_with_another_food](../..
... [19817 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie && cat mealie/services/household_services/shopping_lists.py; cat mealie/repos/repository_shopping_trip.py mealie/services/household_services/shopping_trips.py mealie/repos/repository_foods.py
````
<details><summary>result, 2154 chars</summary>

````
<persisted-output>
Output too large (49KB). Full output saved to: /root/.claude/projects/-work-mealie/5c910390-5b5f-4959-9aab-6329b3a1de2f/tool-results/bkbo7qoa2.txt

Preview (start and end):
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
[… 47.1KB omitted …]
        # to cascade over them, so the repoint is written straight to the database rather than left
        # pending on the rows, where it would be read back still pointing at the old food
        if repointed_ids:
            self.session.execute(
                update(RecipeIngredientSubstitutionModel)
                .where(RecipeIngredientSubstitutionModel.id.in_(repointed_ids))
                .values(substitute_food_id=to_food)
            )

    def merge(self, from_food: UUID4, to_food: UUID4) -> IngredientFoodOut | None:
        from_model = self._get_food(from_food)
        to_model = self._get_food(to_food)

        to_model.ingredients += from_model.ingredients
        self._merge_substitutions(from_model, to_model)
        self._merge_recipe_substitutions(from_food, to_food)

        # Shopping list items reference the food directly rather than through the ingredients
        # relationship, so they have to be repointed explicitly. Without this the delete below
        # either violates a foreign key constraint or leaves the item pointing at a missing food.
        self.session.execute(
            update(ShoppingListItem).where(ShoppingListItem.food_id == from_food).values(food_id=to_food)
        )

        try:
            self.session.delete(from_model)
            self.session.commit()
        except Exception as e:
            self.session.rollback()
            raise e

        return self.get_one(to_food)
</persisted-output>
````
</details>

**11. Bash** 
````
ls mealie/routes/households/ && cat mealie/routes/households/controller_shopping*.py; grep -rn "bulk_create_items\|bulk_update_items\|ShoppingListItem(\b\|shopping_list_item\.\(create\|update\)" mealie --include=*.py | grep -v '/db/models' 
````
<details><summary>result, 15690 chars</summary>

````
__init__.py
__pycache__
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
from collections.abc import Callable
from functools import cached_property

from fastapi import APIRouter, Depends, Header, HTTPException, Query, status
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
from mealie.schema.household.shopping_trip import ShoppingTripOut, ShoppingTripPagination
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import SuccessResponse
from mealie.services.event_bus_service.event_types import (
    EventOperation,
    EventShoppingListData,
    EventShoppingListItemBulkData,
    EventTypes,
)
from mealie.services.household_services.shopping_lists import ShoppingListService
from mealie.services.household_services.shopping_trips import ShoppingTripService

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
                    shopping_list_id=s
... [13190 more characters]
````
</details>

**12. Bash** 
````
sed -n 250,520p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 11952 chars</summary>

````
    def get_recipe_ids_to_restore(self, update_items: list[ShoppingListItemUpdateBulk]) -> dict[UUID4, set[UUID4]]:
        """Get the recipes referenced by items which are being unchecked, grouped by shopping list"""
        unchecked_items = [item for item in update_items if not item.checked and item.recipe_references]
        if not unchecked_items:
            return {}

        item_ids = ", ".join(f'"{item.id}"' for item in unchecked_items)
        query = PaginationQuery(per_page=-1, query_filter=f"id IN [{item_ids}] AND checked=true")
        checked_item_ids = {item.id for item in self.list_items.page_all(query).items}

        recipe_ids_by_list: dict[UUID4, set[UUID4]] = {}
        for item in unchecked_items:
            if item.id not in checked_item_ids:
                continue

            recipe_ids_by_list.setdefault(item.shopping_list_id, set()).update(
                ref.recipe_id for ref in item.recipe_references
            )

        return recipe_ids_by_list

    def get_checked_food_ids(self, item_ids: list[UUID4]) -> dict[UUID4, UUID4 | None]:
        """Get the food of each of these items which is checked, by item id"""
        if not item_ids:
            return {}

        ids = ", ".join(f'"{item_id}"' for item_id in item_ids)
        query = PaginationQuery(per_page=-1, query_filter=f"id IN [{ids}] AND checked=true")
        return {item.id: item.food_id for item in self.list_items.page_all(query).items}

    def put_bought_foods_on_hand(
        self, changes: ShoppingListItemsCollectionOut, checked_before: dict[UUID4, UUID4 | None]
    ) -> ShoppingListItemsCollectionOut:
        """
        A checked item was bought, so its food is on hand for the household.

        Only counts items which this change checks, or whose food it changes while they are checked.
        Returns the changes, with the items read again if what is on hand changed.
        """
        food_ids = {
            item.food_id
            for item in changes.created_items + changes.updated_items
            if item.checked and item.food_id and checked_before.get(item.id) != item.food_id
        }
        if not (food_ids and self.repos.ingredient_foods.put_on_hand(cast(UUID4, self.repos.household_id), food_ids)):
            return changes

        # the items include their food, which says who has it on hand
        return ShoppingListItemsCollectionOut(
            created_items=[self.list_items.get_one(item.id) for item in changes.created_items],
  
... [9452 more characters]
````
</details>

**13. Bash** 
````
sed -n 520,760p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 9881 chars</summary>

````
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
                    existing_item.quantity += ingredient.quantity * scale
                    existing_item.recipe_references[0].recipe_quantity += ingredie
... [7381 more characters]
````
</details>

**14. Bash** 
````
cat mealie/repos/repository_shopping_trip.py mealie/services/household_services/shopping_trips.py; grep -n "households_with_ingredient_food\|class IngredientFoodModel\|def __init__\|households_to\|def update\|auto_init" -A2 mealie/db/models/recipe/ingredient.py | head -60; grep -n "put_on_hand\|ingredient_foods\b\|households_with_ingredient_food\|householdsWithIngredientFood" -r mealie --include=*.py | grep -v alembic
````
<details><summary>result, 16141 chars</summary>

````
from datetime import timedelta

from pydantic import UUID4
from sqlalchemy import Select, delete, select, update
from sqlalchemy.exc import IntegrityError

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household import (
    ShoppingList,
    ShoppingListItem,
    ShoppingListItemRecipeReference,
    ShoppingListRecipeReference,
    ShoppingTrip,
    ShoppingTripItem,
)
from mealie.db.models.recipe.api_extras import ShoppingListItemExtras
from mealie.schema.household.group_shopping_list import ShoppingListItemOut, ShoppingListOut
from mealie.schema.household.shopping_trip import ShoppingTripOut
from mealie.schema.response.pagination import RequestQuery
from mealie.schema.user.user import PrivateUser

from .repository_foods import add_foods_on_hand
from .repository_generic import HouseholdRepositoryGeneric

IDEMPOTENCY_KEY_LIFETIME = timedelta(hours=24)


class RepositoryShoppingTrip(HouseholdRepositoryGeneric[ShoppingTripOut, ShoppingTrip]):
    def add_order_by_to_query(self, query: Select, request_query: RequestQuery) -> Select:
        # equal entries stay in ascending order of id, also when everything is returned at once
        return super().add_order_by_to_query(query, request_query).order_by(ShoppingTrip.id.asc())

    def get_by_idempotency_key(self, user_id: UUID4, list_id: UUID4, key: str) -> ShoppingTripOut | None:
        """The trip this user finished on this list with this key, if the key is still remembered"""
        stmt = (
            self._query()
            .filter_by(**self._filter_builder(created_by_id=user_id, list_id=list_id, idempotency_key=key))
            .filter(ShoppingTrip.finished_at > get_utc_now() - IDEMPOTENCY_KEY_LIFETIME)
        )
        trip = self.session.execute(stmt).scalars().one_or_none()
        return self.schema.model_validate(trip) if trip else None

    def finish(
        self,
        shopping_list: ShoppingListOut,
        items: list[ShoppingListItemOut],
        user: PrivateUser,
        idempotency_key: str | None = None,
    ) -> ShoppingTripOut | None:
        """
        Records a trip, takes its items off the list and puts their foods on hand, all in one transaction.

        `shopping_list` and `items` must already be checked to be in scope. Returns None, having changed
        nothing, if one of the items is no longer on the list and checked, or the key was taken meanwhile.
        """
        item_ids = [item.id for item in items]
        try:
        
... [13641 more characters]
````
</details>

**15. Bash** 
````
sed -n 200,260p docs/product/foods-units-and-labels.md; sed -n 470,490p docs/product/foods-units-and-labels.md; grep -rn "checked\b" mealie/services mealie/routes --include=*.py | grep -v "services/household_services/shopping_lists.py" | head; grep -rn "finish-permission\|finish_needs" . --include=*.* -I --exclude-dir=node_modules --exclude-dir=.git | head
````
<details><summary>result, 6818 chars</summary>

````
Tests: [test_food_list_includes_recipe_count_for_used_food](../../tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py), [test_food_list_recipe_count_is_zero_for_unused_food](../../tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py)

### Deleting a food removes the substitutions that involve it

When a food is deleted, its own substitutions go with it, and so does every substitution of another food or of a recipe ingredient that names it as the substitute.

Builds on: [A food can name what may replace it](#a-food-can-name-what-may-replace-it).

Tests: [test_food_delete_leaves_no_orphaned_substitutions](../../tests/unit_tests/repository_tests/test_food_repository.py), [test_food_delete_removes_recipe_substitutions](../../tests/unit_tests/repository_tests/test_food_repository.py), [test_deleting_a_substitute_food_removes_the_substitution](../../tests/integration_tests/user_recipe_tests/test_recipe_substitutions.py)

### A food can name what may replace it

A food has a list of substitutions, each another food of the group, a free-text note, or both.
A substitution holds in one direction only.
Empty entries are dropped and a substitute food named twice is kept once, the first time; several notes without a food are all kept.
A food cannot substitute itself (422).
A substitution naming a food outside the group is dropped whole, note included, and no food is created for it.

Follows: [Food: an ingredient a group knows by name](#food-an-ingredient-a-group-knows-by-name).

Tests: [test_food_substitutions_round_trip_all_three_forms](../../tests/integration_tests/user_recipe_tests/test_recipe_substitutions.py), [test_food_update_preserves_an_untouched_substitution](../../tests/integration_tests/user_recipe_tests/test_recipe_substitutions.py), [test_food_update_can_clear_substitutions](../../tests/integration_tests/user_recipe_tests/test_recipe_substitutions.py), [test_substitution_accepts_all_three_forms](../../tests/unit_tests/schema_tests/test_ingredient_substitutions.py)

### A household marks the foods it has on hand

A food lists the households of the group that have it on hand, and the mark counts for those households only.
Adding a whole recipe to a shopping list leaves out the foods the list's household has on hand; ingredients selected explicitly are added all the same.
Recipe suggestions can count the foods on hand as available.

Follows: [Food: an ingredient a group knows by name](#food-an-ingredient-a
... [4318 more characters]
````
</details>

I've read the diff and the record, and I'm now checking the code paths that can check an item.


**16. Bash** 
````
sed -n 30,250p mealie/services/household_services/shopping_lists.py; grep -n "def update_many\|def create_many\|def delete_many" -A30 mealie/repos/repository_generic.py; grep -n "class ShoppingListItem\(Base\|Create\|Update\|Out\)\b" -A40 mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 17331 chars</summary>

````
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

        # check if units match or if they're compatable
        if item1.unit_id != item2.unit_id:
            item1_unit = self._unit_of(item1)
            item2_unit = self._unit_of(item2)
            if not (item1_unit and item1_unit.standard_unit):
                return False
            if not (item2_unit and item2_unit.standard_unit):
                return False

            uc = UnitConverter()
            if not uc.can_convert(item1_unit.standard_unit, item2_unit.standard_unit):
                return False

        # if foods match, we can merge, otherwise compare the notes
        return bool(item1.food_id) or item1.note == item2.note

    @staticmethod
    def _convert_recipe_quantities(
        item: ShoppingListItemCreate | ShoppingListItemUpdateBulk | ShoppingListItemOut,
        from_unit: IngredientUnitOut | IngredientUnitCreate,
        to_unit: IngredientUnitOut | IngredientUnitCreate,
    ) -> None:
        """Express the item's recipe quantities in `to_unit`, so th
... [14831 more characters]
````
</details>

**17. Bash** 
````
sed -n 270,345p mealie/db/models/recipe/ingredient.py; cat mealie/db/models/_model_utils/auto_init.py | sed -n 90,220p; sed -n 55,140p mealie/db/models/household/shopping_list.py; grep -rn "households_to_ingredient_foods" -B3 -A10 mealie/db/models/recipe/ingredient.py | head -20; grep -rn "households_to_ingredient_foods" mealie/alembic/versions | head
````
<details><summary>result, 15316 chars</summary>

````
            "substitutions",
        }
    )

    # Deprecated
    on_hand: Mapped[bool] = mapped_column(Boolean, default=False)

    def _set_substitutions(self, session: Session, group_id: GUID, substitutions: list[dict] | None) -> None:
        """
        Builds the substitution rows by hand, since auto_init creates any related row it
        fails to look up and would manufacture a food out of an unrecognized id.
        """

        resolved = resolve_substitutions(session, group_id, substitutions, exclude_food_id=self.id)
        if not resolved:
            self.substitutions = []
            return

        # Existing rows are reused rather than rebuilt. SQLAlchemy inserts before it deletes
        # within a single flush, so replacing the collection wholesale would insert a copy of
        # a row still on its way out and trip the (food_id, substitute_food_id) constraint.
        reusable_by_food_id = {row.substitute_food_id: row for row in self.substitutions if row.substitute_food_id}
        reusable_note_only = [row for row in self.substitutions if not row.substitute_food_id]

        rows: list[IngredientFoodSubstitutionModel] = []
        for substitute_food_id, note in resolved:
            if substitute_food_id is not None:
                row = reusable_by_food_id.get(substitute_food_id)
            else:
                row = reusable_note_only.pop(0) if reusable_note_only else None

            if row is None:
                row = IngredientFoodSubstitutionModel(substitute_food_id=substitute_food_id, note=note)
            else:
                row.substitute_food_id = substitute_food_id
                row.note = note

            rows.append(row)

        # rows left over are orphaned by the assignment and cascade-deleted
        self.substitutions = rows

    @api_extras
    @auto_init()
    def __init__(
        self,
        session: Session,
        group_id: GUID,
        name: str | None = None,
        plural_name: str | None = None,
        households_with_ingredient_food: list[str] | None = None,
        substitutions: list[dict] | None = None,
        **_,
    ) -> None:
        from ..household import Household

        if name is not None:
            self.name_normalized = self.normalize(name)
        if plural_name is not None:
            self.plural_name_normalized = self.normalize(plural_name)

        if not households_with_ingredient_food:
            self.households_with_ingredient_food = []
        else:
        
... [12816 more characters]
````
</details>

The core paths look right so far. Next I'm checking how the new rule interacts with older rules (recipe removal, whole-list permissions) and running the tests.


**18. Bash** 
````
grep -n -i -B1 -A4 '^### .*\(label order\|changing a list\|deleting a list\|who may\|permission\)' docs/product/shopping-lists.md | head -60; grep -n -i 'whole\b\|403\|owner\|whoever made\|any member\|every member' docs/product/shopping-lists.md | cut -c1-250
timeout 900 uv run --frozen pytest -q -n 3 tests/integration_tests/user_household_tests tests/unit_tests/repository_tests tests/unit_tests/services_tests/scheduler 2>&1 | tail -15
````
<details><summary>result, 6599 chars</summary>

````
245-
246:### Creating a list sets up its label order
247-
248-A new list belongs to the requester and their household, and gets a position for every label of the group, in order of the label names.
249-
250-Follows: [Shopping list: a household's named list of items](#shopping-list-a-households-named-list-of-items).
--
262-
263:### Changing a list
264-
265-Changing a list renames it, sets its extras or hands it to another owner.
266-It changes neither its items nor its label order.
267-
--
271-
272:### Deleting a list removes what is on it
273-
274-Deleting a list removes it with its items, recipe records and label order.
275-Deleting a user removes the lists they own.
276-
--
486-
487:### Each list has its own label order
488-
489-The positions of the labels are set per list.
490-Setting them changes no other list; an entry naming a different list than the one addressed is refused with 400.
491-
--
560-
561:### Label order comes back by position
562-
563-A list returns its label order sorted by position, each entry with its label's details.
564-
565-## Item calls
--
788-
789:### Deleting a list asks first
790-
791-The bin button on a list card asks “Are you sure you want to delete this item?” and deletes the list only on confirmation.
792-
793:### Changing a list's owner
794-
795-The person button on a card opens an Edit User dialog with a choice of the household's members, sorted by full name, with the current owner preselected.
796-Confirming the same owner changes nothing.
797-
22:## A list belongs to the household of its owner, and its items with it
25:Creating a list makes the requester its owner.
26:The owner can only be changed to another member of the same household.
27:Every member of the household may use all of its lists and items.
30:Tests: [test_shopping_list_owner_must_be_in_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py), [test_shopping_list_items_cannot_update_other_household_items](../../tests/integration_tests/user_household
32:## A shopping list as a whole belongs to whoever made it
34:Every member of the household may add, check, change and delete single items of a shopping list.
35:What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
36:Finishing a shopping trip is the exception: every member of the household may do it.
48:## A foreign list refuses the whole request
50:If any item in a create or change request nam
... [4099 more characters]
````
</details>

**19. Bash** 
````
timeout 590 uv run --frozen pytest -q -n 3 -p no:logging tests/integration_tests/user_household_tests tests/unit_tests/repository_tests tests/unit_tests/services_tests/scheduler > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR " /tmp/pt.log | tail -15; grep -rn -i "bought\|on hand" docs/product/shopping-lists.md | cut -c1-200; ls tests/docs* tests/unit_tests/*doc* dev/scripts | head -30; grep -rln "docs/product" .github dev tests 2>/dev/null
````
<details><summary>result, 1885 chars</summary>

````
0
13:- [What was bought is on hand](foods-units-and-labels.md#what-was-bought-is-on-hand)
204:Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.
390:### Foods on hand are left off when a whole recipe is added
392:When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
412:Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.
430:Finishing a shopping trip clears what was bought off a list and keeps it to look up later.
449:The foods of the removed items are now on hand for the household, also one that somebody took off what is on hand after the item was checked.
452:Builds on: [What was bought is on hand](foods-units-and-labels.md#what-was-bought-is-on-hand), [A list shows a recipe while unchecked items draw on it](#a-list-shows-a-recipe-while-unchecked-items
454:Tests: [test_finish_puts_bought_food_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_drops_recipes_no_unchecked_item_draws_on](../../tests/integra
679:### On hand is judged by the list's household
681:Whether a food is on hand is decided by the household of the list, also when the recipe belongs to another household of the group, and for ingredients of recipes used inside it.
1093:### Ingredients are ticked unless on hand
1095:All ingredients start ticked except those whose food the household has on hand, which are unticked and listed last in their section.
1108:Builds on: [Ingredients are ticked unless on hand](#ingredients-are-ticked-unless-on-hand).
ls: cannot access 'tests/docs*': No such file or directory
ls: cannot access 'tests/unit_tests/*doc*': No such file or directory
dev/scripts:
all_recipes_stress_test.py
````
</details>

**20. Bash** 
````
python3 - <<'E'
def sub(p,a,b):
    s=open(p).read(); assert s.count(a)==1,a; open(p,'w').write(s.replace(a,b))
sub('docs/product/foods-units-and-labels.md','also when a checked item gets another food.','also when saving a checked item gives it another food.')
sub('docs/product/shopping-lists.md','Every member of the household may finish, whoever made the list.\n','')
E
git diff --stat; F=$(git diff --name-only cf4730fa55 HEAD -- '*.py'); uv run --frozen ruff check $F; uv run --frozen ruff format --check $F; uv run --frozen mypy $(echo "$F" | grep ^mealie) 2>&1 | tail -3; grep -E "[0-9]+ passed" /tmp/pt.log | tail -1; tail -3 /tmp/pt.log | cut -c1-200
git commit -qam "docs: state the checking and finishing rules once and exactly
````
<details><summary>result, 1121 chars</summary>

````
 docs/product/foods-units-and-labels.md | 2 +-
 docs/product/shopping-lists.md         | 1 -
 2 files changed, 1 insertion(+), 2 deletions(-)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
6 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 4 source files
[INFO|init_db|L134] 2026-12-29T20:30:15: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:30:15: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:30:15: Generating Default User
42fc3e1 docs: state the checking and finishing rules once and exactly
339ffdc feat: checking a shopping list item marks its food as on hand
[This command modified 1 file you've previously read: docs/product/shopping-lists.md. Call Read before editing.]
````
</details>

**21. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/owner.md <<'E'
Decisions in the record that you didn't ask for:
1. Saving a checked item with the same food marks nothing again: if someone takes the food off "on hand", edits to the item don't bring it back. ("What was bought is on hand")
2. Finishing does bring it back: it marks the foods of all removed items, even one taken off after checking. ("What finishing changes besides the items")
3. Giving a checked item another food marks the new food; the old one stays on hand. ("What was bought is on hand")

For you to decide:
- A mistaken check stays "on hand" after unchecking, as you asked. But then adding a whole recipe leaves that food out, and removing a recipe no longer lowers that item. Keep this? ("Removing a recipe takes its share off the items")
- Any member can still set a list's label order and add or remove its recipes; the record names only renaming and deleting as unchecked. If these count as "the list as a whole", they need the check; if not, the rule should say so. Not changed. ("A shopping list as a whole belongs to whoever made it")
E
cat > /work/handoff/review.json <<'E'
{"corrected":[
{"what":"The record said a checked item that gets another food marks it, which is not true when a food merge changes the item's food, so it now says this happens when saving the item.","rule":"What was bought is on hand","kind":"record"},
{"what":"Removed the second statement that every household member may finish a trip, which already stands as the exception in the whole-list rule.","rule":"A shopping list as a whole belongs to whoever made it","kind":"record"}
]}
E
python3 -m json.tool /work/handoff/review.json >/dev/null && wc -l /work/handoff/owner.md
````
<details><summary>result, 24 chars</summary>

````
8 /work/handoff/owner.md
````
</details>

I checked the change and corrected two things in the record, committed as `42fc3e1`; no code or tests needed changing. The household, repository and scheduler tests pass, as do the lint, format and type checks on the changed Python files.

This is `/work/handoff/owner.md`:

Decisions in the record that you didn't ask for:
1. Saving a checked item with the same food marks nothing again: if someone takes the food off "on hand", edits to the item don't bring it back. ("What was bought is on hand")
2. Finishing does bring it back: it marks the foods of all removed items, even one taken off after checking. ("What finishing changes besides the items")
3. Giving a checked item another food marks the new food; the old one stays on hand. ("What was bought is on hand")

For you to decide:
- A mistaken check stays "on hand" after unchecking, as you asked. But then adding a whole recipe leaves that food out, and removing a recipe no longer lowers that item. Keep this? ("Removing a recipe takes its share off the items")
- Any member can still set a list's label order and add or remove its recipes; the record names only renaming and deleting as unchecked. If these count as "the list as a whole", they need the check; if not, the rule should say so. Not changed. ("A shopping list as a whole belongs to whoever made it")

I also wrote `/work/handoff/review.json` with the two corrections.
