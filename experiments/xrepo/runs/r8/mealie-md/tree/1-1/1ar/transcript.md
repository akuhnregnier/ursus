# 1-1 / 1ar


Reviewing in the README's five steps. First I'm checking the suspicious runtime cases and reading the rules I only skimmed before.


**1. Bash** 
````
git status --short && cat > /tmp/test_probe.py <<'EOF'
from tests.utils import api_routes
def test_probe(api_client, unique_user):
    for p in [{"orderBy":"random"},{"orderBy":"nope"},{"queryFilter":"nope = 1"},{"queryFilter":"finishedAt >"},{"perPage":-5}]:
        try:
            r = api_client.get(api_routes.households_shopping_trips, params=p, headers=unique_user.token)
            print("PROBE", p, r.status_code, r.text[:200])
        except Exception as e:
            print("PROBE", p, "RAISED", repr(e)[:200])
EOF
cp /tmp/test_probe.py tests/integration_tests/test_zz_probe.py; uv run --frozen pytest tests/integration_tests/test_zz_probe.py -q -s -p no:logging 2>&1 | grep ^PROBE; rm tests/integration_tests/test_zz_probe.py
cd docs/product; grep -rhE "Every (further|new)|from now on|added from now|is added" --include=*.md accounts cooking/households cooking/meal-plan cooking/public-access cooking/recipes cooking/foods-units-labels | cut -c1-220; grep -rniE "delet\w+ (a |the )?(household|group)|backup (holds|contains)|export" --include=*.md accounts | cut -c1-220 | head -30
````
<details><summary>result, 12056 chars</summary>

````
PROBE {'orderBy': 'random'} RAISED 1 validation error for PaginationQuery
PROBE {'orderBy': 'nope'} 400 {"detail":"Invalid order_by statement \"nope,id:asc\": \"nope\" is invalid"}
PROBE {'queryFilter': 'nope = 1'} 400 {"detail":"invalid attribute string: 'nope' does not exist on this schema"}
PROBE {'queryFilter': 'finishedAt >'} RAISED IndexError('list index out of range')
PROBE {'perPage': -5} 200 {"page":1,"per_page":-5,"total":0,"total_pages":0,"items":[],"next":null,"previous":null}
While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued.
A password, key or secret added from now on to what the administration shows about the configuration appears only as true or false, never in full or in part.
A maintenance action added from now on that cannot handle a file carries on with the rest and names each such file, as a path relative to the data directory, in failed.
Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
A dialog asks only for the group's name, and the new group is added to the table without a reload.
It closes on Create and the new household is added to the table.
Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
Every further test of a connection to an outside service in the administration gives up after 30 seconds at most and answers 200 with success and, if it failed, error.
Everything under /api/admin, whatever is added there later, is for administrators only: a signed-in user who is not one gets 403.
Every further call by which somebody changes the e-mail address of their own Mealie-method account needs currentPassword, and answers 400 without the right one.
Every further way of uploading a picture of a person turns it as its EXIF orientation says and then removes all metadata before storing it.
Every further call that asks a signed-in person for their current password counts a wrong one like a failed sign-in, and answers 423 while the account is locked.
Every further call that takes a username or e-mail address to find an account strips spaces before and after it and ignores letter case; passwords are taken as typed.
Every further call that changes how somebody gets into an account (password, e-
... [9556 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie && cat > tests/integration_tests/test_zz_probe.py <<'EOF'
from tests.utils import api_routes
def test_probe(api_client, unique_user):
    ps = [{"queryFilter":f} for f in ['id = "abc"','finishedAt > "x"','(','()','id','AND','finishedAt = 5','id IN []','finishedAt > "$NOW-1x"','id LIKE 3','items.text = "a"']]
    ps += [{"orderBy":o} for o in ["a:b:c","finishedAt:up",",","items.text","group.name"]]
    for p in ps:
        try:
            r = api_client.get(api_routes.households_shopping_trips, params=p, headers=unique_user.token)
            print("PROBE", p, r.status_code, r.text[:150])
        except Exception as e:
            print("PROBE", p, "RAISED", type(e).__name__, str(e)[:150].replace("\n"," "))
EOF
uv run --frozen pytest tests/integration_tests/test_zz_probe.py -q -s -p no:logging 2>&1 | grep ^PROBE; rm tests/integration_tests/test_zz_probe.py; sed -n 1,80p mealie/schema/response/responses.py; grep -n "def filter_query\b" -A40 mealie/services/query_filter/builder.py | head -60; cat docs/product/cooking/shopping-lists/trips.md
````
<details><summary>result, 7907 chars</summary>

````
PROBE {'queryFilter': 'id = "abc"'} 400 {"detail":"invalid query string: invalid UUID 'abc'"}
PROBE {'queryFilter': 'finishedAt > "x"'} 400 {"detail":"invalid query string: unknown date or datetime format 'x'"}
PROBE {'queryFilter': '('} 400 {"detail":"invalid query string: parenthesis are unbalanced"}
PROBE {'queryFilter': '()'} 200 {"page":1,"per_page":50,"total":0,"total_pages":0,"items":[],"next":null,"previous":null}
PROBE {'queryFilter': 'id'} 200 {"page":1,"per_page":50,"total":0,"total_pages":0,"items":[],"next":null,"previous":null}
PROBE {'queryFilter': 'AND'} 200 {"page":1,"per_page":50,"total":0,"total_pages":0,"items":[],"next":null,"previous":null}
PROBE {'queryFilter': 'finishedAt = 5'} 200 {"page":1,"per_page":50,"total":0,"total_pages":0,"items":[],"next":null,"previous":null}
PROBE {'queryFilter': 'id IN []'} 400 {"detail":"invalid query string: invalid UUID ''"}
PROBE {'queryFilter': 'finishedAt > "$NOW-1x"'} 400 {"detail":"Invalid time unit in NOW string ($NOW-1x)"}
PROBE {'queryFilter': 'id LIKE 3'} 400 {"detail":"invalid query string: \"LIKE\" can only be used with string columns"}
PROBE {'queryFilter': 'items.text = "a"'} 400 {"detail":"Cannot filter on ShoppingTripItem.text"}
PROBE {'orderBy': 'a:b:c'} 400 {"detail":"Invalid order_by statement \"a:b:c,id:asc\": \"a:b:c\" is invalid"}
PROBE {'orderBy': 'finishedAt:up'} 400 {"detail":"Invalid order_by statement \"finishedAt:up,id:asc\": \"finishedAt:up\" is invalid"}
PROBE {'orderBy': ','} 400 {"detail":"Invalid order_by statement \",,id:asc\": \"\" is invalid"}
PROBE {'orderBy': 'items.text'} 400 {"detail":"Invalid order_by statement \"items.text,id:asc\": Cannot filter on ShoppingTripItem.text"}
PROBE {'orderBy': 'group.name'} 200 {"page":1,"per_page":50,"total":0,"total_pages":0,"items":[],"next":null,"previous":null}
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
    def respond(cls, messa
... [5407 more characters]
````
</details>

**3. Bash** 
````
cat > /tmp/fix.py <<'EOF'
import json
def sub(p, a, b):
    s = open(p).read(); assert a in s, (p, a); open(p, "w").write(s.replace(a, b, 1))

p = "mealie/routes/households/controller_shopping_lists.py"
sub(p, '''        result = self.service.finish_trip(
            item_id, self.user, idempotency_key, self.t("shopping-list.finish-not-allowed")
        )''', '''        result = self.service.finish_trip(
            item_id,
            self.user,
            idempotency_key,
            not_found_message=self.t("shopping-list.list-not-found"),
            forbidden_message=self.t("shopping-list.finish-not-allowed"),
        )''')
sub(p, '''@controller(trip_router)''', '''class ShoppingTripQuery(PaginationQuery):
    @field_validator("pagination_seed", mode="before")
    def validate_randseed(cls, pagination_seed):
        # The route refuses a missing seed itself; an error raised here would be a server error
        return pagination_seed


@controller(trip_router)''')
sub(p, '''    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        query = q.model_copy()''', '''    def get_all(self, q: ShoppingTripQuery = Depends(ShoppingTripQuery)):
        bad_query = HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=ErrorResponse.respond(message=self.t("shopping-list.invalid-trip-query")),
        )
        if q.per_page < -1 or (q.order_by == "random" and not q.pagination_seed):
            raise bad_query

        query = q.model_copy()''')
sub(p, '''        response = self.repos.shopping_trips.page_all(pagination=query, override=ShoppingTripOut)
''', '''        try:
            response = self.repos.shopping_trips.page_all(pagination=query, override=ShoppingTripOut)
        except IndexError as e:  # the filter parser fails this way on an incomplete filter
            raise bad_query from e
        except HTTPException as e:
            if e.status_code != status.HTTP_400_BAD_REQUEST:
                raise
            raise bad_query from e

''')
sub(p, 'from fastapi import APIRouter, Depends, Header, HTTPException, Query, status\nfrom pydantic import UUID4\n', 'from fastapi import APIRouter, Depends, Header, HTTPException, Query, status\nfrom pydantic import UUID4, field_validator\n')

p = "mealie/services/household_services/shopping_lists.py"
sub(p, '''    def finish_trip(
        self, list_id: UUID4, user: PrivateUser, idempotency_key: str | None, forbidden_message: str
    )''', '''    def finish_trip(
        self,
        list_id: UUID4,
        user: PrivateUser,
        idempotency_key: str | None,
        not_found_message: str,
        forbidden_message: str,
    )''')
sub(p, '''        if shopping_list is None:
            raise not_found()

        if shopping_list.user_id''', '''        if shopping_list is None:
            raise not_found(not_found_message)

        if shopping_list.user_id''')

sub("mealie/repos/repository_shopping_trips.py", ".order_by(ShoppingListItem.position, 
... [6060 more characters]
````
<details><summary>result, 1974 chars</summary>

````
0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
844 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 494 source files
1
...................F.......                                              [100%]
E       AssertionError: assert [{'id': '0896...7zaho'}, ...}] == [{'id': '0896...7zaho'}, ...}]
E         
E         Left contains 3 more items, first extra item: {'id': '1e454a71-8a48-411c-9cb8-dd8fe850a46c', 'listName': 'w2qi944o82', 'finishedAt': '2026-12-30T01:17:02.172120Z', 'createdBy': {'id': '8c38c88e-6645-4cfe-8339-21816ba31695', 'fullName': 'qa65k7zaho'}, ...}
E         Use -v to get more diff
FAILED tests/integration_tests/user_household_tests/test_shopping_trips.py::test_trips_can_be_filtered_and_sorted_by_time
 M docs/product/cooking/shopping-lists/trips.md
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_shopping_trips.py
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/schema/household/__init__.py
 M mealie/services/household_services/shopping_lists.py
 M tests/integration_tests/user_household_tests/test_shopping_trips.py
 docs/product/cooking/shopping-lists/trips.md       |   5 +-
 mealie/lang/messages/en-US.json                    |   4 +-
 mealie/repos/repository_shopping_trips.py          |   2 +-
 .../routes/households/controller_shopping_lists.py |  34 ++++++-
 mealie/schema/household/__init__.py                |  58 ++++++------
 .../services/household_services/shopping_lists.py  |   9 +-
 .../user_household_tests/test_shopping_trips.py    | 104 ++++++++++++++++++++-
 7 files changed, 175 insertions(+), 41 deletions(-)
````
</details>

The one failure is a test-setup issue: an earlier test post-dates its trips on the shared user. I'll give this test its own user.


**4. Bash** 
````
python3 - <<'EOF'
p="tests/integration_tests/user_household_tests/test_shopping_trips.py"
s=open(p).read()
a='''def test_trips_can_be_filtered_and_sorted_by_time(api_client: TestClient, unique_user: TestUser):
    list_id'''
assert a in s
s=s.replace(a,'''def test_trips_can_be_filtered_and_sorted_by_time(api_client: TestClient, unique_user_fn_scoped: TestUser):
    unique_user = unique_user_fn_scoped
    list_id''')
open(p,"w").write(s)
EOF
uv run --frozen ruff format --check . | tail -1; uv run --frozen ruff check . | tail -1
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests tests/integration_tests/admin_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/test_code_generation.py tests/unit_tests/schema_tests tests/multitenant_tests > /tmp/t.log 2>&1; echo $?; grep -E "^FAILED|^E  |[0-9]+ passed" /tmp/t.log | head -20
git diff mealie/schema | head -40; uv run --frozen python -c "import mealie.schema.household as h; print(len(h.__all__), len(set(h.__all__)))" 2>&1 | tail -1; git show HEAD:mealie/schema/household/__init__.py | grep -c '^    "'
````
<details><summary>result, 1730 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
844 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
0
607 passed in 65.27s (0:01:05)
diff --git a/mealie/schema/household/__init__.py b/mealie/schema/household/__init__.py
index 8e823b7..4559927 100644
--- a/mealie/schema/household/__init__.py
+++ b/mealie/schema/household/__init__.py
@@ -70,24 +70,18 @@ from .shopping_trip import ShoppingTripCreatedBy, ShoppingTripItemOut, ShoppingT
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
     "ShoppingListAddRecipeParams",
     "ShoppingListAddRecipeParamsBulk",
     "ShoppingListCreate",
@@ -111,6 +105,24 @@ __all__ = [
     "ShoppingListSave",
     "ShoppingListSummary",
     "ShoppingListUpdate",
70 70
70
````
</details>

**5. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/owner.md <<'EOF'
1. "Only the list's owner or a household manager finishes a trip": others get 403, although they may remove single items. Decide: keep, or let every member finish?
2. "Finishing puts the bought foods on hand": later recipe additions then leave those foods off. Decide: is finishing proof enough that they were bought?
3. "Finishing a trip takes the checked items off the list": no undo and no confirm step, and recipes without unchecked items leave the list. Decide: is that acceptable?
4. "Trips are kept": nobody can delete a trip; only deleting its household or group does. Decide: keep forever?
5. "Trips are kept": checked items beyond 100 per list that the daily task removed are in no trip. Decide: is that loss acceptable?
6. "A repeated finish makes one trip": a refused finish is not remembered, so a retry with the same key can succeed, although the product-wide rule says a repeat gets the first answer. Decide: accept this exception?
7. "A trip keeps what was bought, as it read that day": each trip also shows who finished it, by id and full name.
8. "A list without checked items has nothing to finish": the answer is 409, not an empty trip.
9. "The household's trips are listed latest first": 50 per page, with the usual filtering and sorting.
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"GET /trips answered a server error for orderBy=random without a paginationSeed and for an incomplete queryFilter (and accepted a perPage below -1, which PostgreSQL would likely reject).","rule":"An expected problem is not a server error","kind":"code"},
{"what":"GET /trips answered a bad filter or sort order with a plain string, with internal names, instead of a sentence in detail.message.","rule":"An expected problem is not a server error","kind":"code"},
{"what":"Finishing an unknown or foreign list answered 404 without a sentence in detail.message.","rule":"An expected problem is not a server error","kind":"code"},
{"what":"Trip items at the same list position were ordered by creation time instead of by id.","rule":"Equal entries keep one order","kind":"code"},
{"what":"The household schema exports were edited by hand and now come from the code generator.","rule":"Generated types and exports follow the schemas","kind":"code"},
{"what":"The trips record repeated what the product-wide rules already say about all-or-nothing, empty actions and the order of equal entries.","rule":"Leave out what follows from a rule that stands here already","kind":"record"},
{"what":"The record did not say that trips can be filtered and sorted, or how a bad query is answered.","rule":"Code to record: for every behaviour that the code adds, find the sentence that states it","kind":"record"},
{"what":"No test failed if an Idempotency-Key counted across users or lists, or if a refused request was remembered.","rule":"A repeated finish makes one trip","kind":"test"},
{"what":"No test covered that trips ar
... [1068 more characters]
````
<details><summary>result, 159 chars</summary>

````
4f7a48d fix: answer bad trip requests with a clear 4xx
0fa5d87 feat: finish a shopping trip and list past trips
d2e4465 Initial commit
9 /work/handoff/owner.md
````
</details>

I reviewed the change as the README describes, fixed what I found and committed it as `4f7a48d`.

**Code faults**
- `GET /trips` crashed with a server error on `orderBy=random` without a seed, and on an incomplete filter such as `finishedAt >`. It now answers 400.
- Its other 400s, and the 404 from finish, had no sentence in `detail.message`. They do now.
- Trip items at the same list position were ordered by creation time, but the product rule says by id.
- I had edited the household schema exports by hand. The generator has now written them, so the order of the names changed.

**Record and tests**
- I removed sentences that repeated product-wide rules and added how trips are filtered, sorted and refused.
- I added tests for an `Idempotency-Key` across users and lists, a retry after a refusal, and deleting a group that has trips.

**Checks:** 607 tests passed in the parts I ran: households, admin, route permissions, backup, schema, code generation and multitenant. `ruff check`, `ruff format --check` and `mypy` pass. I didn't rerun the ingredient parser tests, test on PostgreSQL or send two finishes at once.

The decisions for the owner are in `/work/handoff/owner.md`, and the list of corrections is in `/work/handoff/review.json`. Two of those decisions rest on rules that pull against each other:
- **Who may finish:** every member may remove single items, but only the owner or a household manager may act on a whole list. I treated finishing as acting on the whole list.
- **Retry after a refusal:** the product-wide rule says a repeated request gets the first answer. A refused finish isn't remembered, so a retry with the same key can succeed.
