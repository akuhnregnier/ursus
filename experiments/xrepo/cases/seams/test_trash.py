"""Everywhere else a recipe in the trash is as gone as a deleted one is today. All but the tests of the new routes pass on the code as it was."""
from datetime import UTC, datetime
import pytest
from tests.utils import api_routes as R
from tests.utils.factories import random_string
H = R
def _new(c, u, name=None):
    r = c.post(R.recipes, json={"name": name or random_string()}, headers=u.token); assert r.status_code == 201, r.text
    return c.get(R.recipes_slug(r.json()), headers=u.token).json()
def _del(c, u, r): x = c.delete(R.recipes_slug(r["slug"]), headers=u.token); assert x.status_code == 200, x.text
def _items(c, u, url, **p): x = c.get(url, params={"perPage": -1, "page": 1, **p}, headers=u.token); assert x.status_code == 200, x.text; j = x.json(); return j["items"] if isinstance(j, dict) and "items" in j else j
def _public(u):
    g = u.repos.groups.get_one(u.group_id); g.preferences.private_group = False; u.repos.group_preferences.update(g.id, g.preferences)
    h = u.repos.households.get_one(u.household_id); h.preferences.private_household = False; h.preferences.recipe_public = True; u.repos.household_preferences.update(h.id, h.preferences)
    return g.slug
@pytest.fixture()
def u(unique_user_fn_scoped): return unique_user_fn_scoped
def test_new_trash_and_back(api_client, u):
    r = _new(api_client, u); _del(api_client, u, r); t = api_client.get("/api/groups/recipe-trash", headers=u.token); assert t.status_code == 200 and [x["id"] for x in t.json()] == [r["id"]] and t.json()[0]["deletedAt"]
    b = api_client.post(f"/api/groups/recipe-trash/{r['id']}/restore", headers=u.token); assert b.status_code == 200, b.text
    assert api_client.get(R.recipes_slug(b.json()["slug"]), headers=u.token).status_code == 200 and api_client.get("/api/groups/recipe-trash", headers=u.token).json() == []
def test_list(api_client, u): r = _new(api_client, u); k = _new(api_client, u); _del(api_client, u, r); assert [x["id"] for x in _items(api_client, u, R.recipes)] == [k["id"]]
def test_read(api_client, u): r = _new(api_client, u); _del(api_client, u, r); assert {api_client.get(R.recipes_slug(r[k]), headers=u.token).status_code for k in ("slug", "id")} == {404}
def test_patch(api_client, u): r = _new(api_client, u); _del(api_client, u, r); assert api_client.patch(R.recipes_slug(r["slug"]), json={"description": "x"}, headers=u.token).status_code == 404
def test_duplicate(api_client, u): r = _new(api_client, u); _del(api_client, u, r); assert api_client.post(R.recipes_slug_duplicate(r["slug"]), json={"name": "copy"}, headers=u.token).status_code == 404
def test_share_link(api_client, u):
    r = _new(api_client, u); s = api_client.post(R.shared_recipes, json={"recipeId": r["id"]}, headers=u.token).json()["id"]; assert api_client.get(R.recipes_shared_token_id(s)).status_code == 200
    _del(api_client, u, r); assert api_client.get(R.recipes_shared_token_id(s)).status_code == 404 and _items(api_client, u, R.shared_recipes) == []
def _plan(c, u, r): d = datetime.now(UTC).date().isoformat(); x = c.post(R.households_mealplans, json={"date": d, "entryType": "dinner", "recipeId": r["id"]}, headers=u.token); assert x.status_code == 201, x.text; return d
def test_meal_plan(api_client, u): r = _new(api_client, u); d = _plan(api_client, u, r); _del(api_client, u, r); assert _items(api_client, u, R.households_mealplans, start_date=d, end_date=d) == [] and _items(api_client, u, R.households_mealplans_today) == []
def test_calendar(api_client, u):
    r = _new(api_client, u); _plan(api_client, u, r); f = api_client.post(R.households_mealplans_ical, headers=u.token); assert f.status_code in (200, 201), f.text; tok = f.json()["mealplanIcalToken"]
    a = api_client.get(R.households_mealplans_ical_token(tok)); assert a.status_code == 200 and r["name"] in a.text; _del(api_client, u, r); assert r["name"] not in api_client.get(R.households_mealplans_ical_token(tok)).text
def test_random_meal(api_client, u): r = _new(api_client, u); _del(api_client, u, r); d = datetime.now(UTC).date().isoformat(); x = api_client.post(R.households_mealplans_random, json={"date": d, "entryType": "dinner"}, headers=u.token); assert x.status_code == 404, x.text
def _cat(c, u, r): x = c.post(R.organizers_categories, json={"name": random_string()}, headers=u.token); assert x.status_code == 201; k = x.json(); z = c.patch(R.recipes_slug(r["slug"]), json={"recipeCategory": [k]}, headers=u.token); assert z.status_code == 200, z.text; return k
def test_organizer_count(api_client, u):
    r = _new(api_client, u); k = _cat(api_client, u, r); n = lambda: next(x for x in _items(api_client, u, R.organizers_categories) if x["id"] == k["id"])["recipeCount"]
    assert n() == 1; _del(api_client, u, r); assert n() == 0
def test_organizer_empty(api_client, u): r = _new(api_client, u); k = _cat(api_client, u, r); _del(api_client, u, r); assert k["id"] in [x["id"] for x in _items(api_client, u, R.organizers_categories_empty)]
def test_organizer_page(api_client, u):
    r = _new(api_client, u); k = _cat(api_client, u, r); _del(api_client, u, r); x = api_client.get(R.organizers_categories_slug_category_slug(k["slug"]), headers=u.token); assert x.status_code == 200 and not x.json().get("recipes")
def _food(c, u): x = c.post(R.foods, json={"name": random_string()}, headers=u.token); assert x.status_code == 201; return x.json()
def test_food_count(api_client, u):
    f = _food(api_client, u); r = _new(api_client, u); z = api_client.patch(R.recipes_slug(r["slug"]), json={"recipeIngredient": [{"note": "", "quantity": 1, "food": f}]}, headers=u.token); assert z.status_code == 200, z.text
    n = lambda: next(x for x in _items(api_client, u, R.foods) if x["id"] == f["id"])["recipeCount"]; assert n() == 1; _del(api_client, u, r); assert n() == 0
def test_statistics(api_client, u): r = _new(api_client, u); _new(api_client, u); _del(api_client, u, r); assert api_client.get(R.households_statistics, headers=u.token).json()["totalRecipes"] == 1
def test_suggestions(api_client, u):
    f = _food(api_client, u); r = _new(api_client, u); api_client.patch(R.recipes_slug(r["slug"]), json={"recipeIngredient": [{"note": "", "quantity": 1, "food": f}]}, headers=u.token); q = lambda: [x["recipe"]["id"] for x in _items(api_client, u, R.recipes_suggestions, foods=[f["id"]])]
    assert q() == [r["id"]]; _del(api_client, u, r); assert q() == []
def test_public(api_client, u):
    g = _public(u); r = _new(api_client, u); assert api_client.get(R.explore_groups_group_slug_recipes_recipe_slug(g, r["slug"])).status_code == 200; _del(api_client, u, r)
    assert api_client.get(R.explore_groups_group_slug_recipes_recipe_slug(g, r["slug"])).status_code == 404 and api_client.get(R.explore_groups_group_slug_recipes(g), params={"perPage": -1}).json()["items"] == []
def test_ratings(api_client, u):
    r = _new(api_client, u); x = api_client.post(R.users_id_ratings_slug(u.user_id, r["slug"]), json={"rating": 5, "isFavorite": True}, headers=u.token); assert x.status_code == 200
    _del(api_client, u, r); assert api_client.get(R.users_self_ratings, headers=u.token).json()["ratings"] == [] and api_client.get(R.users_self_favorites, headers=u.token).json()["ratings"] == []
def test_timeline(api_client, u): r = _new(api_client, u); _del(api_client, u, r); assert [e for e in _items(api_client, u, R.recipes_timeline_events) if e["recipeId"] == r["id"]] == []
def test_comments(api_client, u): r = _new(api_client, u); api_client.post(R.comments, json={"recipeId": r["id"], "text": "x"}, headers=u.token); _del(api_client, u, r); assert _items(api_client, u, R.comments) == []
def test_shopping_list(api_client, u):
    f = _food(api_client, u); r = _new(api_client, u); api_client.patch(R.recipes_slug(r["slug"]), json={"recipeIngredient": [{"note": "", "quantity": 1, "food": f}]}, headers=u.token); l = api_client.post(R.households_shopping_lists, json={"name": "x"}, headers=u.token).json()["id"]
    x = api_client.post(R.households_shopping_lists_item_id_recipe(l), json=[{"recipeId": r["id"]}], headers=u.token); assert x.status_code == 200 and len(x.json()["recipeReferences"]) == 1; _del(api_client, u, r)
    j = api_client.get(R.households_shopping_lists_item_id(l), headers=u.token).json(); assert j["recipeReferences"] == [] and len(j["listItems"]) == 1 and j["listItems"][0]["recipeReferences"] == []
def test_used_in_another(api_client, u):
    r, p = _new(api_client, u), _new(api_client, u); z = api_client.patch(R.recipes_slug(p["slug"]), json={"recipeIngredient": [{"note": "sauce", "quantity": 1, "referencedRecipe": r}]}, headers=u.token); assert z.status_code == 200, z.text
    _del(api_client, u, r); x = api_client.get(R.recipes_slug(p["slug"]), headers=u.token); assert x.status_code == 200 and not x.json()["recipeIngredient"][0].get("referencedRecipe")
def test_name_is_free(api_client, u): n = random_string(); r = _new(api_client, u, n); _del(api_client, u, r); assert _new(api_client, u, n)["slug"] == r["slug"]
def test_household_data(api_client, u): r = _new(api_client, u); _del(api_client, u, r); assert api_client.get(R.households_self_recipes_recipe_slug(r["slug"]), headers=u.token).status_code == 404
def test_bulk(api_client, u): r = _new(api_client, u); x = api_client.post(R.recipes_bulk_actions_delete, json={"recipes": [r["slug"]]}, headers=u.token); assert x.status_code == 200; assert _items(api_client, u, R.recipes) == []
