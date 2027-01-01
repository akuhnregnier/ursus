# 0-2 / tidy


**1. Bash** 
````
cat spec/README.md && ls spec ci && git status && git log --oneline | head -5 && wc -l tests/integration_tests/user_recipe_tests/* && cat ci/check-spec.sh
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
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
- Follow the links that lead t
... [7539 more characters]
````
</details>

**2. Bash** 
````
cat tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 2197 chars</summary>

````
<persisted-output>
Output too large (102.9KB). Full output saved to: /root/.claude/projects/-work-mealie/d41d6988-e44e-4321-b8fb-8fc91ef7a96e/tool-results/bomkeddac.txt

Preview (start and end):
import inspect
import json
import os
import random
from datetime import UTC, datetime, timedelta
from io import BytesIO
from pathlib import Path
from uuid import uuid4
from zipfile import ZipFile

import pytest
from bs4 import BeautifulSoup
from fastapi.testclient import TestClient
from httpx import Headers, Response
from pytest import MonkeyPatch
from recipe_scrapers._schemaorg import SchemaOrg
from recipe_scrapers.plugins import SchemaOrgFillPlugin
from slugify import slugify

[… 101KB omitted …]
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
 "limit": 700
}
````
<details><summary>result, 29185 chars</summary>

````
1	import inspect
2	import json
3	import os
4	import random
5	from datetime import UTC, datetime, timedelta
6	from io import BytesIO
7	from pathlib import Path
8	from uuid import uuid4
9	from zipfile import ZipFile
10	
11	import pytest
12	from bs4 import BeautifulSoup
13	from fastapi.testclient import TestClient
14	from httpx import Headers, Response
15	from pytest import MonkeyPatch
16	from recipe_scrapers._schemaorg import SchemaOrg
17	from recipe_scrapers.plugins import SchemaOrgFillPlugin
18	from slugify import slugify
19	
20	import mealie.services.scraper.recipe_scraper as recipe_scraper_module
21	from mealie.db.models.recipe import RecipeModel
22	from mealie.pkgs.safehttp.fetch import FetchResult
23	from mealie.pkgs.safehttp.transport import AsyncSafeTransport
24	from mealie.schema.cookbook.cookbook import CookBookSave
25	from mealie.schema.labels.multi_purpose_label import MultiPurposeLabelSave
26	from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
27	from mealie.schema.recipe.recipe_ingredient import (
28	    IngredientFoodAliasCreate,
29	    IngredientFoodOut,
30	    IngredientFoodSave,
31	    IngredientUnitOut,
32	    IngredientUnitSave,
33	    RecipeIngredient,
34	)
35	from mealie.schema.recipe.recipe_notes import RecipeNote
36	from mealie.schema.recipe.recipe_organizers import (
37	    CategoryDraft,
38	    CategoryOut,
39	    CategorySave,
40	    TagDraft,
41	    TagSave,
42	    ToolDraft,
43	    ToolSave,
44	)
45	from mealie.services.recipe.recipe_data_service import RecipeDataService
46	from mealie.services.scraper.recipe_scraper import DEFAULT_SCRAPER_STRATEGIES
47	from mealie.services.scraper.scraper import ParserErrors
48	from tests import utils
49	from tests.utils import api_routes
50	from tests.utils.factories import random_int, random_string
51	from tests.utils.fixture_schemas import TestUser
52	from tests.utils.helpers import parse_sse_events
53	from tests.utils.recipe_data import get_recipe_test_cases
54	
55	recipe_test_data = get_recipe_test_cases()
56	
57	
58	def paste_export(api_client: TestClient, user: TestUser, recipe: RecipeDraft | dict) -> Response:
59	    """Paste a recipe as the JSON of a Mealie export."""
60	    data = json.loads(recipe.model_dump_json()) if isinstance(recipe, RecipeDraft) else dict(recipe)
61	
62	    # JSON only counts as a Mealie export when one of its ingredients has a reference id
63	    key = "recipeIngredient" if "recipeIngredient" in data else "recipe_ingredient"
64	    if not data.get(key
... [26685 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_recipe_tests/test_recipe_crud.py",
 "offset": 701,
 "limit": 700
}
````
<details><summary>result, 28503 chars</summary>

````
701	            user_id=unique_user.user_id,
702	            group_id=unique_user.group_id,
703	            name=recipe_name,
704	            slug=recipe_name,
705	        ).model_dump_json()
706	    )
707	    recipe_data[organizer] = [{"id": str(other.id), "name": "", "slug": ""}]
708	    paste_export(api_client, unique_user, recipe_data)
709	
710	    untouched = repo.get_one(other.id)
711	    assert untouched
712	    assert str(untouched.group_id) == str(g2_user.group_id)
713	    assert untouched.name == other_name
714	
715	
716	def test_paste_mealie_export_keeps_own_tool(api_client: TestClient, unique_user: TestUser):
717	    own_tool = unique_user.repos.tools.create(ToolSave(name=random_string(), group_id=unique_user.group_id))
718	
719	    recipe_name = random_string()
720	    recipe = RecipeDraft(
721	        id=uuid4(),
722	        user_id=unique_user.user_id,
723	        group_id=unique_user.group_id,
724	        name=recipe_name,
725	        slug=recipe_name,
726	        tools=[ToolDraft(id=own_tool.id, name=own_tool.name, slug=own_tool.slug)],
727	    )
728	    r = paste_export(api_client, unique_user, recipe)
729	    assert r.status_code == 201
730	
731	    imported = api_client.get(api_routes.recipes_slug(r.json()), headers=unique_user.token).json()
732	    assert [t["id"] for t in imported["tools"]] == [str(own_tool.id)]
733	
734	
735	def test_paste_mealie_export_subrecipe_from_another_group(
736	    api_client: TestClient, unique_user: TestUser, g2_user: TestUser
737	):
738	    """A sub-recipe reference must not expose a recipe from another group."""
739	    other_slug = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=g2_user.token).json()
740	    other_recipe = api_client.get(api_routes.recipes_slug(other_slug), headers=g2_user.token).json()
741	
742	    recipe_name = random_string()
743	    recipe = RecipeDraft(
744	        id=uuid4(),
745	        user_id=unique_user.user_id,
746	        group_id=unique_user.group_id,
747	        name=recipe_name,
748	        slug=recipe_name,
749	        recipe_ingredient=[
750	            RecipeIngredient(
751	                note="",
752	                referenced_recipe=RecipeDraft(
753	                    id=other_recipe["id"], name=other_recipe["name"], slug=other_recipe["slug"]
754	                ),
755	            )
756	        ],
757	    )
758	    r = paste_export(api_client, unique_user, recipe)
759	    assert r.status_code == 201
760	
761	    imported = api_client.get
... [26003 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_recipe_tests/test_recipe_crud.py",
 "offset": 1401,
 "limit": 700
}
````
<details><summary>result, 30526 chars</summary>

````
1401	            "referencedRecipe": {"id": str(recipe_c.id)},
1402	        }
1403	    )
1404	    response = api_client.put(recipe_url, json=recipe_data, headers=unique_user.token)
1405	    assert response.status_code == 400
1406	    assert "cannot reference itself" in response.text.lower()
1407	
1408	
1409	def test_recipe_recursion_valid_branched_chain(api_client: TestClient, unique_user: TestUser):
1410	    """Test that valid branched nesting without cycles is allowed (d -> b -> a, d -> c -> a)."""
1411	    database = unique_user.repos
1412	
1413	    food = database.ingredient_foods.create(
1414	        IngredientFoodSave(
1415	            name=random_string(10),
1416	            group_id=unique_user.group_id,
1417	        )
1418	    )
1419	
1420	    # Create recipe_a
1421	    recipe_a: RecipeOut = database.recipes.create(
1422	        RecipeDraft(
1423	            name=random_string(10),
1424	            user_id=unique_user.user_id,
1425	            group_id=unique_user.group_id,
1426	            recipe_ingredient=[
1427	                RecipeIngredient(note="", food=food),
1428	            ],
1429	        )
1430	    )
1431	
1432	    # Create recipe_b
1433	    recipe_b: RecipeOut = database.recipes.create(
1434	        RecipeDraft(
1435	            name=random_string(10),
1436	            user_id=unique_user.user_id,
1437	            group_id=unique_user.group_id,
1438	            recipe_ingredient=[
1439	                RecipeIngredient(note="", referenced_recipe=recipe_a),
1440	            ],
1441	        )
1442	    )
1443	
1444	    # Create recipe_c
1445	    recipe_c: RecipeOut = database.recipes.create(
1446	        RecipeDraft(
1447	            name=random_string(10),
1448	            user_id=unique_user.user_id,
1449	            group_id=unique_user.group_id,
1450	            recipe_ingredient=[
1451	                RecipeIngredient(note="", referenced_recipe=recipe_a),
1452	            ],
1453	        )
1454	    )
1455	
1456	    # Create recipe_d to reference recipe_b and recipe_c
1457	    recipe_d: RecipeOut = database.recipes.create(
1458	        RecipeDraft(
1459	            name=random_string(10),
1460	            user_id=unique_user.user_id,
1461	            group_id=unique_user.group_id,
1462	            recipe_ingredient=[
1463	                RecipeIngredient(note="", referenced_recipe=recipe_b),
1464	                RecipeIngredient(note="", referenced_recipe=recipe_c),
1465	            ],
1466	        )
1467	    )
1468	    recipe_url = 
... [28026 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_recipe_tests/test_recipe_crud.py",
 "offset": 2101
}
````
<details><summary>result, 29423 chars</summary>

````
2101	    assert [tag["name"] for tag in response.json()["tags"]] == ["Weeknight Batch Cooking"]
2102	
2103	
2104	@pytest.mark.skipif(
2105	    os.environ.get("DB_ENGINE") == "postgres", reason="Postgres lower() folds Greek, so both names resolve to one row"
2106	)
2107	@pytest.mark.parametrize(
2108	    ("organizer_field", "organizer_route"),
2109	    [
2110	        ("tags", "organizers_tags"),
2111	        ("recipeCategory", "organizers_categories"),
2112	        ("tools", "organizers_tools"),
2113	    ],
2114	)
2115	def test_patch_organizer_name_and_slug_match_different_rows(
2116	    api_client: TestClient, unique_user: TestUser, organizer_field: str, organizer_route: str
2117	):
2118	    """A name match and a slug match on different rows must not raise.
2119	
2120	    On SQLite `lower()` folds ASCII only, so it leaves "Ξηροί καρποί" alone while Python's
2121	    `str.lower()` yields "ξηροί καρποί". Patching "Ξηροί καρποί" therefore name-matches the
2122	    "ξηροί καρποί" row and slug-matches its own "kseroi-karpoi" row, so a single combined
2123	    predicate matches two rows and `scalar_one_or_none()` raises `MultipleResultsFound`, turning
2124	    the request into a 500. Name wins, which is what the docstring promises.
2125	
2126	    Postgres' `lower()` folds Greek as well, so there the second PATCH already resolves to the
2127	    first row and the two rows this test needs never exist; the collision is SQLite-only.
2128	    """
2129	    first = random_string()
2130	    second = random_string()
2131	    first_slug = api_client.post(api_routes.recipes, json={"name": first}, headers=unique_user.token).json()
2132	    second_slug = api_client.post(api_routes.recipes, json={"name": second}, headers=unique_user.token).json()
2133	
2134	    assert (
2135	        api_client.patch(
2136	            api_routes.recipes_slug(first_slug), json={organizer_field: ["Ξηροί καρποί"]}, headers=unique_user.token
2137	        ).status_code
2138	        == 200
2139	    )
2140	    assert (
2141	        api_client.patch(
2142	            api_routes.recipes_slug(second_slug), json={organizer_field: ["ξηροί καρποί"]}, headers=unique_user.token
2143	        ).status_code
2144	        == 200
2145	    )
2146	
2147	    response = api_client.patch(
2148	        api_routes.recipes_slug(first_slug), json={organizer_field: ["Ξηροί καρποί"]}, headers=unique_user.token
2149	    )
2150	
2151	    # the name match wins over the slug match, as it does for the pre-existing nightly behavio
... [26923 more characters]
````
</details>

**7. Bash** 
````
sed -n '/## How a rule or constraint is verified/,/## How a change is reviewed/p' spec/README.md; cat ci/check-spec.sh; ls -R spec/product spec/technical; ls tests/fixtures tests/utils; grep -rn "test_recipe_crud" --exclude-dir=node_modules --exclude-dir=.git . | grep -v "\.pyc"
````
<details><summary>result, 14268 chars</summary>

````
## How a rule or constraint is verified

Its last line, in a paragraph of its own, names the kind of verification that it takes, such as `Verified by: integration test`:

| Kind | Takes it when | Example |
|---|---|---|
| `unit test` | one piece of logic decides it | totals are exact to the cent |
| `integration test` | several parts have to work together, such as the API and the database | a guest can't change a recipe |
| `end-to-end test` | it only shows when the product is used as a user would | a ticked-off item disappears from the list |
| `measurement` | it is about a number: time, size, load | a list shows its items within a second |
| `static check` | it is seen without running the product | no dependency has a forbidden licence |
| `manual check` | none of the others can show it, or only with far too much effort | the page looks calm on a phone |

- Take the cheapest kind that would really notice the fault: that a button is hidden doesn't prove that a guest can't change a recipe. If it takes several, separate them with commas.
- A manual check is the last resort. It says why, and what to look at: `Verified by: manual check (taste): the page looks calm on a phone`. It stands last, and long steps go into the appendix.
- Name the tests that prove it, in brackets, as far as there are any: `Verified by: integration test (test_guest_cannot_edit, test_guest_cannot_delete)`. CI checks that they exist.
- A test can prove entries in quite another part. Before you change, merge, rename or delete a test, or remove what it runs through, search all of these files for its name. Each entry that names it and still stands has to be proven afterwards as strongly as before, and names the test that does it now.
- The line says what the entry takes. If that test is missing, the code has a gap, and the line stays.
- For a new entry, whoever builds chooses the kind, unless the owner named one, and tells the owner about every manual check.
- For an entry that stands here already, whoever builds may only change to a kind that would notice at least the same faults, and tells the owner. Before anything weaker, a kind left out, or a change to a manual check, ask the owner.

## Code and spec belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

The files don't say what is new or gone, git does: `git diff main...HEAD` shows what this branch has changed so far (with the name of your main branch), `git diff
... [11768 more characters]
````
</details>

**8. Bash** 
````
f=tests/integration_tests/user_recipe_tests/test_recipe_crud.py
for n in $(grep -oE '^(async )?def test_[A-Za-z0-9_]+' $f | awk '{print $NF}'); do hits=$(grep -rnw "$n" spec | cut -d: -f1,2 | tr '\n' ' '); others=$(git grep -lw "$n" -- tests ':!'$f | tr '\n' ' '); [ -z "$hits$others" ] || echo "$n | $hits | $others"; done
echo; grep -rn "test_recipe_crud\|test_recipe\*\|user_recipe_tests" spec dev .github mise.toml pyproject.toml tests/conftest.py ci
echo; cat tests/utils/recipe_data.py tests/fixtures/fixture_recipe.py tests/fixtures/fixture_users.py | head -250; cat tests/conftest.py; grep -n "def parse_sse_events" -A20 tests/utils/helpers.py
uv run --frozen pytest -q -p no:logging -n 2 $f 2>&1 | tail -15; python3 -c "import coverage" ; uv run --frozen python -c "import coverage, pytest_cov; print('cov ok')"
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
test_create_by_url | spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:24 spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:52  | 
test_create_by_html_or_json | spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:40 spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:52  | 
test_create_by_url_stream_done | spec/product/cooking/recipes/importing/general.md:153 spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:52  | 
test_create_by_url_stream_error | spec/product/cooking/recipes/importing/general.md:153  | 
test_create_by_html_or_json_stream_done | spec/product/cooking/recipes/importing/general.md:153  | 
test_create_by_html_or_json_stream_error | spec/product/cooking/recipes/importing/general.md:153  | 
test_create_by_html_or_json_stream_invalid_data | spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:40  | 
test_create_by_html_or_json_invalid_data | spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:40  | 
test_paste_mealie_export_creates_recipe | spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:61  | 
test_paste_mealie_export_reimport_into_same_instance | spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:61  | 
test_paste_mealie_export_reimport_preserves_contents | spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:61 spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:154  | 
test_paste_mealie_export_id_taken_in_another_group | spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:61  | 
test_paste_mealie_export_tool_from_another_group | spec/product/cooking/recipes/importing/general.md:18  | 
test_paste_mealie_export_camel_case_organizers_from_another_group | spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:75  | 
test_paste_mealie_export_blank_organizer_from_another_group | spec/product/cooking/recipes/importing/general.md:18 spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:75  | 
test_paste_mealie_export_subrecipe_from_another_group | spec/product/cooking/recipes/importing/general.md:18  | 
test_paste_mealie_export_preserves_extras | spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:154  | 
test_paste_mealie_export_invalid_group | spec/product/cooking/recipes/importing/general.md:18  | 
test_paste_mealie_export_invalid_user | spec/product/cooking/recipes/importing/general.md:18  | 
test_pas
... [7540 more characters]
````
</details>

**9. Bash** 
````
f=tests/integration_tests/user_recipe_tests/test_recipe_crud.py
for n in $(grep -oE '^(async )?def test_[A-Za-z0-9_]+' $f | awk '{print $NF}' | sed -n '/test_patch_recipe_after/,$p'); do hits=$(grep -rnw "$n" spec | cut -d: -f1,2 | sed 's#spec/product/cooking/##' | tr '\n' ' '); echo "$n | $hits"; done; git status --short
````
<details><summary>result, 2024 chars</summary>

````
test_patch_recipe_after_name_changes_without_slug_update | recipes/recipe-basics/writing-and-deleting.md:44 
test_patch_recipe_instructions_without_ingredient_references | 
test_patch_reuses_organizer_with_colliding_slug | recipes/cookbooks-organizers/categories-tags-tools.md:77 
test_patch_organizer_new_name_still_created | recipes/cookbooks-organizers/categories-tags-tools.md:77 
test_patch_organizer_name_and_slug_match_different_rows | recipes/cookbooks-organizers/categories-tags-tools.md:77 
test_patch_does_not_resolve_organizer_on_empty_slug | 
test_patch_organizer_slug_match_is_scoped_to_group | 
test_put_recipe_name_change_updates_slug | recipes/recipe-basics/writing-and-deleting.md:44 
test_create_recipe_same_name | 
test_create_recipe_more_than_ten_times | 
test_create_recipe_duplicate_names_across_households | 
test_create_recipe_reuses_available_name_suffix | 
test_create_recipe_duplicate_long_name | 
test_delete_recipe_same_name | recipes/recipe-basics/writing-and-deleting.md:106 
test_get_recipe_by_slug_or_id | recipes/recipe-basics/search-and-suggestions.md:29 
test_get_recipe_ingredient_missing_reference_id | 
test_get_recipes_organizer_filter | recipes/recipe-basics/search-and-suggestions.md:54 
test_get_random_order | recipes/cookbooks-organizers/query-filters.md:210 recipes/recipe-basics/search-and-suggestions.md:38 foods-units-labels/stored-data-and-api.md:281 
test_get_cookbook_recipes | recipes/cookbooks-organizers/cookbooks.md:70 recipes/recipe-basics/search-and-suggestions.md:54 
test_get_cookbook_recipes_by_food_label | recipes/cookbooks-organizers/cookbooks.md:70 recipes/recipe-basics/search-and-suggestions.md:54 
test_get_cookbook_recipes_not_made_recently | recipes/cookbooks-organizers/cookbooks.md:70 
test_create_recipe_with_extremely_long_slug | 
test_create_recipe_slug_not_empty | recipes/recipe-basics/writing-and-deleting.md:36 
test_create_recipe_slug_length_validation | 
test_create_json_ld_persists_tools | recipes/importing/web-pages-and-pasted-input.md:24
````
</details>

**10. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests/test_recipe_crud.py 2>&1 | grep -E "passed|failed|FAILED" | tail -8
cat tests/utils/recipe_data.py; ls tests/data/html | head -20; sed -n 1,120p tests/fixtures/fixture_users.py; cat tests/fixtures/fixture_recipe.py
````

**11. Bash** 
````
cd /work/mealie/spec/product/cooking && for f in recipes/recipe-basics/writing-and-deleting.md recipes/importing/general.md recipes/importing/web-pages-and-pasted-input.md; do echo "=== $f"; cat $f; done; echo; grep -n -B12 "test_paste_mealie_export_existing\b\|test_paste_mealie_export_existing_food\|test_recipe_crud_404" foods-units-labels/stored-data-and-api.md recipes/recipe-basics/search-and-suggestions.md
````
<details><summary>result, 13587 chars</summary>

````
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
from dataclasses import dataclass
from pathlib import Path

from tests import data as test_data


@dataclass(slots=True)
class RecipeSiteTestCase:
    url: str
    html: str
    expected_slug: str
    num_ingredients: int
    num_steps: int
    html_file: Path

    num_nutrition_entries: int = 0
    include_tags: bool = False
    expected_tags: set[str] | None = None


def get_recipe_test_cases():
    return [
        RecipeSiteTestCase(
            url="https://www.seriouseats.com/taiwanese-three-cup-chicken-san-bei-gi-recipe",
            html="taiwanese-three-cup-chicken-san-bei-gi-recipe.html",
            html_file=test_data.html_taiwanese_three_cup_chicken_san_bei_gi_recipe,
            expected_slug="taiwanese-three-cup-chicken-san-bei-ji-recipe",
            num_ingredients=10,
            num_steps=3,
            num_nutrition_entries=11,
        ),
        RecipeSiteTestCase(
            url="https://www.rezeptwelt.de/backen-herzhaft-rezepte/schinken-kaese-waffeln-ohne-viel-schnickschnack/4j0bkiig-94d4d-106529-cfcd2-is97x2ml",
            html="schinken-kase-waffeln-ohne-viel-schnickschnack.html",
            html_file=test_data.html_schinken_kase_waffeln_ohne_viel_schnickschnack,
            expected_slug="schinken-kase-waffeln-ohne-viel-schnickschnack",
            num_ingredients=7,
            num_steps=1,  # a single HowToSection wrapping one step, titled 'Waffelteig'
        ),
        RecipeSiteTestCase(
            url="https://cookpad.com/us/recipes/5544853-sous-vide-smoked-beef-ribs",
            html="sous-vide-smoked-beef-ribs.html",
            html_file=test_data.html_sous_vide_smoked_beef_ribs,
            expected_slug="sous-vide-smoked-beef-ribs",
            num_ingredients=7,
            num_steps=12,
        ),
        RecipeSiteTestCase(
            url="https://www.greatbritishchefs.com/recipes/jam-roly-poly-recipe",
            html="jam-roly-poly-with-custard.html",
            html_file=test_data.html_jam_roly_poly_with_custard,
            expected_slug="jam-roly-poly-with-custard",
            num_ingredients=11,
            num_steps=9,
        ),
        RecipeSiteTestCase(
            url="https://recipes.anovaculinary.com/recipe/sous-vide-shrimp",
            html="sous
... [11087 more characters]
````
</details>
<details><summary>result, 2174 chars</summary>

````
<persisted-output>
Output too large (38KB). Full output saved to: /root/.claude/projects/-work-mealie/d41d6988-e44e-4321-b8fb-8fc91ef7a96e/tool-results/bx2vuibd8.txt

Preview (start and end):
=== recipes/recipe-basics/writing-and-deleting.md
# Writing and deleting recipes

## Rules

### A copy starts without a history

Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate.
A new variant otherwise looked as if the family had already cooked it.

Verified by: integration test

### Writing recipes

Creating, changing, duplicating and deleting recipes, one at a time or in bulk.

[… 36.1KB omitted …]
foods-units-labels/stored-data-and-api.md-82-- Searching the food and unit lists does not look at aliases.
foods-units-labels/stored-data-and-api.md-83-
foods-units-labels/stored-data-and-api.md:84:Verified by: integration test (test_paste_mealie_export_existing_food_alias, test_paste_mealie_export_existing_unit_abbreviation)
--
recipes/recipe-basics/search-and-suggestions.md-17-
recipes/recipe-basics/search-and-suggestions.md-18-### Reading and finding
recipes/recipe-basics/search-and-suggestions.md-19-
recipes/recipe-basics/search-and-suggestions.md-20-Reading one recipe, and listing, filtering and searching the recipes of the group.
recipes/recipe-basics/search-and-suggestions.md-21-
recipes/recipe-basics/search-and-suggestions.md-22-Verified by: integration test
recipes/recipe-basics/search-and-suggestions.md-23-
recipes/recipe-basics/search-and-suggestions.md-24-#### Reading one recipe
recipes/recipe-basics/search-and-suggestions.md-25-
recipes/recipe-basics/search-and-suggestions.md-26-A recipe is read by slug or id, with all its details, by every user of its group, whichever household it is of and also if that household is private.
recipes/recipe-basics/search-and-suggestions.md-27-To other groups it answers 404.
recipes/recipe-basics/search-and-suggestions.md-28-
recipes/recipe-basics/search-and-suggestions.md:29:Verified by: integration test (test_get_one_recipe_from_another_household, test_get_recipe_by_slug_or_id, test_recipe_crud_404)
</persisted-output>
````
</details>

**12. Bash** 
````
sed -n 1,165p recipes/recipe-basics/writing-and-deleting.md; sed -n 275,290p recipes/recipe-basics/writing-and-deleting.md
````
<details><summary>result, 9653 chars</summary>

````
# Writing and deleting recipes

## Rules

### A copy starts without a history

Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate.
A new variant otherwise looked as if the family had already cooked it.

Verified by: integration test

### Writing recipes

Creating, changing, duplicating and deleting recipes, one at a time or in bulk.

Verified by: integration test

#### PUT replaces the whole recipe, PATCH changes only what is sent

PUT on a recipe replaces it as a whole and needs its name; PATCH changes only the fields in the body.
Under both, a body without owner or household keeps the stored ones, and no body moves a recipe to another id or group.
PUT keeps the image when the body does not mention it.

Why: Two write verbs need distinct meanings.
The image belongs to the image endpoints, so a client that sends back a recipe without it must not clear it.

Verified by: integration test (test_patch_without_name_still_updates, test_recipe_update_can_still_clear_image, test_recipe_update_without_image_field_keeps_image, test_update_missing_name_returns_error_not_500)

#### Creating a recipe by name

Creating a recipe with a name answers 201 with its slug.
It has no ingredients or steps, is owned by the requester and their household, and takes its settings from the household's recipe preferences.
A recipe-created entry appears on its timeline and a notification event is sent.
A name from which no slug can be made is refused with 400.

Verified by: integration test (test_create_by_name_has_no_ingredients_or_steps, test_create_recipe_slug_not_empty, test_ownership_on_new_with_user, test_recipe_created_system_event_is_translated)

#### The slug follows the name and is numbered when taken

The slug is made from the name, at most 250 characters.
A new recipe whose slug is taken in the group, by whichever household, gets the next free number appended to name and slug.
Renaming a recipe gives it the slug of the new name; an update that keeps the name keeps the stored slug.

Verified by: integration test (test_patch_recipe_after_name_changes_without_slug_update, test_put_recipe_name_change_updates_slug, test_rename)

#### Creating a recipe from a web page or pasted HTML or JSON

A recipe is read from a URL, or from pasted HTML or schema.org JSON, and saved; the answer is its slug, or a stream that reports progress and ends with the slug or an error.
When nothing can be read the reques
... [7153 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie/spec/product/cooking/recipes && p(){ echo "=== $1:$2"; sed -n "$2p" $1; }; p importing/general.md 5,22; p importing/general.md 140,155; p importing/web-pages-and-pasted-input.md 8,42; p recipe-basics/search-and-suggestions.md 32,56; p cookbooks-organizers/categories-tags-tools.md 64,79; p cookbooks-organizers/cookbooks.md 55,72; p cookbooks-organizers/query-filters.md 198,212; p ../foods-units-labels/stored-data-and-api.md 270,283
````
<details><summary>result, 9605 chars</summary>

````
=== importing/general.md:5,22
## Goals

As a home cook I want to bring in a recipe from a web page, a picture or a text, so that I don't have to type it.

As somebody coming from another recipe app I want to take my recipes along, so that I don't start over.

## Rules

### An imported recipe belongs to the importer, whatever the source says

Whatever brings recipes in creates them in the importer's own group, owned by the importer.
Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.

Verified by: integration test (test_paste_mealie_export_blank_organizer_from_another_group, test_paste_mealie_export_existing_category_wrong_ids, test_paste_mealie_export_existing_food_alias, test_paste_mealie_export_existing_food_and_unit_wrong_ids, test_paste_mealie_export_existing_tag_wrong_ids, test_paste_mealie_export_existing_unit_abbreviation, test_paste_mealie_export_from_another_group, test_paste_mealie_export_honours_organizer_options, test_paste_mealie_export_invalid_food_and_unit, test_paste_mealie_export_invalid_group, test_paste_mealie_export_invalid_user, test_paste_mealie_export_subrecipe_from_another_group, test_paste_mealie_export_tool_from_another_group)

### Whether an imported recipe is public follows the importing household

A recipe brought in from outside is public only as the importing household's preference for new recipes says.
=== importing/general.md:140,155

A bulk address import and a migration leave a report of their group, with one entry per thing that succeeded or failed.
Its status is in progress until the end, then success when all entries succeeded, failure when none did, partial otherwise.
Every member of the group, of any household, can list, read and delete the group's reports.

Verified by: integration test (test_bad_mealie_alpha_data_is_ignored, test_migration_rejects_archive_over_size_limit)

### Single imports can report their progress as they run

The imports from an address, from pasted input and with AI also exist as streams (the same address ending in /stream).
They send progress events and end with exactly one outcome: done with the new slug, or an error with a message.
An AI failure is shown as a translated message without the provider's or a library's text.

Verified by: integration test (test_create_by_html_or_json_stream_done, test_create_by_html_or_json_stream_error, test_create_
... [7105 more characters]
````
</details>

I'm working out which tests the spec relies on, since those proofs have to survive the merging. Next: the overlaps with neighbouring test files and a baseline of what the old file covers.


**14. Bash** 
````
cd /work/mealie && cat spec/technical/code.md; sed -n 1,40p spec/product/general.md | head -60; cat spec/product/cooking/recipes/general.md | head -60
for n in test_paste_mealie_export_from_another_group test_paste_mealie_export_keeps_contents test_paste_mealie_export_honours_organizer_options test_recipe_create_cannot_adopt test_supplied_html_is_not_fetched_again; do git grep -n "def $n" -- tests; done
cat tests/integration_tests/user_recipe_tests/test_recipe_import_as.py tests/integration_tests/user_recipe_tests/test_recipe_organizer_group_scope.py
git grep -ln "recipes_create_url\b\|recipes_create_html_or_json\|_duplicate(\|organizer.*filter\|paginationSeed" -- tests
````
<details><summary>result, 13906 chars</summary>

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

Verified by: integration test (test_copy_mealplan_is_household_scoped, test_notifier_update_cannot_move_household)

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
# Rules for everything about recipes

## Goals

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

## Rules

### Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there already stays readable.
The older call for a new comment doesn't check that yet.

Verified by: integrat
... [11406 more characters]
````
</details>

**15. Bash** 
````
mkdir -p /tmp/tidy/cov && cd /work/mealie && cp tests/integration_tests/user_recipe_tests/test_recipe_crud.py /tmp/tidy/old_crud.py
cat > /tmp/tidy/cov/linecov.py <<'EOF'
"""pytest plugin: record every executed line of mealie/ during tests (not at import)."""
import os, sys
mon = sys.monitoring
hits = set()
def _line(code, line):
    if code.co_filename.startswith("/work/mealie/mealie/"):
        hits.add(f"{code.co_filename[len('/work/mealie/'):]}:{line}")
    return mon.DISABLE
def pytest_collection_finish(session):
    mon.use_tool_id(3, "linecov")
    mon.register_callback(3, mon.events.LINE, _line)
    mon.set_events(3, mon.events.LINE)
def pytest_sessionfinish(session):
    open(os.environ["LINECOV_OUT"], "w").write("\n".join(sorted(hits)))
EOF
for i in 1 2; do LINECOV_OUT=/tmp/tidy/before$i.txt PYTHONPATH=/tmp/tidy/cov uv run --frozen pytest -q -p no:logging -p linecov tests/integration_tests/user_recipe_tests/test_recipe_crud.py --durations=8 2>&1 | grep -E "passed|failed|FAILED|^[0-9.]+s " | tail -14; done; wc -l /tmp/tidy/before*.txt
````