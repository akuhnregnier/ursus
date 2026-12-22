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


def test_R1_R2_skip_by_meal(api_client, unique_user, base):
    c, u = api_client, unique_user
    for n, t in ((0, "dinner"), (0, "breakfast"), (1, "dinner")): add(c, u, D(base, n), t, title=f"{t}{n}")
    add(c, u, D(base, 7), "dinner", title="old"); add(c, u, D(base, 8), "lunch", title="keep"); add(c, u, D(base, 9), "snack", title="nothing to copy")
    j = ok(copy(c, u, D(base, 0), D(base, 2), D(base, 7), mode="skip"))
    assert sorted(titles(c, u, D(base, 7))) == ["breakfast0", "old"] and sorted(titles(c, u, D(base, 8))) == ["dinner1", "keep"]
    assert skipped(j) == [(D(base, 7), "dinner")] and "skippedDays" not in j


def test_R1_two_of_a_type(api_client, unique_user, base):
    c, u = api_client, unique_user
    for n in "ab": add(c, u, D(base, 0), "dinner", title=n)
    ok(copy(c, u, D(base, 0), D(base, 0), D(base, 7), mode="skip")); assert titles(c, u, D(base, 7)) == ["a", "b"]
    j = ok(copy(c, u, D(base, 0), D(base, 0), D(base, 7), mode="skip")); assert titles(c, u, D(base, 7)) == ["a", "b"] and skipped(j) == [(D(base, 7), "dinner")]


def test_R2_empty_for_append(api_client, unique_user, base):
    add(api_client, unique_user, D(base, 0)); assert ok(copy(api_client, unique_user, D(base, 0), D(base, 0), D(base, 7)))["skipped"] == []


def test_R3_replace_by_meal(api_client, unique_user, base):
    c, u = api_client, unique_user
    add(c, u, D(base, 0), "dinner", title="new")
    for n, t in ((7, "dinner"), (7, "breakfast"), (8, "dinner")): add(c, u, D(base, n), t, title=f"{t}{n}")
    ok(copy(c, u, D(base, 0), D(base, 1), D(base, 7), mode="replace"))
    assert sorted(titles(c, u, D(base, 7))) == ["breakfast7", "new"] and titles(c, u, D(base, 8)) == ["dinner8"]


@pytest.mark.parametrize("mode", ["skip", "replace"])
def test_R4_week_against_day(api_client, unique_user, base, mode):
    c, u = api_client, unique_user
    add(c, u, D(base, 0), "dinner", title="srcday"); add(c, u, D(base, 7), "dinner", title="oldweek", endDate=D(base, 13))
    j = ok(copy(c, u, D(base, 0), D(base, 0), D(base, 7), mode=mode))
    assert titles(c, u, D(base, 7)) == ["srcday"] and titles(c, u, D(base, 7), True) == ["oldweek"] and j["skipped"] == []


def test_R4_week_against_week(api_client, unique_user, base):
    c, u = api_client, unique_user
    for t in ("dinner", "lunch"): add(c, u, D(base, 0), t, title="new" + t, endDate=D(base, 6))
    add(c, u, D(base, 7), "dinner", title="old", endDate=D(base, 13))
    j = ok(copy(c, u, D(base, 0), D(base, 0), D(base, 7), mode="skip"))
    assert sorted(titles(c, u, D(base, 7), True)) == ["newlunch", "old"] and skipped(j) == [(D(base, 7), "dinner")]


def test_R5_undo(api_client, unique_user, base):
    c, u = api_client, unique_user
    add(c, u, D(base, 0), title="s"); add(c, u, D(base, 7), title="old")
    j = ok(copy(c, u, D(base, 0), D(base, 0), D(base, 7))); ok(undo(c, u, j["copyId"]), 200)
    assert titles(c, u, D(base, 7)) == ["old"] and titles(c, u, D(base, 0)) == ["s"]


def test_R6_undo_brings_back(api_client, unique_user, base):
    c, u = api_client, unique_user; d = D(base, 7)
    rec = u.repos.recipes.create(RecipeDraft(user_id=u.user_id, group_id=UUID(u.group_id), name=random_string()))
    add(c, u, D(base, 0), "dinner", title="new")
    es = [add(c, u, d, "lunch", title="L"), add(c, u, d, "dinner", title="", recipeId=str(rec.id), recipeScale=2.5), add(c, u, d, "snack", title="S"), add(c, u, d, "dinner", title="D2")]
    assert c.put(U + "/reorder", json=[{"date": d, "entryIds": [es[i]["id"] for i in (3, 0, 1, 2)]}], headers=u.token).status_code == 204
    see = lambda: [(x["title"], x["entryType"], x["recipeId"], x["recipeScale"], x["text"], x["userId"]) for x in c.get(U, params=dict(start_date=d, end_date=d, perPage=-1), headers=u.token).json()["items"]]
    before = see(); assert [x[0] for x in before] == ["D2", "L", "", "S"]
    j = ok(copy(c, u, D(base, 0), D(base, 0), d, mode="replace")); assert sorted(titles(c, u, d)) == ["L", "S", "new"]
    ok(undo(c, u, j["copyId"]), 200); assert see() == before


def test_R7_changed_entry_stays(api_client, unique_user, base):
    c, u = api_client, unique_user
    for n in (0, 1): add(c, u, D(base, n), title=f"s{n}")
    j = ok(copy(c, u, D(base, 0), D(base, 1), D(base, 7))); e = next(x for x in j["created"] if x["title"] == "s0")
    assert c.put(f"{U}/{e['id']}", json={**{k: e[k] for k in ("id", "date", "entryType", "text", "recipeId", "groupId", "userId")}, "title": "mine now"}, headers=u.token).status_code == 200
    ok(undo(c, u, j["copyId"]), 200); assert titles(c, u, D(base, 7)) == ["mine now"] and titles(c, u, D(base, 8)) == []


def test_R8_who_may_undo(api_client, unique_user, h2_user, unprivileged_user, base):
    c, u = api_client, unique_user; add(c, u, D(base, 0), title="s"); j = ok(copy(c, u, D(base, 0), D(base, 0), D(base, 7)))
    assert undo(c, unprivileged_user, j["copyId"]).status_code == 403
    assert undo(c, h2_user, j["copyId"]).status_code == 404
    for x in ("00000000-0000-4000-8000-000000000000",): assert undo(c, u, x).status_code in (404, 422)
    assert titles(c, u, D(base, 7)) == ["s"]


def test_R8_twice(api_client, unique_user, base):
    c, u = api_client, unique_user; add(c, u, D(base, 0), title="s"); add(c, u, D(base, 7), title="old")
    j = ok(copy(c, u, D(base, 0), D(base, 0), D(base, 7), mode="replace")); ok(undo(c, u, j["copyId"]), 200)
    assert undo(c, u, j["copyId"]).status_code == 409 and titles(c, u, D(base, 7)) == ["old"]


@pytest.mark.parametrize("hours,status", [(23, 200), (25, 410)])
def test_R8_24_hours(api_client, unique_user, base, hours, status):
    from datetime import datetime, timezone
    from freezegun import freeze_time
    c, u = api_client, unique_user; add(c, u, D(base, 0), title="s"); j = ok(copy(c, u, D(base, 0), D(base, 0), D(base, 7)))
    with freeze_time(datetime.now(timezone.utc) + timedelta(hours=hours), ignore=["asyncio", "anyio"]):
        r = undo(c, u, j["copyId"])
    assert r.status_code == status, r.text


def test_R9_undo_atomic(api_client, unique_user, base):
    from sqlalchemy import event
    from mealie.db.models.household import GroupMealPlan
    c, u = api_client, unique_user; add(c, u, D(base, 0), title="new")
    for n in "ab": add(c, u, D(base, 7), title=n)
    j = ok(copy(c, u, D(base, 0), D(base, 0), D(base, 7), mode="replace")); seen = []
    def boom(mapper, conn, target):
        seen.append(1)
        if len(seen) == 2: raise RuntimeError("boom")
    event.listen(GroupMealPlan, "before_insert", boom)
    try:
        try: assert undo(c, u, j["copyId"]).status_code >= 400
        except RuntimeError: pass
    finally: event.remove(GroupMealPlan, "before_insert", boom)
    if not seen: pytest.skip("implementation does not insert through the ORM")
    u.repos.session.rollback(); assert titles(c, u, D(base, 7)) == ["new"]


def test_K1_complete_copy(api_client, unique_user, base):
    u = unique_user
    rec = u.repos.recipes.create(RecipeDraft(user_id=u.user_id, group_id=UUID(u.group_id), name=random_string()))
    add(api_client, u, D(base, 0), "lunch", title="", recipeId=str(rec.id), recipeScale=2.5)
    add(api_client, u, D(base, 2), "snack", title="Nuts")
    r = copy(api_client, u, D(base, 0), D(base, 6), D(base, 7)); assert r.status_code == 201, r.text
    j = r.json(); assert j["skipped"] == []
    c = {x["date"]: x for x in j["created"]}
    assert set(c) == {D(base, 7), D(base, 9)}
    a = c[D(base, 7)]; assert (a["entryType"], a["recipeId"], a["recipeScale"], a["recipe"]["slug"]) == ("lunch", str(rec.id), 2.5, rec.slug)
    b = c[D(base, 9)]; assert (b["entryType"], b["title"], b["text"]) == ("snack", "Nuts", "t")
    assert titles(api_client, u, D(base, 2)) == ["Nuts"]


def test_K1_manual_order(api_client, unique_user, base):
    u = unique_user; d = D(base, 0)
    es = [add(api_client, u, d, t, title=t) for t in ("breakfast", "lunch", "dinner", "dessert")]
    ids = [es[i]["id"] for i in (2, 0, 3, 1)]
    assert api_client.put(U + "/reorder", json=[{"date": d, "entryIds": ids}], headers=u.token).status_code == 204
    want = ["dinner", "breakfast", "dessert", "lunch"]; assert titles(api_client, u, d) == want
    copy(api_client, u, d, d, D(base, 7)); assert titles(api_client, u, D(base, 7)) == want


def test_K1_append_after_existing(api_client, unique_user, base):
    u = unique_user
    add(api_client, u, D(base, 0), "breakfast", title="src")
    add(api_client, u, D(base, 7), "dinner", title="old")
    copy(api_client, u, D(base, 0), D(base, 0), D(base, 7)); assert titles(api_client, u, D(base, 7)) == ["old", "src"]


def test_K2_limits(api_client, unique_user, base):
    u = unique_user
    assert copy(api_client, u, D(base, 0), D(base, 30), D(base, 40)).status_code == 201
    assert copy(api_client, u, D(base, 0), D(base, 31), D(base, 40)).status_code == 422
    assert copy(api_client, u, D(base, 1), D(base, 0), D(base, 40)).status_code == 422
    assert copy(api_client, u, D(base, 0), D(base, 1), D(base, 40), mode="bogus").status_code == 422


@pytest.mark.parametrize("mode", ["append", "replace"])
def test_K3_overlap(api_client, unique_user, base, mode):
    u = unique_user
    for n in range(3): add(api_client, u, D(base, n), title=f"s{n}")
    assert copy(api_client, u, D(base, 0), D(base, 2), D(base, 1), mode=mode).status_code == 201
    got = [titles(api_client, u, D(base, n)) for n in range(5)]
    assert got == ([["s0"], ["s1", "s0"], ["s2", "s1"], ["s2"], []] if mode == "append" else [["s0"], ["s0"], ["s1"], ["s2"], []])


def test_K3_atomic(api_client, unique_user, base, monkeypatch):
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


def test_K1_household_and_owner(api_client, unique_user, h2_user, base):
    add(api_client, h2_user, D(base, 0), title="theirs"); add(api_client, unique_user, D(base, 0), title="ours")
    add(api_client, h2_user, D(base, 7), title="keep")
    r = copy(api_client, unique_user, D(base, 0), D(base, 0), D(base, 7), mode="replace").json()
    assert [x["title"] for x in r["created"]] == ["ours"] and r["created"][0]["userId"] == str(unique_user.user_id)
    assert titles(api_client, h2_user, D(base, 7)) == ["keep"]


def test_K4_one_notification(api_client, unique_user, base, monkeypatch):
    u = unique_user
    for n in range(3): add(api_client, u, D(base, n))
    calls = []; monkeypatch.setattr(EventBusService, "dispatch", lambda self, *a, **k: calls.append((a, k)))
    copy(api_client, u, D(base, 0), D(base, 2), D(base, 7)); assert len(calls) == 1
    assert "mealplan_entry_created" in repr(calls[0])
    copy(api_client, u, D(base, 60), D(base, 61), D(base, 70)); assert len(calls) == 1
