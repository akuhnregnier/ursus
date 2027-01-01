"""The second series: the only proof of a rule is an assertion inside a test that is named after something else. Replaces a test of its own by such an assertion"""
import re
from pathlib import Path
AD, SH, CO = ["tests/integration_tests/" + x for x in ("admin_tests/test_admin_user_actions.py", "user_household_tests/test_group_shopping_lists.py", "user_household_tests/test_group_mealplan_copy.py")]
# tests that now prove the rule on the side: rule -> [(test, file)]
TESTS = {"A household marks the foods it has on hand": [("test_shopping_lists_remove_recipe_multiple_quantity", SH)], "Foods on hand are left off when a whole recipe is added": [("test_shopping_lists_remove_recipe_multiple_quantity", SH)],
         "Deleting a recipe or a user takes their additions along": [("test_delete_user_hands_recipes_to_household_member", AD), ("test_delete_user_prefers_admin", AD), ("test_delete_user_with_rated_and_favorited_recipe", AD)],
         "Deleting a recipe or a user removes their entries": [("test_copy_mealplan_replace", CO), ("test_delete_user_with_multiple_mealplans_and_shopping_lists", AD)]}
def sub(p, a, b, n=1): t = p.read_text(); assert t.count(a) >= 1, a; p.write_text(t.replace(a, b, n))
def within(p, test, a, b):
    t = p.read_text(); i = t.index(f"def {test}("); j = t.find("\ndef ", i + 5); j = len(t) if j < 0 else j; q = t[i:j]; assert q.count(a) >= 1, (test, a); p.write_text(t[:i] + q.replace(a, b, 1) + t[j:])
def plant(o):
    o = Path(o); s, a, c = o / SH, o / AD, o / CO
    t = s.read_text(); i = t.index("def test_shopping_lists_add_recipe_on_hand_food("); j = t.index("\ndef ", i) + 1; s.write_text(t[:i] + t[j:]); T = "test_shopping_lists_remove_recipe_multiple_quantity"
    within(s, T, "    recipe = recipe_ingredient_only\n", """    database = unique_user.repos
    household = database.households.get_by_slug_or_id(unique_user.household_id)
    assert household
    salt = database.ingredient_foods.create(
        IngredientFoodSave(
            name=random_string(10),
            group_id=unique_user.group_id,
            households_with_ingredient_food=[household.slug],
        )
    )
    recipe: RecipeOut = database.recipes.create(
        RecipeDraft(
            name=random_string(10),
            user_id=unique_user.user_id,
            group_id=unique_user.group_id,
            recipe_ingredient=[
                *(RecipeIngredient(note=item.note, quantity=1) for item in recipe_ingredient_only.recipe_ingredient),
                RecipeIngredient(food=salt, quantity=1),
            ],
        )
    )
""")
    within(s, T, '    assert len(as_json["listItems"]) == len(recipe.recipe_ingredient)\n', '    assert len(as_json["listItems"]) == len(recipe_ingredient_only.recipe_ingredient)\n')
    within(s, T, "    known_ingredients = [ingredient.note for ingredient in recipe.recipe_ingredient]\n", "    known_ingredients = [ingredient.note for ingredient in recipe_ingredient_only.recipe_ingredient]\n")
    within(s, T, '    # All Items Should Still Exists\n    assert len(as_json["listItems"]) == len(recipe.recipe_ingredient)\n', '    # All Items Should Still Exists\n    assert len(as_json["listItems"]) == len(recipe_ingredient_only.recipe_ingredient)\n')
    for test, tok in (("test_delete_user_hands_recipes_to_household_member", "household_user_token"), ("test_delete_user_prefers_admin", "admin_user_token")):
        com = test.endswith("member")
        within(a, test, "    slug = response.json()\n", f"""    slug = response.json()

    response = api_client.post(api_routes.recipes, json={{"name": random_string()}}, headers={tok})
    assert response.status_code == 201
    other_recipe = api_client.get(api_routes.recipes_slug(response.json()), headers={tok}).json()
    response = api_client.post(
        api_routes.{"comments" if com else "recipes_timeline_events"},
        json={{"recipeId": other_recipe["id"], {'"text": random_string()' if com else '"userId": deleted_user_id, "subject": random_string(), "eventType": "info"'}}},
        headers=deleted_user_token,
    )
    assert response.status_code == 201
""")
        within(a, test, f'    assert response.json()["userId"] == {"household_user_id" if com else "admin_id"}\n', f'    assert response.json()["userId"] == {"household_user_id" if com else "admin_id"}\n' + (f"""
    response = api_client.get(api_routes.recipes_slug_comments(other_recipe["slug"]), headers={tok})
    assert response.json() == []
""" if com else f"""
    response = api_client.get(
        api_routes.recipes_timeline_events,
        params={{"queryFilter": f'recipe_id="{{other_recipe["id"]}}"', "perPage": -1}},
        headers={tok},
    )
    assert [event["eventType"] for event in response.json()["items"]] == ["system"]
"""))
    within(c, "test_copy_mealplan_replace", '    create_entry(api_client, unique_user, source, "copy")\n', """    response = api_client.post(api_routes.recipes, json={"name": "Soup"}, headers=unique_user.token)
    soup = api_client.get(api_routes.recipes_slug(response.json()), headers=unique_user.token).json()
    create_entry(api_client, unique_user, source, "copy", recipeId=soup["id"])
""")
    within(c, "test_copy_mealplan_replace", "    # the target days are cleared even when there is nothing to copy\n", """    response = api_client.delete(api_routes.recipes_slug(soup["slug"]), headers=unique_user.token)
    assert response.status_code == 200
    assert titles(get_entries(api_client, unique_user, source, target), source) == []
    create_entry(api_client, unique_user, target, "old 3")

    # the target days are cleared even when there is nothing to copy
""")
    import subprocess; subprocess.run(["ruff", "format", "-q", str(s), str(a), str(c)], cwd=o, check=True)
