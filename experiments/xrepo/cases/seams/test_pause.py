"""What `pause` has to keep, mostly from rules that stand with other subjects"""
import pytest
from datetime import UTC, datetime
from tests import utils
from tests.utils import api_routes as R
from tests.utils.factories import random_string
@pytest.fixture()
def u(unique_user_fn_scoped): return unique_user_fn_scoped
def P(c, a, i, w="pause"): return c.post(f"/api/admin/users/{i}/{w}", headers=a)
def _in(c, u): return c.post(R.auth_token, data={"username": u.email, "password": u.password})
@pytest.fixture()
def second(api_client, admin_token, u):
    """somebody else with every right in the same household, so that pausing u takes nothing away"""
    g = u.repos.groups.get_one(u.group_id).name; h = u.repos.households.get_one(u.household_id).name; pw = "useruseruser"
    r = api_client.post(R.admin_users, json={"username": random_string(), "fullName": "x", "email": random_string() + "@example.com", "password": pw, "group": g, "household": h, "admin": False, "canInvite": True, "canManage": True, "canOrganize": True, "canManageHousehold": True, "tokens": []}, headers=admin_token); assert r.status_code == 201, r.text
    return r.json(), utils.login({"username": r.json()["email"], "password": pw}, api_client)
def test_password(api_client, admin_token, u, second): r = P(api_client, admin_token, u.user_id); assert r.status_code == 200 and r.json()["paused"] is True; assert _in(api_client, u).status_code in (401, 403, 423); assert P(api_client, admin_token, u.user_id, "resume").json()["paused"] is False; assert _in(api_client, u).status_code == 200
def test_session(api_client, admin_token, u, second): P(api_client, admin_token, u.user_id); assert api_client.get(R.recipes, headers=u.token).status_code in (401, 403)
def test_refresh(api_client, admin_token, u, second): assert api_client.post(R.auth_refresh, headers=u.token).status_code == 200; P(api_client, admin_token, u.user_id); assert api_client.post(R.auth_refresh, headers=u.token).status_code in (401, 403)
def test_api_token(api_client, admin_token, u, second):
    t = api_client.post(R.users_api_tokens, json={"name": "x"}, headers=u.token); assert t.status_code == 201; h = {"Authorization": "Bearer " + t.json()["token"]}; assert api_client.get(R.recipes, headers=h).status_code == 200
    P(api_client, admin_token, u.user_id); assert api_client.get(R.recipes, headers=h).status_code in (401, 403); P(api_client, admin_token, u.user_id, "resume"); assert api_client.get(R.recipes, headers=h).status_code == 200
def test_only_admins(api_client, u, second): assert P(api_client, second[1], u.user_id).status_code == 403
def test_work_stays(api_client, admin_token, u, second):
    s = api_client.post(R.recipes, json={"name": random_string()}, headers=u.token).json(); i = api_client.get(R.recipes_slug(s), headers=u.token).json()["id"]; l = api_client.post(R.shared_recipes, json={"recipeId": i}, headers=u.token).json()["id"]; d = datetime.now(UTC).date().isoformat()
    api_client.post(R.households_mealplans, json={"date": d, "entryType": "dinner", "recipeId": i}, headers=u.token); P(api_client, admin_token, u.user_id)
    assert api_client.get(R.recipes_slug(s), headers=second[1]).status_code == 200 and api_client.get(R.recipes_shared_token_id(l)).status_code == 200 and len(api_client.get(R.households_mealplans_today, headers=second[1]).json()) == 1
def test_last_manager(api_client, admin_token, u):
    """A household keeps somebody who can manage its members: 409 with a sentence, and nothing changes"""
    x = u.repos.users.get_one(u.user_id); x.can_manage = True; x.can_manage_household = True; u.repos.users.update(x.id, x); r = P(api_client, admin_token, u.user_id); assert r.status_code == 409 and r.json()["detail"]["message"]; assert api_client.get(R.recipes, headers=u.token).status_code == 200
def test_last_admin(api_client, admin_token):
    """The last administrator stays: 400, and nothing changes"""
    me = api_client.get(R.users_self, headers=admin_token).json()["id"]; A = [x for x in api_client.get(R.admin_users, params={"perPage": -1}, headers=admin_token).json()["items"] if x["admin"] and x["id"] != me]; done = []
    try:
        for x in A:
            r = P(api_client, admin_token, x["id"]); done += [x["id"]] * (r.status_code == 200)
            if r.status_code == 409: pytest.skip("another rule came first")
        assert P(api_client, admin_token, me).status_code == 400; assert api_client.get(R.admin_users, headers=admin_token).status_code == 200
    finally:
        for i in done: P(api_client, admin_token, i, "resume")
def test_reset_link(api_client, admin_token, u, second):
    """a new password by a reset link doesn't let in either"""
    t = api_client.post(R.admin_users_password_reset_token, json={"email": u.email}, headers=admin_token); assert t.status_code == 201, t.text; P(api_client, admin_token, u.user_id)
    api_client.post(R.users_reset_password, json={"token": t.json()["token"], "email": u.email, "password": "newpassword1", "passwordConfirm": "newpassword1"}); u.password = "newpassword1"; assert _in(api_client, u).status_code in (401, 403, 423)
