# 0-1 / list


**1. Bash** 
````
cat spec/README.md && ls spec ci && git log --oneline | head -5 && git status && grep -rniE "recipe_id\}/delete|remove_recipe|RecipeDelete|RemoveRecipe|remove.{0,30}recipe.{0,30}(list|shopping)" --include=* -I . --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=.venv | grep -v "lang/messages" | cut -c1-200
````
<details><summary>result, 17122 chars</summary>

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
... [14622 more characters]
````
</details>

**2. Bash** 
````
cat ci/check-spec.sh; cat spec/open.md 2>/dev/null; find spec -type f | xargs wc -l; grep -rniE "recipe" spec --include=*.md | grep -iE "list|shopping" ; cat mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 2095 chars</summary>

````
<persisted-output>
Output too large (77.2KB). Full output saved to: /root/.claude/projects/-work-mealie/a85316c1-6a69-4534-9274-afd1259b7fd8/tool-results/bnvvlr391.txt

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

**3. Bash** 
````
sed -n 230,330p mealie/routes/households/controller_shopping_lists.py; sed -n 230,300p mealie/schema/household/group_shopping_list.py; sed -n 740,1420p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -rnE "remove_recipe_ingredients|remove_unused_recipe|RemoveRecipe|recipe_decrement|recipeDecrement|shopping_lists_item_id_recipe_recipe_id_delete" mealie tests dev docs
````
<details><summary>result, 2154 chars</summary>

````
<persisted-output>
Output too large (33.7KB). Full output saved to: /root/.claude/projects/-work-mealie/a85316c1-6a69-4534-9274-afd1259b7fd8/tool-results/bwf7svetc.txt

Preview (first 2KB):
        if shopping_list:
            self.publish_event(
                event_type=EventTypes.shopping_list_deleted,
                document_data=EventShoppingListData(operation=EventOperation.delete, shopping_list_id=shopping_list.id),
                group_id=shopping_list.group_id,
                household_id=shopping_list.household_id,
                message=self.t("notifications.generic-deleted", name=shopping_list.name),
            )

        return shopping_list

    # =======================================================================
    # Other Operations

    @router.put("/{item_id}/label-settings", response_model=ShoppingListOut)
    def update_label_settings(self, item_id: UUID4, data: list[ShoppingListMultiPurposeLabelUpdate]):
        for setting in data:
            if setting.shopping_list_id != item_id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"object {setting.id} has an invalid shopping list id",
                )

        self.repos.shopping_list_multi_purpose_labels.update_many(data)
        updated_list = self.get_one(item_id)

        self.publish_event(
            event_type=EventTypes.shopping_list_updated,
            document_data=EventShoppingListData(operation=EventOperation.update, shopping_list_id=updated_list.id),
            group_id=updated_list.group_id,
            household_id=updated_list.household_id,
            message=self.t("notifications.generic-updated", name=updated_list.name),
        )

        return updated_list

    @router.post("/{item_id}/recipe", response_model=ShoppingListOut)
    def add_recipe_ingredients_to_list(self, item_id: UUID4, data: list[ShoppingListAddRecipeParamsBulk]):
        shopping_list, items = self.service.add_recipe_ingredients_to_list(item_id, data)

        publish_list_item_events(self.publish_event, items)
        return shopping_list

...
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/mealie/services/household_services/shopping_lists.py"
}
````
<details><summary>result, 33650 chars</summary>

````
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
12	from mealie.schema.household.group_shopping_list import (
13	    ShoppingListAddRecipeParamsBulk,
14	    ShoppingListCreate,
15	    ShoppingListItemBase,
16	    ShoppingListItemCreate,
17	    ShoppingListItemOut,
18	    ShoppingListItemRecipeRefCreate,
19	    ShoppingListItemRecipeRefOut,
20	    ShoppingListItemRecipeRefUpdate,
21	    ShoppingListItemsCollectionOut,
22	    ShoppingListItemUpdate,
23	    ShoppingListItemUpdateBulk,
24	    ShoppingListMultiPurposeLabelCreate,
25	    ShoppingListOut,
26	    ShoppingListSave,
27	)
28	from mealie.schema.recipe.recipe_ingredient import (
29	    IngredientFoodOut,
30	    IngredientUnitCreate,
31	    IngredientUnitOut,
32	    RecipeIngredient,
33	)
34	from mealie.schema.response.pagination import OrderDirection, PaginationQuery
35	from mealie.services.parser_services._base import DataMatcher
36	from mealie.services.parser_services.parser_utils import UnitConverter, merge_quantity_and_unit
37	
38	
39	class ShoppingListService:
40	    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80
41	
42	    def __init__(self, repos: AllRepositories):
43	        self.repos = repos
44	        self.shopping_lists = repos.group_shopping_lists
45	        self.list_items = repos.group_shopping_list_item
46	        self.list_item_refs = repos.group_shopping_list_item_references
47	        self.list_refs = repos.group_shopping_list_recipe_refs
48	        self.data_matcher = DataMatcher(self.repos, food_fuzzy_match_threshold=self.DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD)
49	
50	    def _unit_of(self, item: ShoppingListItemBase) -> IngredientUnitOut | IngredientUnitCreate | None:
51	        """The item's unit, looked up by id when only the id is set."""
52	        if item.unit:
53	            return item.unit
54	        return self.data_matcher.units_by_id.get(item.unit_id) if item.unit_id else None
55	
56	    def can_merge(self, item1: ShoppingListItemBase, item2: ShoppingListItemBase) -> bool:
57	        """Check to see if this item can be merged with another item"""
58	
59	        if any(
60	            [
61	            
... [31150 more characters]
````
</details>

**5. Bash** 
````
sed -n 280,330p mealie/routes/households/controller_shopping_lists.py; sed -n 230,300p mealie/schema/household/group_shopping_list.py; grep -rnE "remove_recipe_ingredients|remove_unused_recipe|RemoveRecipe|recipe_decrement|recipeDecrement|shopping_lists_item_id_recipe_recipe_id_delete" mealie tests dev docs
````
<details><summary>result, 7371 chars</summary>

````
        data = data or ShoppingListAddRecipeParams(recipe_increment_quantity=1)
        bulk_data = [data.cast(ShoppingListAddRecipeParamsBulk, recipe_id=recipe_id)]
        return self.add_recipe_ingredients_to_list(item_id, bulk_data)

    @router.post("/{item_id}/recipe/{recipe_id}/delete", response_model=ShoppingListOut)
    def remove_recipe_ingredients_from_list(
        self, item_id: UUID4, recipe_id: UUID4, data: ShoppingListRemoveRecipeParams | None = None
    ):
        shopping_list, items = self.service.remove_recipe_ingredients_from_list(
            item_id, recipe_id, data.recipe_decrement_quantity if data else 1
        )

        publish_list_item_events(self.publish_event, items)
        return shopping_list
    items: list[ShoppingListSummary]


class ShoppingListUpdate(ShoppingListSave):
    id: UUID4
    list_items: list[ShoppingListItemOut] = []


class ShoppingListOut(ShoppingListUpdate, MealieOutModel):
    household_id: UUID4
    recipe_references: list[ShoppingListRecipeRefOut] = []
    label_settings: list[ShoppingListMultiPurposeLabelOut] = []
    model_config = ConfigDict(from_attributes=True)

    @field_validator("recipe_references", "label_settings", mode="before")
    def default_none_to_empty_list(cls, v):
        return v or []

    @classmethod
    def loader_options(cls) -> list[LoaderOption]:
        return [
            selectinload(ShoppingList.extras),
            selectinload(ShoppingList.list_items).options(*ShoppingListItemOut.loader_options()),
            selectinload(ShoppingList.recipe_references).options(*ShoppingListRecipeRefOut.loader_options()),
            selectinload(ShoppingList.label_settings).joinedload(ShoppingListMultiPurposeLabel.label),
            joinedload(ShoppingList.user).load_only(User.household_id, User.group_id),
        ]


class ShoppingListAddRecipeParams(MealieModel):
    recipe_increment_quantity: float = 1
    recipe_ingredients: list[RecipeIngredient] | None = None
    """optionally override which ingredients are added from the recipe"""


class ShoppingListAddRecipeParamsBulk(ShoppingListAddRecipeParams):
    recipe_id: UUID4


class ShoppingListRemoveRecipeParams(MealieModel):
    recipe_decrement_quantity: float = 1
mealie/schema/household/__init__.py:40:    ShoppingListRemoveRecipeParams,
mealie/schema/household/__init__.py:109:    "ShoppingListRemoveRecipeParams",
grep: mealie/schema/household/__pycache__/group_shopping_list.cpython-314.pyc: binary file matches
grep: mealie
... [4871 more characters]
````
</details>

**6. Bash** 
````
grep -rniE "recipe" spec --include=*.md | grep -iE "list|shopping" | cut -c1-300
````
<details><summary>result, 2072 chars</summary>

````
<persisted-output>
Output too large (36.2KB). Full output saved to: /root/.claude/projects/-work-mealie/a85316c1-6a69-4534-9274-afd1259b7fd8/tool-results/bk0xji39o.txt

Preview (first 2KB):
spec/technical/web-app.md:21:### Recipe filtering has one list of fields
spec/technical/web-app.md:23:Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
spec/product/general.md:5:A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
spec/product/general.md:14:Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
spec/product/general.md:259:The calls for single shopping list items and for many recipes at once are older and send more.
spec/product/accounts/administration/scheduled-tasks.md:64:#### Trimming lists also tidies recipe links
spec/product/accounts/administration/scheduled-tasks.md:66:When the daily trim removes checked items, a list also drops references to recipes that none of its items use any more.
spec/product/accounts/administration/backups-and-maintenance.md:221:The storage view lists temp, backups, groups, recipes and users; a folder that does not exist counts as 0 bytes.
spec/product/accounts/users/accounts-and-profiles.md:143:The profile page greets the person by full name and shows the household's numbers of recipes, categories, tags and tools as cards that link to those lists.
spec/product/accounts/users/accounts-and-profiles.md:163:The settings page lets a person choose recipes (default), meal planner or shopping lists as the page shown after sign-in.
spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:28:Every member of the group can list and open the cookbooks of all its households and see their recipes.
spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:36:A cookbook holds no list of recipes: its recipes are whatever matches its query filter when it is read.
...
</persisted-output>
````
</details>

**7. Bash** 
````
sed -n 20,200p ci/check-spec.sh; ls -R spec
````
<details><summary>result, 7617 chars</summary>

````
# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side, and an appendix at the end (what looks like a heading in a block of code is none)
levels() { find "$SPEC/$1" -name '*.md' -exec awk -v a="$2" -v b="$3" 'FNR == 1 {code = end = 0} /^ *(```|~~~)/ {code = !code}
    !code && /^## / {h = $0; sub(/^## */, "", h); sub(/ *$/, "", h); if (end || (h != a && h != b && h != "Appendix")) print FILENAME ":" FNR ": " $0; if (h == "Appendix") end = 1}' {} + 2>/dev/null; }
wrong="$(levels product Goals Rules)$(levels technical Constraints Decisions)$(levels glossary.md Terms Terms)"; [ -z "$wrong" ] || no "The only \`##\` headings are Goals and Rules in product/, Constraints and Decisions in technical/, Terms in glossary.md, and Appendix as the last one; entries stand below them: $wrong"
stray=$(find "$SPEC" -name '*.md' ! -path "$SPEC/product/*" ! -path "$SPEC/technical/*" ! -path "$SPEC/README.md" ! -path "$SPEC/glossary.md" ! -path "$SPEC/open.md"); [ -z "$stray" ] || no "Neither in product/ nor in technical/: $stray"

# The last line of every rule and constraint says how it is verified. A heading that only holds others needs none
unverified=$(find "$SPEC/product" "$SPEC/technical" -name '*.md' -exec awk '
    function finish(next_depth) { if (head != "" && !ok && (text || next_depth <= depth)) print file ": " head; head = ""; text = ok = 0 }
    FNR == 1 {finish(0); file = FILENAME; code = binds = 0} /^ *(```|~~~)/ {code = !code}
    !code && /^#+ / {d = index($0, " ") - 1; finish(d); if (d == 2) binds = /^## +(Rules|Constraints) *$/; else if (binds && d > 2) {head = $0; depth = d}; next}
    binds && NF {text = 1; ok = !code && /^Verified by: ((unit test|integration test|end-to-end test|measurement|static check)(, (unit test|integration test|end-to-end test|measurement|static check))*(, 
... [5117 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/spec/product && cat general.md; cat cooking/shopping-lists/general.md cooking/shopping-lists/recipes-on-lists.md
````
<details><summary>result, 27909 chars</summary>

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
... [25409 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie/spec && cat product/cooking/general.md product/cooking/shopping-lists/lists-and-items.md product/cooking/shopping-lists/web-app-pages.md
````
<details><summary>result, 2107 chars</summary>

````
<persisted-output>
Output too large (43KB). Full output saved to: /root/.claude/projects/-work-mealie/a85316c1-6a69-4534-9274-afd1259b7fd8/tool-results/biqe5yp6e.txt

Preview (first 2KB):
# Rules for cooking: recipes, meals and households

## Goals

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

## Rules

### Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

Verified by: integration test

### Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

Verified by: end-to-end test

### A bad list query is refused

These paged lists accept a query filter and an order.
A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

Verified by: integration test

### Another household's item does not exist

Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.

Verified by: integration test

### A change replaces the whole object

PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
A notifier's address is the exception and is kept.

Verified by: integration test

### Some household reads need no permission

Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.

Verified by: integration test

### Editors save on a button

...
</persisted-output>
````
</details>

**10. Bash** 
````
cat technical/code.md technical/stored-data.md technical/queries.md; cat technical/database.md technical/web-app.md; grep -rniE "recipes-on-lists|(take|taking|taken|remov)[a-z]* .{0,60}(recipe|list)|recipe.{0,60}(taken|removed|off)|decrement|/delete" . 
````

**11. Bash** 
````
cd /work/mealie && sed -n 700,1600p tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 19085 chars</summary>

````
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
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
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.

Verified by: integration test
# Web app

## Decisions

### Household preferences are fetched again on entry

The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.

Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.

### The tab opens before share links are made

For a link action that needs share links, an 
... [16585 more characters]
````
</details>
<details><summary>result, 2153 chars</summary>

````
<persisted-output>
Output too large (32KB). Full output saved to: /root/.claude/projects/-work-mealie/a85316c1-6a69-4534-9274-afd1259b7fd8/tool-results/bndwxlose.txt

Preview (first 2KB):
            user_id=unique_user.user_id,
            group_id=unique_user.group_id,
            recipe_ingredient=[
                RecipeIngredient(note=food_a.name, food=food_a, quantity=3),
                RecipeIngredient(note="nested recipe b", referenced_recipe=recipe_b),
            ],
        )
    )

    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify([ShoppingListAddRecipeParamsBulk(recipe_id=recipe_a.id).model_dump()]),
        headers=unique_user.token,
    )
    utils.assert_deserialize(response, 200)

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(shopping_list.id),
        headers=unique_user.token,
    )
    shopping_list_json = utils.assert_deserialize(response, 200)
    assert len(shopping_list_json["listItems"]) == 2

    # check off and uncheck every item; only the recipe that was added to the list should be restored
    for checked in [True, False]:
        for item in shopping_list_json["listItems"]:
            item["checked"] = checked

        response = api_client.put(
            api_routes.households_shopping_items,
            json=shopping_list_json["listItems"],
            headers=unique_user.token,
        )
        utils.assert_deserialize(response, 200)

        response = api_client.get(
            api_routes.households_shopping_lists_item_id(shopping_list.id),
            headers=unique_user.token,
        )
        shopping_list_json = utils.assert_deserialize(response, 200)
        assert len(shopping_list_json["listItems"]) == 2
        for item in shopping_list_json["listItems"]:
            assert item["checked"] == checked
            assert len(item["recipeReferences"]) == 1

    refs = shopping_list_json["recipeReferences"]
    assert len(refs) == 1
    assert refs[0]["recipeId"] == str(recipe_a.id)
    assert refs[0]["recipeQuantity"] == 1


...
</persisted-output>
````
</details>

**12. Bash** 
````
sed -n 855,1080p tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 8839 chars</summary>

````
            RecipeDraft(
                name=random_string(10),
                user_id=unique_user.user_id,
                group_id=unique_user.group_id,
                recipe_ingredient=[RecipeIngredient(food=food, unit=unit, quantity=quantity)],
            )
        )
        for unit, quantity in zip(units, quantities, strict=True)
    ]

    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify([ShoppingListAddRecipeParamsBulk(recipe_id=recipes[i].id).model_dump() for i in add_order]),
        headers=unique_user.token,
    )
    utils.assert_deserialize(response, 200)

    def remove_recipe(index: int) -> list[dict]:
        response = api_client.post(
            api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipes[index].id),
            headers=unique_user.token,
        )
        return utils.assert_deserialize(response, 200)["listItems"]

    # only the other recipe's share remains
    kept = 1 - removed
    items = remove_recipe(removed)
    assert len(items) == 1
    grams_per_unit = {str(unit.id): unit.standard_quantity for unit in units}
    quantity_in_grams = items[0]["quantity"] * grams_per_unit[items[0]["unitId"]]
    assert quantity_in_grams == pytest.approx((500, 1000)[kept])

    assert remove_recipe(kept) == []


def test_shopping_lists_add_recipe_with_merge(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_lists: list[ShoppingListOut],
):
    shopping_list = random.choice(shopping_lists)

    # build a recipe that has some ingredients more than once
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user.token)
    recipe_slug = utils.assert_deserialize(response, 201)

    response = api_client.get(f"{api_routes.recipes}/{recipe_slug}", headers=unique_user.token)
    recipe_data = utils.assert_deserialize(response, 200)

    ingredient_1 = {"quantity": random_int(1, 10), "note": random_string()}
    ingredient_2 = {"quantity": random_int(1, 10), "note": random_string()}
    ingredient_duplicate_1 = {"quantity": random_int(1, 10), "note": random_string()}
    ingredient_duplicate_2 = {
        "quantity": random_int(1, 10),
        "note": ingredient_duplicate_1["note"],
    }

    recipe_data["recipeIngredient"] = [
        ingredient_1,
        ingredient_2,
        ingredient_duplicate_1,
        ingredient_duplicate_2,
    ]
    response = a
... [6339 more characters]
````
</details>

**13. Bash** 
````
sed -n 1080,1370p tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 10086 chars</summary>

````
        assert len(refs) == 1

        # base recipe quantity is 1
        assert refs[0]["recipeQuantity"] == 1

        # scale was unspecified, which defaults to 1
        assert refs[0]["recipeScale"] == 1

    recipe_scale = round(random.uniform(1, 10), 5)
    payload = utils.jsonify(
        [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=recipe_scale).model_dump()]
    )

    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(sample_list.id),
        headers=unique_user.token,
        json=payload,
    )

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(sample_list.id),
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)

    assert len(as_json["recipeReferences"]) == 1
    assert as_json["recipeReferences"][0]["recipeQuantity"] == 1 + recipe_scale

    for item in as_json["listItems"]:
        assert item["quantity"] == 1 + recipe_scale
        refs = item["recipeReferences"]

        assert len(refs) == 1
        assert refs[0]["recipeQuantity"] == 1
        assert refs[0]["recipeScale"] == 1 + recipe_scale


def test_shopping_list_add_recipe_scale_merges_duplicate_foods(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_list: ShoppingListOut,
):
    database = unique_user.repos
    food = database.ingredient_foods.create(IngredientFoodSave(name=random_string(10), group_id=unique_user.group_id))
    recipe: RecipeOut = database.recipes.create(
        RecipeDraft(
            name=random_string(10),
            user_id=unique_user.user_id,
            group_id=unique_user.group_id,
            recipe_ingredient=[
                RecipeIngredient(note="batter", food=food, quantity=1),
                RecipeIngredient(note="topping", food=food, quantity=2),
            ],
        )
    )

    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify(
            [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=2).model_dump()]
        ),
        headers=unique_user.token,
    )
    utils.assert_deserialize(response, 200)

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(shopping_list.id),
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)

    assert len(as_json["listItems"]) == 1
    item = as_json["list
... [7586 more characters]
````
</details>

**14. Bash** 
````
sed -n 1370,1620p tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 8807 chars</summary>

````
def test_recipe_decrement_max(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_lists: list[ShoppingListOut],
    recipe_ingredient_only: RecipeOut,
):
    sample_list = random.choice(shopping_lists)
    recipe = recipe_ingredient_only

    recipe_scale = 10
    payload = utils.jsonify(
        [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=recipe_scale).model_dump()]
    )

    # first add a bunch of quantity to the list
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(sample_list.id),
        headers=unique_user.token,
        json=payload,
    )

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(sample_list.id),
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)

    assert len(as_json["recipeReferences"]) == 1
    assert as_json["recipeReferences"][0]["recipeQuantity"] == recipe_scale

    for item in as_json["listItems"]:
        assert item["quantity"] == recipe_scale
        refs = item["recipeReferences"]

        assert len(refs) == 1
        assert refs[0]["recipeQuantity"] == 1
        assert refs[0]["recipeScale"] == recipe_scale

    # next add a little bit more of one item
    item_additional_quantity = random_int(1, 10)
    item_json = random.choice(as_json["listItems"])
    item_json["quantity"] += item_additional_quantity

    response = api_client.put(
        api_routes.households_shopping_items_item_id(item_json["id"]),
        json=item_json,
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)
    item_json = as_json["updatedItems"][0]
    assert item_json["quantity"] == recipe_scale + item_additional_quantity

    # now remove way too many instances of the recipe
    payload = {"recipeDecrementQuantity": recipe_scale * 100}
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(sample_list.id, recipe.id),
        headers=unique_user.token,
        json=payload,
    )

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(sample_list.id),
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)

    # check that only the original recipe quantity and its reference were removed, not the additional quantity
    assert len(as_json["recipeReferences"]) == 0
    assert len(as_json["listItems"]) == 1

    item 
... [6307 more characters]
````
</details>

**15. Bash** 
````
sed -n 700,855p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -n "^def test\|api_routes.households_shopping_lists_item_id_recipe" tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -rln "shopping" tests
````
<details><summary>result, 13009 chars</summary>

````
            user_id=unique_user.user_id,
            group_id=unique_user.group_id,
            recipe_ingredient=[
                RecipeIngredient(note=food_a.name, food=food_a, quantity=3),
                RecipeIngredient(note="nested recipe b", referenced_recipe=recipe_b),
            ],
        )
    )

    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify([ShoppingListAddRecipeParamsBulk(recipe_id=recipe_a.id).model_dump()]),
        headers=unique_user.token,
    )
    utils.assert_deserialize(response, 200)

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(shopping_list.id),
        headers=unique_user.token,
    )
    shopping_list_json = utils.assert_deserialize(response, 200)
    assert len(shopping_list_json["listItems"]) == 2

    # check off and uncheck every item; only the recipe that was added to the list should be restored
    for checked in [True, False]:
        for item in shopping_list_json["listItems"]:
            item["checked"] = checked

        response = api_client.put(
            api_routes.households_shopping_items,
            json=shopping_list_json["listItems"],
            headers=unique_user.token,
        )
        utils.assert_deserialize(response, 200)

        response = api_client.get(
            api_routes.households_shopping_lists_item_id(shopping_list.id),
            headers=unique_user.token,
        )
        shopping_list_json = utils.assert_deserialize(response, 200)
        assert len(shopping_list_json["listItems"]) == 2
        for item in shopping_list_json["listItems"]:
            assert item["checked"] == checked
            assert len(item["recipeReferences"]) == 1

    refs = shopping_list_json["recipeReferences"]
    assert len(refs) == 1
    assert refs[0]["recipeId"] == str(recipe_a.id)
    assert refs[0]["recipeQuantity"] == 1


def test_shopping_list_remove_recipe_ignores_checked_items(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_list: ShoppingListOut,
    recipe_ingredient_only: RecipeOut,
):
    # add a recipe to a list twice and check off one of its items
    recipe = recipe_ingredient_only
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify(
            [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=2).model_dump()]
        ),
    
... [10509 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie/spec/product/cooking/shopping-lists && sed -n 75,130p lists-and-items.md; sed -n 330,460p lists-and-items.md; grep -n -i "recipe" web-app-pages.md
````
<details><summary>result, 7256 chars</summary>

````
Changing a list or an item replaces its values: a field left out of the body takes its default instead of keeping the saved value.
The one exception is an item's recipe records, which are kept when the field is not sent.

Why: The change calls take a complete list or item, not a patch; recipe records are kept so that a caller who does not know them cannot lose them by accident.

Verified by: integration test

### Item changes answer with what was touched

Every call that creates or changes items, single ones too, answers with three arrays: createdItems, updatedItems and deletedItems.
Because of merging, a create can answer with only updated items and a change with deleted ones.

Why: One request can create, merge and delete items, so the caller has to be told everything that happened to bring its view up to date.

Verified by: integration test

### Lists

Creating, reading, changing and deleting shopping lists.

Verified by: integration test

#### Creating a list sets up its label order

A new list belongs to the requester and their household, and gets a position for every label of the group, in order of the label names.

Verified by: integration test

#### Reading lists

The household's lists are returned paginated, without their items.
A single list is returned with its items in position order, its recipes and its label order.

Verified by: integration test

#### Changing a list

Changing a list renames it, sets its extras or hands it to another owner.
It changes neither its items nor its label order.

Verified by: integration test

#### Deleting a list removes what is on it

Deleting a list removes it with its items, recipe records and label order.
Deleting a user removes the lists they own.

Verified by: integration test

#### A change of items counts as a change of the list

Adding, changing or deleting items moves the list's last-updated time forward.

Verified by: integration test

Verified by: integration test

#### Bulk delete takes ids in the address

Bulk delete takes the item ids as repeated ids query parameters.
Without any it deletes nothing and still reports success.

Verified by: integration test

#### Deleting items answers only success

Unlike creating and changing, deleting items answers with a plain success message and does not list the removed items.

Verified by: integration test

#### Moving leaves the old list's records

Moving an item to another list announces and re-checks only the target list.
The old list keeps showing the item'
... [4756 more characters]
````
</details>

I'm mapping which spec entries and tests depend on recipe removal, so nothing that stays loses its test. Next I'll check a few remaining points.


**17. Bash** 
````
cd /work/mealie && grep -rniE "convert|conversion" spec/product/cooking/shopping-lists spec/product/cooking/foods-units-labels/matching-and-measures.md; grep -rnE "households_with_ingredient_food|households_with_tool|on_hand|onHand" tests/integration_tests/user_household_tests tests/unit_tests/services_tests | head -20; grep -rnE "shopping/lists|shopping_lists" tests --include=*.py | grep -iE "permission|\{recipe|remove" | grep -v api_routes/ | head; grep -rln "permission" tests/unit_tests tests/integration_tests/*.py | head; sed -n 540,700p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -n "generat" mise.toml; cat dev/code-generation/main.py; sed -n 25,50p frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-recipes.ts
````
<details><summary>result, 11827 chars</summary>

````
spec/product/cooking/shopping-lists/recipes-on-lists.md:90:Ingredients of one recipe that are the same thing become one item whose quantities are added as plain numbers, without converting between different units.
spec/product/cooking/shopping-lists/recipes-on-lists.md:139:A quantity left within a billionth of zero after a removal, as unit conversion can leave, is treated as zero.
spec/product/cooking/shopping-lists/lists-and-items.md:140:Two items are the same thing when both are unchecked, they have the same food (or no food and exactly the same note), and their units are the same or can be converted into each other through their standard units.
spec/product/cooking/shopping-lists/lists-and-items.md:155:Quantities are summed; differing standard units are converted, to the larger unit if the sum is at least 1 of it and else to the smaller.
spec/product/cooking/shopping-lists/lists-and-items.md:392:#### Units without a standard never convert
spec/product/cooking/shopping-lists/lists-and-items.md:394:Two different units merge only if both have a standard unit and these can be converted.
spec/product/cooking/foods-units-labels/matching-and-measures.md:72:A unit can carry a standard quantity of a standard unit, which the product uses to convert between units.
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1240:            households_with_ingredient_food=[household.slug],
tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py:207:            if food.on_hand:
tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py:208:                assert {hh.id for hh in food.households_with_ingredient_food} == household_ids
tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py:210:                assert not food.households_with_ingredient_food
tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py:214:            if tool.on_hand:
tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py:215:                assert {hh.id for hh in tool.households_with_tool} == household_ids
tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py:217:                assert not tool.households_with_tool
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1162:def test_shopping_lists_remove_recipe(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1226:def test_shopping_lists_remove_recipe_multiple_quantity(
tests/unit_tests/test_main.py
tests/unit_tests/test_ex
... [9327 more characters]
````
</details>

**18. Bash** 
````
grep -n "shopping" tests/integration_tests/test_route_permissions.py | head -30; sed -n 135,175p spec/product/cooking/shopping-lists/lists-and-items.md
````
<details><summary>result, 1748 chars</summary>

````
Verified by: integration test

#### Items that are the same thing are one item on a list

Whatever adds or changes items merges items of one list that are the same thing instead of keeping them side by side.
Two items are the same thing when both are unchecked, they have the same food (or no food and exactly the same note), and their units are the same or can be converted into each other through their standard units.

Verified by: integration test

#### Adding items

Items are added singly or in bulk.
The answer says which items were created and which existing ones were updated by merging.
A new item with a negative quantity is not created.

Verified by: integration test

#### Merging adds up quantities and keeps the item already there

When items merge, the item already on the list (else the first of the request) stays.
Quantities are summed; differing standard units are converted, to the larger unit if the sum is at least 1 of it and else to the smaller.
Differing notes are joined with ' | ', each once.
The times of the same recipe are added up.

Verified by: integration test

#### A new item is labelled from its food

A new item without a label takes the label of its food, or of a food of the group that its text matches, also approximately.
An item without a label of its own shows the label of its food.

Verified by: integration test

#### Changing, checking off and reordering items

Items are changed singly or in bulk: values, checked state, position and list.
A changed item that now equals another unchecked item is merged into it and deleted.
A negative quantity deletes the item.
Recipe records that are not sent are kept; an empty list of them clears them.
Of the same item twice in a request only the first counts.
````
</details>

**19. Bash** 
````
grep -rnE "recipe_quantity|recipeQuantity" tests --include=test_*.py | grep -v "test_group_shopping_lists.py"; grep -n "standard_unit" tests/integration_tests/user_household_tests/test_group_shopping_list*.py
````
<details><summary>result, 531 chars</summary>

````
tests/integration_tests/user_household_tests/test_group_shopping_list_items.py:649:def test_shopping_list_merge_standard_unit(
tests/integration_tests/user_household_tests/test_group_shopping_list_items.py:679:def test_shopping_list_merge_standard_unit_different_foods(
tests/integration_tests/user_household_tests/test_group_shopping_list_items.py:709:def test_shopping_list_merge_standard_unit_incompatible_units(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:847:                standard_unit="gram",
````
</details>

**20. Bash** 
````
grep -rnE "recipeQuantity|recipeScale|recipeNote" frontend/app --include=*.vue --include=*.ts | grep -vE "lib/api/types|__tests__" | head -20
````
<details><summary>result, 2516 chars</summary>

````
frontend/app/components/Domain/Household/GroupMealPlanEntryDialog.vue:80:            v-model="recipeScale"
frontend/app/components/Domain/Household/GroupMealPlanEntryDialog.vue:195:const recipeScale = ref(1);
frontend/app/components/Domain/Household/GroupMealPlanEntryDialog.vue:217:  recipeScale.value = 1;
frontend/app/components/Domain/Household/GroupMealPlanEntryDialog.vue:233:  recipeScale.value = props.entry?.recipeScale ?? 1;
frontend/app/components/Domain/Household/GroupMealPlanEntryDialog.vue:247:    recipeScale: isRecipe.value ? recipeScale.value : 1,
frontend/app/components/Domain/Mealplan/MealPlanScaleControl.test.ts:29:  recipeScale: 1.5,
frontend/app/components/Domain/Mealplan/MealPlanScaleControl.test.ts:67:    expect(actions.updateOne).toHaveBeenCalledExactlyOnceWith({ ...meal, recipeScale: 2 });
frontend/app/components/Domain/Mealplan/MealPlanScaleControl.test.ts:73:    await wrapper.setProps({ meal: { ...meal, recipeScale: 3 } });
frontend/app/components/Domain/Mealplan/MealPlanScaleControl.test.ts:86:    expect(actions.updateOne).toHaveBeenCalledExactlyOnceWith({ ...meal, recipeScale: 2 });
frontend/app/components/Domain/Mealplan/MealPlanAddRecipeDialog.vue:51:  recipeScale?: number;
frontend/app/components/Domain/Mealplan/MealPlanAddRecipeDialog.vue:53:  recipeScale: 1,
frontend/app/components/Domain/Mealplan/MealPlanAddRecipeDialog.vue:76:    recipeScale: props.recipeScale,
frontend/app/components/Domain/Recipe/RecipeContextMenu/RecipeContextMenu.vue:72:  recipeScale?: number;
frontend/app/components/Domain/Recipe/RecipeContextMenu/RecipeContextMenu.vue:96:  recipeScale: 1,
frontend/app/components/Domain/Recipe/RecipeContextMenu/RecipeContextMenuContent.vue:40:  <MealPlanAddRecipeDialog v-model="mealplannerDialog" :recipe-id="recipeId" :recipe-scale="recipeScale" />
frontend/app/components/Domain/Recipe/RecipeContextMenu/RecipeContextMenuContent.vue:129:  recipeScale?: number;
frontend/app/components/Domain/Recipe/RecipeContextMenu/RecipeContextMenuContent.vue:152:  recipeScale: 1,
frontend/app/components/Domain/Recipe/RecipeContextMenu/RecipeContextMenuContent.vue:294:  recipeRef.value ? { scale: props.recipeScale, ...recipeRef.value } : undefined,
frontend/app/components/Domain/Recipe/RecipeContextMenu/RecipeContextMenuContent.vue:359:  const response = await groupRecipeActionsStore.execute(action, props.recipe, props.recipeScale);
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageHeader.vue:5:      :recipe-sca
... [16 more characters]
````
</details>

**21. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new="", count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

p = "mealie/services/household_services/shopping_lists.py"
s = open(p).read()
a = s.index("    def remove_recipe_ingredients_from_list(")
b = s.index("    def create_one_list(")
open(p, "w").write(s[:a] + s[b:])
sub(p, "    ShoppingListItemRecipeRefOut,\n")

p = "mealie/routes/households/controller_shopping_lists.py"
s = open(p).read()
a = s.index('    @router.post("/{item_id}/recipe/{recipe_id}/delete"')
end = "        publish_list_item_events(self.publish_event, items)\n        return shopping_list\n"
b = s.index(end, a) + len(end)
open(p, "w").write((s[:a].rstrip() + "\n" + s[b:]))
sub(p, "    ShoppingListRemoveRecipeParams,\n")

sub("mealie/schema/household/group_shopping_list.py", "\n\nclass ShoppingListRemoveRecipeParams(MealieModel):\n    recipe_decrement_quantity: float = 1\n")

p = "spec/product/cooking/shopping-lists/general.md"
sub(p, "the number of times a recipe is added or removed have", "the number of times a recipe is added have")
sub(p, "adding or removing recipes all answer", "adding recipes all answer")
sub(p, "and adding or removing recipes does not change it.", "and adding recipes does not change it.")

p = "spec/product/cooking/shopping-lists/recipes-on-lists.md"
sub(p, "Putting the ingredients of recipes on a list and taking them off again.", "Putting the ingredients of recipes on a list.")
s = open(p).read()
a = s.index("#### Removing a recipe takes its share off the items")
b = s.index("#### A list shows a recipe while")
s = s[:a] + s[b:]
a = s.index("### Removing recipes in detail")
b = s.index("### Add to List dialog for recipes")
open(p, "w").write(s[:a] + s[b:])

p = "tests/integration_tests/user_household_tests/test_group_shopping_lists.py"
s = open(p).read()
def block(start, end):
    a = s.index(start); b = s.index(end, a); return a, b

# checked items: adding (also a negative number of times) leaves them alone
a, b = block("def test_shopping_list_remove_recipe_ignores_checked_items(", '@pytest.mark.parametrize("add_order"')
t = s[a:b]
t = t.replace("def test_shopping_list_remove_recipe_ignores_checked_items(", "def test_shopping_list_add_recipe_ignores_checked_items(")
start = t.index("    # remove one instance of the recipe; only")
stop = t.index("    response = api_client.get(", start)
t = t[:start] + '''    # lower the recipe by one; only the unchecked items should change
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify(
            [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=-1).model_dump()]
        ),
        headers=unique_user.token,
    )
    utils.assert_deserialize(response, 200)

''' + t[stop:]
s = s[:a] + t + s[b:]

# per-recipe quantities follow the unit of a merged item
a,
... [2107 more characters]
````
<details><summary>result, 3287 chars</summary>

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
On branch list-change
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   mealie/routes/households/controller_shopping_lists.py
	modified:   mealie/schema/_mealie/__init__.py
	modified:   mealie/schema/admin/__init__.py
	modified:   mealie/schema/group/__init__.py
	modified:   mealie/schema/household/__init__.py
	modified:   mealie/schema/household/group_shopping_list.py
	modified:   mealie/schema/meal_plan/__init__.py
	modified:   mealie/schema/openai/__init__.py
	modified:   mealie/schema/recipe/__init__.py
	modified:   mealie/schema/response/__init__.py
	modified:   mealie/schema/user/__init__.py
	modified:   mealie/services/household_services/shopping_lists.py
	modified:   spec/product/cooking/shopping-lists/general.md
	modified:   spec/product/cooking/shopping-lists/recipes-on-lists.md
	modified:   tests/integration_tests/user_household_tests/test_group_shopping_lists.py

no changes added to commit (use "git add" and/or "git commit -a")
 .../routes/households/controller_shopping_lists.py |  12 -
 mealie/schema/_mealie/__init__.py                  |   8 +-
 mealie/schema/admin/__init__.py                    |  16 +-
 mealie/schema/group/__init__
... [787 more characters]
````
</details>

The code generator can't finish without the web app's dependencies, and it left unrelated reordering in the schema exports. I'll restore those and run only the server-side generators.


**22. Bash** 
````
git checkout -q -- mealie/schema/*/__init__.py && uv run --frozen python dev/code-generation/main.py schema routes 2>&1 | tail -15; git status --short
````
<details><summary>result, 1672 chars</summary>

````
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
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/household/group_shopping_list.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/household_services/shopping_lists.py
 M spec/product/cooking/shopping-lists/general.md
 M spec/product/cooking/shopping-lists/recipes-on-lists.md
 M tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
</details>

**23. Bash** 
````
git checkout -q -- mealie/schema/*/__init__.py && PRODUCTION=false uv run --frozen python dev/code-generation/main.py schema routes 2>&1 | tail -15; uv run --frozen ruff check --fix mealie/schema tests/utils; uv run --frozen ruff format mealie tests; git status --short; git diff mealie/schema tests/utils
````
<details><summary>result, 14799 chars</summary>

````
                             [MealieAnalytics]                                  
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.26ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
Found 13 errors (13 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
12 files reformatted, 838 files left unchanged
[01/01/27 17:19:36] INFO     Generating pytest routes...              main.py:54
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
712 files left unchanged
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/household/group_shopping_list.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/household_services/shopping_lists.py
 M spec/product/cooking/shopping-lists/general.md
 M spec/product/cooking/shopping-lists/recipes-on-lists.md
 M tests/integration_tests/user_household_tests/test_group_shopping_lists.py
 M tests/utils/api_routes/__init__.py
diff --git a/mealie/schema/_mealie/__init__.py b/mealie/schema/_mealie/__init__.py
index 385dffe..387abed 100644
--- a/mealie/schema/_mealie/__init__.py
+++ b/mealie/schema/_mealie/__init__.py
@@ -3,12 +3,12 @@ from .datetime_parse import DateError, DateTimeError, DurationError, TimeError
 from .mealie_model import 
... [12299 more characters]
````
</details>

The schema export churn is only ordering, so I'll restore those files and drop just the two removed lines. Then I'll run the tests and the spec check.


**24. Bash** 
````
git checkout -q -- mealie/schema/*/__init__.py && sed -i '/ShoppingListRemoveRecipeParams/d' mealie/schema/household/__init__.py && git status --short && uv run --frozen ruff check mealie tests && uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie/services/household_services/shopping_lists.py mealie/routes/households/controller_shopping_lists.py 2>&1 | tail -5; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/user_household_tests/test_group_shopping_list_items.py tests/integration_tests/user_household_tests/test_group_notifications.py tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/scheduler/tasks/test_delete_old_checked_shopping_list_items.py tests/unit_tests/schema_tests 2>&1 | tail -30
````
<details><summary>result, 5012 chars</summary>

````
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/schema/household/__init__.py
 M mealie/schema/household/group_shopping_list.py
 M mealie/services/household_services/shopping_lists.py
 M spec/product/cooking/shopping-lists/general.md
 M spec/product/cooking/shopping-lists/recipes-on-lists.md
 M tests/integration_tests/user_household_tests/test_group_shopping_lists.py
 M tests/utils/api_routes/__init__.py
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 2ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
712 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 2 source files
[INFO|migration|L611] 2027-01-01T17:19:59: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T17:19:59: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T17:19:59: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T17:19:59: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:19:59: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T17:19:59: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T17:19:59: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T17:19:59: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T17:19:59: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|m
... [2512 more characters]
````
</details>

**25. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/user_household_tests/test_group_shopping_list_items.py tests/integration_tests/user_household_tests/test_group_notifications.py tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/scheduler/tasks/test_delete_old_checked_shopping_list_items.py tests/unit_tests/schema_tests > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/t.log | tail -15; sh ci/check-spec.sh main
````
<details><summary>result, 176 chars</summary>

````
0
🔍 4 Total (in 7ms) 🔗 4 Unique ✅ 2 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
````
</details>

**26. Bash** 
````
tail -4 /tmp/t.log; git diff --stat && git commit -qam "feat!: remove taking a recipe off a shopping list

Remove POST /api/households/shopping/lists/{id}/recipe/{recipe_id}/delete
with its service method, request schema and test route helper. People
delete or check off the items instead; the numbers confused them.

Adding recipes and the recipes a list shows are unchanged.

The web app is not changed yet: its minus button on a linked recipe still
calls the removed route, and spec/product/cooking/shopping-lists/web-app-pages.md
still describes that button. Both follow in a change of their own, as do
the generated TypeScript types.
````
<details><summary>result, 2042 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:21:06: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:21:06: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:21:06: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:21:06: Generating Default User
 .../routes/households/controller_shopping_lists.py |  12 -
 mealie/schema/household/__init__.py                |   2 -
 mealie/schema/household/group_shopping_list.py     |   4 -
 .../services/household_services/shopping_lists.py  |  94 ------
 spec/product/cooking/shopping-lists/general.md     |   6 +-
 .../cooking/shopping-lists/recipes-on-lists.md     |  46 +--
 .../test_group_shopping_lists.py                   | 316 ++-------------------
 tests/utils/api_routes/__init__.py                 |   5 -
 8 files changed, 21 insertions(+), 464 deletions(-)
🔍 4 Total (in 7ms) 🔗 4 Unique ✅ 2 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
0897c06 feat!: remove taking a recipe off a shopping list
199-
200-#### Linked recipes under the list
201-
202:If recipes are linked, the page shows their number and a card for each with the times it was added, a minus button that removes it once and a plus button that adds it once more.
203-A click is ignored while an earlier one is still being processed.
204-
205-Verified by: end-to-end test
206-
207-#### Seeing which recipes an item is for
208-
--
398-#### Offline banner and limits
399-
400-Offline, a banner says items can still be added, changed and removed and will sync once back online.
401:The linked recipes and their plus and minus buttons are disabled.
402-
403-Verified by: integration test
404-
405-#### Unsaved changes survive and are retried
406-
407-Changes that fail to save stay queued in the browser and are laid over the reloaded list, then sent again while that list's page is open: deletions first, then updates, then new items.
````
</details>

**27. Bash** 
````
uv run --frozen pytest -p no:logging -n 2 -o addopts= -rfE tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/user_household_tests/test_group_shopping_list_items.py tests/integration_tests/user_household_tests/test_group_notifications.py tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/scheduler/tasks/test_delete_old_checked_shopping_list_items.py tests/unit_tests/schema_tests > /tmp/t.log 2>&1; echo $?; grep -E "[0-9]+ (passed|failed)" /tmp/t.log; git status --short
````
<details><summary>result, 82 chars</summary>

````
0
============================= 336 passed in 38.16s =============================
````
</details>

I removed `POST /api/households/shopping/lists/{id}/recipe/{recipe_id}/delete` along with the server code that only served it, and committed it on this branch. The 336 tests in the files I ran (shopping lists and items, notifications, route permissions, checked-item trim, schemas) pass, as do ruff and the spec check. mypy passes on the two edited source files. I didn't run the full suite.

**Before you merge**
- **The web app breaks until its change lands.** The minus button on a linked recipe still calls the removed route, so it will fail. `web-app-pages.md` in the spec still describes that button, and I left it for the web change.
- **Generated TypeScript types are not updated.** They still contain `ShoppingListRemoveRecipeParams`. The generator needs the web app's dependencies, so run `mise run dev:generate` in the web change.

**What changed**
- **Code:** the route, the service method, the request schema and the test route helper are gone.
- **Kept:** each item still records its recipes and quantities, because the API returns them.
- **Tests:** removal tests are gone. Where they also checked behaviour that stays, I rewrote them to use adding: checked items are left alone, foods on hand are skipped, zero quantities, and per-recipe quantities after units are merged.

**Spec**
- **Removed:** the rule "Removing a recipe takes its share off the items" and the section "Removing recipes in detail".
- **Reworded:** three entries in the shopping lists `general.md` now speak only of adding. The "Recipes on lists" summary no longer mentions taking them off.
- **Decisions and kinds of verification:** none changed, and there is nothing new to check by hand.

**Side effects of keeping adding as it was**
- Adding a recipe a negative number of times still lowers matching items and the recipe's count, so API users can still take a share off that way.
- A recipe can stay on a list with no items drawing on it, for example after its items are moved to another list. It now goes only when items on that list are next added, changed or deleted.
