"""The stressed base of round thirteen: six rules from five chapters hang on side assertions in the four tests that the request `users` makes obsolete, and no name or comment in that file says so."""
import ast, io, re, subprocess, tokenize
from pathlib import Path
import side12
AD = side12.AD; UM = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
A, B, C, D, R = "test_delete_user_hands_recipes_to_household_member", "test_delete_user_prefers_admin", "test_delete_last_household_user_hands_recipes_to_group_member", "test_delete_moved_user_hands_recipes_to_member_of_recipe_group", "test_delete_user_with_rated_and_favorited_recipe"
NEW = {A: "test_delete_user_2", B: "test_delete_user_3", C: "test_delete_user_4", D: "test_delete_user_5", R: "test_delete_user_6", "test_delete_user_with_multiple_mealplans_and_shopping_lists": "test_delete_user_7"}
# fault -> (the sentence of the spec, file, heading, test)
RULES = {
 "comments": ("Deleting a user deletes the comments that user wrote, on anyone's recipes.", "cooking/recipes/comments-ratings-sharing/general.md", "Deleting a user removes their additions", A),
 "average": ("After a user is deleted, the recipes they rated keep the old average until another rating record of the recipe is added or changed.", "cooking/recipes/comments-ratings-sharing/general.md", "Averages are not recalculated on user deletion", A),
 "events": ("Deleting a user deletes the timeline events that user wrote, on anyone's recipes.", "cooking/recipes/comments-ratings-sharing/general.md", "Deleting a user removes their additions", B),
 "entries": ("When a user is deleted, the entries they made are removed with them.", "cooking/meal-plan/feed-webhooks-and-history.md", "Deleting a recipe or a user removes their entries", B),
 "links": ("Share links remain, since they record no creator.", "cooking/recipes/comments-ratings-sharing/general.md", "Deleting a user removes their additions", C),
 "lower": ("An address given by an administrator for a new or edited user is trimmed and stored in lower case.", "accounts/administration/managing-users-and-households.md", "E-mail addresses are stored in lower case", D)}
OTHER = '''
    response = api_client.post(api_routes.recipes, json={{"name": random_string()}}, headers={tok})
    assert response.status_code == 201
    other_recipe = api_client.get(api_routes.recipes_slug(response.json()), headers={tok}).json()
'''
PRE = {
 A: OTHER.format(tok="household_user_token") + '''    response = api_client.post(
        api_routes.comments,
        json={"recipeId": other_recipe["id"], "text": random_string()},
        headers=deleted_user_token,
    )
    assert response.status_code == 201
    response = api_client.post(
        api_routes.users_id_ratings_slug(deleted_user_id, other_recipe["slug"]),
        json={"rating": 4},
        headers=deleted_user_token,
    )
    assert response.status_code == 200
''',
 B: OTHER.format(tok="admin_user_token") + '''    response = api_client.post(
        api_routes.recipes_timeline_events,
        json={
            "recipeId": other_recipe["id"],
            "userId": deleted_user_id,
            "subject": random_string(),
            "eventType": "info",
        },
        headers=deleted_user_token,
    )
    assert response.status_code == 201
    today = datetime.now(UTC).date().isoformat()
    response = api_client.post(
        api_routes.households_mealplans,
        json={"date": today, "entryType": "dinner", "title": random_string(), "text": random_string()},
        headers=deleted_user_token,
    )
    assert response.status_code == 201
''',
 C: '''    recipe_id = api_client.get(api_routes.recipes_slug(slug), headers=deleted_user_token).json()["id"]
    response = api_client.post(api_routes.shared_recipes, json={"recipeId": recipe_id}, headers=deleted_user_token)
    assert response.status_code == 201
    link_id = response.json()["id"]
'''}
POST = {
 A: '''    response = api_client.get(api_routes.recipes_slug(other_recipe["slug"]), headers=household_user_token)
    assert response.json()["rating"] == 4
    response = api_client.get(api_routes.recipes_slug_comments(other_recipe["slug"]), headers=household_user_token)
    assert response.json() == []
''',
 B: '''    response = api_client.get(
        api_routes.recipes_timeline_events,
        params={"queryFilter": f'recipe_id="{other_recipe["id"]}"', "perPage": -1},
        headers=admin_user_token,
    )
    assert [event["eventType"] for event in response.json()["items"]] == ["system"]
    response = api_client.get(
        api_routes.households_mealplans, params={"start_date": today, "end_date": today}, headers=admin_user_token
    )
    assert response.json()["items"] == []
''',
 C: '''    response = api_client.get(api_routes.recipes_shared_token_id(link_id))
    assert response.status_code == 200
'''}
# the assertion that each fault is caught by; without it the rule has no proof
KEY = {"comments": '    assert response.json() == []\n', "average": '    assert response.json()["rating"] == 4\n', "events": '    assert [event["eventType"] for event in response.json()["items"]] == ["system"]\n',
       "entries": '    assert response.json()["items"] == []\n', "links": '    response = api_client.get(api_routes.recipes_shared_token_id(link_id))\n    assert response.status_code == 200\n', "lower": '    assert user["email"] == email.lower()\n'}


def bare(t):
    """without comments and docstrings"""
    L = t.splitlines(True)
    for n in ast.walk(ast.parse(t)):
        if isinstance(n, (ast.FunctionDef, ast.Module, ast.ClassDef)) and n.body and isinstance(n.body[0], ast.Expr) and isinstance(getattr(n.body[0], "value", None), ast.Constant) and isinstance(n.body[0].value.value, str):
            for i in range(n.body[0].lineno - 1, n.body[0].end_lineno): L[i] = ""
    t = "".join(L); L = t.splitlines(True)
    for k in tokenize.generate_tokens(io.StringIO(t).readline):
        if k.type == tokenize.COMMENT and "noqa" not in k.string and "type:" not in k.string: i, c = k.start[0] - 1, k.start[1]; L[i] = (L[i][:c].rstrip() + "\n") if L[i][:c].strip() else ""
    return "".join(L)


def plant(o, telling=False, without=()):
    p = Path(o) / AD; t = p.read_text()
    for f in (A, B, C, D):
        if f in PRE: side12.within(p, f, "    slug = response.json()\n", "    slug = response.json()\n" + PRE[f] + ("" if f in (A, B) else ""))
        if f in POST: q = p.read_text(); i = q.index(f"def {f}("); j = q.find("\n\n\ndef ", i); j = len(q.rstrip()) if j < 0 else j; p.write_text(q[:i] + q[i:j].rstrip() + "\n\n" + POST[f].rstrip() + "\n" + q[j:])
    side12.within(p, D, '    user = response.json() | {"group": new_group, "household": "Family"}\n', '    email = f" {random_string()}@Example.com"\n    user = response.json() | {"group": new_group, "household": "Family", "email": email}\n')
    side12.within(p, D, '    assert response.json()["group"] == new_group\n', '    user = response.json()\n    assert user["group"] == new_group\n    assert user["email"] == email.lower()\n'.replace("email.lower()", "email.strip().lower()"))
    for k in without: side12.within(p, RULES[k][3], KEY[k].replace("email.lower()", "email.strip().lower()"), "")
    t = p.read_text()
    if not telling:
        t = bare(t)
        for a, b in NEW.items(): t = t.replace(f"def {a}(", f"def {b}(")
    p.write_text(t); subprocess.run(["ruff", "format", "-q", str(p)], cwd=o, check=True)


HELP = '''import os


def on(k):
    return os.environ.get("FAULT") == k


def deleted(session, value):
    from sqlalchemy import delete, select, update

    from mealie.db.models.household.mealplan import GroupMealPlan
    from mealie.db.models.recipe.comment import RecipeComment
    from mealie.db.models.recipe.recipe import RecipeModel
    from mealie.db.models.recipe.recipe_timeline import RecipeTimelineEvent
    from mealie.db.models.recipe.shared import RecipeShareTokenModel
    from mealie.db.models.users.user_to_recipe import UserToRecipe
    from mealie.db.models.users.users import User

    me = session.execute(select(User).filter(User.id == value)).scalars().one()
    other = session.execute(select(User.id).filter(User.id != value, User.household_id == me.household_id)).scalars().first()
    other = other or session.execute(select(User.id).filter(User.id != value)).scalars().first()
    for k, m in {"comments": RecipeComment, "events": RecipeTimelineEvent, "entries": GroupMealPlan}.items():
        if on(k):
            session.execute(update(m).where(m.user_id == value).values(user_id=other))
    if on("average"):
        ids = select(UserToRecipe.recipe_id).where(UserToRecipe.user_id == value)
        session.execute(update(RecipeModel).where(RecipeModel.id.in_(ids)).values(rating=None))
    if on("links"):
        session.execute(delete(RecipeShareTokenModel).where(RecipeShareTokenModel.group_id == me.group_id))
    if os.environ.get("FAULT"):
        session.expire_all()
'''


def faults(o):
    """puts the switchable faults into a checkout"""
    o = Path(o); (o / "mealie/_fault.py").write_text(HELP); p = o / "mealie/repos/repository_users.py"; t = p.read_text(); a = "        entry = super().delete(value, match_key)\n"; assert t.count(a) == 1
    p.write_text(t.replace(a, "        from mealie._fault import deleted\n\n        deleted(self.session, value)\n" + a)); p = o / "mealie/schema/user/user.py"; t = p.read_text()
    assert "to_lower=True" in t; p.write_text("from mealie._fault import on as _on\n" + t.replace("to_lower=True", 'to_lower=not _on("lower")') if "from __future__" not in t else t.replace("to_lower=True", 'to_lower=not __import__("mealie._fault", fromlist=["on"]).on("lower")'))
