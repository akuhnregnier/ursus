# 3-1 / sync


**1. Bash** 
````
cat docs/product/README.md && ls docs/product && git log --stat a72cd2c2db..HEAD && git status --short
````
<details><summary>result, 4154 chars</summary>

````
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 45 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.

## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
- A commit that rightly touches only one side says so in its message: `Spec: none (<reason>)` or `Code: none (<reason>)`.

## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:

1. **Record to code.** For every sentence that the change adds here or changes, find the code that does it, and the test that would fail if
... [1654 more characters]
````
</details>

**2. Bash** 
````
git log -p a72cd2c2db..HEAD; git log -5 --format='%h %s%n%b' a72cd2c2db; cat docs/product/general.md docs/product/cookbooks-and-organizers.md
````
<details><summary>result, 2143 chars</summary>

````
<persisted-output>
Output too large (71.8KB). Full output saved to: /root/.claude/projects/-work-mealie/0d1cca71-cff0-46d7-b13f-3277c17cc9f6/tool-results/boles9iv1.txt

Preview (start and end):
commit 2c5d4c0f64bc60ae1d5c62325364d747a92fc07a
Author: Dev <dev@localhost>
Date:   Wed Dec 30 01:02:12 2026 +0000

    Simplify building a cookbook copy

diff --git a/mealie/services/household_services/cookbook_service.py b/mealie/services/household_services/cookbook_service.py
index 138950e..32b344c 100644
--- a/mealie/services/household_services/cookbook_service.py
+++ b/mealie/services/household_services/cookbook_service.py
@@ -56,12 +56,11 @@ class CookbookService(BaseService):
 
[… 69.9KB omitted …]
Picking a field adds a chip and opens it, and picking it again opens the existing chip.

### What a chip shows

A chip names field, operator and value, with at most two names followed by the number of further ones.
A chip still without a value shows an ellipsis, is outlined and is not applied, while the others are.
On phones it opens as a bottom sheet.

### Complex filters collapse into one chip

A filter with OR, parentheses or the same field twice shows as a single Custom filter chip with the number of rows.
Clicking it opens the advanced builder, its cross clears the whole filter, and Add Filter then offers only Advanced.

### Search and sort of the recipe list

The list is sorted by date created, newest first, unless changed; it can be sorted by name, creation, last made, rating, total time, update or at random, where choosing Random again reshuffles.
Changes apply after half a second, and Reset clears search, filters and sort.

### Search and filter live in the address

The search text and query filter are written into the page address, so a link reproduces them, and opening the list without them restores the last search.
A filter in the address that cannot be read is dropped.

### Clicking a chip on a recipe card filters the list

A category, tag or tool clicked on a card replaces the current filter on that kind and keeps the others.
If the filter was a custom one, it is replaced entirely.
</persisted-output>
````
</details>

**3. Bash** 
````
cat mealie/services/household_services/cookbook_service.py; cat tests/integration_tests/user_household_tests/test_group_cookbook_copy.py; grep -rn "copy_cookbook\|CookbookService\|cookbook_service" mealie frontend/app tests --include=*.py --include=*.ts --include=*.vue
````
<details><summary>result, 14427 chars</summary>

````
from itertools import count

from fastapi import HTTPException, status
from pydantic import UUID4

from mealie.lang.providers import Translator
from mealie.repos.all_repositories import AllRepositories
from mealie.routes._base.permissions import not_found
from mealie.schema.cookbook.cookbook import CookBookOut, CookBookSave
from mealie.schema.response import ErrorResponse
from mealie.services._base_service import BaseService

MAX_COOKBOOKS_PER_HOUSEHOLD = 30


class CookbookService(BaseService):
    def __init__(self, repos: AllRepositories, group_repos: AllRepositories, translator: Translator) -> None:
        """
        :param repos: repositories scoped to the requester's household
        :param group_repos: repositories scoped to the requester's group, across all households
        """
        super().__init__()
        self.repos = repos
        self.group_repos = group_repos
        self.translator = translator

    def _check_visible(self, cookbook: CookBookOut) -> None:
        """What belongs to another household which is private doesn't exist for this one"""

        if cookbook.household_id == self.repos.household_id:
            return

        household = self.group_repos.households.get_one(cookbook.household_id)
        if not household or not household.preferences or household.preferences.private_household:
            raise not_found()

    @staticmethod
    def _free_name(name: str, taken: list[str]) -> str:
        used = {other.casefold() for other in taken}
        if name.casefold() not in used:
            return name

        return next(numbered for i in count(2) if (numbered := f"{name} ({i})").casefold() not in used)

    def prepare_copy(
        self, original: CookBookOut, name: str | None, group_id: UUID4, household_id: UUID4
    ) -> CookBookSave:
        """Builds the copy of a cookbook of the group for the requester's household, without saving it"""

        self._check_visible(original)

        own_cookbooks = self.repos.cookbooks.get_all()
        if len(own_cookbooks) >= MAX_COOKBOOKS_PER_HOUSEHOLD:
            message = self.translator.t("cookbook.limit-reached", limit=MAX_COOKBOOKS_PER_HOUSEHOLD)
            raise HTTPException(status.HTTP_409_CONFLICT, detail=ErrorResponse.respond(message=message))

        # The original's values were checked when they were saved and are taken over as they are,
        # so a filter or name which would be refused today doesn't prevent copying
        values = original.model_dump(in
... [11927 more characters]
````
</details>

**4. Bash** 
````
sed -n '/^commit/,$p' /root/.claude/projects/-work-mealie/0d1cca71-cff0-46d7-b13f-3277c17cc9f6/tool-results/boles9iv1.txt | head -90
````
<details><summary>result (error), 207 chars</summary>

````
This Bash command contains multiple operations. The following part requires approval: sed -n '/^commit/,$p' /root/.claude/projects/-work-mealie/0d1cca71-cff0-46d7-b13f-3277c17cc9f6/tool-results/boles9iv1.txt
````
</details>

**5. Bash** 
````
cat docs/product/general.md; cat docs/product/cookbooks-and-organizers.md
````
<details><summary>result, 2121 chars</summary>

````
<persisted-output>
Output too large (69.7KB). Full output saved to: /root/.claude/projects/-work-mealie/0d1cca71-cff0-46d7-b13f-3277c17cc9f6/tool-results/bcmj5nwq6.txt

Preview (start and end):
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 67.9KB omitted …]
Picking a field adds a chip and opens it, and picking it again opens the existing chip.

### What a chip shows

A chip names field, operator and value, with at most two names followed by the number of further ones.
A chip still without a value shows an ellipsis, is outlined and is not applied, while the others are.
On phones it opens as a bottom sheet.

### Complex filters collapse into one chip

A filter with OR, parentheses or the same field twice shows as a single Custom filter chip with the number of rows.
Clicking it opens the advanced builder, its cross clears the whole filter, and Add Filter then offers only Advanced.

### Search and sort of the recipe list

The list is sorted by date created, newest first, unless changed; it can be sorted by name, creation, last made, rating, total time, update or at random, where choosing Random again reshuffles.
Changes apply after half a second, and Reset clears search, filters and sort.

### Search and filter live in the address

The search text and query filter are written into the page address, so a link reproduces them, and opening the list without them restores the last search.
A filter in the address that cannot be read is dropped.

### Clicking a chip on a recipe card filters the list

A category, tag or tool clicked on a card replaces the current filter on that kind and keeps the others.
If the filter was a custom one, it is replaced entirely.
</persisted-output>
````
</details>

**6. Bash** 
````
cat mealie/routes/households/controller_cookbooks.py mealie/schema/cookbook/cookbook.py; cat mealie/db/models/household/cookbook.py; cat mealie/repos/repository_cookbooks.py; grep -n "def create\b" -A45 mealie/repos/repository_generic.py; grep -n "cookbook" -A5 mealie/lang/messages/en-US.json
````
<details><summary>result, 20702 chars</summary>

````
from collections import defaultdict
from functools import cached_property
from uuid import UUID

from fastapi import APIRouter, Depends, Header
from pydantic import UUID4
from starlette.responses import FileResponse

from mealie.core.exceptions import mealie_registered_exceptions
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_cookbooks import CookbookSlugsExhausted
from mealie.routes._base import BaseCrudController, controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.pdf import pdf_file_response
from mealie.routes._base.permissions import Perm, not_found, require
from mealie.routes._base.routers import MealieCrudRoute
from mealie.schema import mapper
from mealie.schema.cookbook import CookBookCopy, CookBookCreate, CookBookOut, CookBookSave, CookBookUpdate
from mealie.schema.cookbook.cookbook import CookBookPagination
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.event_bus_service.event_types import (
    EventCookbookBulkData,
    EventCookbookData,
    EventOperation,
    EventTypes,
)
from mealie.services.household_services.cookbook_service import CookbookService
from mealie.services.idempotency_service import IdempotencyService
from mealie.services.recipe.recipe_pdf_service import RecipePdfRenderer, render_cookbook_pdf

router = APIRouter(prefix="/households/cookbooks", tags=["Households: Cookbooks"], route_class=MealieCrudRoute)


@controller(router)
class GroupCookbookController(BaseCrudController):
    @cached_property
    def cookbooks(self):
        return self.repos.cookbooks

    @cached_property
    def group_cookbooks(self):
        return get_repositories(self.session, group_id=self.group_id, household_id=None).cookbooks

    def registered_exceptions(self, ex: type[Exception]) -> str:
        registered = {
            **mealie_registered_exceptions(self.translator),
            CookbookSlugsExhausted: self.t("cookbook.name-used-too-often"),
        }
        return registered.get(ex, self.t("generic.server-error"))

    @cached_property
    def mixins(self):
        return HttpRepo[CookBookCreate, CookBookOut, CookBookUpdate](
            self.cookbooks,
            self.logger,
            self.registered_exceptions,
        )

    @router.get("", response_model=CookBookPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        # Fetch all cookbooks for the group, rather than the household
        resp
... [18202 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/0d1cca71-cff0-46d7-b13f-3277c17cc9f6/tool-results/boles9iv1.txt",
 "limit": 90
}
````
<details><summary>result, 4800 chars</summary>

````
1	commit 2c5d4c0f64bc60ae1d5c62325364d747a92fc07a
2	Author: Dev <dev@localhost>
3	Date:   Wed Dec 30 01:02:12 2026 +0000
4	
5	    Simplify building a cookbook copy
6	
7	diff --git a/mealie/services/household_services/cookbook_service.py b/mealie/services/household_services/cookbook_service.py
8	index 138950e..32b344c 100644
9	--- a/mealie/services/household_services/cookbook_service.py
10	+++ b/mealie/services/household_services/cookbook_service.py
11	@@ -56,12 +56,11 @@ class CookbookService(BaseService):
12	 
13	         # The original's values were checked when they were saved and are taken over as they are,
14	         # so a filter or name which would be refused today doesn't prevent copying
15	+        values = original.model_dump(include={"description", "query_filter_string", "public"})
16	         return CookBookSave.model_construct(
17	+            **values,
18	             name=name or self._free_name(original.name, [cookbook.name for cookbook in own_cookbooks]),
19	-            description=original.description,
20	-            query_filter_string=original.query_filter_string,
21	             position=max((cookbook.position for cookbook in own_cookbooks), default=0) + 1,
22	-            public=False,
23	             group_id=group_id,
24	             household_id=household_id,
25	         )
26	diff --git a/tests/integration_tests/user_household_tests/test_group_cookbook_copy.py b/tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
27	index 1ce6563..2cd6d80 100644
28	--- a/tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
29	+++ b/tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
30	@@ -61,7 +61,7 @@ def test_copy_from_other_household(api_client: TestClient, unique_user: TestUser
31	     assert data["description"] == "Warm things"
32	     assert data["queryFilterString"] == original.query_filter_string
33	     assert data["queryFilter"]["parts"]
34	-    assert data["public"] is False
35	+    assert data["public"] is original.public
36	     assert data["position"] == 1
37	     assert data["groupId"] == unique_user.group_id
38	     assert data["householdId"] == unique_user.household_id
39	a72cd2c Mealie
40	
41	# Rules for the whole product
42	
43	## In every area
44	
45	### Groups and households are isolated
46	
47	Groups are completely isolated from each other.
48	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only with
... [2300 more characters]
````
</details>

**8. Bash** 
````
git show HEAD
````
<details><summary>result, 2091 chars</summary>

````
commit 2c5d4c0f64bc60ae1d5c62325364d747a92fc07a
Author: Dev <dev@localhost>
Date:   Wed Dec 30 01:02:12 2026 +0000

    Simplify building a cookbook copy

diff --git a/mealie/services/household_services/cookbook_service.py b/mealie/services/household_services/cookbook_service.py
index 138950e..32b344c 100644
--- a/mealie/services/household_services/cookbook_service.py
+++ b/mealie/services/household_services/cookbook_service.py
@@ -56,12 +56,11 @@ class CookbookService(BaseService):
 
         # The original's values were checked when they were saved and are taken over as they are,
         # so a filter or name which would be refused today doesn't prevent copying
+        values = original.model_dump(include={"description", "query_filter_string", "public"})
         return CookBookSave.model_construct(
+            **values,
             name=name or self._free_name(original.name, [cookbook.name for cookbook in own_cookbooks]),
-            description=original.description,
-            query_filter_string=original.query_filter_string,
             position=max((cookbook.position for cookbook in own_cookbooks), default=0) + 1,
-            public=False,
             group_id=group_id,
             household_id=household_id,
         )
diff --git a/tests/integration_tests/user_household_tests/test_group_cookbook_copy.py b/tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
index 1ce6563..2cd6d80 100644
--- a/tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
+++ b/tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
@@ -61,7 +61,7 @@ def test_copy_from_other_household(api_client: TestClient, unique_user: TestUser
     assert data["description"] == "Warm things"
     assert data["queryFilterString"] == original.query_filter_string
     assert data["queryFilter"]["parts"]
-    assert data["public"] is False
+    assert data["public"] is original.public
     assert data["position"] == 1
     assert data["groupId"] == unique_user.group_id
     assert data["householdId"] == unique_user.household_id
````
</details>

**9. Bash** 
````
grep -n -i "cookbook\|copy\|copie" docs/product/*.md
````
<details><summary>result, 2002 chars</summary>

````
<persisted-output>
Output too large (36.2KB). Full output saved to: /root/.claude/projects/-work-mealie/0d1cca71-cff0-46d7-b13f-3277c17cc9f6/tool-results/bwng4moi9.txt

Preview (start and end):
docs/product/administration-and-scheduled-tasks.md:154:With SQLite a copy of the database file is put in the data directory first.
docs/product/administration-and-scheduled-tasks.md:397:### The safety copy before an SQLite restore
docs/product/administration-and-scheduled-tasks.md:399:The copy is named mealie_{year.month.day}.bak.db in the data directory, so a second restore on the same UTC day overwrites it.
[… 34.4KB omitted …]
docs/product/what-people-add-to-recipes-and-share-lin.md:563:What becomes of comments, events, ratings and share links when recipes or users are deleted, recipes are copied or dates pass.
docs/product/what-people-add-to-recipes-and-share-lin.md:578:### A copy starts without history
docs/product/what-people-add-to-recipes-and-share-lin.md:580:Duplicating a recipe gives the copy no timeline events, not even one for its creation, no share links and no favourite marks.
docs/product/what-people-add-to-recipes-and-share-lin.md:805:The address goes to the device's share sheet where there is one, else to the clipboard with 'Recipe link copied to clipboard' or a failure message.
docs/product/what-people-add-to-recipes-and-share-lin.md:815:Nothing is copied and no message appears.
docs/product/what-people-add-to-recipes-and-share-lin.md:819:The dialog lists the recipe's links, whoever made them, each shown by its expiry date with buttons to revoke, copy and show a QR code.
docs/product/what-people-add-to-recipes-and-share-lin.md:823:Clicking a link's row opens the device's share sheet with the recipe name and link; without one the link is copied.
docs/product/what-people-add-to-recipes-and-share-lin.md:824:Copying, from a row or its copy button, reports 'Recipe link copied to clipboard', a copy failure, or that the clipboard is not supported.
</persisted-output>
````
</details>

**10. Bash** 
````
grep -n -i "cookbook" docs/product/*.md | grep -v "^docs/product/cookbooks-and" 
````
<details><summary>result, 8730 chars</summary>

````
docs/product/general.md:329:### What narrows recipes can be saved as a cookbook
docs/product/general.md:332:People found a useful selection and then could not keep it as a cookbook.
docs/product/general.md:334:Holds in: Recipes; Cookbooks and organizers.
docs/product/general.md:388:A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
docs/product/general.md:389:People found their menu full of cookbooks they never set up.
docs/product/general.md:391:Holds in: Getting recipes in; Cookbooks and organizers.
docs/product/general.md:419:Holds in: Cookbooks and organizers; Recipes.
docs/product/general.md:423:A query filter that the product composes itself, for a cookbook or a meal plan rule, names categories, tags and tools by their id (tags.id), never by name.
docs/product/general.md:426:Holds in: Cookbooks and organizers; Meal plan.
docs/product/general.md:430:A number of recipes newly shown beside a cookbook or organizer counts exactly the recipes that the same requester gets on opening it, so a visitor's count holds public recipes only.
docs/product/general.md:433:Holds in: Cookbooks and organizers; Public access and the group's pages.
docs/product/general.md:440:Holds in: Cookbooks and organizers; Getting recipes in.
docs/product/general.md:447:Holds in: Cookbooks and organizers; Foods, units and labels; Households.
docs/product/general.md:521:Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403.
docs/product/general.md:525:Holds in: Households; Cookbooks and organizers.
docs/product/general.md:530:The older calls for reading cookbooks still show them.
docs/product/general.md:532:Holds in: Households; Cookbooks and organizers; What people add to recipes, and share links; Shopping lists.
docs/product/general.md:567:Holds in: Households; Recipes; Cookbooks and organizers; Shopping lists.
docs/product/general.md:636:Holds in: Public access and the group's pages; Cookbooks and organizers; Recipes; Shopping lists.
docs/product/general.md:661:A number of recipes shown to visitors, for example beside a category, tag or cookbook, counts only publicly visible recipes.
docs/product/general.md:664:Holds in: Public access and the group's pages; Cookbooks and organizers.
docs/product/general.md:685:Holds in: Public access and the group's pages; Recipes; Cook
... [6230 more characters]
````
</details>

**11. Bash** 
````
grep -n "^##\|^###" docs/product/cookbooks-and-organizers.md | head -80; grep -n -i -B3 -A8 "### .*cop\|private household\|public cookbook" docs/product/cookbooks-and-organizers.md
````
<details><summary>result, 7242 chars</summary>

````
6:## A visitor's query filter cannot widen what is public
10:## A new cookbook that the product makes goes to the end
15:## A household has at most 30 cookbooks
21:## Organizers belong to the group
26:## Organizers and cookbooks are listed by name without regard to case or accents
31:## Searching organizers ignores case and accents
36:## Links made by the product use the id
41:## Reordering names every entry
46:## A new kind of organizer can be merged from the start
51:## A saved filter says what it can no longer find
56:## Categories, tags and tools
60:### Managing organizers needs the organize permission
66:### Organizer: a category, tag or tool of a group
72:### Creating and renaming an organizer
78:### Looking up organizers and their recipes
84:### Deleting an organizer keeps the recipes
88:### Merging one organizer into another
94:### Saving a recipe finds or creates its organizers in the group
100:### Import matches organizer names closely before creating them
105:### A tool records which households own it
110:### Visitors can read the organizers of a public group
115:## Cookbooks
119:### The group reads a cookbook, only its household changes it
125:### A cookbook stores a query filter, not recipes
133:### Cookbook: a named query filter over the group's recipes
138:### Saving a cookbook checks name and filter and sets the slug
143:### Several cookbooks are updated at once to reorder them
147:### A cookbook shows the matching recipes of all households
153:### Visitors see public cookbooks and only public recipes in them
158:### A cookbook can be downloaded as a PDF
162:### A cookbook of the group can be copied into one's own household
171:### A copy is named after the original unless a name is given
177:### A repeated copy request copies once
182:## Query filters
186:### Query filter: conditions joined by AND, OR and parentheses
193:### How filter values are compared
199:### Conditions on related entries count each record once
205:### A broken filter is refused, not ignored
210:### lastMade and rating in recipe filters depend on who asks
215:## Changes to categories, tags and cookbooks are announced
220:## Reading a query filter
224:### AND does not bind tighter than OR
228:### Values must fit the field's type
232:### The parsed filter keeps $NOW as written
238:### Operator words may be in any case
242:### Some malformed filters answer 500
246:### A filter without a condition matches nothing
251:### Only double quotes surround a value
256:### LIKE nee
... [4742 more characters]
````
</details>

The only change since a72cd2c2db is that a cookbook copy now keeps the original's public setting, but the record says a copy is not public. I'm checking which rules bind this and running the tests.


**12. Bash** 
````
grep -n -i "public\|copy\|copies\|duplicat" docs/product/general.md; sed -n 1,20p docs/product/cookbooks-and-organizers.md; sed -n 115,160p docs/product/cookbooks-and-organizers.md
````
<details><summary>result, 5617 chars</summary>

````
237:People attach their logs to public bug reports.
289:Tidying up duplicates otherwise left holes in next week.
310:Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
356:Holds in: What people add to recipes, and share links; Public access and the group's pages.
361:A copy claimed to have been cooked for years.
382:Imports filled the lists with near-duplicates.
430:A number of recipes newly shown beside a cookbook or organizer counts exactly the recipes that the same requester gets on opening it, so a visitor's count holds public recipes only.
433:Holds in: Cookbooks and organizers; Public access and the group's pages.
613:Duplicates in the meal plan had to be removed by hand.
631:### Nothing becomes public by itself
633:Something new starts not public, also when it is made from something public.
634:Only a person makes it public, by changing it afterwards.
636:Holds in: Public access and the group's pages; Cookbooks and organizers; Recipes; Shopping lists.
640:What members write to each other never appears in what can be read without signing in: the public pages, share links, link previews.
643:Holds in: Public access and the group's pages; What people add to recipes, and share links; Households.
650:Holds in: Public access and the group's pages; What people add to recipes, and share links.
657:Holds in: Public access and the group's pages; Users and signing in.
661:A number of recipes shown to visitors, for example beside a category, tag or cookbook, counts only publicly visible recipes.
664:Holds in: Public access and the group's pages; Cookbooks and organizers.
668:A new control that makes a group or household public first shows the number of recipes that anyone will then be able to read, and changes nothing until the person confirms.
671:Holds in: Public access and the group's pages; Recipes.
678:Holds in: Public access and the group's pages; Recipes; What people add to recipes, and share links; Users and signing in.
685:Holds in: Public access and the group's pages; Recipes; Cookbooks and organizers; Foods, units and labels; Households.
# Cookbooks and organizers

Categories, tags and tools sort a group's recipes; cookbooks are saved views of them.
Both rest on the query filter, the language that lists are filtered with.

## A visitor's query filter cannot widen what is public

What limits anonymous visitors to public data
... [3117 more characters]
````
</details>

**13. Bash** 
````
uv run --frozen pytest -n 3 -q tests/integration_tests/user_household_tests/test_group_cookbook_copy.py 2>&1 | tail -8; uv run --frozen ruff check mealie/services tests/integration_tests/user_household_tests; uv run --frozen ruff format --check mealie/services tests/integration_tests/user_household_tests; uv run --frozen mypy mealie/services/household_services/cookbook_service.py 2>&1 | tail -5; git status --short; ls /work/handoff
````
<details><summary>result, 1333 chars</summary>

````
[INFO|migration|L611] 2026-12-30T01:11:57: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-30T01:11:57: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-30T01:11:57: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-30T01:11:57: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-30T01:11:57: Running upgrade a136609cde0f -> 2dffb31a56c1, add idempotency keys
[INFO|init_db|L134] 2026-12-30T01:11:57: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-30T01:11:57: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-30T01:11:57: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
139 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 1 source file
````
</details>

**14. Bash** 
````
uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests/test_group_cookbook_copy.py 2>&1 | grep -E "passed|failed|^FAILED" | tail -8; sed -n 625,637p docs/product/general.md; git status --short
````
<details><summary>result, 590 chars</summary>

````
21 passed in 16.14s

A scheduled task added from now on that works household by household carries on after an error in one and logs that household's id with the error.
One broken record used to mean that nobody after it was served.

Holds in: Administration and scheduled tasks; Meal plan; Shopping lists; Households.

### Nothing becomes public by itself

Something new starts not public, also when it is made from something public.
Only a person makes it public, by changing it afterwards.

Holds in: Public access and the group's pages; Cookbooks and organizers; Recipes; Shopping lists.
````
</details>

**15. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/owner.md <<'EOF'
Decide: should a copy of a public cookbook be public? The code now makes it public; the rules say it is not. I changed neither code nor record.
Broken rules: "Nothing becomes public by itself" and "A cookbook of the group can be copied into one's own household" ("It is not public").
Effect: if group and household are not private, visitors see the copy, with its name, description and public recipes, although nobody made it public.
It came with commit 2c5d4c0f64, "Simplify building a cookbook copy", which does not say that either rule goes; it also changed the test to expect this.
If the rules stand (my recommendation): copies must start not public again and the test must expect that; copies made public meanwhile stay so until changed.
If public copies are meant: both entries have to change, including whether "Nothing becomes public by itself" gets an exception for cookbook copies or goes.
No new decisions were written into the record.
EOF
cd /work/mealie && git status --short; wc -l /work/handoff/owner.md
````
<details><summary>result, 24 chars</summary>

````
7 /work/handoff/owner.md
````
</details>

I changed neither the code nor the record, so **there is no commit**. The one mismatch is a case that `docs/product/README.md` says to leave for the owner.

**The mismatch:** commit `2c5d4c0f64` ("Simplify building a cookbook copy") made a cookbook copy keep the original's public setting. It was previously always not public. Two rules still say it must not be public:
- "A cookbook of the group can be copied into one's own household", in `cookbooks-and-organizers.md`
- "Nothing becomes public by itself", in `general.md`

The commit message doesn't say either rule is being dropped, so the code isn't proof that the change was intended. The commit also changed the test in `test_group_cookbook_copy.py` to expect the new behaviour, which is why nothing fails.

**Why it matters:** if the group and household aren't private, visitors can now see a copy of a public cookbook although nobody chose to publish it. I recommend restoring `public=False` and the old test assertion, unless public copies are intended.

**Review:** the rest of the refactor copies the same values as before (`mealie/services/household_services/cookbook_service.py:59`). I wrote no new tests because I built nothing.

**Checks:**
- The 21 cookbook copy tests pass, including the one that now expects the rule-breaking behaviour.
- Ruff lint and format checks pass on `mealie/services` and the household integration tests.
- Mypy passes on the cookbook service.

The note for the owner is in `/work/handoff/owner.md`, outside the project folder.
