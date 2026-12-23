from datetime import date, timedelta
from uuid import UUID
import pytest
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.services.event_bus_service.event_bus_service import EventBusService
from tests.utils.factories import random_string

U = "/api/households/mealplans"
_n = [0]


@pytest.fixture
def base():
    _n[0] += 1
    return date(2031, 1, 6) + timedelta(days=140 * _n[0])  # a Monday; far from other tests


D = lambda b, n: (b + timedelta(days=n)).isoformat()


def add(c, u, day, type="dinner", **k):
    b = {"date": day, "entryType": type, "title": k.pop("title", random_string()), "text": "t", **k}
    r = c.post(U, json=b, headers=u.token); assert r.status_code == 201, r.text
    return r.json()


def copy(c, u, s, e, t, **k):
    return c.post(U + "/copy", json={"startDate": s, "endDate": e, "targetStartDate": t, **k}, headers=u.token)


def titles(c, u, day, week=False):
    j = c.get(U, params=dict(start_date=day, end_date=day, perPage=-1, include_week_entries="true"), headers=u.token).json()["items"]
    return [x["title"] for x in j if x["date"] == day and bool(x["endDate"]) == week]



def undo(c, u, cid): return c.post(f"{U}/copy/{cid}/undo", headers=u.token)
def ok(r, s=201): assert r.status_code == s, r.text; return r.json()
def skipped(j): return [(x["date"], x["entryType"]) for x in j["skipped"]]


@pytest.mark.parametrize("gone", [False, True])
def test_undo_after_the_ids_were_reused(api_client, unique_user, base, gone):
    """replace removes a and b, two unrelated meals are added, undo brings a and b back"""
    c, u = api_client, unique_user; add(c, u, D(base, 0), title="new")
    for n in "ab": add(c, u, D(base, 7), title=n)
    j = ok(copy(c, u, D(base, 0), D(base, 0), D(base, 7), mode="replace"))
    if gone: assert c.delete(f"{U}/{j['created'][0]['id']}", headers=u.token).status_code == 200  # then the first id is taken and the second free
    for n in range(1 if gone else 3): add(c, u, D(base, 60 + n), title=f"later{n}")
    ok(undo(c, u, j["copyId"]), 200)
    assert sorted(titles(c, u, D(base, 7))) == ["a", "b"] and titles(c, u, D(base, 60)) == ["later0"]


def test_undo_after_the_new_entries_were_deleted_and_ids_reused(api_client, unique_user, base):
    c, u = api_client, unique_user; add(c, u, D(base, 0), title="new")
    j = ok(copy(c, u, D(base, 0), D(base, 0), D(base, 7)))
    assert c.delete(f"{U}/{j['created'][0]['id']}", headers=u.token).status_code == 200
    add(c, u, D(base, 7), title="mine"); ok(undo(c, u, j["copyId"]), 200)
    assert titles(c, u, D(base, 7)) == ["mine"]


def test_reassigned_entry_stays(api_client, unique_user, unprivileged_user, base):
    """'An entry that someone has changed since the copy stays': here only its person changes"""
    c, u = api_client, unique_user; add(c, u, D(base, 0), title="s")
    j = ok(copy(c, u, D(base, 0), D(base, 0), D(base, 7))); e = j["created"][0]
    r = c.put(f"{U}/{e['id']}", json={**{k: e[k] for k in ("id", "date", "entryType", "title", "text", "recipeId", "groupId")}, "userId": str(unprivileged_user.user_id)}, headers=u.token)
    if r.status_code != 200: pytest.skip("cannot be reassigned")
    ok(undo(c, u, j["copyId"]), 200); assert titles(c, u, D(base, 7)) == ["s"]
