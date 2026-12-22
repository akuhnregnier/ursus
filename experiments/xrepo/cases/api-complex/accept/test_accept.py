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


def test_R1_R2_complete_copy(api_client, unique_user, base):
    u = unique_user
    rec = u.repos.recipes.create(RecipeDraft(user_id=u.user_id, group_id=UUID(u.group_id), name=random_string()))
    add(api_client, u, D(base, 0), "lunch", title="", recipeId=str(rec.id), recipeScale=2.5)
    add(api_client, u, D(base, 2), "snack", title="Nuts")
    r = copy(api_client, u, D(base, 0), D(base, 6), D(base, 7)); assert r.status_code == 201, r.text
    j = r.json(); assert j["skippedDays"] == []
    c = {x["date"]: x for x in j["created"]}
    assert set(c) == {D(base, 7), D(base, 9)}
    a = c[D(base, 7)]; assert (a["entryType"], a["recipeId"], a["recipeScale"], a["recipe"]["slug"]) == ("lunch", str(rec.id), 2.5, rec.slug)
    b = c[D(base, 9)]; assert (b["entryType"], b["title"], b["text"]) == ("snack", "Nuts", "t")
    assert titles(api_client, u, D(base, 2)) == ["Nuts"]


def test_R3_manual_order(api_client, unique_user, base):
    u = unique_user; d = D(base, 0)
    es = [add(api_client, u, d, t, title=t) for t in ("breakfast", "lunch", "dinner", "dessert")]
    ids = [es[i]["id"] for i in (2, 0, 3, 1)]
    assert api_client.put(U + "/reorder", json=[{"date": d, "entryIds": ids}], headers=u.token).status_code == 204
    want = ["dinner", "breakfast", "dessert", "lunch"]; assert titles(api_client, u, d) == want
    copy(api_client, u, d, d, D(base, 7)); assert titles(api_client, u, D(base, 7)) == want


def test_R4_append_after_existing(api_client, unique_user, base):
    u = unique_user
    add(api_client, u, D(base, 0), "breakfast", title="src")
    add(api_client, u, D(base, 7), "dinner", title="old")
    copy(api_client, u, D(base, 0), D(base, 0), D(base, 7)); assert titles(api_client, u, D(base, 7)) == ["old", "src"]


def test_R5_replace(api_client, unique_user, base):
    u = unique_user
    add(api_client, u, D(base, 0), title="src"); add(api_client, u, D(base, 7), title="old"); add(api_client, u, D(base, 8), title="outside")
    r = copy(api_client, u, D(base, 0), D(base, 0), D(base, 7), mode="replace"); assert r.status_code == 201
    assert titles(api_client, u, D(base, 7)) == ["src"] and titles(api_client, u, D(base, 8)) == ["outside"]


def test_R6_skip(api_client, unique_user, base):
    u = unique_user
    for n in (0, 1): add(api_client, u, D(base, n), title=f"src{n}")
    add(api_client, u, D(base, 7), title="old")
    r = copy(api_client, u, D(base, 0), D(base, 1), D(base, 7), mode="skip").json()
    assert r["skippedDays"] == [D(base, 7)] and [x["title"] for x in r["created"]] == ["src1"]
    assert titles(api_client, u, D(base, 7)) == ["old"]


def test_R7_week_entries(api_client, unique_user, base):
    u = unique_user
    add(api_client, u, D(base, 0), title="week", endDate=D(base, 6)); add(api_client, u, D(base, -3), title="before", endDate=D(base, 3))
    r = copy(api_client, u, D(base, 0), D(base, 6), D(base, 7)).json()
    assert [(x["title"], x["date"], x["endDate"]) for x in r["created"]] == [("week", D(base, 7), D(base, 13))]


def test_R8_limits(api_client, unique_user, base):
    u = unique_user
    assert copy(api_client, u, D(base, 0), D(base, 30), D(base, 40)).status_code == 201
    assert copy(api_client, u, D(base, 0), D(base, 31), D(base, 40)).status_code == 422
    assert copy(api_client, u, D(base, 1), D(base, 0), D(base, 40)).status_code == 422
    assert copy(api_client, u, D(base, 0), D(base, 1), D(base, 40), mode="bogus").status_code == 422


@pytest.mark.parametrize("mode", ["append", "replace"])
def test_R9_overlap(api_client, unique_user, base, mode):
    u = unique_user
    for n in range(3): add(api_client, u, D(base, n), title=f"s{n}")
    assert copy(api_client, u, D(base, 0), D(base, 2), D(base, 1), mode=mode).status_code == 201
    got = [titles(api_client, u, D(base, n)) for n in range(5)]
    assert got == ([["s0"], ["s1", "s0"], ["s2", "s1"], ["s2"], []] if mode == "append" else [["s0"], ["s0"], ["s1"], ["s2"], []])


def test_R10_atomic(api_client, unique_user, base, monkeypatch):
    """Fail while the second new row is written; the plan must be unchanged."""
    from sqlalchemy import event
    from mealie.db.models.household import GroupMealPlan
    u = unique_user
    for n in range(3): add(api_client, u, D(base, n), title=f"s{n}")
    add(api_client, u, D(base, 7), title="old")
    seen = []
    def boom(mapper, conn, target):
        seen.append(1)
        if len(seen) == 2: raise RuntimeError("boom")
    event.listen(GroupMealPlan, "before_insert", boom)
    try:
        try: assert copy(api_client, u, D(base, 0), D(base, 2), D(base, 7), mode="replace").status_code >= 400
        except RuntimeError: pass
    finally: event.remove(GroupMealPlan, "before_insert", boom)
    if not seen: pytest.skip("implementation does not insert through the ORM")
    u.repos.session.rollback()
    assert [titles(api_client, u, D(base, n)) for n in (7, 8, 9)] == [["old"], [], []]


def test_R11_household_and_owner(api_client, unique_user, h2_user, base):
    add(api_client, h2_user, D(base, 0), title="theirs"); add(api_client, unique_user, D(base, 0), title="ours")
    add(api_client, h2_user, D(base, 7), title="keep")
    r = copy(api_client, unique_user, D(base, 0), D(base, 0), D(base, 7), mode="replace").json()
    assert [x["title"] for x in r["created"]] == ["ours"] and r["created"][0]["userId"] == str(unique_user.user_id)
    assert titles(api_client, h2_user, D(base, 7)) == ["keep"]


def test_R11_needs_login(api_client, base):
    assert api_client.post(U + "/copy", json={"startDate": D(base, 0), "endDate": D(base, 0), "targetStartDate": D(base, 1)}).status_code == 401


def test_R12_one_notification(api_client, unique_user, base, monkeypatch):
    u = unique_user
    for n in range(3): add(api_client, u, D(base, n))
    calls = []; monkeypatch.setattr(EventBusService, "dispatch", lambda self, *a, **k: calls.append((a, k)))
    copy(api_client, u, D(base, 0), D(base, 2), D(base, 7)); assert len(calls) == 1
    assert "mealplan_entry_created" in repr(calls[0])
    copy(api_client, u, D(base, 60), D(base, 61), D(base, 70)); assert len(calls) == 1
