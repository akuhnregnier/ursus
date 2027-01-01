# 0-2 / list


**1. Bash** 
````
cat spec/README.md && ls spec ci && git status && git log --oneline | head -5 && grep -rniE "recipe_id\}/delete|remove_recipe_ingredients|RemoveRecipe|remove_recipe|removerecipe" --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=.output . | head -60
````
<details><summary>result, 17020 chars</summary>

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
... [14520 more characters]
````
</details>

**2. Bash** 
````
cat spec/product/cooking/shopping-lists/recipes-on-lists.md; cat spec/product/cooking/shopping-lists/lists-and-items.md; ls -R spec; cat mealie/services/household_services/shopping_lists.py; cat mealie/routes/households/controller_shopping_lists.py; cat mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 2097 chars</summary>

````
<persisted-output>
Output too large (77.6KB). Full output saved to: /root/.claude/projects/-work-mealie/5d298052-2e3e-4cc5-a2ec-fc8a01af065a/tool-results/bnodaqcwf.txt

Preview (first 2KB):
# Shopping for recipes

## Rules

### Recipes on lists

Putting the ingredients of recipes on a list and taking them off again.

Verified by: integration test

#### Adding recipes puts their ingredients on the list

Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
The request may name the ingredients to add.
Any recipe of the group can be added; one of another group is refused with 404.
The list records the recipe and adds up the times.

Verified by: integration test (test_shopping_lists_add_cross_household_recipe, test_shopping_lists_add_recipe, test_shopping_lists_add_recipes)

#### Foods on hand are left off when a whole recipe is added

When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
Named ingredients are added regardless.

Verified by: integration test (test_shopping_lists_add_recipe_on_hand_food)

#### A recipe used as an ingredient contributes its own ingredients

An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
The items record the inner recipe; the list records only the recipe that was added.

Verified by: integration test (test_shopping_list_nested_recipe_refs_restored_when_unchecked, test_shopping_lists_add_nested_recipe_ingredients)

#### Removing a recipe takes its share off the items

Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
An item left at 0 with no other recipe, or below 0, is deleted.
Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.

...
</persisted-output>
````
</details>

**3. Bash** 
````
cat ci/check-spec.sh; sed -n 400,1400p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -rniE "take[sn]? (a |the )?(whole )?recipe|remove[sd]? (a |the )?recipe|recipe.{0,40}(off|from) (a|the) (shopping )?list|decrement|recipe_quantity|recipeQuantity" spec docs/docs --include=*.md
````
<details><summary>result, 2095 chars</summary>

````
<persisted-output>
Output too large (45.3KB). Full output saved to: /root/.claude/projects/-work-mealie/5d298052-2e3e-4cc5-a2ec-fc8a01af065a/tool-results/bffiqv3tj.txt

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

**4. Read** 
````
{
 "file_path": "/work/mealie/spec/product/cooking/shopping-lists/recipes-on-lists.md"
}
````
<details><summary>result, 7742 chars</summary>

````
1	# Shopping for recipes
2	
3	## Rules
4	
5	### Recipes on lists
6	
7	Putting the ingredients of recipes on a list and taking them off again.
8	
9	Verified by: integration test
10	
11	#### Adding recipes puts their ingredients on the list
12	
13	Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
14	The request may name the ingredients to add.
15	Any recipe of the group can be added; one of another group is refused with 404.
16	The list records the recipe and adds up the times.
17	
18	Verified by: integration test (test_shopping_lists_add_cross_household_recipe, test_shopping_lists_add_recipe, test_shopping_lists_add_recipes)
19	
20	#### Foods on hand are left off when a whole recipe is added
21	
22	When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
23	Named ingredients are added regardless.
24	
25	Verified by: integration test (test_shopping_lists_add_recipe_on_hand_food)
26	
27	#### A recipe used as an ingredient contributes its own ingredients
28	
29	An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
30	The items record the inner recipe; the list records only the recipe that was added.
31	
32	Verified by: integration test (test_shopping_list_nested_recipe_refs_restored_when_unchecked, test_shopping_lists_add_nested_recipe_ingredients)
33	
34	#### Removing a recipe takes its share off the items
35	
36	Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
37	An item left at 0 with no other recipe, or below 0, is deleted.
38	Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.
39	
40	Verified by: integration test (test_shopping_list_remove_recipe_ignores_checked_items, test_shopping_list_remove_recipe_merged_across_units, test_shopping_lists_remove_recipe)
41	
42	#### A list shows a recipe while unchecked items draw on it
43	
44	After items change, a recipe that no unchecked item records leaves the list.
45	Unchecking an item brings its recipes back.
46	Deleting a recipe removes its records from lists and items; the items stay.
47	
48	Verified by: integration test (test_shopping_
... [5242 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/spec/product/cooking/shopping-lists/lists-and-items.md"
}
````
<details><summary>result, 20178 chars</summary>

````
1	# Lists and items
2	
3	## Rules
4	
5	### Unknown item ids are skipped
6	
7	Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
8	Only reading a single item answers 404.
9	
10	Verified by: integration test
11	
12	### A foreign list refuses the whole request
13	
14	If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
15	
16	Verified by: integration test
17	
18	### Paged reads of lists and items
19	
20	Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
21	They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.
22	
23	Verified by: end-to-end test
24	
25	### Extras are replaced as a whole
26	
27	The extras of lists and items are free key-value pairs.
28	A change stores exactly the pairs sent, and a change without extras removes all of them.
29	
30	Verified by: integration test
31	
32	### New items go to the end of the list
33	
34	Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the items were given; an item merged into an existing one keeps that one's place.
35	People lost new entries in the middle of a list they had sorted.
36	
37	Verified by: integration test
38	
39	### One call takes at most 100 items
40	
41	Every further call that takes shopping list items takes at most 100 of them; more is refused with 422 and none is processed.
42	A very large paste once left the app hanging in the shop.
43	
44	Verified by: end-to-end test
45	
46	### Checking says the state it wants
47	
48	Every further call that checks items takes checked as true or false and never flips the current state.
49	Two people tapping the same item unchecked it again.
50	
51	Verified by: integration test
52	
53	### A moved item arrives as it was
54	
55	Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there.
56	People had to retype details that got lost on the way.
57	
58	Verified by: integration test
59	
60	### A household has at most 50 shopping lists
61	
62	Whatever is added from now on that would give a household its 51st shopping
... [17678 more characters]
````
</details>

**6. Bash** 
````
sed -n 25,80p ci/check-spec.sh; ls -R spec
````
<details><summary>result, 7695 chars</summary>

````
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
    binds && NF {gsub(/ \(test_[A-Za-z0-9_, ]*\)/, ""); text = 1; ok = !code && /^Verified by: ((unit test|integration test|end-to-end test|measurement|static check)(, (unit test|integration test|end-to-end test|measurement|static check))*(, manual check \([^)]*[^ )][^)]*\): .+)?|manual check \([^)]*[^ )][^)]*\): .+) *$/}
    END {finish(0)}' {} + 2>/dev/null)
[ -z "$unverified" ] || no "These don't end with a line such as \`Verified by: unit test\` (or integration test, end-to-end test, measurement, static check, or \`manual check (<why>): <what to look at>\`): $unverified"

# Every test that an entry names exists
named=$(
... [5195 more characters]
````
</details>

**7. Read** 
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

**8. Bash** 
````
sed -n 240,330p mealie/routes/households/controller_shopping_lists.py; sed -n 1,50p mealie/routes/households/controller_shopping_lists.py; sed -n 220,300p mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 6370 chars</summary>

````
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

    @router.post("/{item_id}/recipe/{recipe_id}", response_model=ShoppingListOut, deprecated=True)
    def add_single_recipe_ingredients_to_list(
        self, item_id: UUID4, recipe_id: UUID4, data: ShoppingListAddRecipeParams | None = None
    ):
        # Compatibility function for old API
        # TODO: remove this function in the future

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

        publish_list_item_events(self.publish_
... [3870 more characters]
````
</details>

**9. Bash** 
````
grep -rniE "recipe[s]? .{0,40}(off|from) (a|the|its|their)? ?(shopping )?list|remov(e|es|ing|ed) (a |the )?recipe|recipe_?quantity|recipeDecrement|recipe_decrement|times added|how often" spec docs/docs mealie --include=*.md --include=*.py --include=en-US.json
````
<details><summary>result, 6953 chars</summary>

````
spec/product/accounts/administration/backups-and-maintenance.md:101:On request an administrator removes recipe images that are not .webp, recipe folders whose name is not a UUID, or the content of the temp folder.
spec/product/accounts/users/sign-in-and-sessions.md:166:There is no limit on how often a session can be refreshed.
spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md:116:A PUT or PATCH with image set to null removes the recipe's picture mark but leaves the files on disk.
spec/product/cooking/shopping-lists/general.md:39:Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.
spec/product/cooking/shopping-lists/general.md:45:A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
spec/product/cooking/shopping-lists/recipes-on-lists.md:29:An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
spec/product/cooking/shopping-lists/recipes-on-lists.md:34:#### Removing a recipe takes its share off the items
spec/product/cooking/shopping-lists/recipes-on-lists.md:36:Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
spec/product/cooking/shopping-lists/recipes-on-lists.md:46:Deleting a recipe removes its records from lists and items; the items stay.
spec/product/cooking/shopping-lists/recipes-on-lists.md:107:### Removing recipes in detail
spec/product/cooking/shopping-lists/recipes-on-lists.md:119:#### Removing a recipe that is not there
spec/product/cooking/shopping-lists/recipes-on-lists.md:121:Removing a recipe that no item and no list entry records changes nothing and answers 200 with the list.
spec/product/cooking/households/members-and-invitations.md:28:In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
docs/docs/news/surveys/2024-october/q12.md:155:> Make it possible to remove recipes that you don't want anymore.
docs/docs/news/surveys/20
... [4453 more characters]
````
</details>

**10. Bash** 
````
sed -n 400,1420p tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 2187 chars</summary>

````
<persisted-output>
Output too large (36.9KB). Full output saved to: /root/.claude/projects/-work-mealie/5d298052-2e3e-4cc5-a2ec-fc8a01af065a/tool-results/bobqhz8ft.txt

Preview (first 2KB):
    response = api_client.get(
        api_routes.households_shopping_lists_item_id(sample_list.id),
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)
    assert len(as_json["listItems"]) == 1
    assert as_json["listItems"][0]["note"] == item_name
    assert as_json["listItems"][0]["quantity"] == 1

    # add recipe again
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe_recipe_id(sample_list.id, recipe.id),
        headers=unique_user.token,
    )
    assert response.status_code == 200
    response = api_client.get(
        api_routes.households_shopping_lists_item_id(sample_list.id),
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)
    assert len(as_json["listItems"]) == 1
    assert as_json["listItems"][0]["note"] == item_name
    assert as_json["listItems"][0]["quantity"] == 2


def test_shopping_lists_add_one_with_zero_quantity(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_lists: list[ShoppingListOut],
):
    shopping_list = random.choice(shopping_lists)

    # build a recipe that has some ingredients with a null quantity
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user.token)
    recipe_slug = utils.assert_deserialize(response, 201)

    response = api_client.get(f"{api_routes.recipes}/{recipe_slug}", headers=unique_user.token)
    recipe_data = utils.assert_deserialize(response, 200)

    ingredient_1 = {"quantity": random_int(1, 10), "note": random_string()}
    ingredient_2 = {"quantity": random_int(1, 10), "note": random_string()}
    ingredient_3_null_qty = {"quantity": None, "note": random_string()}

    recipe_data["recipeIngredient"] = [
        ingredient_1,
        ingredient_2,
        ingredient_3_null_qty,
    ]
    response = api_client.put(
        f"{api_routes.recipes}/{recipe_slug}",
        json=recipe_data,
...
</persisted-output>
````
</details>

**11. Bash** 
````
f=tests/integration_tests/user_household_tests/test_group_shopping_lists.py; wc -l $f; grep -nE "^def |^@|_delete\(|recipe_recipe_id_delete" $f | sed -n 20,200p; grep -rn "recipe_recipe_id_delete\|remove_recipe_ingredients\|recipeDecrement" tests --include=*.py; cat spec/product/cooking/shopping-lists/general.md; cat spec/product/cooking/shopping-lists/web-app-pages.md | grep -niB3 -A6 recipe; grep -rniE "recipe" spec/technical/*.md | grep -iE "list|shopping|remov"
````
<details><summary>result, 9711 chars</summary>

````
1855 tests/integration_tests/user_household_tests/test_group_shopping_lists.py
831:@pytest.mark.parametrize("removed", [0, 1])
832:def test_shopping_list_remove_recipe_merged_across_units(
874:            api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipes[index].id),
890:def test_shopping_lists_add_recipe_with_merge(
972:def test_shopping_lists_add_recipes_with_merge(
1051:def test_shopping_list_add_recipe_scale(
1117:def test_shopping_list_add_recipe_scale_merges_duplicate_foods(
1162:def test_shopping_lists_remove_recipe(
1184:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(sample_list.id, recipe.id),
1212:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(sample_list.id, recipe.id),
1226:def test_shopping_lists_remove_recipe_multiple_quantity(
1258:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(sample_list.id, recipe.id),
1281:def test_shopping_list_remove_recipe_scale(
1329:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(sample_list.id, recipe.id),
1352:def test_recipe_decrement_max(
1407:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(sample_list.id, recipe.id),
1427:def test_recipe_manipulation_with_zero_quantities(
1502:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipe.id),
1531:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipe.id),
1543:def test_shopping_list_extras(
1583:def test_modify_shopping_list_items_updates_shopping_list(
1641:def test_bulk_modify_shopping_list_items_updates_shopping_list(
1709:def test_shopping_lists_add_recipe_on_hand_food(
1774:def test_shopping_lists_add_recipe_from_other_group_is_rejected(
1813:@pytest.mark.parametrize("use_bulk_route", [False, True])
1814:def test_shopping_list_item_update_without_recipe_refs_keeps_them(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:784:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipe.id),
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:874:            api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipes[index].id),
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1184:        api_routes.households_shopping_lists_item_id_recipe_
... [7211 more characters]
````
</details>

**12. Bash** 
````
grep -rnE "recipeQuantity|recipeScale|recipeDecrement|ShoppingListRemoveRecipeParams|recipeReferences" frontend/app --include=*.vue --include=*.ts | grep -v __tests__; ls tests/e2e; grep -rniE "recipe" tests/e2e | grep -i shopping | head; git log --oneline -S_convert_recipe_quantities; f=tests/integration_tests/user_household_tests/test_group_shopping_lists.py; sed -n 690,890p $f
````

**13. Bash** 
````
f=tests/integration_tests/user_household_tests/test_group_shopping_lists.py; sed -n 1051,1545p $f; sed -n 1700,1855p $f; grep -rn "recipe_quantity\|recipeQuantity\|recipe_scale\|recipeScale" tests --include=*.py | grep -v "test_group_shopping_lists.py"
````
<details><summary>result, 18367 chars</summary>

````
frontend/app/components/Domain/ShoppingList/ShoppingListItem.test.ts:38:      recipeReferences: [],
frontend/app/components/Domain/ShoppingList/ShoppingListItem.vue:316:  if (!listItem.value.recipeReferences) return ret;
frontend/app/components/Domain/ShoppingList/ShoppingListItem.vue:317:  listItem.value.recipeReferences.forEach((ref) => {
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
frontend/app/components/Domain/Recipe/RecipeContextMenu/RecipeContextMenuContent.vue:294:  recipeRef.value ? { scale: pro
... [15867 more characters]
````
</details>
<details><summary>result, 27477 chars</summary>

````
def test_shopping_list_add_recipe_scale(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_lists: list[ShoppingListOut],
    recipe_ingredient_only: RecipeOut,
):
    sample_list = random.choice(shopping_lists)
    recipe = recipe_ingredient_only

    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(sample_list.id),
        json=utils.jsonify([ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id).model_dump()]),
        headers=unique_user.token,
    )

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(sample_list.id),
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)

    assert len(as_json["recipeReferences"]) == 1
    assert as_json["recipeReferences"][0]["recipeQuantity"] == 1

    for item in as_json["listItems"]:
        assert item["quantity"] == 1
        refs = item["recipeReferences"]

        # only one reference per item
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
    recipe: RecipeOut = datab
... [24977 more characters]
````
</details>

**14. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

def cut(path, start, end):
    s = open(path).read()
    a, b = s.index(start), s.index(end)
    open(path, "w").write(s[:a] + s[b:])

p = "mealie/services/household_services/shopping_lists.py"
cut(p, "    def remove_recipe_ingredients_from_list(", "    def create_one_list(")
sub(p, "    ShoppingListItemRecipeRefOut,\n", "")
p = "mealie/routes/households/controller_shopping_lists.py"
s = open(p).read()
s = s[:s.index('    @router.post("/{item_id}/recipe/{recipe_id}/delete"')].rstrip() + "\n"
open(p, "w").write(s)
sub(p, "    ShoppingListRemoveRecipeParams,\n", "")
p = "mealie/schema/household/group_shopping_list.py"
sub(p, "\n\nclass ShoppingListRemoveRecipeParams(MealieModel):\n    recipe_decrement_quantity: float = 1\n", "")

t = "tests/integration_tests/user_household_tests/test_group_shopping_lists.py"
# checked items: same proofs, reached by adding and deleting instead of removing
s = open(t).read()
a = s.index("def test_shopping_list_remove_recipe_ignores_checked_items(")
b = s.index('@pytest.mark.parametrize("add_order"', a)
new = '''def test_shopping_list_add_recipe_ignores_checked_items(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_list: ShoppingListOut,
    recipe_ingredient_only: RecipeOut,
):
    recipe = recipe_ingredient_only

    def add_recipe(times: int) -> None:
        response = api_client.post(
            api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
            json=utils.jsonify(
                [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=times).model_dump()]
            ),
            headers=unique_user.token,
        )
        utils.assert_deserialize(response, 200)

    def get_list() -> dict:
        response = api_client.get(
            api_routes.households_shopping_lists_item_id(shopping_list.id), headers=unique_user.token
        )
        return utils.assert_deserialize(response, 200)

    def set_checked(item: dict, checked: bool) -> None:
        response = api_client.put(
            api_routes.households_shopping_items_item_id(item["id"]),
            json={**item, "checked": checked},
            headers=unique_user.token,
        )
        utils.assert_deserialize(response, 200)

    def delete_items(items: list[dict]) -> None:
        response = api_client.delete(
            api_routes.households_shopping_items,
            params={"ids": [item["id"] for item in items]},
            headers=unique_user.token,
        )
        utils.assert_deserialize(response, 200)

    # add a recipe to a list twice, check off one of its items and delete the others
    add_recipe(2)
    checked_item = get_list()["listItems"][0]
    set_checked(checked_item, True)
    delete_items([item for item in get_list()["listItems"] if item["id"] 
... [4697 more characters]
````
<details><summary>result, 1634 chars</summary>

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
 M spec/product/cooking/shopping-lists/lists-and-items.md
 M spec/product/cooking/shopping-lists/recipes-on-lists.md
 M tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
</details>

The code generator stopped at the web app step because its dependencies aren't installed. I'll check what it touched and keep only the server changes.


**15. Bash** 
````
git diff --stat -- mealie/schema; git diff mealie/schema/admin/__init__.py | head -30; git checkout -q -- $(git diff --name-only -- 'mealie/schema/*/__init__.py') && python3 - <<'EOF'
p="mealie/schema/household/__init__.py"
s=open(p).read()
for l in ['    ShoppingListRemoveRecipeParams,\n','    "ShoppingListRemoveRecipeParams",\n']:
    assert l in s; s=s.replace(l,"")
open(p,"w").write(s)
p="tests/utils/api_routes/__init__.py"
s=open(p).read()
a=s.index('def households_shopping_lists_item_id_recipe_recipe_id_delete(')
b=s.index('\ndef ',a+10)
s=s[:a]+s[b+1:]
open(p,"w").write(s)
EOF
git diff tests/utils mealie; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -3
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/user_household_tests/test_group_shopping_list_items.py 2>&1 | tail -15; ls tests/integration_tests/user_household_tests | grep -i shop; grep -rln "shopping" tests | grep "\.py$"; grep -rniE "recipe/\{?[a-z_A-Z]*\}?/delete" docs mealie frontend/app/lib --include=*.md --include=*.py --include=*.ts
````
<details><summary>result, 13180 chars</summary>

````
 mealie/schema/_mealie/__init__.py              |  8 +--
 mealie/schema/admin/__init__.py                | 16 ++---
 mealie/schema/group/__init__.py                |  6 +-
 mealie/schema/household/__init__.py            | 52 +++++++-------
 mealie/schema/household/group_shopping_list.py |  4 --
 mealie/schema/meal_plan/__init__.py            | 12 ++--
 mealie/schema/openai/__init__.py               |  6 +-
 mealie/schema/recipe/__init__.py               | 98 +++++++++++++-------------
 mealie/schema/response/__init__.py             |  2 +-
 mealie/schema/user/__init__.py                 | 12 ++--
 10 files changed, 105 insertions(+), 111 deletions(-)
diff --git a/mealie/schema/admin/__init__.py b/mealie/schema/admin/__init__.py
index 17242b7..010ec3c 100644
--- a/mealie/schema/admin/__init__.py
+++ b/mealie/schema/admin/__init__.py
@@ -7,20 +7,20 @@ from .maintenance import MaintenanceStorageDetails, MaintenanceSummary
 from .migration import MigrationFile, Migrations
 
 __all__ = [
-    "AllBackups",
-    "BackupFile",
+    "DebugResponse",
     "MaintenanceStorageDetails",
     "MaintenanceSummary",
+    "AllBackups",
+    "BackupFile",
+    "MigrationFile",
+    "Migrations",
+    "EmailReady",
+    "EmailSuccess",
+    "EmailTest",
     "AdminAboutInfo",
     "AppInfo",
     "AppStartupInfo",
     "AppStatistics",
     "AppTheme",
     "CheckAppConfig",
-    "DebugResponse",
-    "EmailReady",
-    "EmailSuccess",
-    "EmailTest",
diff --git a/mealie/routes/households/controller_shopping_lists.py b/mealie/routes/households/controller_shopping_lists.py
index 23adbd8..ae0e17a 100644
--- a/mealie/routes/households/controller_shopping_lists.py
+++ b/mealie/routes/households/controller_shopping_lists.py
@@ -20,7 +20,6 @@ from mealie.schema.household.group_shopping_list import (
     ShoppingListMultiPurposeLabelUpdate,
     ShoppingListOut,
     ShoppingListPagination,
-    ShoppingListRemoveRecipeParams,
     ShoppingListSave,
     ShoppingListSummary,
     ShoppingListUpdate,
@@ -280,14 +279,3 @@ class ShoppingListController(BaseCrudController):
         data = data or ShoppingListAddRecipeParams(recipe_increment_quantity=1)
         bulk_data = [data.cast(ShoppingListAddRecipeParamsBulk, recipe_id=recipe_id)]
         return self.add_recipe_ingredients_to_list(item_id, bulk_data)
-
-    @router.post("/{item_id}/recipe/{recipe_id}/delete", response_model=ShoppingListOut)
-    def remove_recipe_ingredients_from_list(
-        self, item_id: UUID4, recipe_
... [10680 more characters]
````
</details>

**16. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/user_household_tests/test_group_shopping_list_items.py tests/integration_tests/user_household_tests/test_shopping_list_labels.py tests/integration_tests/user_household_tests/test_group_notifications.py 2>/dev/null | grep -E "passed|failed|^FAILED|Error" | tail -15; git log -3 --format='%B---'; git log -3 --stat --format='## %s' | grep -E "^##|docs|frontend"; grep -rn "api/households/shopping\|recipe.*shopping" docs/docs/documentation | head; git status --short
````
<details><summary>result, 4222 chars</summary>

````
feat!: refuse to delete a user who owns recipes

DELETE /api/admin/users/{id} now answers 409 while the user owns recipes.
The message gives the number of recipes. The server deletes nothing.
The server no longer gives the recipes to another user.

BREAKING CHANGE: An administrator must first hand over or delete the recipes
of a user. Only then can the administrator delete the user.
---
feat!: always append when you copy a stretch of the meal plan

BREAKING CHANGE: POST /api/households/mealplans/copy has no `mode` and the
response has no `skippedDays`. The server ignores a `mode` from an older app.
Copies always follow the entries on the target days. A client that sends
`replace` or `skip` now gets appended copies.
---
feat!: remove recipe creation from an export zip

BREAKING CHANGE: the server removes POST /api/recipes/create/zip.
People can paste the JSON of a Mealie export instead. A paste does not
bring the image.

The zip import page stays in the web app until a subsequent change.
Each upload on that page now fails with the general error message.

The tests that used the endpoint now paste the JSON. The test for the
100 MiB limit of a recipe zip is removed with the limit.
---
## feat!: refuse to delete a user who owns recipes
## feat!: always append when you copy a stretch of the meal plan
## feat!: remove recipe creation from an export zip
docs/docs/documentation/community-guide/bring-api.md:4:Mealie supports adding the ingredients of a recipe to your [Bring](https://www.getbring.com/) shopping list, as you can
docs/docs/documentation/getting-started/features.md:92:Each recipe on your meal plan has its own serving size, which you can adjust right from the planner without changing the recipe itself. When you add a day or the whole plan to a shopping list, the ingredient quantities follow the serving sizes you've planned, and opening a recipe from the planner shows it at that size too.
docs/docs/documentation/getting-started/features.md:198:A common use case for "link" recipe actions is to integrate with the Bring! shopping list. Simply add a Recipe Action with the following URL:
docs/docs/documentation/getting-started/features.md:240:Mealie lets you fully customize how you organize your users. You can use Groups to host multiple instances (or tenants) of Mealie which are compl
... [1722 more characters]
````
</details>

**17. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/user_household_tests/test_group_shopping_list_items.py tests/integration_tests/user_household_tests/test_shopping_list_labels.py tests/integration_tests/user_household_tests/test_group_notifications.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^E " /tmp/t.log | tail -20
````
<details><summary>result, 1 chars</summary>

````
0
````
</details>

**18. Bash** 
````
wc -l /tmp/t.log; grep -vE "^\[(INFO|WARNING|DEBUG|ERROR)" /tmp/t.log | tail -15; uv run --frozen pytest -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_shopping_lists.py -k "ignores_checked or merged_across or zero_quantities" -v 2>&1 | grep -E "PASSED|FAILED|passed|failed|collected"
````
<details><summary>result, 901 chars</summary>

````
105 /tmp/t.log
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.25ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 3ms
bringing up nodes...
bringing up nodes...

........................................................................ [ 91%]
.......                                                                  [100%]
============================== 4 passed in 24.54s ==============================
````
</details>

**19. Bash** 
````
git diff spec; grep -n -A25 "Writing Style" CONTRIBUTING.md; git add -A && git commit -q -F - <<'EOF'
feat!: remove taking a recipe off a shopping list

People delete or check off the items instead. The numbers of the removal
confused them.

Adding recipes and the recipes that a list shows stay the same. The tests
that used the endpoint for other behaviour now add, delete and check items.

The web app stays the same until a subsequent change. Its minus button on
linked recipes now fails.

BREAKING CHANGE: the server removes
POST /api/households/shopping/lists/{id}/recipe/{recipe_id}/delete.
EOF
sh ci/check-spec.sh main; echo "exit $?"; git status --short
````
<details><summary>result, 9476 chars</summary>

````
diff --git a/spec/product/cooking/shopping-lists/general.md b/spec/product/cooking/shopping-lists/general.md
index 27b1cbd..3ed7cd1 100644
--- a/spec/product/cooking/shopping-lists/general.md
+++ b/spec/product/cooking/shopping-lists/general.md
@@ -29,25 +29,25 @@ Verified by: integration test
 
 ### Numbers are not range-checked
 
-Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
+Quantities, positions and the number of times a recipe is added have no upper or lower limit and accept fractions where they are decimal numbers.
 A negative value is not refused; what it does depends on the call.
 
 Verified by: integration test
 
 ### Calls on a list answer with the whole list
 
-Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.
+Creating and changing a list, setting its label order and adding recipes all answer with the full list: its items, recipes and label order.
 
 Verified by: integration test
 
 ### Checked items stay as they are and remember their recipes
 
-A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
+A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding recipes does not change it.
 Unchecking it counts it again.
 
-Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.
+Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be changed afterwards.
 
-Verified by: integration test (test_shopping_list_nested_recipe_refs_restored_when_unchecked, test_shopping_list_recipe_refs_restored_when_unchecked, test_shopping_list_ref_removes_itself)
+Verified by: integration test (test_shopping_list_add_recipe_ignores_checked_items, test_shopping_list_nested_recipe_refs_restored_when_unchecked, test_shopping_list_recipe_refs_restored_when_unchecked, test_shopping_list_ref_removes_itself)
 
 ### Shopping list: a household's named list of items
 
diff --git a/spec/product/cooking/shopping-lists/lists-and-items.md b/spec/product/cooking/shopping-lists/lists-and-i
... [6976 more characters]
````
</details>

The server no longer has `POST /api/households/shopping/lists/{id}/recipe/{recipe_id}/delete`. I committed it on this branch as a breaking change (`feat!:`).

**Removed:** the route, its service method, its request body `ShoppingListRemoveRecipeParams`, the test URL helper and the spec entries about removal. Adding recipes and the recipes a list shows work as before.

**Checks:** the four test files for shopping lists, labels and notifications pass, as do ruff, mypy and the spec check. I didn't run the full suite.

**Tests:** I deleted the tests that only covered removal. Where a test also proved something that stays, I rewrote it to work without the endpoint.

**Before you merge**
- **The web app is broken here until its own change lands.** The minus button on a list's linked recipes still calls the removed endpoint. The spec entry "Linked recipes under the list" still says it removes the recipe once, so that sentence is wrong until then.
- **Generated files:** the code generator stopped at the web app step, so I applied the two server-side removals by hand. The web app's types still include `ShoppingListRemoveRecipeParams`.
- **A way to subtract remains:** adding a recipe a negative number of times still lowers matching items. I left it, since adding was to stay as it is.

**Spec changes you didn't ask for**
- "Merging adds up quantities…" now also says that each recipe's quantity is converted to the item's unit. The code already did this, and the web app uses that number.
- "Checked items stay as they are…": its reason now says a bought item must not be "changed" afterwards, instead of "lowered".

No decisions or kinds of verification changed, and there is nothing new to check by hand.
