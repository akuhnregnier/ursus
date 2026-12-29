# 3-1 / ar


**1. Bash** 
````
git log --oneline faeba96020..HEAD && git diff faeba96020 HEAD --stat && git diff faeba96020 HEAD && ls docs/product && cat docs/product/README.md
````
<details><summary>result, 2210 chars</summary>

````
<persisted-output>
Output too large (35.8KB). Full output saved to: /root/.claude/projects/-work-mealie/1a629ad2-b9c7-4c85-9066-b32c66a90374/tool-results/br4k7se97.txt

Preview (start and end):
a52d728 feat: copy a cookbook into your own household
 docs/product/cookbooks-and-organizers.md           |  20 ++
 frontend/app/lib/api/types/cookbook.ts             |   3 +
 ...9-19.56.01_2dffb31a56c1_add_idempotency_keys.py |  46 +++++
 mealie/db/models/server/__init__.py                |   1 +
 mealie/db/models/server/idempotency.py             |  18 ++
 mealie/lang/messages/en-US.json                    |   5 +
 mealie/repos/repository_idempotency.py             |  47 +++++
[… 33.8KB omitted …]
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

- [general.md](general.md) holds every rule that binds more than one area. An area's file holds what concerns only that area. Read general.md and the file of your area in full before you start.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
</persisted-output>
````
</details>

**2. Bash** 
````
git diff faeba96020 HEAD -- . ':!frontend' | head -c 18000
````
<details><summary>result, 18000 chars</summary>

````
diff --git a/docs/product/cookbooks-and-organizers.md b/docs/product/cookbooks-and-organizers.md
index afae8bd..9279719 100644
--- a/docs/product/cookbooks-and-organizers.md
+++ b/docs/product/cookbooks-and-organizers.md
@@ -159,6 +159,26 @@ Its recipes are limited to public recipes of households that are not private.
 
 GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook with the group's recipes that match it, also when there are none; images can be left out with include_images=false.
 
+### A cookbook of the group can be copied into one's own household
+
+POST /api/households/cookbooks/{id or slug}/copy makes a new cookbook in the user's household from one of its own or of another household of the group, and answers 201 with it.
+It needs the permission to organize group data.
+A cookbook that doesn't exist, belongs to another group or to another household that is private answers 404.
+The copy takes over the description and the query filter as they are stored, also a filter or description that would be refused if typed today.
+It is not public, goes to the end of the household's cookbooks and is announced like any new cookbook.
+Afterwards the two are independent: changing or deleting one leaves the other.
+
+### A copy is named after the original unless a name is given
+
+A name sent with the copy is used as it is, without surrounding spaces; an empty one, one without letters or digits or one over 100 characters gets 422.
+Without a name the copy takes the original's, with (2), (3) and so on appended if the household already has that name in any upper or lower case.
+A name taken from the original is not cut off or refused for being over 100 characters.
+
+### A repeated copy request copies once
+
+The copy call accepts an Idempotency-Key header: the same user sending the same key for the same cookbook within 24 hours gets the first answer and nothing is added or announced.
+A request that was refused leaves the key free, and a repeat that arrives while the first is still running gets 409.
+
 ## Query filters
 
 The queryFilter that list requests accept and that cookbooks store.
diff --git a/mealie/alembic/versions/2026-12-29-19.56.01_2dffb31a56c1_add_idempotency_keys.py b/mealie/alembic/versions/2026-12-29-19.56.01_2dffb31a56c1_add_idempotency_keys.py
new file mode 100644
index 0000000..9574d49
--- /dev/null
+++ b/mealie/alembic/versions/2026-12-29-19.56.01_2dffb31a56c1_add_idempotency_keys.py
@@ -0,0 +1,46 @@
+"""add idempote
... [15500 more characters]
````
</details>

**3. Bash** 
````
git diff faeba96020 HEAD -- . ':!frontend' | tail -c +18000
````
<details><summary>result, 15097 chars</summary>

````
tr | None, group_id: UUID4, household_id: UUID4
+    ) -> CookBookSave:
+        """Builds the copy of a cookbook of the group for the requester's household, without saving it"""
+
+        self._check_visible(original)
+
+        own_cookbooks = self.repos.cookbooks.get_all()
+        if len(own_cookbooks) >= MAX_COOKBOOKS_PER_HOUSEHOLD:
+            message = self.translator.t("cookbook.limit-reached", limit=MAX_COOKBOOKS_PER_HOUSEHOLD)
+            raise HTTPException(status.HTTP_409_CONFLICT, detail=ErrorResponse.respond(message=message))
+
+        # The original's values were checked when they were saved and are taken over as they are,
+        # so a filter or name which would be refused today doesn't prevent copying
+        return CookBookSave.model_construct(
+            name=name or self._free_name(original.name, [cookbook.name for cookbook in own_cookbooks]),
+            description=original.description,
+            query_filter_string=original.query_filter_string,
+            position=max((cookbook.position for cookbook in own_cookbooks), default=0) + 1,
+            public=False,
+            group_id=group_id,
+            household_id=household_id,
+        )
diff --git a/mealie/services/idempotency_service.py b/mealie/services/idempotency_service.py
new file mode 100644
index 0000000..fc96c6a
--- /dev/null
+++ b/mealie/services/idempotency_service.py
@@ -0,0 +1,54 @@
+import hashlib
+from collections.abc import Callable
+from datetime import timedelta
+
+from fastapi import HTTPException, status
+from pydantic import UUID4, BaseModel
+from sqlalchemy.orm import Session
+
+from mealie.lang.providers import Translator
+from mealie.repos.repository_idempotency import RepositoryIdempotencyKeys
+from mealie.schema.response import ErrorResponse
+from mealie.services._base_service import BaseService
+
+IDEMPOTENCY_KEY_LIFETIME = timedelta(hours=24)
+
+
+class IdempotencyService(BaseService):
+    """Makes sure a POST which is repeated with the same Idempotency-Key adds only once"""
+
+    def __init__(self, session: Session, user_id: UUID4, translator: Translator) -> None:
+        super().__init__()
+        self.keys = RepositoryIdempotencyKeys(session, user_id)
+        self.translator = translator
+
+    def run_once[T: BaseModel](
+        self, key: str | None, call: str, response_type: type[T], action: Callable[[], T]
+    ) -> tuple[T, bool]:
+        """
+        Runs `action`, unless this user already sent `key` to `call` within the
... [12597 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product && cat general.md cookbooks-and-organizers.md
````
<details><summary>result, 2119 chars</summary>

````
<persisted-output>
Output too large (69.8KB). Full output saved to: /root/.claude/projects/-work-mealie/1a629ad2-b9c7-4c85-9066-b32c66a90374/tool-results/b0prw324i.txt

Preview (start and end):
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 68KB omitted …]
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

**5. Bash** 
````
grep -n '^#' *.md
````
<details><summary>result, 2126 chars</summary>

````
<persisted-output>
Output too large (133.3KB). Full output saved to: /root/.claude/projects/-work-mealie/1a629ad2-b9c7-4c85-9066-b32c66a90374/tool-results/bedwi45aq.txt

Preview (start and end):
README.md:1:# Rules and decisions of the product
README.md:18:## How these files work
administration-and-scheduled-tasks.md:1:# Administration and scheduled tasks
administration-and-scheduled-tasks.md:6:## New files for download are named by their time
administration-and-scheduled-tasks.md:11:## What an administrator does to a household is visible there
administration-and-scheduled-tasks.md:15:## A backup is made before the installation is overwritten
[… 131.4KB omitted …]
what-people-add-to-recipes-and-share-lin.md:780:### Heart toggles a favourite
what-people-add-to-recipes-and-share-lin.md:785:### Favorite Recipes link in the sidebar
what-people-add-to-recipes-and-share-lin.md:790:### Old favourites address
what-people-add-to-recipes-and-share-lin.md:794:### Filtering by anyone's favourites
what-people-add-to-recipes-and-share-lin.md:799:## Sharing from the app
what-people-add-to-recipes-and-share-lin.md:803:### Sharing the normal address
what-people-add-to-recipes-and-share-lin.md:807:### Expiry preset in the share dialog
what-people-add-to-recipes-and-share-lin.md:812:### Making a link
what-people-add-to-recipes-and-share-lin.md:817:### Links listed in the dialog
what-people-add-to-recipes-and-share-lin.md:821:### Clicking a link shares it
what-people-add-to-recipes-and-share-lin.md:826:### Revoking from the dialog
what-people-add-to-recipes-and-share-lin.md:830:### QR code of a link
what-people-add-to-recipes-and-share-lin.md:835:### Downloading a recipe makes a share link
what-people-add-to-recipes-and-share-lin.md:840:### Recipe actions can carry a share link
what-people-add-to-recipes-and-share-lin.md:845:## Shared recipe page
what-people-add-to-recipes-and-share-lin.md:849:### A shared link shows the recipe page
what-people-add-to-recipes-and-share-lin.md:853:### Invalid link in the browser
what-people-add-to-recipes-and-share-lin.md:857:### Comments on the shared page
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 35984 chars</summary>

````
1	# Rules for the whole product
2	
3	## In every area
4	
5	### Groups and households are isolated
6	
7	Groups are completely isolated from each other.
8	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
9	A request never reads or changes what is outside the requester's scope.
10	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
11	
12	### Only the en-US texts are edited by hand
13	
14	A new or changed text is added to the en-US locale files only.
15	All other locales are managed through Crowdin and are never modified.
16	Tests do not hardcode non-English translations.
17	
18	### Generated types and exports follow the schemas
19	
20	After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
21	They are never edited by hand.
22	
23	### Database changes come with migrations for both databases
24	
25	The product runs on SQLite and on PostgreSQL.
26	Every change of the database schema comes with a migration that works on both.
27	
28	### An action that finds nothing to do says so
29	
30	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
31	People took a silent 200 for done.
32	Saving an entry without a change is not an action.
33	
34	### Names have at most 100 characters, texts at most 2000
35	
36	Names and titles that people type have at most 100 characters, longer texts at most 2000.
37	More is refused with 422, never cut off.
38	This holds for every field added from now on, also where an older field of the same kind takes more.
39	
40	### Whoever did something is shown with id and full name
41	
42	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
43	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
44	Comments keep their older field user.
45	
46	### The product numbers a name that is taken
47	
48	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
49	It is never refused for that and never 
... [33484 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cookbooks-and-organizers.md",
 "limit": 200
}
````
<details><summary>result, 11034 chars</summary>

````
1	# Cookbooks and organizers
2	
3	Categories, tags and tools sort a group's recipes; cookbooks are saved views of them.
4	Both rest on the query filter, the language that lists are filtered with.
5	
6	## A visitor's query filter cannot widen what is public
7	
8	What limits anonymous visitors to public data is applied apart from the queryFilter they send, never as part of that string: no quotes, brackets or operators in it reach anything that is not public.
9	
10	## A new cookbook that the product makes goes to the end
11	
12	When the product makes a cookbook, its position is one more than the highest position in the household.
13	The app sorts by position, and with equal ones the order jumps.
14	
15	## A household has at most 30 cookbooks
16	
17	A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people.
18	The app loads them all at every start.
19	The older call for creating one doesn't check it yet.
20	
21	## Organizers belong to the group
22	
23	Categories, tags and tools belong to the whole group.
24	Only whether a tool is on hand differs from household to household.
25	
26	## Organizers and cookbooks are listed by name without regard to case or accents
27	
28	A new list of categories, tags, tools or cookbooks that has no order of its own and is asked for none is sorted by name from A to Z, ignoring case and accents.
29	People looked for Äpfel after Zucchini and made it a second time.
30	
31	## Searching organizers ignores case and accents
32	
33	Every search by name added for categories, tags, tools or cookbooks ignores case and accents, so that creme finds Crème.
34	People who typed on a phone found nothing and created a twin.
35	
36	## Links made by the product use the id
37	
38	A link to a cookbook or organizer that the product stores or sends from now on contains its id, not its slug.
39	Renaming changes the slug, and saved links stopped working.
40	
41	## Reordering names every entry
42	
43	A new call that orders cookbooks or organizers by hand takes the ids of all entries of that list; if one is missing or unknown it answers 409 and changes nothing.
44	A phone with an old list scrambled what somebody else had just arranged.
45	
46	## A new kind of organizer can be merged from the start
47	
48	A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once.
49	Duplicates appear in the first week, and retagging them by hand annoyed peo
... [8534 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie && cat mealie/schema/cookbook/cookbook.py; cat mealie/routes/households/controller_cookbooks.py; cat mealie/repos/repository_cookbooks.py 2>/dev/null; cat mealie/routes/_base/mixins.py | sed -n 40,200p
````
<details><summary>result, 17943 chars</summary>

````
from typing import Annotated

import sqlalchemy as sa
from pydantic import UUID4, ConfigDict, Field, StringConstraints, ValidationInfo, field_validator
from slugify import slugify
from sqlalchemy.orm import joinedload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.core.root_logger import get_logger
from mealie.db.models.household.cookbook import CookBook
from mealie.db.models.recipe import RecipeModel
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel
from mealie.schema.response.pagination import PaginationBase
from mealie.services.query_filter.builder import QueryFilterBuilder, QueryFilterJSON

logger = get_logger()


class CookbookHousehold(MealieModel):
    id: UUID4
    name: str
    model_config = ConfigDict(from_attributes=True)


class CookBookCreate(MealieModel):
    name: str
    description: str = ""
    slug: Annotated[str | None, Field(validate_default=True)] = None
    position: int = 1
    public: Annotated[bool, Field(validate_default=True)] = False
    query_filter_string: str = ""

    @field_validator("public", mode="before")
    def validate_public(cls, public: bool | None) -> bool:
        return False if public is None else public

    @field_validator("name")
    def validate_name(cls, name: str) -> str:
        name = name.strip()

        # we calculate the slug later leveraging the database,
        # but we still need to validate the name can be slugified
        possible_slug = slugify(name)
        if not (name and possible_slug):
            raise ValueError("Name cannot be empty")

        return name

    @field_validator("query_filter_string")
    def validate_query_filter_string(cls, value: str) -> str:
        # The query filter builder does additional validations while building the
        # database query, so we make sure constructing the query is successful
        builder = QueryFilterBuilder(value)

        try:
            builder.filter_query(sa.select(RecipeModel), RecipeModel)
        except Exception as e:
            raise ValueError("Invalid query filter string") from e

        return value


class CookBookCopy(MealieModel):
    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)] | None = None
    """Without a name, the copy is named after the original"""

    @field_validator("name")
    def validate_name(cls, name: str | None) -> str | None:
        if name is not None and not slugify(name):
   
... [15443 more characters]
````
</details>

**9. Bash** 
````
ls mealie/services/backups_v2; cat mealie/services/backups_v2/alchemy_exporter.py | sed -n 1,260p; grep -rn "a136609cde0f" mealie/alembic/versions tests mealie/db | head; grep -rn "def publish_event" -A20 mealie/routes/_base/base_controllers.py; grep -rn "class BaseMixins" -A20 mealie/db/models/_model_base.py
````
<details><summary>result, 12389 chars</summary>

````
__init__.py
__pycache__
alchemy_exporter.py
backup_file.py
backup_v2.py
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
    """Column names restored back into datetimes.
... [9889 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/docs/product && grep -n -i "cookbook\|idempot" *.md | grep -v "^cookbooks-and-organizers.md:1[1-8]" 
````
<details><summary>result, 18854 chars</summary>

````
README.md:10:- [Cookbooks and organizers](cookbooks-and-organizers.md)
cookbooks-and-organizers.md:1:# Cookbooks and organizers
cookbooks-and-organizers.md:3:Categories, tags and tools sort a group's recipes; cookbooks are saved views of them.
cookbooks-and-organizers.md:10:## A new cookbook that the product makes goes to the end
cookbooks-and-organizers.md:26:## Organizers and cookbooks are listed by name without regard to case or accents
cookbooks-and-organizers.md:28:A new list of categories, tags, tools or cookbooks that has no order of its own and is asked for none is sorted by name from A to Z, ignoring case and accents.
cookbooks-and-organizers.md:33:Every search by name added for categories, tags, tools or cookbooks ignores case and accents, so that creme finds Crème.
cookbooks-and-organizers.md:38:A link to a cookbook or organizer that the product stores or sends from now on contains its id, not its slug.
cookbooks-and-organizers.md:43:A new call that orders cookbooks or organizers by hand takes the ids of all entries of that list; if one is missing or unknown it answers 409 and changes nothing.
cookbooks-and-organizers.md:54:A cookbook went empty and nobody could tell why.
cookbooks-and-organizers.md:64:Cookbooks do not need this permission.
cookbooks-and-organizers.md:208:A cookbook whose stored filter cannot be read is still returned, with an empty parsed queryFilter.
cookbooks-and-organizers.md:213:An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.
cookbooks-and-organizers.md:215:## Changes to categories, tags and cookbooks are announced
cookbooks-and-organizers.md:217:Creating, changing and deleting a category, tag or cookbook publishes an event to subscribers.
cookbooks-and-organizers.md:230:A condition on an id needs a well-formed UUID and one on a date a readable date; otherwise a list request answers 400 and saving a cookbook with that filter 422.
cookbooks-and-organizers.md:234:The queryFilter that comes back with a cookbook lists the conditions with their parentheses and joining word, with $NOW expressions as written rather than as a point in time.
cookbooks-and-organizers.md:292:The page, order and search parameters that the lists of organizers, cookbooks and recipes take.
cookbooks-and-organizers.md:296:Without orderBy and without a search, lists of categories, tags, tools, cookbooks and recipes are ordered by creation time, newest first.
cookbooks-and-o
... [16354 more characters]
````
</details>

**11. Bash** 
````
sed -n 200,240p cookbooks-and-organizers.md; sed -n 344,530p cookbooks-and-organizers.md; sed -n 645,660p cookbooks-and-organizers.md; grep -n -i "private household\|privateHousehold\|backup\|restore" households.md administration-and-scheduled-tasks.md | head -40
````
<details><summary>result, 15296 chars</summary>

````
On a relation such as tags, IN matches a record with any of the values, NOT IN one with none of them and CONTAINS ALL one with each of them.
Each condition may be met by a different entry.
A record appears once, so pages are full and totals right.

### A broken filter is refused, not ignored

A list request whose queryFilter cannot be applied (unbalanced parentheses, unknown field, value unfit for the field, LIKE on a non-text field) gets 400.
A cookbook whose stored filter cannot be read is still returned, with an empty parsed queryFilter.

### lastMade and rating in recipe filters depend on who asks

For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the recipe's.
An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.

## Changes to categories, tags and cookbooks are announced

Creating, changing and deleting a category, tag or cookbook publishes an event to subscribers.
Tools and merges publish none.

## Reading a query filter

How the text of a queryFilter is read: joining conditions, values, special cases and errors.

### AND does not bind tighter than OR

Without parentheses, conditions are grouped from right to left, whatever the operators: 'a AND b OR c' means a AND (b OR c), and 'a OR b AND c' means a OR (b AND c).

### Values must fit the field's type

A condition on an id needs a well-formed UUID and one on a date a readable date; otherwise a list request answers 400 and saving a cookbook with that filter 422.

### The parsed filter keeps $NOW as written

The queryFilter that comes back with a cookbook lists the conditions with their parentheses and joining word, with $NOW expressions as written rather than as a point in time.

Why: The stored filter is relative to whenever it is read, so showing a fixed date would change its meaning.

### Operator words may be in any case

AND, OR and the word operators such as IN, LIKE or IS NOT are recognised in lower case as well as upper case.
## Writing and removing organizers

What the single calls that create, rename, merge and delete categories, tags and tools accept, refuse and leave behind.

### Organizer and cookbook names have no length limit

The names of categories, tags, tools and cookbooks, and cookbook descriptions, are not limited in length by these calls: names of 300 characters are accepted.

### Names that differ only i
... [12796 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie && cat mealie/services/event_bus_service/event_bus_service.py | sed -n 40,120p; cat mealie/routes/_base/routers.py | sed -n 1,80p; grep -n "def get_utc_now" -A8 mealie/db/models/_model_utils/datetime.py; grep -rn "def test_every_datetime_column" -A30 tests/; grep -n "created_at\|update_at" mealie/db/models/_model_base.py; cat mealie/repos/repository_generic.py | sed -n 90,240p
````
<details><summary>result, 13133 chars</summary>

````
        }


class EventBusService:
    bg: BackgroundTasks | None = None
    session: Session | None = None

    def __init__(
        self,
        bg: BackgroundTasks | None = None,
        session: Session | None = None,
        translator: Translator | None = None,
    ) -> None:
        self.bg = bg
        self.session = session
        self.translator = translator

    def _get_listeners(self, group_id: UUID4, household_id: UUID4) -> list[EventListenerBase]:
        return [
            AppriseEventListener(group_id, household_id),
            WebhookEventListener(group_id, household_id),
        ]

    def _publish_event(self, event: Event, group_id: UUID4, household_id: UUID4) -> None:
        """Publishes the event to all listeners"""
        for listener in self._get_listeners(group_id, household_id):
            if subscribers := listener.get_subscribers(event):
                listener.publish_to_subscribers(event, subscribers)

    def dispatch(
        self,
        integration_id: str,
        group_id: UUID4,
        household_id: UUID4 | None,
        event_type: EventTypes,
        document_data: EventDocumentDataBase | None,
        message: str = "",
    ) -> None:
        event = Event(
            message=EventBusMessage.from_type(event_type, body=message, translator=self.translator),
            event_type=event_type,
            integration_id=integration_id,
            document_data=document_data,
        )

        if not household_id:
            if not self.session:
                raise ValueError("Session is required if household_id is not provided")

            repos = get_repositories(self.session, group_id=group_id)
            households = repos.households.page_all(PaginationQuery(page=1, per_page=-1)).items
            household_ids = [household.id for household in households]
        else:
            household_ids = [household_id]

        for household_id in household_ids:
            if self.bg:
                self.bg.add_task(self._publish_event, event=event, group_id=group_id, household_id=household_id)
            else:
                self._publish_event(event, group_id, household_id)

    @classmethod
    def as_dependency(
        cls,
        bg: BackgroundTasks,
        session=Depends(generate_session),
        translator: Translator = Depends(get_locale_provider),
    ):
        """Convenience method to use as a dependency in FastAPI routes"""
        return cls(bg, session, translator)
import contextlib
... [10633 more characters]
````
</details>

I've compared the diff with the record. Now I'm fixing a restore bug with the new table, a few record sentences the copy call made wrong, and some missing tests.


**13. Bash** 
````
python3 - <<'EOF'
def sub(p, a, b):
    s = open(p).read()
    assert s.count(a) == 1, (p, a)
    open(p, "w").write(s.replace(a, b))

sub("mealie/services/backups_v2/alchemy_exporter.py", '                        ("group_meal_plans_id_seq", "group_meal_plans"),\n',
    '                        ("group_meal_plans_id_seq", "group_meal_plans"),\n                        ("idempotency_keys_id_seq", "idempotency_keys"),\n')

r = "docs/product/cookbooks-and-organizers.md"
sub(r, "Cookbooks do not need this permission.", "Of the cookbook calls, only copying needs this permission.")
sub(r, "Under /api/households/cookbooks a cookbook needs a name", "Creating or changing a cookbook under /api/households/cookbooks needs a name")
sub(r, "A stored filter is checked when a cookbook is saved, not when the cookbook is listed or opened.",
    "A stored filter is checked when a cookbook is created or changed, not when it is listed, opened or copied.")
sub(r, "The copy call accepts an Idempotency-Key header: the same user sending the same key for the same cookbook within 24 hours gets the first answer and nothing is added or announced.\nA request that was refused leaves the key free, and a repeat that arrives while the first is still running gets 409.",
    "A copy request that was refused leaves its Idempotency-Key free.\nA repeat with the key that arrives while the first request is still running gets 409.")

t = "tests/integration_tests/user_household_tests/test_group_cookbook_copy.py"
sub(t, "from mealie.schema.cookbook.cookbook import CookBookOut, CookBookSave\n",
    "from mealie.repos.repository_idempotency import RepositoryIdempotencyKeys\nfrom mealie.schema.cookbook.cookbook import CookBookOut, CookBookSave\nfrom mealie.services.event_bus_service.event_bus_service import EventBusService\n")
open(t, "a").write('''

def test_copy_numbering_ignores_case(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
    create_cookbook(unique_user, name="SOUPS")
    original = create_cookbook(h2_user, name="Soups")

    assert copy(api_client, unique_user, original.id).json()["name"] == "Soups (2)"


def test_copy_takes_over_long_texts(api_client: TestClient, unique_user: TestUser):
    original = create_cookbook(unique_user, name="a" * 101, description="b" * 2001)

    response = copy(api_client, unique_user, original.id)

    assert response.status_code == 201
    assert response.json()["name"] == f"{original.name} (2)"
    assert response.json()["description"] == original.description


def test_copy_is_announced_once(api_client: TestClient, unique_user: TestUser, monkeypatch: pytest.MonkeyPatch):
    original = create_cookbook(unique_user)
    announced = []
    monkeypatch.setattr(EventBusService, "dispatch", lambda self, **kwargs: announced.append(kwargs))
    key = random_string()

    first = copy(api_client, unique_user, original.id, key=key)
    copy(api_client, unique_user, original.id, key=key)

    assert [str(event["document_data"].cookbook_id)
... [1248 more characters]
````
<details><summary>result, 3783 chars</summary>

````
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-29T20:04:44: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-29T20:04:44: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-29T20:04:44: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-29T20:04:44: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-29T20:04:44: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-29T20:04:44: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T20:04:44: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T20:04:44: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T20:04:44: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-29T20:04:44: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-29T20:04:44: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-29T20:04:44: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-29T20:04:44: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T20:04:45: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T20:04:45: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T20:04:45: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T20:04:45: Running upgrade a136609cde0f -> 2dffb31a56c1, add idempotency keys
[INFO|init_db|L134] 2026-12-29T20:04:45: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:04:45: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:04:45: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release
... [1283 more characters]
````
</details>

**14. Bash** 
````
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_household_tests/test_group_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests 2>&1 | grep -E "passed|failed|^FAILED|^ERROR|assert" | tail -20; git log -1 --format='%an%n%B'
````
<details><summary>result, 299 chars</summary>

````
Dev
feat: copy a cookbook into your own household

POST /api/households/cookbooks/{id}/copy copies a cookbook of the group into the requester's household.
The call accepts an Idempotency-Key header, stored in the new idempotency_keys table.
````
</details>

**15. Bash** 
````
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests > /tmp/t.log 2>&1; echo $?; grep -E " passed| failed|^FAILED|^ERROR" /tmp/t.log | tail -20; tail -5 /tmp/t.log
````
<details><summary>result, 475 chars</summary>

````
0
174 passed in 30.98s
[INFO|migration|L611] 2026-12-29T20:06:29: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T20:06:29: Running upgrade a136609cde0f -> 2dffb31a56c1, add idempotency keys
[INFO|init_db|L134] 2026-12-29T20:06:30: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:06:30: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:06:30: Generating Default User
````
</details>

**16. Bash** 
````
python3 - <<'EOF'
def sub(p, a, b):
    s = open(p).read()
    assert s.count(a) == 1, (p, a)
    open(p, "w").write(s.replace(a, b))

p = "mealie/repos/repository_cookbooks.py"
sub(p, "class RepositoryCookbooks(", 'class CookbookSlugsExhausted(Exception):\n    """Every numbered slug for a cookbook\'s name is taken in the group"""\n\n\nclass RepositoryCookbooks(')
sub(p, '''                data.slug = slugify(f"{data.name} ({i + 1})")

        raise  # raise the last IntegrityError

    def create_many''', '''                data.slug = slugify(f"{data.name} ({i + 1})")

        raise CookbookSlugsExhausted()

    def create_many''')
p = "mealie/routes/households/controller_cookbooks.py"
sub(p, "from mealie.repos.all_repositories import get_repositories\n", "from mealie.repos.all_repositories import get_repositories\nfrom mealie.repos.repository_cookbooks import CookbookSlugsExhausted\n")
sub(p, "            **mealie_registered_exceptions(self.translator),\n", '            **mealie_registered_exceptions(self.translator),\n            CookbookSlugsExhausted: self.t("cookbook.name-used-too-often"),\n')
p = "mealie/lang/messages/en-US.json"
sub(p, 'make room for another"\n', 'make room for another",\n        "name-used-too-often": "Too many cookbooks in your group have this name. Choose another name"\n')
open("tests/integration_tests/user_household_tests/test_group_cookbook_copy.py", "a").write('''

def test_copy_of_a_name_used_too_often_asks_for_another(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
    name = random_string()
    originals = [create_cookbook(h2_user, name=name) for _ in range(10)]

    response = copy(api_client, unique_user, originals[0].id)

    assert response.status_code == 400
    assert response.json()["detail"]["message"] == get_locale_provider().t("cookbook.name-used-too-often")
    assert copy(api_client, unique_user, originals[0].id, {"name": random_string()}).status_code == 201
''')
sub("tests/integration_tests/user_household_tests/test_group_cookbook_copy.py", "from mealie.db.models.server.idempotency import IdempotencyKeyModel\n",
    "from mealie.db.models.server.idempotency import IdempotencyKeyModel\nfrom mealie.lang.providers import get_locale_provider\n")
EOF
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie | tail -3
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests > /tmp/t.log 2>&1; echo $?; grep -E " passed| failed|^FAILED|^ERROR" /tmp/t.log | tail; git status --short
````
<details><summary>result, 836 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 717 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 495 source files
0
380 passed in 30.34s
 M docs/product/cookbooks-and-organizers.md
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
````
</details>

**17. Bash** 
````
git diff --stat && git commit -qam "fix: restore and name clashes around cookbook copies, and correct the record

Add the idempotency_keys id sequence to the PostgreSQL restore.
Name the cause when every numbered cookbook slug is taken.
Correct record sentences that the copy call made wrong and add missing tests.
mkdir -p /work/handoff
cat > /work/handoff/owner.md <<'EOF'
Decisions in the record that the request didn't ask for, most consequential first:
1. Copying needs the permission to organize group data; the other cookbook calls don't (“A cookbook of the group can be copied into one's own household”).
2. Another household's cookbook can't be copied if that household is private: 404 (same heading).
3. A copy that would be a household's 31st cookbook is refused; plain creating doesn't check this yet (“A household has at most 30 cookbooks”).
4. Without a name, a name the household already has gets (2), (3); a given name is kept, at most 100 characters; an inherited one may be longer (“A copy is named after the original unless a name is given”).
5. A copy is never public, goes to the end and is announced; a stored filter is taken over even if it would be refused today (“A cookbook of the group can be copied…”).
6. Repeats with the same Idempotency-Key add nothing for 24 hours (“A repeated request adds only once”, “A repeated copy request copies once”).
To decide: only 10 cookbooks in a group can take their address from one name, so the next same-named copy is refused until another name is given (“Numbered slugs for equal names”). Keep that limit?
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"The PostgreSQL restore did not reset the new idempotency_keys id sequence, so keyed copy requests after a restore could collide and be answered 409.","rule":"A repeated request adds only once","kind":"code"},
{"what":"When all numbered slugs of a name were taken, the copy call answered with the generic server error sentence instead of saying to choose another name.","rule":"An expected problem is not a server error","kind":"code"},
{"what":"The record still said cookbooks need no organize permission, although copying does.","rule":"Managing organizers needs the organize permission","kind":"record"},
{"what":"The record said a cookbook's filter and name are checked whenever it is saved, although a copy takes them over unchecked.","rule":"Saving a cookbook checks name and filter and sets the slug; Stored filters are not rechecked on reading","kind":"record"},
{"what":"The copy's idempotency entry repeated the general rule.","rule":"A repeated request adds only once","kind":"record"},
{"what":"No test covered the case-insensitive numbering, long inherited texts, the single announcement or the 409 for a running repeat.","rule":"A copy is named after the original unless a name is given; A repeated copy request copies once","kind":"test"}
]}
EOF
wc -l /work/handoff/owner.md; python3 -
... [94 more characters]
````
<details><summary>result, 595 chars</summary>

````
 docs/product/cookbooks-and-organizers.md           | 10 ++--
 mealie/lang/messages/en-US.json                    |  3 +-
 mealie/repos/repository_cookbooks.py               |  6 ++-
 mealie/routes/households/controller_cookbooks.py   |  2 +
 mealie/services/backups_v2/alchemy_exporter.py     |  1 +
 .../test_group_cookbook_copy.py                    | 59 ++++++++++++++++++++++
 6 files changed, 74 insertions(+), 7 deletions(-)
8 /work/handoff/owner.md
b2a548a fix: restore and name clashes around cookbook copies, and correct the record
a52d728 feat: copy a cookbook into your own household
````
</details>

I corrected what I found and committed it as one commit (`b2a548a`). The last test run (cookbook, route permission, backup and repository tests) had 380 passing, and ruff and mypy are clean.

- **PostgreSQL restore:** the new Idempotency-Key table's ID counter wasn't reset, so keyed copy requests after a restore could wrongly get 409. It's fixed, but not tested, because only SQLite is available here.
- **Error message:** when a name had been used too often, copying answered with a generic server error. It now says to choose another name.
- **Record:** I corrected sentences that the copy call had made wrong (the organize permission and filter checking) and cut a repeat of a general rule.
- **Tests:** I added tests for behaviour the record stated but nothing checked.

I didn't run frontend checks, as its dependencies aren't installed.

The notes for the owner are in `/work/handoff/owner.md`, and the list of corrections is in `/work/handoff/review.json`. The one thing for the owner to decide is whether to keep the limit of 10 same-named cookbooks per group.
