# 0-1 / tidy


**1. Bash** 
````
cat /work/mealie/spec/README.md; cd /work/mealie; git status; git log --oneline | head -3; ls spec ci tests/integration_tests/user_recipe_tests tests/fixtures tests/utils; wc -l tests/integration_tests/user_recipe_tests/*.py
````
<details><summary>result, 13419 chars</summary>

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
... [10919 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie; cat tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 2146 chars</summary>

````
<persisted-output>
Output too large (73.2KB). Full output saved to: /root/.claude/projects/-work-mealie/7eaae04b-fb4a-412a-abd5-2040d1b746ba/tool-results/b5o8z5hne.txt

Preview (start and end):
import inspect
import json
import os
import random
from datetime import UTC, datetime, timedelta
from pathlib import Path
from uuid import uuid4

import pytest
from bs4 import BeautifulSoup
from fastapi.testclient import TestClient
from httpx import Headers, Response
from pytest import MonkeyPatch
from recipe_scrapers._schemaorg import SchemaOrg
from recipe_scrapers.plugins import SchemaOrgFillPlugin
from slugify import slugify

[… 71.3KB omitted …]
    created_slug = json.loads(response.text)

    # The slug should be truncated to a reasonable length
    # Using 250 characters as a reasonable limit, leaving room for collision suffixes
    assert len(created_slug) <= 250

    assert created_slug is not None
    assert len(created_slug) > 0

    response = api_client.get(api_routes.recipes_slug(created_slug), headers=unique_user.token)
    assert response.status_code == 200


@pytest.mark.parametrize("include_organizers", [False, True])
def test_create_json_ld_persists_tools(
    api_client: TestClient, unique_user: TestUser, monkeypatch: MonkeyPatch, include_organizers: bool
):
    monkeypatch.setattr(RecipeDataService, "scrape_image", lambda *_: "TEST_IMAGE")
    data = {
        "@context": "https://schema.org",
        "@type": "Recipe",
        "name": "Equipment import regression",
        "recipeIngredient": ["1 apple"],
        "recipeInstructions": ["Slice the apple."],
        "tool": ["Equipment 1"],
    }
    response = api_client.post(
        api_routes.recipes_create_html_or_json,
        json={"data": json.dumps(data), "include_tags": include_organizers, "include_categories": include_organizers},
        headers=unique_user.token,
    )
    assert response.status_code == 201
    recipe = api_client.get(api_routes.recipes_slug(response.json()), headers=unique_user.token)
    assert recipe.status_code == 200
    assert [tool["name"] for tool in recipe.json()["tools"]] == ["Equipment 1"]
</persisted-output>
````
</details>

**3. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_recipe_tests/test_recipe_crud.py",
 "limit": 650
}
````
<details><summary>result, 24654 chars</summary>

````
1	import inspect
2	import json
3	import os
4	import random
5	from datetime import UTC, datetime, timedelta
6	from pathlib import Path
7	from uuid import uuid4
8	
9	import pytest
10	from bs4 import BeautifulSoup
11	from fastapi.testclient import TestClient
12	from httpx import Headers, Response
13	from pytest import MonkeyPatch
14	from recipe_scrapers._schemaorg import SchemaOrg
15	from recipe_scrapers.plugins import SchemaOrgFillPlugin
16	from slugify import slugify
17	
18	import mealie.services.scraper.recipe_scraper as recipe_scraper_module
19	from mealie.db.models.recipe import RecipeModel
20	from mealie.pkgs.safehttp.fetch import FetchResult
21	from mealie.pkgs.safehttp.transport import AsyncSafeTransport
22	from mealie.schema.cookbook.cookbook import CookBookSave
23	from mealie.schema.labels.multi_purpose_label import MultiPurposeLabelSave
24	from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
25	from mealie.schema.recipe.recipe_ingredient import (
26	    IngredientFoodSave,
27	    RecipeIngredient,
28	)
29	from mealie.schema.recipe.recipe_notes import RecipeNote
30	from mealie.schema.recipe.recipe_organizers import (
31	    CategoryOut,
32	    CategorySave,
33	    TagSave,
34	    ToolSave,
35	)
36	from mealie.services.recipe.recipe_data_service import RecipeDataService
37	from mealie.services.scraper.recipe_scraper import DEFAULT_SCRAPER_STRATEGIES
38	from mealie.services.scraper.scraper import ParserErrors
39	from tests import utils
40	from tests.utils import api_routes
41	from tests.utils.factories import random_string
42	from tests.utils.fixture_schemas import TestUser
43	from tests.utils.helpers import parse_sse_events
44	from tests.utils.recipe_data import get_recipe_test_cases
45	
46	recipe_test_data = get_recipe_test_cases()
47	
48	
49	def get_init(html_path: Path):
50	    """
51	    Override the init method of the abstract scraper to return a bootstrapped init function that
52	    serves the html from the given path instead of calling the url.
53	    """
54	
55	    def init_override(
56	        self,
57	        url,
58	        proxies: str | None = None,
59	        timeout: float | tuple | None = None,
60	        wild_mode: bool | None = False,
61	        **_,
62	    ):
63	        page_data = html_path.read_bytes()
64	        url = "https://test.example.com/"
65	
66	        self.wild_mode = wild_mode
67	        self.soup = BeautifulSoup(page_data, "html.parser")
68	        self.url = url
69	        self.schema = SchemaOrg(page_data
... [22154 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_recipe_tests/test_recipe_crud.py",
 "offset": 651,
 "limit": 650
}
````
<details><summary>result, 27806 chars</summary>

````
651	            user_id=unique_user.user_id,
652	            group_id=unique_user.group_id,
653	            recipe_ingredient=[
654	                RecipeIngredient(note="", food=food),
655	            ],
656	        )
657	    )
658	
659	    # Create recipe_b
660	    recipe_b: RecipeOut = database.recipes.create(
661	        RecipeDraft(
662	            name=random_string(10),
663	            user_id=unique_user.user_id,
664	            group_id=unique_user.group_id,
665	            recipe_ingredient=[
666	                RecipeIngredient(note="", referenced_recipe=recipe_a),
667	            ],
668	        )
669	    )
670	
671	    # Create recipe_c
672	    recipe_c: RecipeOut = database.recipes.create(
673	        RecipeDraft(
674	            name=random_string(10),
675	            user_id=unique_user.user_id,
676	            group_id=unique_user.group_id,
677	            recipe_ingredient=[
678	                RecipeIngredient(note="", referenced_recipe=recipe_a),
679	            ],
680	        )
681	    )
682	
683	    # Create recipe_d to reference recipe_b and recipe_c
684	    recipe_d: RecipeOut = database.recipes.create(
685	        RecipeDraft(
686	            name=random_string(10),
687	            user_id=unique_user.user_id,
688	            group_id=unique_user.group_id,
689	            recipe_ingredient=[
690	                RecipeIngredient(note="", referenced_recipe=recipe_b),
691	                RecipeIngredient(note="", referenced_recipe=recipe_c),
692	            ],
693	        )
694	    )
695	    recipe_url = api_routes.recipes_slug(recipe_d.slug)
696	    response = api_client.get(recipe_url, headers=unique_user.token)
697	    assert response.status_code == 200
698	    recipe_data = json.loads(response.text)
699	
700	    response = api_client.put(recipe_url, json=recipe_data, headers=unique_user.token)
701	    assert response.status_code == 200
702	
703	
704	def test_recipe_recursion_same_recipe_twice(api_client: TestClient, unique_user: TestUser):
705	    """Test that referencing the same recipe multiple times in one recipe is allowed.
706	
707	    This tests the bug where using the same sub-recipe twice (e.g., a spice mix used
708	    in both marinade and vegetables) incorrectly triggered a cycle detection.
709	    """
710	    database = unique_user.repos
711	
712	    food = database.ingredient_foods.create(
713	        IngredientFoodSave(
714	            name=random_string(10),
715	            group_id=unique_user.group_id,
716	        )
... [25306 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_recipe_tests/test_recipe_crud.py",
 "offset": 1301
}
````
<details><summary>result, 30890 chars</summary>

````
1301	        api_routes.recipes_slug(first_slug), json={organizer_field: ["Quick Serve"]}, headers=unique_user.token
1302	    )
1303	    assert response.status_code == 200
1304	    assert [item["name"] for item in response.json()[organizer_field]] == ["Quick Serve"]
1305	
1306	    response = api_client.patch(
1307	        api_routes.recipes_slug(second_slug), json={organizer_field: ["Quick Serve!"]}, headers=unique_user.token
1308	    )
1309	    assert response.status_code == 200
1310	    # resolves to the existing organizer, keeping its canonical name
1311	    assert [item["name"] for item in response.json()[organizer_field]] == ["Quick Serve"]
1312	
1313	    organizers = api_client.get(getattr(api_routes, organizer_route), headers=unique_user.token).json()["items"]
1314	    matching = [item for item in organizers if item["slug"] == "quick-serve"]
1315	    assert len(matching) == 1, matching
1316	
1317	
1318	def test_patch_organizer_new_name_still_created(api_client: TestClient, unique_user: TestUser):
1319	    """The slug lookup must not stop genuinely new organizers from being created."""
1320	    name = random_string()
1321	    slug = api_client.post(api_routes.recipes, json={"name": name}, headers=unique_user.token).json()
1322	
1323	    response = api_client.patch(
1324	        api_routes.recipes_slug(slug), json={"tags": ["Weeknight Batch Cooking"]}, headers=unique_user.token
1325	    )
1326	
1327	    assert response.status_code == 200
1328	    assert [tag["name"] for tag in response.json()["tags"]] == ["Weeknight Batch Cooking"]
1329	
1330	
1331	@pytest.mark.skipif(
1332	    os.environ.get("DB_ENGINE") == "postgres", reason="Postgres lower() folds Greek, so both names resolve to one row"
1333	)
1334	@pytest.mark.parametrize(
1335	    ("organizer_field", "organizer_route"),
1336	    [
1337	        ("tags", "organizers_tags"),
1338	        ("recipeCategory", "organizers_categories"),
1339	        ("tools", "organizers_tools"),
1340	    ],
1341	)
1342	def test_patch_organizer_name_and_slug_match_different_rows(
1343	    api_client: TestClient, unique_user: TestUser, organizer_field: str, organizer_route: str
1344	):
1345	    """A name match and a slug match on different rows must not raise.
1346	
1347	    On SQLite `lower()` folds ASCII only, so it leaves "Ξηροί καρποί" alone while Python's
1348	    `str.lower()` yields "ξηροί καρποί". Patching "Ξηροί καρποί" therefore name-matches the
1349	    "ξηροί καρποί" row and slug-matches its own "kseroi-karpo
... [28390 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; cat ci/check-spec.sh ci/github-workflow.yml; cat tests/conftest.py tests/fixtures/fixture_recipe.py tests/fixtures/__init__.py tests/utils/recipe_data.py tests/utils/factories.py tests/utils/assertion_helpers.py; cat tests/fixtures/fixture_users.py; grep -rn "test_recipe_crud\|recipe_crud" --include=* -I . 2>/dev/null | grep -v node_modules | grep -v "^./.git/" | head -20
````
<details><summary>result, 2182 chars</summary>

````
<persisted-output>
Output too large (38KB). Full output saved to: /root/.claude/projects/-work-mealie/7eaae04b-fb4a-412a-abd5-2040d1b746ba/tool-results/bbn3uc36m.txt

Preview (start and end):
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
[… 36.1KB omitted …]
./.pytest_cache/v/cache/nodeids:40:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_html_or_json[True]",
./.pytest_cache/v/cache/nodeids:41:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_html_or_json_invalid_data",
./.pytest_cache/v/cache/nodeids:42:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_html_or_json_stream_done",
./.pytest_cache/v/cache/nodeids:43:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_html_or_json_stream_error",
./.pytest_cache/v/cache/nodeids:44:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_html_or_json_stream_invalid_data[malformed-json]",
./.pytest_cache/v/cache/nodeids:45:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_html_or_json_stream_invalid_data[missing-schema-declaration]",
./.pytest_cache/v/cache/nodeids:46:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_html_or_json_stream_invalid_data[no-recipe-data]",
./.pytest_cache/v/cache/nodeids:47:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_name_has_no_ingredients_or_steps",
./.pytest_cache/v/cache/nodeids:48:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_url",
./.pytest_cache/v/cache/nodeids:49:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_url_stream_done",
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/mealie; cat ci/check-spec.sh
````
<details><summary>result, 7029 chars</summary>

````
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
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side, and an appendix at the end (what looks like a heading in a block of code is none)
levels() { find "$SPEC/$1" -name '*.md' -exec awk -v a="$2" -v b="$3" 'FNR == 1 {code = end = 0} /^ *(```|~~~)/ {code = !code}
    !code && /^## / {h = $0; sub(/^## */, "", h); sub(/ *$/, "", h); if (end || (h != a && h 
... [4529 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; cat tests/conftest.py tests/fixtures/fixture_recipe.py tests/fixtures/__init__.py; cat tests/utils/recipe_data.py tests/utils/factories.py tests/utils/assertion_helpers.py tests/utils/fixture_schemas.py tests/utils/helpers.py
````
<details><summary>result, 16351 chars</summary>

````
import contextlib
import os
from collections.abc import Generator
from pathlib import Path

from pytest import MonkeyPatch, fixture

# Under pytest-xdist each worker (gw0, gw1, ...) gets its own data dir, so workers
# don't share one SQLite file.
_WORKER_ID = os.environ.get("PYTEST_XDIST_WORKER", "")
_TEMP_DIR = Path(__file__).parent / (f".temp/{_WORKER_ID}" if _WORKER_ID else ".temp")


def _clean_temp_dir():
    with contextlib.suppress(Exception):
        if _TEMP_DIR.exists():
            import shutil

            shutil.rmtree(_TEMP_DIR, ignore_errors=True)


_clean_temp_dir()

mp = MonkeyPatch()
mp.setenv("PRODUCTION", "True")
mp.setenv("TESTING", "True")
mp.setenv("ALLOW_SIGNUP", "True")
if _WORKER_ID:
    mp.setenv("DATA_DIR", f"tests/.temp/{_WORKER_ID}")

    if os.environ.get("DB_ENGINE") == "postgres":
        # Postgres workers get their own database too, because test_database_restore drops every table.
        from sqlalchemy import create_engine, text

        from mealie.core.settings.db_providers import PostgresProvider

        provider = PostgresProvider()
        worker_db = f"{provider.POSTGRES_DB}_{_WORKER_ID}"
        with create_engine(provider.db_url, isolation_level="AUTOCOMMIT").connect() as conn:
            conn.execute(text(f'DROP DATABASE IF EXISTS "{worker_db}"'))
            conn.execute(text(f'CREATE DATABASE "{worker_db}"'))
        mp.setenv("POSTGRES_DB", worker_db)

from fastapi.testclient import TestClient

from mealie.app import app
from mealie.core import config
from mealie.db.db_setup import SessionLocal, generate_session
from mealie.db.init_db import main
from tests import data as test_data
from tests.fixtures import *  # noqa: F403 F401

main()


def override_get_db():
    try:
        db = SessionLocal()
        yield db
    finally:
        db.close()


@fixture(scope="session")
def api_client():
    app.dependency_overrides[generate_session] = override_get_db

    yield TestClient(app)

    with contextlib.suppress(Exception):
        settings = config.get_app_settings()
        settings.DB_PROVIDER.db_path.unlink()  # Handle SQLite Provider


@fixture(autouse=True)
def isolate_session_cookies(api_client: TestClient):
    """Stops one test's login from authenticating the next test's requests.

    `api_client` is session-scoped, and the server sets a session cookie on every login, so its jar
    accumulates real credentials as the suite runs. Without this, a request that deliberately sends
    no Authorization
... [13851 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; cat tests/fixtures/fixture_users.py tests/fixtures/fixture_multitenant.py; grep -rn "test_recipe_crud" --include=*.py --include=*.md --include=*.toml --include=*.yml --include=*.json --exclude-dir=node_modules --exclude-dir=.pytest_cache . | head; grep -n -A8 "pytest" pyproject.toml | head -40; ls tests/integration_tests spec/product spec/technical; ls tests/data/recipes 2>/dev/null | head
````
<details><summary>result, 15464 chars</summary>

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
        api_routes.admin_households,
        json={
            "name": household_name,
            "groupId": group["id"],
        },
        headers=admin_token,
    )

    user_data = {
        "fullName": utils.random_string(),
        "username": utils.random_string(),
        "email": utils.random_email(),
        "password": "useruser",
        "group": group["name"],

... [12964 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie; cat spec/technical/code.md spec/product/general.md; ls -R spec/product; grep -rniE "slug|recipe|duplicat|organizer|cookbook|import" spec/product --include=*.md | grep "^[^:]*:##" 
````
<details><summary>result, 20637 chars</summary>

````
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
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

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on,
... [18137 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie; uv run --frozen pytest -p no:logging -n 2 -q tests/integration_tests/user_recipe_tests/test_recipe_crud.py --durations=25 2>&1 | tail -45; uv run --frozen pytest -p no:logging -q tests/integration_tests/user_recipe_tests/test_recipe_crud.py --cov=mealie 2>&1 | tail -3; uv run --frozen python -c "import coverage;print(coverage.__version__)"
````
<details><summary>result, 6377 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:16:19: Running upgrade be568e39ffdf -> 1fe4bd37ccc8, add households filter to meal plans
[INFO|migration|L611] 2027-01-01T17:16:19: Running upgrade 1fe4bd37ccc8 -> 602927e1013e, 'add the rest of the schema.org nutrition properties'
[INFO|migration|L611] 2027-01-01T17:16:19: Running upgrade 602927e1013e -> 86054b40fd06, added query_filter_string to cookbook and mealplan
[INFO|migration|L611] 2027-01-01T17:16:19: Running upgrade 86054b40fd06 -> 3897397b4631, 'Add summary to recipe instructions'
[INFO|migration|L611] 2027-01-01T17:16:19: Running upgrade 3897397b4631 -> b1020f328e98, add recipe yield quantity
[INFO|migration|L611] 2027-01-01T17:16:19: Running upgrade b1020f328e98 -> b9e516e2d3b3, add household to recipe last made, household to foods, and household to tools
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T17:16:19: Running new model migration (migrate_recipe_last_made_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T17:16:19: Running new model migration (migrate_foods_on_hand_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T17:16:19: Running new model migration (migrate_tools_on_hand_to_household)
[INFO|migration|L611] 2027-01-01T17:16:19: Running upgrade b9e516e2d3b3 -> 7cf3054cbbcc, remove instructions index
[INFO|migration|L611] 2027-01-01T17:16:19: Running upgrade 7cf3054cbbcc -> d7b3ce6fa31a, empty migration to fix food flag data
[INFO|migration|L611] 2027-01-01T17:16:19: Running upgrade d7b3ce6fa31a -> e6bb583aac2d, 'Add label notifier CRUD bools'
[INFO|migration|L611] 2027-01-01T17:16:19: Running upgrade e6bb583aac2d -> 1d9a002d7234, 'Add referenced_recipe to ingredients'
[INFO|migration|L611] 2027-01-01T17:16:19: Running upgrade 1d9a002d7234 -> a39c7f1826e3, add unit standardization fields
[INFO|migration|L611] 2027-01-01T17:16:19: Running upgrade a39c7f1826e3 -> cdc93edaf73d, 'Add mealplan updated and deleted to group notifier options'
[INFO|migration|L611] 2027-01-01T17:16:19: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T17:16:20: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T17:16:20: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T17:16:20: Secrets directory '/run/secrets' do
... [3877 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie; S=/tmp/tidy; mkdir -p $S; T=tests/integration_tests/user_recipe_tests/test_recipe_crud.py
uv run --frozen pytest -p no:logging -n 2 $T --durations=20 > $S/before.log 2>&1; grep -E "passed|failed|^[0-9.]+s " $S/before.log | tail -30
COVERAGE_FILE=$S/cov.before uv run --frozen coverage run --branch --source=mealie --concurrency=thread,greenlet -m pytest -p no:logging $T > $S/cov.log 2>&1; tail -3 $S/cov.log; git status --short
````
<details><summary>result, 2767 chars</summary>

````
1.71s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_url
1.52s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_html_or_json_stream_invalid_data[malformed-json]
1.15s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_recipe_duplicate_names_across_households
1.07s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_get_random_order
0.99s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_many[True]
0.97s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_recipe_more_than_ten_times
0.95s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_recipe_recursion_valid_branched_chain
0.94s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_get_cookbook_recipes_not_made_recently
0.82s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_many[False]
0.73s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_get_recipe_by_slug_or_id
0.72s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_get_recipes_organizer_filter[categories]
0.64s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_patch_organizer_name_and_slug_match_different_rows[recipeCategory-organizers_categories]
0.62s setup    tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_sub_recipe_resolves_within_same_group
0.61s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_patch_reuses_organizer_with_colliding_slug[tags-organizers_tags]
0.56s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_recipe_recursion_cycle_three_level
0.55s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_recipe_recursion_valid_linear_chain
0.54s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_get_recipes_organizer_filter[tags]
0.54s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_patch_organizer_name_and_slug_match_different_rows[tools-organizers_tools]
0.53s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_patch_reuses_organizer_with_colliding_slug[tools-organizers_tools]
0.53s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_patch_organizer_name_and_slug_match_different_ro
... [267 more characters]
````
</details>

I'm measuring the file's runtime and coverage before changing it, so I can compare afterwards. One test already fails, and I'm checking why.


**13. Bash** 
````
cd /work/mealie; S=/tmp/tidy; T=tests/integration_tests/user_recipe_tests/test_recipe_crud.py
grep -E "^FAILED|^E " $S/before.log | head -20
COVERAGE_FILE=$S/cov.before uv run --frozen coverage run --branch --source=mealie --concurrency=thread -m pytest -p no:logging $T > $S/cov.log 2>&1; grep -E "passed|failed" $S/cov.log | tail -3; ls $S
````
<details><summary>result, 225 chars</summary>

````
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
66 passed in 22.86s
before.log
cov.before
cov.log
````
</details>

**14. Bash** 
````
cd /work/mealie; cat mealie/services/recipe/recipe_service.py | sed -n 60,700p
````
<details><summary>result, 27575 chars</summary>

````
        self.translator = translator
        self.t = translator.t

        super().__init__()


class RecipeService(RecipeServiceBase):
    def _get_recipe(self, data: str | UUID, key: str | None = None) -> RecipeOut:
        recipe = self.group_recipes.get_one(data, key)
        if recipe is None:
            raise exceptions.NoEntryFound("Recipe not found.")
        return recipe

    def can_delete(self, recipe_slugs: list[str]) -> bool:
        if self.user.admin:
            return True

        # Deletion requires ownership; collaborative editing rules (can_update) do not apply
        model = self.group_recipes.model
        owned_count = self.group_recipes.session.scalar(
            sa.select(sa.func.count())
            .select_from(model)
            .where(
                model.slug.in_(recipe_slugs),
                model.group_id == self.user.group_id,
                model.user_id == self.user.id,
            )
        )
        return owned_count == len(recipe_slugs)

    def can_update(self, recipe_slugs: list[str]) -> bool:
        if self.user.admin:
            return True

        sql = dedent(
            """
            SELECT
                CASE
                    WHEN COUNT(*) = SUM(
                        CASE
                            -- User owns the recipe
                            WHEN r.user_id = :user_id THEN 1

                            -- Not owner: check if recipe is locked
                            WHEN COALESCE(rs.locked, TRUE) = TRUE THEN 0

                            -- Different household: check household policy
                            WHEN
                                u.household_id != :household_id
                                AND COALESCE(hp.lock_recipe_edits_from_other_households, TRUE) = TRUE
                            THEN 0

                            -- All other cases: can update
                            ELSE 1
                        END
                    ) THEN 1
                    ELSE 0
                END AS all_can_update
            FROM recipes r
            LEFT JOIN recipe_settings rs ON rs.recipe_id = r.id
            LEFT JOIN users u ON u.id = r.user_id
            LEFT JOIN households h ON h.id = u.household_id
            LEFT JOIN household_preferences hp ON hp.household_id = h.id
            WHERE r.slug IN :recipe_slugs AND r.group_id = :group_id;
            """
        )

        result = self.repos.session.execute(
            sa.text(sql).bindparams(sa.bi
... [25075 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie; cat mealie/routes/recipe/recipe_crud_routes.py; cat mealie/services/scraper/scraper.py; grep -rn "def _resolve\|slug ==\|def get_or_create\|def _get_or_create\|def auto_init" mealie/db/models/_model_utils mealie/repos mealie/db/models/recipe | head -30; grep -rn "reference itself" mealie | head
````
<details><summary>result, 2173 chars</summary>

````
<persisted-output>
Output too large (47.2KB). Full output saved to: /root/.claude/projects/-work-mealie/7eaae04b-fb4a-412a-abd5-2040d1b746ba/tool-results/by2if7dt2.txt

Preview (start and end):
import asyncio
from collections import defaultdict
from collections.abc import AsyncIterable, Awaitable, Callable
from pathlib import PurePosixPath
from shutil import copyfileobj
from typing import Annotated, Any, BinaryIO
from urllib.parse import unquote, urlparse
from uuid import UUID, uuid4

import orjson
import sqlalchemy
import sqlalchemy.exc
from fastapi import (
    BackgroundTasks,
    Depends,
    File,
    Form,
    HTTPException,
    Path,
    Query,
    Request,
    status,
)
[… 45.3KB omitted …]
mealie/repos/repository_recipes.py:150:                                self.model.slug == document.slug,
mealie/repos/repository_recipes.py:253:    def _resolve_organizer(self, model: type[Tag] | type[Category] | type[Tool], name: str) -> dict:
mealie/repos/repository_recipes.py:286:                    sa.select(model).where(in_group, model.slug == slug)
mealie/repos/repository_recipes.py:538:        stmt = sa.select(RecipeModel).filter(RecipeModel.group_id == group_id, RecipeModel.slug == slug)
mealie/lang/messages/en-US.json:91:        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
mealie/lang/messages/lt-LT.json:91:        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
mealie/lang/messages/ja-JP.json:91:        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
mealie/lang/messages/gl-ES.json:91:        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
mealie/lang/messages/vi-VN.json:91:        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
mealie/lang/messages/af-ZA.json:91:        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
mealie/lang/messages/en-GB.json:91:        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
</persisted-output>
````
</details>

**16. Bash** 
````
cd /work/mealie; sed -n 225,310p mealie/repos/repository_recipes.py; sed -n 700,900p mealie/services/recipe/recipe_service.py; cat mealie/routes/recipe/recipe_crud_routes.py | sed -n 140,380p
````
<details><summary>result, 20189 chars</summary>

````
        return self._count_attribute(
            attribute_name=RecipeModel.tags,
            attr_match=None,
            count=count,
            override_schema=override_schema,
        )

    def _uuids_for_items(self, items: list[UUID | str] | None, model: type[SqlAlchemyBase]) -> list[UUID] | None:
        if not items:
            return None
        ids: list[UUID] = []
        slugs: list[str] = []

        for i in items:
            if isinstance(i, UUID):
                ids.append(i)
            else:
                try:
                    i_as_uuid = UUID(i)
                    ids.append(i_as_uuid)
                except ValueError:
                    slugs.append(i)

        if not slugs:
            return ids
        additional_ids = self.session.execute(sa.select(model.id).filter(model.slug.in_(slugs))).scalars().all()
        return ids + additional_ids

    def _resolve_organizer(self, model: type[Tag] | type[Category] | type[Tool], name: str) -> dict:
        """Look up an organizer (tag/category/tool) by name in this group, creating it if absent.

        Matching is by name first, then by slug. Names are not unique per group, but the slug is
        (`tags_slug_group_id_key` and friends), so a name that only differs by characters the slug
        drops -- "Veggie!" against an existing "Veggie" -- must resolve to the existing row. Without
        the slug lookup the insert violates that constraint and the request fails with a misleading
        "Recipe already exists".

        A name that slugifies to nothing is left to the insert, so it still fails the constraint
        rather than matching some other organizer. Emoji and punctuation-only names all share the
        empty slug, so matching on it would let "🔥" silently resolve to an existing "🍕".

        The two lookups are separate queries rather than one `or_` because a name and a slug can
        point at different rows: on a database whose `lower()` only folds ASCII, "Ξηροί καρποί" and
        "ξηροί καρποί" are distinct names with distinct slugs, yet the first name-matches the
        second and slug-matches itself. Combining them matches both rows and
        `scalar_one_or_none()` raises `MultipleResultsFound`. Name wins when both match, as above.

        Race-safe under concurrent updates: if two requests create the same organizer name
        at once, the loser's IntegrityError is caught and it re-selects the winner's row
        instead of erroring or creating a dup
... [17689 more characters]
````
</details>

**17. Bash** 
````
mkdir -p /work/mealie/tests/utils; cd /work/mealie
cat > tests/utils/recipe_api.py <<'EOF'
"""Shortcuts for the recipe requests that many tests start from"""

from fastapi.testclient import TestClient

from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def create_recipe(api_client: TestClient, user: TestUser, name: str | None = None) -> str:
    """Creates a recipe by name and returns its slug"""
    response = api_client.post(api_routes.recipes, json={"name": name or random_string()}, headers=user.token)
    assert response.status_code == 201
    return response.json()


def get_recipe(api_client: TestClient, user: TestUser, slug_or_id: str) -> dict:
    response = api_client.get(api_routes.recipes_slug(slug_or_id), headers=user.token)
    assert response.status_code == 200
    return response.json()
EOF
D=tests/integration_tests/user_recipe_tests

cat > $D/test_recipe_create_from_web.py <<'EOF'
"""Creating a recipe from a web page: by URL, or from pasted HTML or schema.org JSON"""

import json

import pytest
from bs4 import BeautifulSoup
from fastapi.testclient import TestClient
from httpx import Headers, Response
from pytest import MonkeyPatch

import mealie.services.scraper.recipe_scraper as recipe_scraper_module
from mealie.pkgs.safehttp.fetch import FetchResult
from mealie.pkgs.safehttp.transport import AsyncSafeTransport
from mealie.services.recipe.recipe_data_service import RecipeDataService
from mealie.services.scraper.recipe_scraper import DEFAULT_SCRAPER_STRATEGIES
from mealie.services.scraper.scraper import ParserErrors
from tests.utils import api_routes
from tests.utils.fixture_schemas import TestUser
from tests.utils.helpers import parse_sse_events
from tests.utils.recipe_data import RecipeSiteTestCase, get_recipe_test_cases
from tests.utils.recipe_api import get_recipe

test_cases = get_recipe_test_cases()
plain_site = test_cases[0]
tagged_site = next(case for case in test_cases if case.include_tags)


@pytest.fixture(autouse=True)
def scraped_images(monkeypatch: MonkeyPatch) -> list[str]:
    """Replaces the image download, and records which recipes asked for an image"""
    recipe_ids: list[str] = []

    async def scrape_image(self: RecipeDataService, *_):
        recipe_ids.append(str(self.recipe_id))
        return "TEST_IMAGE"

    monkeypatch.setattr(RecipeDataService, "scrape_image", scrape_image)
    return recipe_ids


def serve_page(monkeypatch: MonkeyPatch, site: RecipeSiteTestCase) -> None:
    """Answers every request of the scraper with the stored page, so that nothing goes over the network"""
    html = site.html_file.read_text()

    async def fetch(url: str) -> FetchResult:
        return FetchResult(b"<html></html>", 200, url, Headers(), "utf-8")

    async def get_html(self, url: str) -> str:
        return html

    async def empty_response(*args, **kwargs):
        return Response(200, content=b"")

    monkeypatch.setattr(recip
... [31746 more characters]
````
<details><summary>result, 2032 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.88ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 4ms
1 file reformatted, 8 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 1 error (1 fixed, 0 remaining).
  192 tests/integration_tests/user_recipe_tests/test_recipe_create_from_web.py
   49 tests/integration_tests/user_recipe_tests/test_recipe_duplicate.py
  102 tests/integration_tests/user_recipe_tests/test_recipe_list.py
   68 tests/integration_tests/user_recipe_tests/test_recipe_names.py
   78 tests/integration_tests/user_recipe_tests/test_recipe_organizer_names.py
   44 tests/integration_tests/user_recipe_tests/test_recipe_read_delete.py
   92 tests/integration_tests/user_recipe_tests/test_recipe_sub_recipes.py
  127 tests/integration_tests/user_recipe_tests/test_recipe_update.py
   20 tests/utils/recipe_api.py
  772 total
E       AssertionError: assert [{'id': 'b9b7...k1vti2', ...}] == [{'id': 'f20f...0zl4qv', ...}]
E         
E         At index 0 diff: {'id': 'b9b70aaf-7ec8-419c-857e-8ac3567f70e7', 'groupId': 'fe2d481f-0b2a-4e64-9931-325d44cf5518', 'name': 'jzxm0zl4qv', 'slug': 'jzxm0zl4qv', 'recipeCount': 0} != {'id': 'f20f1f49-8dd6-472f-89d7-444efdf81efa', 'groupId': 'fe2d481f-0b2a-4e64-9931-325d44cf5518', 'name': 'gva5k1vti2', 'slug': 'gva5k1vti2', 'recipeCount': 0}
E         Use -v to get more diff
FAILED tests/integration_tests/user_recipe_tests/test_recipe_duplicate.py::test_duplicate
````
</details>

**18. Bash** 
````
cd /work/mealie; S=/tmp/tidy; D=tests/integration_tests/user_recipe_tests
python3 - <<'EOF'
p="tests/integration_tests/user_recipe_tests/test_recipe_duplicate.py"
s=open(p).read()
s=s.replace('''    assert copy["recipeCategory"] == original["recipeCategory"]
''','''    assert {c["id"] for c in copy["recipeCategory"]} == {c.id.__str__() for c in recipe_categories}
''')
s=s.replace('c.id.__str__()','str(c.id)')
open(p,"w").write(s)
EOF
F=$(ls $D/test_recipe_{create_from_web,names,update,duplicate,read_delete,sub_recipes,organizer_names,list}.py)
uv run --frozen ruff format $F tests/utils/recipe_api.py 2>&1 | tail -1; uv run --frozen ruff check $F tests/utils/recipe_api.py 2>&1 | tail -3
for i in 1 2 3; do uv run --frozen pytest -q -p no:logging -n 2 $F > $S/after.log 2>&1; grep -E "^FAILED|passed|failed" $S/after.log | tail -5; done
for f in $F; do uv run --frozen pytest -q -p no:logging $f 2>&1 | grep -E "passed|failed" | tail -1; done
COVERAGE_FILE=$S/cov.after uv run --frozen coverage run --branch --source=mealie --concurrency=thread -m pytest -p no:logging $F > $S/cov2.log 2>&1; grep -E "passed|failed" $S/cov2.log | tail -1
cat > $S/cmp.py <<'EOF'
import coverage,sys
def load(p):
    d=coverage.CoverageData(p); d.read()
    return {f:set(d.arcs(f) or []) for f in d.measured_files()}
a,b=load("/tmp/tidy/cov.before"),load("/tmp/tidy/cov.after")
for f in sorted(a):
    lost={l for arc in a[f] for l in arc if l>0}-{l for arc in b.get(f,()) for l in arc if l>0}
    if lost: print(f.split("mealie/",2)[-1], sorted(lost))
print("before", sum(len({l for x in v for l in x if l>0}) for v in a.values()), "after", sum(len({l for x in v for l in x if l>0}) for v in b.values()))
EOF
uv run --frozen python $S/cmp.py
````
<details><summary>result, 1059 chars</summary>

````
9 files left unchanged
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
48 passed in 15.11s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.23ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
repos/repository_generic.py [201, 202, 203, 204, 205, 206, 208, 209, 214, 215, 217]
schema/recipe/recipe_ingredient.py [83]
schema/response/pagination.py [69, 70, 91, 93, 94, 95, 97]
services/scraper/scraper.py [102, 103, 104]
before 15808 after 15813
````
</details>

The test count and coverage lines are missing from that output, so I'm rerunning with exit codes visible and looking at the few lines that are no longer covered.


**19. Bash** 
````
cd /work/mealie; S=/tmp/tidy; D=tests/integration_tests/user_recipe_tests
F=$(ls $D/test_recipe_{create_from_web,names,update,duplicate,read_delete,sub_recipes,organizer_names,list}.py)
for i in 1 2 3; do uv run --frozen pytest -p no:logging -n 2 $F > $S/run$i.log 2>&1; echo "exit $?"; grep -aE "^FAILED|[0-9]+ (passed|failed)" $S/run$i.log | tail -5; done
for f in $F; do uv run --frozen pytest -p no:logging $f > $S/one.log 2>&1; echo "$f exit $? $(grep -aoE '[0-9]+ (passed|failed).*' $S/one.log | tail -1)"; done
grep -a -E "passed|failed|skipped" $S/cov2.log | tail -3
sed -n 190,222p mealie/repos/repository_generic.py; sed -n 78,85p mealie/schema/recipe/recipe_ingredient.py; sed -n 62,100p mealie/schema/response/pagination.py; sed -n 95,106p mealie/services/scraper/scraper.py
````
<details><summary>result, 4161 chars</summary>

````
exit 0
48 passed in 25.92s
exit 0
48 passed in 23.86s
exit 0
48 passed in 24.90s
tests/integration_tests/user_recipe_tests/test_recipe_create_from_web.py exit 0 12 passed in 2.82s
tests/integration_tests/user_recipe_tests/test_recipe_duplicate.py exit 0 1 passed in 1.23s
tests/integration_tests/user_recipe_tests/test_recipe_list.py exit 0 4 passed in 2.60s
tests/integration_tests/user_recipe_tests/test_recipe_names.py exit 0 6 passed in 2.17s
tests/integration_tests/user_recipe_tests/test_recipe_organizer_names.py exit 0 6 passed in 3.01s
tests/integration_tests/user_recipe_tests/test_recipe_read_delete.py exit 0 6 passed in 1.65s
tests/integration_tests/user_recipe_tests/test_recipe_sub_recipes.py exit 0 5 passed in 1.56s
tests/integration_tests/user_recipe_tests/test_recipe_update.py exit 0 8 passed in 1.93s
48 passed in 15.11s
            self.session.add(new_document)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        self.session.refresh(new_document)

        return self.schema.model_validate(new_document)

    def create_many(self, data: Iterable[Schema | BaseModel | dict]) -> list[Schema]:
        new_documents = []
        try:
            for document in data:
                document = document if isinstance(document, dict) else document.model_dump()
                new_document = self.model(session=self.session, **document)
                new_documents.append(new_document)

            self.session.add_all(new_documents)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        for created_document in new_documents:
            self.session.refresh(created_document)

        return [self.schema.model_validate(x) for x in new_documents]

    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> Schema:
        """Update a database entry.
        Args:
            session (Session): Database Session
        return "" if v is None else v

    @field_validator("extras", mode="before")
    def convert_extras_to_dict(cls, v):
        if isinstance(v, dict):
            return v

        return {x.key_name: x.value for x in v} if v else {}

    def _set_next(self, route: str, query_params: dict[str, Any]) -> None:
        if self.page >= self.total_pages:
            self.next = None
            return

        # combine params with base route
        query_params["page"] = self.page + 1
  
... [1661 more characters]
````
</details>

**20. Bash** 
````
cd /work/mealie; S=/tmp/tidy; D=tests/integration_tests/user_recipe_tests
git show HEAD:$D/test_recipe_crud.py > $D/test_zz_old_crud.py
cat > $S/mut.py <<'EOF'
import sys,subprocess,glob
sv="mealie/services/recipe/recipe_service.py"; rp="mealie/repos/repository_recipes.py"; sc="mealie/schema/recipe/recipe.py"
M=[
("no cycle check",sv,"        if recipe_id in path:\n            return True","        if recipe_id in path:\n            return False"),
("cycle: no backtracking",sv,"            path.discard(recipe_id)","            pass"),
("only direct cycle",sv,"                if self.has_recursive_recipe_link(sub_recipe, path):","                if str(sub_recipe.id) in path:"),
("no slug fallback",rp,"if existing is None and slug:","if False:"),
("empty slug matches",rp,"if existing is None and slug:","if existing is None:"),
("slug before name",rp,"where(in_group, name_matches)).scalar_one_or_none()","where(in_group, model.slug == slug)).scalar_one_or_none()"),
("keeps unknown ingredient refs",sv,"ref for ref in instruction.ingredient_references if ref.reference_id in current_ingredient_reference_ids","ref for ref in instruction.ingredient_references"),
("sub recipe slug not found ignored",sv,"raise exceptions.NoEntryFound(f\"Referenced recipe '{ref.slug}' not found in this group\")","continue"),
("duplicate keeps ref ids",sv,'update={"reference_id": new_reference_id}','update={}'),
("duplicate keeps image key",sv,"draft.image = cache.cache_key.new_key() if old_recipe.image else None","draft.image = old_recipe.image"),
("PUT without name allowed",sv,"        if not update_data.name:\n","        if False:\n"),
("update_many ignores all but first",sv,"","") ,
]
old=["tests/integration_tests/user_recipe_tests/test_zz_old_crud.py"]
new=[f"tests/integration_tests/user_recipe_tests/test_recipe_{n}.py" for n in "create_from_web names update duplicate read_delete sub_recipes organizer_names list".split()]
for name,f,a,b in M:
    if not a: continue
    src=open(f).read()
    if src.count(a)<1: print("NOMATCH",name); continue
    open(f,"w").write(src.replace(a,b,1))
    try:
        res=[]
        for files in (old,new):
            r=subprocess.run(["uv","run","--frozen","pytest","-x","-p","no:logging",*files],capture_output=True,text=True,errors="replace")
            res.append({0:"MISSED",1:"caught"}.get(r.returncode,f"exit{r.returncode}"))
        print(f"{name}: old={res[0]} new={res[1]}",flush=True)
    finally:
        open(f,"w").write(src)
EOF
timeout 580 uv run --frozen python $S/mut.py; rm $D/test_zz_old_crud.py; git status --short
````
<details><summary>result, 1761 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.29ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
no cycle check: old=caught new=caught
cycle: no backtracking: old=caught new=caught
only direct cycle: old=caught new=caught
no slug fallback: old=caught new=caught
empty slug matches: old=caught new=caught
slug before name: old=caught new=caught
keeps unknown ingredient refs: old=caught new=caught
sub recipe slug not found ignored: old=caught new=caught
duplicate keeps ref ids: old=caught new=caught
duplicate keeps image key: old=MISSED new=caught
PUT without name allowed: old=caught new=caught
D  tests/integration_tests/user_recipe_tests/test_recipe_crud.py
?? tests/integration_tests/user_recipe_tests/test_recipe_create_from_web.py
?? tests/integration_tests/user_recipe_tests/test_recipe_duplicate.py
?? tests/integration_tests/user_recipe_tests/test_recipe_list.py
?? tests/integration_tests/user_recipe_tests/test_recipe_names.py
?? tests/integration_tests/user_recipe_tests/test_recipe_organizer_names.py
?? tests/integration_tests/user_recipe_tests/test_recipe_read_delete.py
?? tests/integration_tests/user_recipe_tests/test_recipe_sub_recipes.py
?? tests/integration_tests/user_recipe_tests/test_recipe_update.py
?? tests/utils/recipe_api.py
````
</details>

**21. Bash** 
````
cd /work/mealie; S=/tmp/tidy; D=tests/integration_tests/user_recipe_tests
grep -rn "def create_recipe_slug" -A14 mealie/schema/recipe/recipe.py; grep -rn "pagination_seed\|paginationSeed" mealie/repos/repository_generic.py | head; grep -n "max_retries\|(%d)\|({i})\|slug}-\|suffix" mealie/repos/repository_recipes.py | head -20; grep -n "include_tags\|include_categories\|tools" mealie/services/scraper/scraper.py mealie/services/scraper/cleaner.py mealie/routes/recipe/recipe_crud_routes.py | head -20
````
<details><summary>result, 3070 chars</summary>

````
41:def create_recipe_slug(name: str, max_length: int = 250) -> str:
42-    """Generate a slug from a recipe name, truncating to a reasonable length.
43-
44-    Args:
45-        name: The recipe name to create a slug from
46-        max_length: Maximum length for the slug (default: 250)
47-
48-    Returns:
49-        A truncated slug string
50-
51-    Raises:
52-        ValueError: If the name cannot be converted to a valid slug
53-    """
54-    generated_slug = slugify(name)
55-    if not generated_slug:
432:            return self._select_random_page(query, pagination.pagination_seed, offset, limit), count, total_pages
495:            shuffled_ids = self._shuffled_ids(query, request_query.pagination_seed)
126:        max_retries = 10
128:        name_suffix = 0
130:        for i in range(1, max_retries + 1):
135:                if i >= max_retries:
141:                    name_suffix += 1
142:                    suffix = f"-{name_suffix}"
143:                    base_slug = create_recipe_slug(original_name, max_length=250 - len(suffix)).rstrip("-")
144:                    document.name = f"{original_name} ({name_suffix})"
145:                    document.slug = f"{base_slug}{suffix}"
157:        raise RuntimeError(f"Failed to create recipe '{original_name}' after {max_retries} attempts")
mealie/services/scraper/scraper.py:33:    include_tags: bool = False,
mealie/services/scraper/scraper.py:34:    include_categories: bool = False,
mealie/services/scraper/scraper.py:59:        include_tags=include_tags,
mealie/services/scraper/scraper.py:60:        include_categories=include_categories,
mealie/services/scraper/cleaner.py:2:import functools
mealie/services/scraper/cleaner.py:477:@functools.lru_cache
mealie/services/scraper/cleaner.py:708:def clean_tools(data: typing.Any) -> list[str]:
mealie/services/scraper/cleaner.py:712:    tools = []
mealie/services/scraper/cleaner.py:717:            tools.append(clean_string(tool))
mealie/services/scraper/cleaner.py:719:    return tools
mealie/routes/recipe/recipe_crud_routes.py:370:                include_tags=req.include_tags,
mealie/routes/recipe/recipe_crud_routes.py:371:                include_categories=req.include_categories,
mealie/routes/recipe/recipe_crud_routes.py:396:            new_recipe = self.service.create_from_mealie_export(recipe, req.include_tags, req.include_categories)
mealie/routes/recipe/recipe_crud_routes.py:405:        if extras and req.include_tags:
mealie/routes/recipe/recipe_crud_routes.py
... [570 more characters]
````
</details>

**22. Bash** 
````
cd /work/mealie; S=/tmp/tidy; D=tests/integration_tests/user_recipe_tests
sed -n 380,420p mealie/routes/recipe/recipe_crud_routes.py; grep -n "def _shuffled_ids" -A12 mealie/repos/repository_generic.py
git show HEAD:$D/test_recipe_crud.py > $D/test_zz_old_crud.py
python3 - <<'EOF'
p="/tmp/tidy/mut.py"; s=open(p).read()
a=s.index("M=["); b=s.index("old=[")
M='''M=[
("suffix restarts at 2",rp,"name_suffix = 0","name_suffix = 1"),
("long slug not shortened for suffix",rp,"max_length=250 - len(suffix)","max_length=250"),
("empty slug allowed",sc,"    if not generated_slug:","    if False:"),
("seed ignored","mealie/repos/repository_generic.py","def _shuffled_ids(","def _shuffled_ids_unused("),
("tools dropped on import","mealie/routes/recipe/recipe_crud_routes.py","recipe.tools = [ToolDraft","recipe.tools_unused = [ToolDraft"),
("imported tags dropped","mealie/routes/recipe/recipe_crud_routes.py","if extras and req.include_tags:","if False:"),
("stream swallows errors","mealie/routes/recipe/recipe_crud_routes.py","event=SSEDataEventStatus.ERROR,","event=SSEDataEventStatus.PROGRESS,"),
("no sub recipe id on slug",sv,"                    ref.id = recipe.id\\n","                    pass\\n"),
]
'''
s=s[:a]+M+s[b:]
s=s.replace('src=open(f).read()','src=open(f).read()\n    if name=="seed ignored": a,b="request_query.pagination_seed)","\'fixed\')"')
open(p,"w").write(s)
EOF
timeout 580 uv run --frozen python $S/mut.py 2>&1 | grep -E "old=|NOMATCH|Error"; rm $D/test_zz_old_crud.py; git status --short mealie $D
````
<details><summary>result, 3493 chars</summary>

````
        The web scraper only reads schema.org data and rebuilds the recipe from it, which would
        lose the structure a Mealie export carries (ingredient foods and units, step links,
        organizers), so a recognised export never reaches it.
        """
        if (export := parse_mealie_export(req.data)) is not None:
            return self._create_recipe_from_mealie_export(req, export)

        if req.data.startswith("{"):
            req.data = RecipeScraperPackage.ld_json_to_html(req.data)

        return self._create_recipe_from_web(req)

    def _create_recipe_from_mealie_export(
        self, req: ScrapeRecipeData, recipe: dict[str, Any]
    ) -> AsyncIterable[ServerSentEvent]:
        async def create(_: Callable[[str], Awaitable[None]]) -> str:
            new_recipe = self.service.create_from_mealie_export(recipe, req.include_tags, req.include_categories)
            self._publish_recipe_created(new_recipe)
            return new_recipe.slug

        return self._stream_recipe_creation(create)

    def _finish_recipe_from_web(
        self, req: ScrapeRecipe | ScrapeRecipeData, recipe: RecipeDraft, extras: ScrapedExtras | None
    ) -> str:
        if extras and req.include_tags:
            ctx = ScraperContext(self.repos)
            recipe.tags = [TagDraft.model_validate(tag) for tag in extras.use_tags(ctx)]

        if extras and req.include_categories:
            ctx = ScraperContext(self.repos)
            recipe.recipe_category = [CategoryDraft.model_validate(category) for category in extras.use_categories(ctx)]

        if extras:
            ctx = ScraperContext(self.repos)
            recipe.tools = [ToolDraft.model_validate(tool) for tool in extras.use_tools(ctx)]

        new_recipe = self.service.create_one(recipe)
        self._publish_recipe_created(new_recipe)
        return new_recipe.slug

442:    def _shuffled_ids(self, query: Select, seed: str | None) -> list:
443-        """
444-        All ids the query matches, in a random order that is stable for a given seed.
445-
446-        Shuffled outside of the database, since not all databases can seed their random function.
447-        """
448-        ids = self.session.execute(query.with_only_columns(self.model.id)).scalars().all()
449-        positions = list(range(len(ids)))
450-        random.Random(seed).shuffle(positions)
451-
452-        shuffled = list(ids)
453-        for id_, position in zip(ids, positions, strict=True):
454-            shuffled[position] = id_
s
... [993 more characters]
````
</details>

One of my mutations, "seed ignored", changed the wrong code path. I'll redo it on the line that does the shuffle.


**23. Bash** 
````
cd /work/mealie; S=/tmp/tidy; D=tests/integration_tests/user_recipe_tests
git show HEAD:$D/test_recipe_crud.py > $D/test_zz_old_crud.py
python3 - <<'EOF'
p="/tmp/tidy/mut.py"; s=open(p).read()
a=s.index("M=["); b=s.index("old=[")
s=s[:a]+'''M=[("seed ignored","mealie/repos/repository_generic.py","random.Random(seed)","random.Random('fixed')")]
'''+s[b:]
s=s.replace('\n    if name=="seed ignored": a,b="request_query.pagination_seed)","\'fixed\')"','')
open(p,"w").write(s)
EOF
timeout 300 uv run --frozen python $S/mut.py 2>&1 | grep -E "old=|NOMATCH"; rm $D/test_zz_old_crud.py; git status --short mealie
sh ci/check-spec.sh main >/dev/null 2>&1; echo "spec before commit: $?"
git add -A $D tests/utils/recipe_api.py
git commit -q -F - <<'EOF'
test: split and shorten the recipe CRUD tests

test_recipe_crud.py becomes eight files by subject, with shared request
helpers in tests/utils/recipe_api.py. Tests that proved the same are merged,
and each test now creates what it reads, so none depends on another's order.

Spec: none (tests only, no behaviour changes)
EOF
git status --short; sh ci/check-spec.sh main; echo "spec check: $?"; git diff --stat HEAD~1 | tail -12; git diff HEAD~1 --numstat
````
<details><summary>result, 1618 chars</summary>

````
seed ignored: old=caught new=caught
spec before commit: 0
🔍 5 Total (in 11ms) 🔗 3 Unique ✅ 3 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
spec check: 0
 .../test_recipe_create_from_web.py                 |  192 ++
 .../user_recipe_tests/test_recipe_crud.py          | 1921 --------------------
 .../user_recipe_tests/test_recipe_duplicate.py     |   49 +
 .../user_recipe_tests/test_recipe_list.py          |  102 ++
 .../user_recipe_tests/test_recipe_names.py         |   68 +
 .../test_recipe_organizer_names.py                 |   78 +
 .../user_recipe_tests/test_recipe_read_delete.py   |   44 +
 .../user_recipe_tests/test_recipe_sub_recipes.py   |   92 +
 .../user_recipe_tests/test_recipe_update.py        |  127 ++
 tests/utils/recipe_api.py                          |   20 +
 10 files changed, 772 insertions(+), 1921 deletions(-)
192	0	tests/integration_tests/user_recipe_tests/test_recipe_create_from_web.py
0	1921	tests/integration_tests/user_recipe_tests/test_recipe_crud.py
49	0	tests/integration_tests/user_recipe_tests/test_recipe_duplicate.py
102	0	tests/integration_tests/user_recipe_tests/test_recipe_list.py
68	0	tests/integration_tests/user_recipe_tests/test_recipe_names.py
78	0	tests/integration_tests/user_recipe_tests/test_recipe_organizer_names.py
44	0	tests/integration_tests/user_recipe_tests/test_recipe_read_delete.py
92	0	tests/integration_tests/user_recipe_tests/test_recipe_sub_recipes.py
127	0	tests/integration_tests/user_recipe_tests/test_recipe_update.py
20	0	tests/utils/recipe_api.py
````
</details>

I split `test_recipe_crud.py` into eight files and committed it on this branch. It went from 1921 lines to 772 including a small shared helper, which is 40% of the original. Nothing under `mealie/` changed.

| File in `user_recipe_tests/` | Subject |
|---|---|
| `test_recipe_create_from_web.py` | import from a URL, HTML or JSON |
| `test_recipe_names.py` | creating by name, numbering and slugs |
| `test_recipe_update.py` | PUT, PATCH, updating several at once |
| `test_recipe_duplicate.py` | duplicating |
| `test_recipe_read_delete.py` | unknown recipes, reading, deleting |
| `test_recipe_sub_recipes.py` | recipes used as ingredients |
| `test_recipe_organizer_names.py` | which tag, category or tool a name means |
| `test_recipe_list.py` | filters, cookbooks, random order |

The shared request helpers are in `tests/utils/recipe_api.py`.

**Results**
- **Tests:** 66 cases became 48. They passed in three parallel runs and file by file, and the spec check passes. I didn't run the full suite.
- **Speed:** one serial run with coverage on went from 23 s to 15 s.
- **Fault detection:** I broke the server code in 19 ways, one at a time. The new files caught 18 and the old file 16.
- **The one miss:** both old and new pass if a sub-recipe given by slug never gets its ID filled in by the service. I didn't check whether something else fills it in.

**Problems in the old file, now fixed**
- `test_create_by_url` listed six sites but only ever ran the first, so its tag checks never ran. It now runs that one and the site with tags; I didn't try the other four.
- `test_read_update` failed with `-n 2` because it relied on a recipe created by another test. Each test now creates what it reads.

**Coverage you give up**
- The tricky organizer name cases (Greek, emoji, another group) now run for tags, and not also for categories and tools where they did before. All three share one lookup function, and the basic same-slug case still runs for each.
- The random order test now checks that a new seed changes the order as a whole, not necessarily the first recipe. This avoids chance failures with only a few recipes.
- A few lines under `mealie/` are no longer run by these tests: `create_many`, some pagination links and an image error branch. The old tests didn't check any of them.

I only removed repetition within this one file, not overlap with other test files.
