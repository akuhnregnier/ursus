# 1-1 / 4ar


I'll review it as the README lays out. The first time I read only the general and food files in full, so this pass also covers the rules in the other areas.


**1. Bash** 
````
git diff f1be738f43 HEAD --stat | tail -3; cd docs/product; for f in $(find . -name '*.md' ! -path './README.md' ! -path './general.md' ! -path './cooking/general.md' ! -path './cooking/foods-units-labels/*' | sort); do echo "=== $f"; grep '^###\? ' $f | sed 's/^#* //' | paste -sd'|'; done
````
<details><summary>result, 2236 chars</summary>

````
<persisted-output>
Output too large (64.8KB). Full output saved to: /root/.claude/projects/-work-mealie/7cb8bc97-aa63-4b30-bd33-3e53e46e8f72/tool-results/bcuos6235.txt

Preview (start and end):
 .../user_group_tests/test_food_clean_up.py         | 177 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   2 +
 10 files changed, 287 insertions(+), 5 deletions(-)
=== ./accounts/administration/ai-and-first-time-setup.md
AI setup calls for a group|Secrets of a provider are write-only|A changed base URL needs the secrets again|What an AI provider needs|Provider names are unique within a group|A provider is reached only through its own group|The prompt list shows built
[… 62.9KB omitted …]
 until the list has loaded|Unchecked items are grouped by label|Same foods are kept together|Reordering items by dragging|Checked items are folded away|A checked item can only be unchecked on its row|Swiping checks an item|Checking off can be undone|Deleting one item is immediate|Checking all items|Unchecking all items|Deleting checked items|Copying the list|No heading for a wholly unlabelled list|Reorder Labels dialog|Manage Labels leaves the list|Linked recipes under the list|Seeing which recipes an item is for|Keeping the screen awake|Adding and editing items in the web app|Typed text becomes a food only on an exact match|The editor works on its own copy|Where the quick-add field sits|Picking a food adds it at once|Empty items are not added|What a new item starts with|More options when adding|Saving typed text as a new food|Editing an item in place|Enter saves in the editor|Quantity cannot go below zero|Changing the food changes the label|Making a label stick to the food|New foods and units from the editor|Searching a long list|No bulk actions or reordering while searching|Search only for lists over 20 items|No typo matching on shopping lists|What search looks at|Search results and no results|Closing search clears it|Staying in step with the server and working offline|Message when changes cannot be saved|Old queued changes are dropped|The open list refreshes itself|Offline banner and limits|Unsaved changes survive and are retried|One rejected item does not block the others
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/mealie && grep -rniE "\bfoods?\b" docs/product --include=*.md | grep -v "foods-units-labels/" | grep -v "cooking/general.md" ; echo ---; grep -rn "food" mealie/db/models --include=*.py | grep -iE "mapped_column|Column\(" ; grep -rln "RequestValidationError" mealie/routes
````
<details><summary>result, 25296 chars</summary>

````
docs/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:214:For someone not signed in to the group, the names offered and shown in filters are loaded from the group's public lists of categories, tags, tools, foods, labels and households.
docs/product/cooking/recipes/cookbooks-organizers/query-filters.md:19:A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case.
docs/product/cooking/recipes/cookbooks-organizers/query-filters.md:236:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date created and date updated.
docs/product/cooking/recipes/cookbooks-organizers/query-filters.md:249:Addresses with separate categories, tags, tools, foods or households parameters, with their require-all flags, are turned into the equivalent query filter.
docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md:29:Why: A cookbook is a saved search: matching recipes appear without being added by hand, and one filter language covers organizers, foods, labels and dates.
docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md:49:A queryFilter of the request narrows them further; its category, tag, tool, food and household parameters are ignored.
docs/product/cooking/recipes/recipe-basics/recipe-page.md:94:When a recipe has ingredients but none has a food or unit, the editor shows a notice with a Parse button.
docs/product/cooking/recipes/recipe-basics/recipe-page.md:145:Editing is offered only if some ingredient has a food or unit, and stepping down stops at 1.
docs/product/cooking/recipes/recipe-basics/writing-and-deleting.md:44:Organizers, foods, units and tools are matched in the importing group or created there, a sub-recipe link is kept only within that group, and an id already in use is replaced.
docs/product/cooking/recipes/recipe-basics/writing-and-deleting.md:161:### Imports match foods and units exactly
docs/product/cooking/recipes/recipe-basics/writing-and-deleting.md:163:An imported recipe reuses a food or unit of the group by its id, or by an exact match of name, plural, alias or abbreviation; otherwise a new one is created.
docs/product/cooking/recipes/recipe-basics/search-and-suggestions.md:33:### Narrowing the list by organizers, foods, households or cookbook
docs/product/cooking/recipes/recipe-basics/search-and-suggestions.md:35:The list 
... [22796 more characters]
````
</details>

**3. Bash** 
````
cat mealie/routes/handlers.py; grep -n "RequestValidationError" -B12 -A18 mealie/routes/households/controller_notices.py; grep -n "route_class\|router = " mealie/routes/households/controller_cookbooks.py mealie/routes/households/controller_mealplan.py mealie/routes/comments/__init__.py; grep -n "class MealieCrudRoute" -A25 mealie/routes/_base/routers.py
export PRODUCTION=false; cat > /tmp/probe_test.py <<'EOF'
from tests.utils import api_routes
def test_probe(api_client, unique_user):
    for kw in ({"json": {"confirm": "yes"}}, {"content": b"{bad"}, {"json": []}):
        r = api_client.post(api_routes.foods_clean_up, headers=unique_user.token, **kw)
        print("PROBE", r.status_code, r.text)
EOF
cp /tmp/probe_test.py tests/integration_tests/test_zz_probe.py; uv run --frozen pytest tests/integration_tests/test_zz_probe.py -s -p no:logging -q 2>&1 | grep PROBE; rm tests/integration_tests/test_zz_probe.py
````
<details><summary>result, 5898 chars</summary>

````
from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from mealie.core.config import get_app_settings
from mealie.core.root_logger import get_logger

logger = get_logger()


def log_wrapper(request: Request, e):
    logger.error("Start 422 Error".center(60, "-"))
    logger.error(f"{request.method} {request.url}")
    logger.error(f"error is {e}")
    logger.error("End 422 Error".center(60, "-"))


def register_debug_handler(app: FastAPI):
    settings = get_app_settings()

    if settings.PRODUCTION and not settings.TESTING:
        return

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        exc_str = f"{exc}".replace("\n", " ").replace("   ", " ")
        log_wrapper(request, exc)
        content = {"status_code": status.HTTP_422_UNPROCESSABLE_CONTENT, "message": exc_str, "data": None}
        return JSONResponse(content=content, status_code=status.HTTP_422_UNPROCESSABLE_CONTENT)

    return validation_exception_handler
1-from collections.abc import Callable
2-from functools import cached_property
3-from uuid import UUID
4-
5-from fastapi import APIRouter, Header, HTTPException, Request, Response, status
6:from fastapi.exceptions import RequestValidationError
7-from fastapi.routing import APIRoute
8-
9-from mealie.lang.providers import get_locale_provider
10-from mealie.routes._base.base_controllers import BaseUserController
11-from mealie.routes._base.controller import controller
12-from mealie.routes._base.permissions import forbidden, not_found
13-from mealie.schema.household.notice import HouseholdNoticeCollection, HouseholdNoticeCreate, HouseholdNoticeOut
14-from mealie.schema.response import ErrorResponse
15-
16-_FIELD_MESSAGE_KEYS = {"title": "notice.invalid-title", "text": "notice.invalid-text", "until": "notice.invalid-until"}
17-
18-
19-class NoticeRoute(APIRoute):
20-    """Answers refused input with a sentence for people in detail.message"""
21-
22-    def get_route_handler(self) -> Callable:
23-        original_route_handler = super().get_route_handler()
24-
25-        async def route_handler(request: Request) -> Response:
26-            try:
27-                return await original_route_handler(request)
28:            except RequestValidationError as e:
29-                field = e.errors()[0]["loc"][-1]
30-                translator = get_locale_provider(
... [3398 more characters]
````
</details>

**4. Bash** 
````
export PRODUCTION=false && python3 - <<'EOF'
from pathlib import Path
def sub(path, old, new):
    p = Path(path); s = p.read_text(); assert s.count(old) == 1, (path, old); p.write_text(s.replace(old, new))
c="mealie/routes/unit_and_foods/foods.py"
sub(c,"""from datetime import timedelta
""","""from collections.abc import Callable
from datetime import timedelta
""")
sub(c,"""from fastapi import APIRouter, Depends, HTTPException, status
""","""from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from fastapi.exceptions import RequestValidationError
""")
sub(c,"""from mealie.db.models._model_utils.datetime import get_utc_now
""","""from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.lang.providers import get_locale_provider
""")
sub(c,'''router = APIRouter(prefix="/foods", tags=["Recipes: Foods"], route_class=MealieCrudRoute)
''','''

class IngredientFoodRoute(MealieCrudRoute):
    """Answers refused input of the clean-up with a sentence for people in detail.message"""

    def get_route_handler(self) -> Callable:
        original_route_handler = super().get_route_handler()
        if not self.path.endswith("/clean-up"):
            return original_route_handler

        async def route_handler(request: Request) -> Response:
            try:
                return await original_route_handler(request)
            except RequestValidationError as e:
                translator = get_locale_provider(request.headers.get("accept-language"))
                raise HTTPException(
                    status.HTTP_422_UNPROCESSABLE_CONTENT,
                    detail=ErrorResponse.respond(message=translator.t("food.invalid-clean-up-request")),
                ) from e

        return route_handler


router = APIRouter(prefix="/foods", tags=["Recipes: Foods"], route_class=IngredientFoodRoute)
''')
sub("mealie/lang/messages/en-US.json",'''to clean up foods",
''','''to clean up foods",
        "invalid-clean-up-request": "To delete the unused foods set confirm to true, to only list them set it to false or leave it out",
''')

t="tests/integration_tests/user_group_tests/test_food_clean_up.py"
sub(t,'''    response = clean_up(api_client, user, {"confirm": confirm})

    assert response.status_code == 422
    assert food_exists''','''    response = clean_up(api_client, user, {"confirm": confirm})

    assert response.status_code == 422
    assert response.json()["detail"]["message"] == get_locale_provider().t("food.invalid-clean-up-request")
    assert food_exists''')
sub(t,'''def test_clean_up_keeps_foods_in_use''','''def test_clean_up_notifies_nobody(
    api_client: TestClient, unique_user_fn_scoped: TestUser, monkeypatch: pytest.MonkeyPatch
):
    user = unique_user_fn_scoped
    make_food(user)
    events: list = []
    monkeypatch.setattr(EventBusService, "dispatch", lambda self, *args, **kwargs: events.append(kwargs))

    response = clean_up(api_client, user, {"confirm": True})

    assert response.status_c
... [1665 more characters]
````
<details><summary>result, 848 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 865 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 507 source files
exit=0
errors="0" failures="0" skipped="0" tests="357"
 M docs/product/cooking/foods-units-labels/stored-data-and-api.md
 M mealie/lang/messages/en-US.json
 M mealie/routes/unit_and_foods/foods.py
 M tests/integration_tests/user_group_tests/test_food_clean_up.py
11036 docs/product/cooking/foods-units-labels/stored-data-and-api.md
````
</details>

**5. Bash** 
````
git commit -qam "fix: answer a refused clean-up request with a sentence and correct its record

A body the clean-up can't read now answers 422 with detail.message. The record
no longer suggests that units are cleaned up or that entries are only deleted
one at a time.
mkdir -p /work/handoff
cat > /work/handoff/owner.md <<'EOF'
1. Nothing is deleted unless the request sends confirm true; without it you only get the names ("What the product picks for removal, it shows first").
2. Foods created less than 14 days ago are kept ("What the product picks for removal is at least 14 days old").
3. Kept as in use: foods in recipes, on shopping lists, named as a substitute, or on hand in a household ("When a food counts as used").
4. A cookbook or meal plan rule that filters on a food does not keep it. Decide: should it?
5. The web app's "Delete Unused" still removes on-hand and substitute foods ("Unused foods and labels can be listed"). Decide: should it follow line 3?
6. A food named as substitute only by another unused food goes one run later; two naming each other stay ("Cleaning up deletes the foods that are not in use"). Decide: is that acceptable?
7. With nothing to remove it answers 409 with a sentence, not an empty list ("An action that finds nothing to do says so").
8. Cleaning up sends no notification ("Food and unit changes notify nobody").
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"A clean-up request with an unreadable body or a non-boolean confirm answered 422 without a sentence in detail.message (and outside production showed a server file path); it now answers with a translated sentence, and the test checks it.","rule":"An expected problem is not a server error","kind":"code"},
{"what":"The changed notification sentence read as if units could be cleaned up too; it now names cleaning up foods only.","rule":"Food and unit changes notify nobody","kind":"record"},
{"what":"The section introduction still said foods are only deleted one at a time; it now mentions the clean-up.","rule":"Writing foods, units and labels through the API: 'Foods, units and labels are each created, replaced and deleted one at a time'","kind":"record"},
{"what":"No test would have failed if the clean-up had sent a notification; one was added.","rule":"Food and unit changes notify nobody","kind":"test"}
]}
EOF
python3 -m json.tool /work/handoff/review.json >/dev/null && echo ok; wc -l /work/handoff/owner.md
````
<details><summary>result, 258 chars</summary>

````
12f1a77 fix: answer a refused clean-up request with a sentence and correct its record
66a5c39 feat: clean up the foods that are not in use
f1be738 test: cover the cookbook limit between save attempts and correct the numbering rule
ok
8 /work/handoff/owner.md
````
</details>

I reviewed the change as the README describes, fixed four problems and committed them as `12f1a77`. The 357 tests I ran pass, and `ruff check`, `ruff format` and `mypy` are clean.

- **Code:** a bad request body, such as `"confirm": "yes"`, got a 422 with no sentence in `detail.message`, which the rules require. Outside production it also showed a server file path. The clean-up route now answers with a translated sentence; other food routes are unchanged.
- **Record:** my notification sentence read as if units could be cleaned up too.
- **Record:** the section intro still said foods are only deleted one at a time.
- **Test:** nothing would have caught the clean-up sending a notification, so I added a test.

The owner's lines (8 of them) are in `/work/handoff/owner.md` and the list of corrections is in `/work/handoff/review.json`. The owner has three things to decide:
- Should a cookbook or meal plan rule that filters on a food keep that food?
- Should the web app's "Delete Unused" button follow the same "in use" definition as the clean-up?
- Is it acceptable that two unused foods naming each other as substitutes are never removed?

As before, I didn't run the full test suite, PostgreSQL, `semgrep` or any frontend checks.
