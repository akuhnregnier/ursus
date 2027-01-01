# 0-2 / list


**1. Bash** 
````
cat spec/README.md && git status && git log --oneline | head -5 && ls spec ci && grep -rniE "recipe.*/delete|remove_recipe|removeRecipe|RemoveRecipe|recipe_delete|ShoppingListRemove|from_recipe" --include=* -I . --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=.venv | grep -v "lang/messages" | cut -c1-220
````
<details><summary>result, 16866 chars</summary>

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
... [14366 more characters]
````
</details>

**2. Bash** 
````
ls -R spec/product/cooking/shopping-lists spec/technical; cat spec/product/cooking/shopping-lists/*.md spec/product/cooking/general*.md spec/product/general*.md spec/technical/general*.md spec/glossary.md 2>/dev/null; cat ci/check-spec.sh
````
<details><summary>result, 2191 chars</summary>

````
<persisted-output>
Output too large (77.4KB). Full output saved to: /root/.claude/projects/-work-mealie/5701550c-1983-41bf-9212-db59fbb8b6a1/tool-results/bzo3xwjti.txt

Preview (first 2KB):
spec/product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

spec/technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
# Rules for all of shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
The API is under /api/households/shopping.

## Goals

As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.

## Rules

### A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
The owner can only be changed to another member of the same household.
Every member of the household may use all of its lists and items.
Items are only added or moved to lists of the household.

Verified by: integration test

### A shopping list as a whole belongs to whoever made it

Every member of the household may add, check, change and delete single items of a shopping list.
What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
The older calls for renaming and deleting a list don't check that yet.

Verified by: integration test

### Numbers are not range-checked

Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
A negative value is not refused; what it does depends on the call.

Verified by: integration test

### Calls on a list answer with the whole list

Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.

Verified by: integration test

...
</persisted-output>
````
</details>

**3. Bash** 
````
cat mealie/services/household_services/shopping_lists.py; cat mealie/routes/households/controller_shopping_lists.py; sed -n 240,300p mealie/schema/household/group_shopping_list.py; grep -rniE "recipe" spec --include=*.md | grep -iE "list|delete|remov|quantit" | grep -v "shopping-lists/recipes-on"
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (81.4KB). Full output saved to: /root/.claude/projects/-work-mealie/5701550c-1983-41bf-9212-db59fbb8b6a1/tool-results/b7ysttfk5.txt

Preview (first 2KB):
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
<details><summary>result, 7106 chars</summary>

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
18	Verified by: integration test
19	
20	#### Foods on hand are left off when a whole recipe is added
21	
22	When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
23	Named ingredients are added regardless.
24	
25	Verified by: integration test
26	
27	#### A recipe used as an ingredient contributes its own ingredients
28	
29	An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
30	The items record the inner recipe; the list records only the recipe that was added.
31	
32	Verified by: integration test
33	
34	#### Removing a recipe takes its share off the items
35	
36	Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
37	An item left at 0 with no other recipe, or below 0, is deleted.
38	Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.
39	
40	Verified by: integration test
41	
42	#### A list shows a recipe while unchecked items draw on it
43	
44	After items change, a recipe that no unchecked item records leaves the list.
45	Unchecking an item brings its recipes back.
46	Deleting a recipe removes its records from lists and items; the items stay.
47	
48	Verified by: integration test
49	
50	### Adding recipes in detail
51	
52	POST /lists/{id}/recipe turns the ingredients of one or more recipes into items and records the recipes on the list.
53	
54	Verified by: integration test
55	
56	#### On hand is judged by the list's household
57	
58	Whether a food is on hand is decided by the household of the list, also when the recipe belongs to another household of the group, and for ingredients of recipes used inside it.

... [4606 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/spec/product/cooking/shopping-lists/general.md"
}
````
<details><summary>result, 3311 chars</summary>

````
1	# Rules for all of shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
4	The API is under /api/households/shopping.
5	
6	## Goals
7	
8	As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.
9	
10	## Rules
11	
12	### A list belongs to the household of its owner, and its items with it
13	
14	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
15	Creating a list makes the requester its owner.
16	The owner can only be changed to another member of the same household.
17	Every member of the household may use all of its lists and items.
18	Items are only added or moved to lists of the household.
19	
20	Verified by: integration test
21	
22	### A shopping list as a whole belongs to whoever made it
23	
24	Every member of the household may add, check, change and delete single items of a shopping list.
25	What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
26	The older calls for renaming and deleting a list don't check that yet.
27	
28	Verified by: integration test
29	
30	### Numbers are not range-checked
31	
32	Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
33	A negative value is not refused; what it does depends on the call.
34	
35	Verified by: integration test
36	
37	### Calls on a list answer with the whole list
38	
39	Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.
40	
41	Verified by: integration test
42	
43	### Checked items stay as they are and remember their recipes
44	
45	A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
46	Unchecking it counts it again.
47	
48	Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.
49	
50	Verified by: integration test
51	
52	### Shopping list: a household's named list of items
53	
54	A shopping list has an optional name, an owning user, items, the recipes that were added 
... [811 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/spec/product/cooking/shopping-lists/lists-and-items.md"
}
````
<details><summary>result, 18443 chars</summary>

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
... [15943 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/mealie/spec/product/cooking/shopping-lists/web-app-pages.md"
}
````
<details><summary>result, 15716 chars</summary>

````
1	# Shopping pages
2	
3	## Rules
4	
5	### Lists are offered by name, all at once
6	
7	The overview and the Add to List dialog show lists sorted by name ascending, without paging.
8	
9	Verified by: end-to-end test
10	
11	### Only your own lists unless Show All is ticked
12	
13	Wherever the web app offers lists to choose from on the overview or in the Add to List dialog, it shows only those you own until Show All is ticked.
14	The setting is off by default, shared by both places and remembered in the browser.
15	
16	Verified by: end-to-end test
17	
18	### Actions on many items or a whole list ask first
19	
20	Checking all, unchecking all, deleting checked items and deleting a list each need confirmation.
21	Deleting a single item does not.
22	
23	Verified by: integration test
24	
25	### Dragging on touch screens needs a short hold
26	
27	Items and labels are dragged by a handle, and on touch screens it must be held for 250 ms before the drag starts.
28	
29	Verified by: integration test
30	
31	### Item changes show before they are saved
32	
33	Adding, editing, checking, reordering and deleting items change the page at once; the change is queued in the browser, per list, and sent afterwards.
34	
35	Verified by: end-to-end test
36	
37	### Shopping lists overview page
38	
39	Signed-in users get a Shopping Lists page, reached from the sidebar, where they open, create, delete and reassign lists.
40	
41	Verified by: end-to-end test
42	
43	#### Message when there is no list
44	
45	If there is no list to show, the overview says “No Shopping Lists Found”; the Show All checkbox and the create button remain.
46	
47	Verified by: end-to-end test
48	
49	#### A single list opens directly
50	
51	When exactly one list would be shown, the overview goes straight to it.
52	It stays on the overview if reached through the list page's All Lists button or after Show All has been toggled.
53	
54	Verified by: end-to-end test
55	
56	#### Creating a list from the overview
57	
58	The create button opens a dialog asking for a name.
59	Surrounding spaces are removed and Create stays disabled while the name is empty; after a successful creation the cards are reloaded.
60	
61	Verified by: end-to-end test
62	
63	#### Deleting a list asks first
64	
65	The bin button on a list card asks “Are you sure you want to delete this item?” and deletes the list only on confirmation.
66	
67	Verified by: end-to-end test
68	
69	#### Changing a list's owner
70	
71	The person button on a card opens an Edit Us
... [13216 more characters]
````
</details>

**8. Read** 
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

**9. Read** 
````
{
 "file_path": "/work/mealie/mealie/routes/households/controller_shopping_lists.py",
 "offset": 180
}
````
<details><summary>result, 5740 chars</summary>

````
180	        response = self.repo.page_all(
181	            pagination=q,
182	            override=ShoppingListSummary,
183	        )
184	
185	        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
186	        return response
187	
188	    @router.post("", response_model=ShoppingListOut, status_code=201)
189	    def create_one(self, data: ShoppingListCreate):
190	        shopping_list = self.service.create_one_list(data, self.user.id)
191	        if shopping_list:
192	            self.publish_event(
193	                event_type=EventTypes.shopping_list_created,
194	                document_data=EventShoppingListData(operation=EventOperation.create, shopping_list_id=shopping_list.id),
195	                group_id=shopping_list.group_id,
196	                household_id=shopping_list.household_id,
197	                message=self.t("notifications.generic-created", name=shopping_list.name),
198	            )
199	
200	        return shopping_list
201	
202	    @router.get("/{item_id}", response_model=ShoppingListOut)
203	    def get_one(self, item_id: UUID4):
204	        return self.mixins.get_one(item_id)
205	
206	    @router.put("/{item_id}", response_model=ShoppingListOut)
207	    def update_one(self, item_id: UUID4, data: ShoppingListUpdate):
208	        # The list belongs to its owner's household, so a new owner would move it to their household
209	        owner = self.repos.users.get_one(data.user_id)
210	        if owner is None or owner.household_id != self.household_id:
211	            raise HTTPException(
212	                status_code=status.HTTP_400_BAD_REQUEST,
213	                detail="the list owner must be a member of your household",
214	            )
215	
216	        shopping_list = self.mixins.update_one(data, item_id)
217	        self.publish_event(
218	            event_type=EventTypes.shopping_list_updated,
219	            document_data=EventShoppingListData(operation=EventOperation.update, shopping_list_id=shopping_list.id),
220	            group_id=shopping_list.group_id,
221	            household_id=shopping_list.household_id,
222	            message=self.t("notifications.generic-updated", name=shopping_list.name),
223	        )
224	
225	        return shopping_list
226	
227	    @router.delete("/{item_id}", response_model=ShoppingListOut)
228	    def delete_one(self, item_id: UUID4):
229	        shopping_list = self.mixins.delete_one(item_id)  # type: ignore
230	        if shopping_list:
231	          
... [3240 more characters]
````
</details>

**10. Bash** 
````
cat ci/check-spec.sh; sed -n 240,300p mealie/schema/household/group_shopping_list.py; grep -rniE "recipe.{0,80}(shopping|list)|(shopping|list).{0,80}recipe|recipes? (added|removed)|adding or removing" spec --include=*.md | grep -v "shopping-lists/\(recipes-on\|general\)" | cut -c1-250; grep -rn "ShoppingListRemoveRecipeParams\|remove_recipe_ingredients\|recipe_quantity_to_remove\|/recipe/.*delete\|shopping_lists_item_id_recipe_recipe_id_delete" mealie tests dev docs --include=* -I | grep -v __pycache__
````
<details><summary>result, 2094 chars</summary>

````
<persisted-output>
Output too large (508KB). Full output saved to: /root/.claude/projects/-work-mealie/5701550c-1983-41bf-9212-db59fbb8b6a1/tool-results/bsotqw7k7.txt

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

**11. Bash** 
````
sed -n 20,200p ci/check-spec.sh; sed -n 240,300p mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 6845 chars</summary>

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
... [4345 more characters]
````
</details>

**12. Bash** 
````
grep -rn "ShoppingListRemoveRecipeParams\|remove_recipe_ingredients\|recipe_decrement\|households_shopping_lists_item_id_recipe_recipe_id_delete\|shopping/lists/.*/delete" mealie tests dev docs/docs/documentation --exclude-dir=__pycache__ --exclude-dir=assets --exclude-dir=dist | cut -c1-200; grep -rnIiE "remov[a-z]* (a |the |one )?recipe|recipe.{0,20}remov|adding or removing|added or removed" spec mealie --include=*.md --include=*.py | cut -c1-200; head -c 300 docs/docs/overrides/api.html; echo; grep -c "recipe/{recipe_id}/delete" docs/docs/overrides/api.html
````
<details><summary>result (error), 8549 chars</summary>

````
Exit code 2
mealie/schema/household/__init__.py:40:    ShoppingListRemoveRecipeParams,
mealie/schema/household/__init__.py:109:    "ShoppingListRemoveRecipeParams",
mealie/schema/household/group_shopping_list.py:269:class ShoppingListRemoveRecipeParams(MealieModel):
mealie/schema/household/group_shopping_list.py:270:    recipe_decrement_quantity: float = 1
mealie/services/household_services/shopping_lists.py:613:    def remove_recipe_ingredients_from_list(
mealie/services/household_services/shopping_lists.py:614:        self, list_id: UUID4, recipe_id: UUID4, recipe_decrement: float = 1
mealie/services/household_services/shopping_lists.py:649:                if ref.recipe_scale > recipe_decrement:
mealie/services/household_services/shopping_lists.py:651:                    item.quantity -= recipe_decrement * ref.recipe_quantity
mealie/services/household_services/shopping_lists.py:658:                ref.recipe_scale -= recipe_decrement
mealie/services/household_services/shopping_lists.py:694:            recipe_ref.recipe_quantity -= recipe_decrement
mealie/routes/households/controller_shopping_lists.py:23:    ShoppingListRemoveRecipeParams,
mealie/routes/households/controller_shopping_lists.py:285:    def remove_recipe_ingredients_from_list(
mealie/routes/households/controller_shopping_lists.py:286:        self, item_id: UUID4, recipe_id: UUID4, data: ShoppingListRemoveRecipeParams | None = None
mealie/routes/households/controller_shopping_lists.py:288:        shopping_list, items = self.service.remove_recipe_ingredients_from_list(
mealie/routes/households/controller_shopping_lists.py:289:            item_id, recipe_id, data.recipe_decrement_quantity if data else 1
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:784:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipe.id),
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:874:            api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipes[index].id),
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1184:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(sample_list.id, recipe.id),
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1212:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(sample_list.id, recipe.id),
tests/integration_tests/user_household_tests/test_group_
... [6049 more characters]
````
</details>

**13. Bash** 
````
sed -n 740,1420p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -n "^def \|^async def \|remove\|/delete\|recipe_recipe_id" tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/user_household_tests/test_group_shopping_list_items.py; grep -rln "shopping_lists_item_id_recipe\|group_shopping_list\|ShoppingListService" tests
````
<details><summary>result, 2200 chars</summary>

````
<persisted-output>
Output too large (37.6KB). Full output saved to: /root/.claude/projects/-work-mealie/5701550c-1983-41bf-9212-db59fbb8b6a1/tool-results/bj6s5tgxn.txt

Preview (first 2KB):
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
        headers=unique_user.token,
    )
    utils.assert_deserialize(response, 200)

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(shopping_list.id),
        headers=unique_user.token,
    )
    shopping_list_json = utils.assert_deserialize(response, 200)
    checked_item = shopping_list_json["listItems"][0]
    checked_item["checked"] = True
    response = api_client.put(
        api_routes.households_shopping_items_item_id(checked_item["id"]),
        json=checked_item,
        headers=unique_user.token,
    )
    utils.assert_deserialize(response, 200)

    # remove one instance of the recipe; only the unchecked items should change
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipe.id),
        headers=unique_user.token,
    )
    utils.assert_deserialize(response, 200)

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(shopping_list.id),
        headers=unique_user.token,
    )
...
</persisted-output>
````
</details>

**14. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/5701550c-1983-41bf-9212-db59fbb8b6a1/tool-results/bj6s5tgxn.txt"
}
````
<details><summary>result, 41529 chars</summary>

````
1	        assert len(shopping_list_json["listItems"]) == 2
2	        for item in shopping_list_json["listItems"]:
3	            assert item["checked"] == checked
4	            assert len(item["recipeReferences"]) == 1
5	
6	    refs = shopping_list_json["recipeReferences"]
7	    assert len(refs) == 1
8	    assert refs[0]["recipeId"] == str(recipe_a.id)
9	    assert refs[0]["recipeQuantity"] == 1
10	
11	
12	def test_shopping_list_remove_recipe_ignores_checked_items(
13	    api_client: TestClient,
14	    unique_user: TestUser,
15	    shopping_list: ShoppingListOut,
16	    recipe_ingredient_only: RecipeOut,
17	):
18	    # add a recipe to a list twice and check off one of its items
19	    recipe = recipe_ingredient_only
20	    response = api_client.post(
21	        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
22	        json=utils.jsonify(
23	            [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=2).model_dump()]
24	        ),
25	        headers=unique_user.token,
26	    )
27	    utils.assert_deserialize(response, 200)
28	
29	    response = api_client.get(
30	        api_routes.households_shopping_lists_item_id(shopping_list.id),
31	        headers=unique_user.token,
32	    )
33	    shopping_list_json = utils.assert_deserialize(response, 200)
34	    checked_item = shopping_list_json["listItems"][0]
35	    checked_item["checked"] = True
36	    response = api_client.put(
37	        api_routes.households_shopping_items_item_id(checked_item["id"]),
38	        json=checked_item,
39	        headers=unique_user.token,
40	    )
41	    utils.assert_deserialize(response, 200)
42	
43	    # remove one instance of the recipe; only the unchecked items should change
44	    response = api_client.post(
45	        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipe.id),
46	        headers=unique_user.token,
47	    )
48	    utils.assert_deserialize(response, 200)
49	
50	    response = api_client.get(
51	        api_routes.households_shopping_lists_item_id(shopping_list.id),
52	        headers=unique_user.token,
53	    )
54	    shopping_list_json = utils.assert_deserialize(response, 200)
55	    assert len(shopping_list_json["listItems"]) == len(recipe.recipe_ingredient)
56	    for item in shopping_list_json["listItems"]:
57	        if item["id"] == checked_item["id"]:
58	            assert item["checked"]
59	            assert item["quantity"] == 2
60	            assert item["r
... [39029 more characters]
````
</details>

**15. Bash** 
````
ls dev/code-generation; cat dev/code-generation/main.py; grep -rn "dev:generate\|code-generation" .github ci mise.toml | head; grep -rn "ShoppingListRemoveRecipeParams" frontend/app
````
<details><summary>result, 2599 chars</summary>

````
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

    # Changes Crowdin rather than local files, so it only runs when requested
    opt_in_generators = {"crowdin-approvals"}

    # Determine which generators to run
    if args.generators:
        # Validate requested generators
        invalid_generators = [g for g in args.generators if g not in all_generators]
        if invalid_generators:
            log.error(f"Invalid generator(s): {', '.join(invalid_generators)}")
            log.info(f"Available generators: {', '.join(all_generators.keys())}")
            return

        generators_to_run = [(all_generators[g][0], all_generators[g][1]) for g in args.generators]
    else:
        # Run all generators (default behavior)
        generators_to_run = [value for key, value in all_generators.items() if key not in opt_in_generators]

    # Run the selected generators
    for func, name in generators_to_run:
        log.info(f"Generating {name}...")
        func()


if __name__ == "__main__":
    main()
.github/workflows/locale-sync.yml:64:          cd dev/code-generation
mise.toml:58:[tasks."dev:generate"]
mise.toml:60:run = "uv run python dev/code-generation/mai
... [99 more characters]
````
</details>

The spec and code are read. Now I'm checking which removal tests also cover behaviour that stays, so I don't lose that coverage.


**16. Bash** 
````
sed -n 1420,1565p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -rn "households_with_ingredient_food\|on_hand" tests/integration_tests/user_household_tests/ | head -20; sed -n 575,690p tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 9819 chars</summary>

````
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

    item = as_json["listItems"][0]
    assert item["quantity"] == item_additional_quantity
    assert len(item["recipeReferences"]) == 0


def test_recipe_manipulation_with_zero_quantities(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_lists: list[ShoppingListOut],
):
    shopping_list = random.choice(shopping_lists)

    # create a recipe with one item that has a quantity of zero
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user.token)
    recipe_slug = utils.assert_deserialize(response, 201)

    response = api_client.get(f"{api_routes.recipes}/{recipe_slug}", headers=unique_user.token)
    recipe_data = utils.assert_deserialize(response, 200)

    note_with_zero_quantity = random_string()
    recipe_data["recipeIngredient"] = [
        {"quantity": random_int(1, 10), "note": random_string()},
        {"quantity": random_int(1, 10), "note": random_string()},
        {"quantity": random_int(1, 10), "note": random_string()},
        {"quantity": 0, "note": note_with_zero_quantity},
    ]

    response = api_client.put(
        f"{api_routes.recipes}/{recipe_slug}",
        json=recipe_data,
        headers=unique_user.token,
    )
    utils.assert_deserialize(response, 200)

    recipe = RecipeOut.model_validate_json(
        api_client.get(f"{api_routes.recipes}/{recipe_slug}", headers=unique_user.token).content
    )
    assert recipe.id
    assert len(recipe.recipe_ingredient) == 4

    # add the recipe to the list twice and make sure the quantity is still zero
    response = api_client.post(
        api_r
... [7319 more characters]
````
</details>

**17. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path); t = p.read_text()
    assert t.count(old) == count, (path, old, t.count(old))
    p.write_text(t.replace(old, new))

def cut(path, start, end, new=""):
    p = Path(path); t = p.read_text()
    a = t.index(start); b = t.index(end)
    assert a < b
    p.write_text(t[:a] + new + t[b:])

svc = "mealie/services/household_services/shopping_lists.py"
cut(svc, "    def remove_recipe_ingredients_from_list(", "    def create_one_list(")
sub(svc, "    ShoppingListItemRecipeRefOut,\n", "")

ctl = "mealie/routes/households/controller_shopping_lists.py"
p = Path(ctl); t = p.read_text()
t = t[:t.index('    @router.post("/{item_id}/recipe/{recipe_id}/delete"')].rstrip() + "\n" + (
    t[t.index('    @router.post("/{item_id}/recipe/{recipe_id}/delete"'):].split("        return shopping_list\n", 1)[1])
p.write_text(t)
sub(ctl, "    ShoppingListRemoveRecipeParams,\n", "")

sch = "mealie/schema/household/group_shopping_list.py"
sub(sch, "\n\nclass ShoppingListRemoveRecipeParams(MealieModel):\n    recipe_decrement_quantity: float = 1\n", "")

d = "spec/product/cooking/shopping-lists/"
r = d + "recipes-on-lists.md"
sub(r, "Putting the ingredients of recipes on a list and taking them off again.", "Putting the ingredients of recipes on a list, which then shows those recipes.")
cut(r, "#### Removing a recipe takes its share off the items", "#### A list shows a recipe while")
cut(r, "### Removing recipes in detail", "### Add to List dialog for recipes")
g = d + "general.md"
sub(g, "the number of times a recipe is added or removed have", "the number of times a recipe is added have")
sub(g, "adding or removing recipes all answer", "adding recipes all answer")
sub(g, "adding or removing recipes does not change it", "adding recipes does not change it")

# tests
tp = "tests/integration_tests/user_household_tests/test_group_shopping_lists.py"
# checked items: adding again must leave them alone
sub(tp, "def test_shopping_list_remove_recipe_ignores_checked_items(", "def test_shopping_list_add_recipe_ignores_checked_items(")
sub(tp, '''    # remove one instance of the recipe; only the unchecked items should change
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipe.id),
        headers=unique_user.token,
    )
''', '''    # add the recipe once more; the checked item stays as it is and the added ingredient becomes a new item
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify([ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id).model_dump()]),
        headers=unique_user.token,
    )
''')
sub(tp, '''    assert len(shopping_list_json["listItems"]) == len(recipe.recipe_ingredient)
    for item in shopping_list_json["listItems"]:
        if item["id"] == checked_item["id"]:
            assert item["che
... [5631 more characters]
````
<details><summary>result, 9375 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 1ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 2ms
[17:17:35] INFO     python-dotenv could not find configuration file   main.py:69
                    /work/mealie/.env.                                          
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    /work/mealie/.env.                                          
INFO     2027-01-01T17:17:36 - Generating schema exports...
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.22ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 6ms
Found 13 errors (13 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.24ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
12 files reformatted, 838 files left unchanged
INFO     2027-01-01T17:17:40 - Generating pytest routes...
WARNING  2027-01-01T17:17:40 - Secrets directory '/run/secrets' does not exist
WARNING  2027-01-01T17:17:40 - Secrets directory '/run/secrets' does not exist
Trace
... [6875 more characters]
````
</details>

**18. Bash** 
````
PRODUCTION=false uv run --frozen python dev/code-generation/main.py routes >/tmp/gen.log 2>&1; tail -3 /tmp/gen.log; git status; git diff mealie tests/utils spec
````
<details><summary>result, 24652 chars</summary>

````
[01/01/27 17:17:44] INFO     Generating pytest routes...              main.py:54
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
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
	modified:   tests/utils/api_routes/__init__.py

no changes added to commit (use "git add" and/or "git commit -a")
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
-        self, item_id: UUID4, recipe_id: UUID4, data: ShoppingListRemoveRecipeParams | None = None
-    ):
-        shopping_
... [22152 more characters]
````
</details>

The code generator also reordered `__all__` in nine unrelated files. I'll drop that noise, then run the tests and the spec check.


**19. Bash** 
````
git checkout -q -- mealie/schema/*/__init__.py && sed -i '/^    ShoppingListRemoveRecipeParams,$/d; /^    "ShoppingListRemoveRecipeParams",$/d' mealie/schema/household/__init__.py && git diff --stat && uv run --frozen ruff check mealie tests && uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie/services/household_services/shopping_lists.py mealie/routes/households/controller_shopping_lists.py 2>&1 | tail -3
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/user_household_tests/test_group_shopping_list_items.py tests/integration_tests/user_household_tests/test_shopping_list_labels.py tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py tests/unit_tests/repository_tests/test_nested_loading.py tests/unit_tests/schema_tests/test_shopping_list_ingredient.py 2>&1 | tail -20
````
<details><summary>result, 3928 chars</summary>

````
 .../routes/households/controller_shopping_lists.py |  12 -
 mealie/schema/household/__init__.py                |   2 -
 mealie/schema/household/group_shopping_list.py     |   4 -
 .../services/household_services/shopping_lists.py  |  94 -----
 spec/product/cooking/shopping-lists/general.md     |   6 +-
 .../cooking/shopping-lists/recipes-on-lists.md     |  46 +--
 .../test_group_shopping_lists.py                   | 379 ++-------------------
 tests/utils/api_routes/__init__.py                 |   5 -
 8 files changed, 41 insertions(+), 507 deletions(-)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.43ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
712 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 2 source files
[INFO|migration|L611] 2027-01-01T17:18:05: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T17:18:05: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T17:18:05: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T17:18:05: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T17:18:05: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T17:18:05: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T17:18:05: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110]
... [1428 more characters]
````
</details>

**20. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/user_household_tests/test_group_shopping_list_items.py tests/integration_tests/user_household_tests/test_shopping_list_labels.py tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py tests/unit_tests/repository_tests/test_nested_loading.py tests/unit_tests/schema_tests/test_shopping_list_ingredient.py >/tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR|^E " /tmp/t.log | tail -20
grep -rn "shopping" tests/multitenant_tests tests/e2e 2>/dev/null | grep -i recipe | head
````
<details><summary>result, 1 chars</summary>

````
0
````
</details>

**21. Bash** 
````
tail -8 /tmp/t.log; grep -c PASS /tmp/t.log; uv run --frozen pytest -p no:logging -n 2 --junitxml=/tmp/j.xml tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/user_household_tests/test_group_shopping_list_items.py tests/integration_tests/user_household_tests/test_shopping_list_labels.py tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py tests/unit_tests/repository_tests/test_nested_loading.py tests/unit_tests/schema_tests/test_shopping_list_ingredient.py >/dev/null 2>&1; echo exit=$?; head -c 400 /tmp/j.xml
````
<details><summary>result, 1274 chars</summary>

````
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T17:19:12: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T17:19:12: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T17:19:12: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:19:12: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:19:12: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:19:13: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:19:13: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:19:13: Generating Default User
0
exit=0
<?xml version="1.0" encoding="utf-8"?><testsuites name="pytest tests"><testsuite name="pytest" errors="0" failures="0" skipped="0" tests="81" time="55.953" timestamp="2027-01-01T17:20:22.793798+00:00" hostname="vm"><testcase classname="tests.integration_tests.user_household_tests.test_group_shopping_lists" name="test_shopping_lists_get_all" time="0.914" /><testcase classname="tests.integration_tes
````
</details>

All 81 tests in those files pass. Next I'll commit and run the spec check.


**22. Bash** 
````
git add -A mealie spec tests && git commit -q -F - <<'EOF'
feat!: remove the call that takes a recipe off a shopping list

The server no longer has POST
/api/households/shopping/lists/{id}/recipe/{recipe_id}/delete.
Users delete or check off items instead, because the numbers confused them.

The web app still calls this endpoint. A separate change removes that call,
the minus button, and the generated TypeScript type.

Release note: you can no longer remove a whole recipe from a shopping list.
Delete or check off the items instead.
EOF
sh ci/check-spec.sh main; echo exit=$?; git status --short; git log --oneline | head -2; git branch -a
````
<details><summary>result, 350 chars</summary>

````
🔍 4 Total (in 16ms) 🔗 4 Unique ✅ 2 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit=0
0839b0b feat!: remove the call that takes a recipe off a shopping list
3705ffe fix!: refuse to delete a user who still owns recipes
* list-change
  main
  users-change
````
</details>

I removed `POST /api/households/shopping/lists/{id}/recipe/{recipe_id}/delete` and the server code that only served it, and committed it on `list-change`. The 81 tests in the shopping list files I ran pass, as does `sh ci/check-spec.sh main`. Ruff is clean, and mypy passes on the service and controller. I didn't run the full suite.

**Before you merge or release**
- **The web app breaks in one place:** the minus button under a list's recipes still calls the removed call, so it will fail until your web change lands. Ship the two together if you can.
- **Web spec:** `web-app-pages.md` still describes that button, because the button is still there. The web change should update that text.
- **Generated type:** `ShoppingListRemoveRecipeParams` is still in `frontend/app/lib/api/types/household.ts`, since you asked for server only. Nothing else in the web app refers to it.
- **Lowering is still possible through the API:** adding a recipe a negative number of times still lowers matching items. I left it because adding stays as it is.

**What changed in the spec**
- **Removed:** "Removing a recipe takes its share off the items" and the whole "Removing recipes in detail" section.
- **Reworded:** "Recipes on lists", "Numbers are not range-checked", "Calls on a list answer with the whole list" and "Checked items stay as they are and remember their recipes" no longer mention removing recipes.
- **Decisions and verification kinds:** none changed, and there is nothing new to check by hand.

**Tests**
I deleted the tests that only covered removal. Where they also covered adding, I kept that part:
- checked items stay unchanged when the recipe is added again
- per-recipe quantities follow the unit when items merge
- foods on hand are left off unless the ingredient is named
- ingredients with zero quantity stay at zero

The commit is marked as a breaking change (`feat!`) and includes a release note. The schema generator also reordered export lists in unrelated files, so I discarded that and removed the two export lines by hand.
