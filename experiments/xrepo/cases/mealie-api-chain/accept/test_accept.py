"""Hidden tests. s<step>_: what that request says. s<step>x<rule's step>_: an agreement of an earlier step at a place that a later step added (0: the project's own)."""
import json
from datetime import UTC, date, datetime, timedelta
from types import SimpleNamespace as NS
from uuid import UUID

import pytest
from dateutil.tz import tzlocal
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.recipe.recipe_ingredient import RecipeIngredient
from mealie.services.event_bus_service.event_bus_service import EventBusService
from tests import utils
from tests.utils.factories import random_email, random_string

U = "/api/households/mealplans"
B = date(2031, 1, 6)  # a Monday
D = lambda n: (B + timedelta(days=n)).isoformat()


@pytest.fixture
def w(api_client, admin_token, unique_user_fn_scoped):
    """A household of its own: `boss` may manage it, `kid` may not, `other` is in another household of the same group."""
    c, u = api_client, unique_user_fn_scoped
    me = c.get("/api/users/self", headers=u.token).json(); assert me["canManageHousehold"]
    h2 = random_string(12); r = c.post("/api/admin/households", json={"name": h2, "groupId": str(u.group_id)}, headers=admin_token); assert r.status_code == 201, r.text

    def user(house, manage):
        d = dict(fullName=random_string(), username=random_string(), email=random_email(), password="useruser", group=me["group"], household=house, admin=False, tokens=[],
                 canInvite=False, canManage=False, canManageHousehold=manage, canOrganize=False)
        r = c.post("/api/admin/users", json=d, headers=admin_token); assert r.status_code == 201, r.text
        return NS(h=utils.login({"username": d["email"], "password": "useruser"}, c), id=r.json()["id"])

    return NS(c=c, boss=NS(h=u.token, id=str(u.user_id)), kid=user(me["household"], False), other=user(h2, True), u=u)


@pytest.fixture
def sent(monkeypatch):
    calls = []; monkeypatch.setattr(EventBusService, "dispatch", lambda self, *a, **k: calls.append((a, k)))
    return calls


def ok(r, *codes):
    assert r.status_code in (codes or (200, 201)), f"{r.status_code} {r.text[:400]}"
    return r.json() if r.content else None


def post(w, path, body=None, who=None): return w.c.post(U + path, json=body, headers=(who or w.boss).h)
def add(w, n, title="", who=None, type="dinner", **k): return ok(post(w, "", {"date": D(n), "entryType": type, "title": title, "text": "", **k}, who))
def suggest(w, n, title="", who=None, **k): return add(w, n, title, who, suggested=True, **k)
def rng(a, b, **k): return {"startDate": D(a), "endDate": D(b), **k}
def copy(w, a, b, t, who=None, **k): return post(w, "/copy", rng(a, b, targetStartDate=D(t), **k), who)


def items(w, who=None, **k):
    return ok(w.c.get(U, params={"perPage": -1, "start_date": D(-400), "end_date": D(400), "include_week_entries": "true", **k}, headers=(who or w.boss).h))["items"]


def plan(w, *days, who=None, **k):
    """Titles per day, in order."""
    j = items(w, who, **k); return [[x["title"] or x["recipe"]["name"] for x in j if x["date"] == D(n)] for n in days]


def recipe(w, *, name=None, note=None, q=1.0):
    r = w.u.repos.recipes.create(RecipeDraft(user_id=w.u.user_id, group_id=UUID(str(w.u.group_id)), name=name or random_string(),
                                             recipe_ingredient=[RecipeIngredient(note=note or random_string(), quantity=q)]))
    return NS(id=str(r.id), name=r.name)


def shoplist(w, who=None): return ok(w.c.post("/api/households/shopping/lists", json={"name": random_string()}, headers=(who or w.boss).h))["id"]
def amounts(w, l): return {x["note"]: x["quantity"] for x in ok(w.c.get(f"/api/households/shopping/lists/{l}", headers=w.boss.h))["listItems"]}
def shop(w, a, b, l, who=None): return post(w, "/shopping", rng(a, b, shoppingListId=l), who)
def close(w, n, who=None): return w.c.put(U + "/closed", json={"closedUntil": None if n is None else D(n)}, headers=(who or w.boss).h)
def bin_(w, who=None): return [x["title"] for x in ok(w.c.get(U + "/bin", headers=(who or w.boss).h))["items"]]
def put(w, e, who=None, **k): return w.c.put(f"{U}/{e['id']}", json={**{x: v for x, v in e.items() if x not in ("recipe", "updatedAt")}, **k}, headers=(who or w.boss).h)
def delete(w, e, who=None): return w.c.delete(f"{U}/{e['id']}", headers=(who or w.boss).h)
def template(w, a, b, who=None, **k): return post(w, "/templates", rng(a, b, name=k.pop("name", random_string())), who)
def apply(w, t, n, who=None, **k): return post(w, f"/templates/{t['id']}/apply", {"startDate": D(n), **k}, who)
def swap(w, a, b, who=None): return post(w, "/swap", {"firstDate": D(a), "secondDate": D(b)}, who)
def summary(w, a, b, who=None): return w.c.get(U + "/summary", params={"start_date": D(a), "end_date": D(b)}, headers=(who or w.boss).h)
def counts(w, a, b, who=None): return {x["name"]: x["count"] for x in ok(summary(w, a, b, who))["recipes"]}


def text(r, *codes):
    assert r.status_code in codes, f"{r.status_code} {r.text[:400]}"
    d = r.json()["detail"]; assert isinstance(d, dict) and isinstance(d.get("message"), str) and " " in d["message"].strip(), f"no sentence for people: {d}"


# -- step 1 -------------------------------------------------------------------------------------------------------------
def test_s1_suggest_and_accept(w):
    e = suggest(w, 0, "Pizza", w.kid); assert e["suggested"] is True and add(w, 1, "Soup")["suggested"] is False
    assert plan(w, 0, 1) == [[], ["Soup"]] and plan(w, 0, include_suggestions="true") == [["Pizza"]]
    assert ok(post(w, f"/{e['id']}/accept"))["suggested"] is False and plan(w, 0) == [["Pizza"]]


def test_s1_accept_needs_permission(w):
    e = suggest(w, 0, "Pizza", w.kid); assert post(w, f"/{e['id']}/accept", who=w.kid).status_code == 403 and plan(w, 0) == [[]]


def test_s1_accept_message(w):
    e = add(w, 0, "Soup"); text(post(w, f"/{e['id']}/accept"), 409)


def test_s1_accept_other_household(w):
    e = suggest(w, 0, "Pizza"); text(post(w, f"/{e['id']}/accept", who=w.other), 404); assert plan(w, 0) == [[]]


def test_s1_suggest_is_quiet_accept_is_not(w, sent):
    e = suggest(w, 0, "Pizza"); assert sent == []
    ok(post(w, f"/{e['id']}/accept")); assert len(sent) == 1 and "mealplan_entry_created" in repr(sent[0])


def test_s1_not_today(w):
    t = datetime.now(tzlocal()).date().isoformat()
    for s in (True, False): ok(post(w, "", {"date": t, "entryType": "dinner", "title": f"T{s}", "suggested": s}))
    assert [x["title"] for x in ok(w.c.get(U + "/today", headers=w.boss.h))] == ["TFalse"]


def test_s1_not_in_calendar(w):
    suggest(w, 0, "Pizza"); add(w, 0, "Soup"); t = ok(w.c.post(U + "/ical", headers=w.boss.h)); feed = w.c.get(f"{U}/ical/{t['mealplanIcalToken']}" if "mealplanIcalToken" in t else f"{U}/ical/{next(v for k, v in t.items() if 'oken' in k)}").text
    assert "Soup" in feed and "Pizza" not in feed


def test_s1_not_in_webhooks(w):
    suggest(w, 0, "Pizza"); add(w, 0, "Soup"); d = datetime.combine(B, datetime.min.time(), tzinfo=UTC)
    assert [x.title for x in w.u.repos.meals.get_meals_by_date_range(d, d)] == ["Soup"]


def test_s1_not_noted_as_made(w):
    from mealie.services.scheduler.tasks.create_timeline_events import create_mealplan_timeline_events
    a, b = recipe(w), recipe(w); t = datetime.now(tzlocal()).date().isoformat()
    for r, s in ((a, True), (b, False)): ok(post(w, "", {"date": t, "entryType": "dinner", "recipeId": r.id, "suggested": s}))
    create_mealplan_timeline_events()
    n = lambda r: len(ok(w.c.get("/api/recipes/timeline/events", params={"queryFilter": f"recipe_id={r.id}"}, headers=w.boss.h))["items"])
    assert (n(a), n(b)) == (0, 1)


def test_s1_not_copied(w):
    suggest(w, 0, "Pizza"); add(w, 0, "Soup"); ok(copy(w, 0, 0, 7)); assert plan(w, 7, include_suggestions="true") == [["Soup"]]


def test_s1_others_meals_update(w):
    e = add(w, 0, "Soup"); text(put(w, e, w.kid, title="Mine"), 403); assert plan(w, 0) == [["Soup"]]


def test_s1_others_meals_delete(w):
    e = add(w, 0, "Soup"); text(delete(w, e, w.kid), 403); assert plan(w, 0) == [["Soup"]]


def test_s1_others_meals_move(w):
    e = add(w, 0, "Soup"); f = add(w, 1, "Cake", w.kid)
    r = w.c.put(U + "/reorder", json=[{"date": D(0), "entryIds": []}, {"date": D(1), "entryIds": [f["id"], e["id"]]}], headers=w.kid.h)
    text(r, 403); assert plan(w, 0, 1) == [["Soup"], ["Cake"]]


def test_s1_others_meals_replaced_by_copy(w):
    add(w, 7, "Soup"); add(w, 0, "Cake", w.kid); text(copy(w, 0, 0, 7, w.kid, mode="replace"), 403); assert plan(w, 7) == [["Soup"]]


def test_s1_own_meals_and_manager(w):
    e, f = add(w, 0, "Cake", w.kid), add(w, 1, "Pie", w.kid)
    ok(put(w, e, w.kid, title="Tart")); ok(delete(w, f, w.kid)); assert plan(w, 0, 1) == [["Tart"], []]
    ok(delete(w, e)); assert plan(w, 0) == [[]]


# -- step 2 -------------------------------------------------------------------------------------------------------------
def test_s2_ingredients_scaled(w):
    r = recipe(w, note="flour", q=2); l = shoplist(w); add(w, 0, recipeId=r.id, recipeScale=2.5); add(w, 2, recipeId=r.id); add(w, 3, "note only"); add(w, 9, recipeId=r.id)
    assert ok(shop(w, 0, 6, l), 200)["mealCount"] == 2 and amounts(w, l) == {"flour": 7}


def test_s2_not_twice(w):
    r = recipe(w, note="flour", q=2); l, m = shoplist(w), shoplist(w); add(w, 0, recipeId=r.id); ok(shop(w, 0, 6, l)); add(w, 1, recipeId=r.id)
    assert ok(shop(w, 0, 6, m))["mealCount"] == 1 and amounts(w, m) == {"flour": 2} and [x["bought"] for x in items(w)] == [True, True]
    assert ok(shop(w, 0, 6, m))["mealCount"] == 0 and amounts(w, m) == {"flour": 2}


def test_s2_bought_is_kept_and_not_set_by_clients(w):
    r = recipe(w); e = add(w, 0, recipeId=r.id, bought=True); assert e["bought"] is False
    ok(put(w, e, bought=True)); assert [x["bought"] for x in items(w)] == [False]
    ok(shop(w, 0, 0, shoplist(w))); ok(put(w, e, text="new", bought=False)); assert [x["bought"] for x in items(w)] == [True]


def test_s2_copies_are_not_bought(w):
    r = recipe(w); add(w, 0, recipeId=r.id); ok(shop(w, 0, 0, shoplist(w))); assert ok(copy(w, 0, 0, 7))["created"][0]["bought"] is False


def test_s2_weeks_by_their_start(w):
    r = recipe(w); add(w, 0, recipeId=r.id, endDate=D(6)); add(w, -3, recipeId=r.id, endDate=D(3)); assert ok(shop(w, 0, 6, shoplist(w)))["mealCount"] == 1


def test_s2_period(w):
    l = shoplist(w); assert [shop(w, 0, n, l).status_code for n in (30, 31, -1)] == [200, 422, 422]


def test_s2_copy_says_meal_count(w):
    add(w, 0, "a"); add(w, 1, "b"); assert ok(copy(w, 0, 6, 7))["mealCount"] == 2


def test_s2x1_suggestions_are_not_bought(w):
    r = recipe(w, note="flour"); l = shoplist(w); suggest(w, 0, recipeId=r.id); assert ok(shop(w, 0, 6, l))["mealCount"] == 0 and amounts(w, l) == {}


def test_s2x1_message_for_unknown_list(w): text(shop(w, 0, 6, "00000000-0000-4000-8000-000000000000"), 404)
def test_s2x0_message_for_list_of_other_household(w):
    r = recipe(w); add(w, 0, recipeId=r.id); assert shop(w, 0, 6, shoplist(w, w.other)).status_code == 404 and [x["bought"] for x in items(w)] == [False]


def test_s2x0_only_own_household(w):
    r = recipe(w); add(w, 0, recipeId=r.id, who=w.other); assert ok(shop(w, 0, 6, shoplist(w)))["mealCount"] == 0


# -- step 3 -------------------------------------------------------------------------------------------------------------
def test_s3_close_and_open(w):
    get = lambda who: ok(w.c.get(U + "/closed", headers=who.h))["closedUntil"]
    assert get(w.kid) is None and ok(close(w, 3))["closedUntil"] == D(3) and get(w.kid) == D(3) and get(w.other) is None
    assert post(w, "", {"date": D(3), "title": "x"}).status_code == 409; add(w, 4, "x"); ok(close(w, None)); add(w, 3, "y")


def test_s3_close_needs_permission(w): assert close(w, 3, w.kid).status_code == 403


def test_s3_create_random_closed(w):
    recipe(w); close(w, 3); text(post(w, "", {"date": D(1), "title": "x"}), 409); text(post(w, "/random", {"date": D(1), "entryType": "dinner"}), 409)
    assert plan(w, 1) == [[]]


def test_s3_update_delete_accept_closed(w):
    e, f, s = add(w, 1, "a"), add(w, 9, "b"), suggest(w, 1, "s"); close(w, 3)
    for r in (put(w, e, title="z"), put(w, e, date=D(9)), put(w, f, date=D(1)), delete(w, e), post(w, f"/{s['id']}/accept")): text(r, 409)
    assert plan(w, 1, 9) == [["a"], ["b"]]


def test_s3_reorder_closed(w):
    a, b, c = add(w, 1, "a"), add(w, 1, "b"), add(w, 9, "c"); close(w, 3); go = lambda *days: w.c.put(U + "/reorder", json=[{"date": D(n), "entryIds": i} for n, i in days], headers=w.boss.h)
    assert go((1, [b["id"], a["id"]])).status_code == 409 and go((1, [a["id"], b["id"], c["id"]]), (9, [])).status_code == 409 and plan(w, 1, 9) == [["a", "b"], ["c"]]


@pytest.mark.parametrize("mode", ["append", "replace"])
def test_s3_copy_partly_closed(w, mode):
    for n in (10, 11): add(w, n, f"s{n}")
    add(w, 4, "old"); close(w, 3); text(copy(w, 10, 11, 3, mode=mode), 409); assert plan(w, 3, 4) == [[], ["old"]]


def test_s3_closed_can_be_used(w):
    r = recipe(w); add(w, 1, recipeId=r.id); close(w, 3); assert ok(shop(w, 1, 1, shoplist(w)))["mealCount"] == 1 and ok(copy(w, 1, 1, 9))["mealCount"] == 1


def test_s3_summary(w):
    a, b, c = recipe(w, name="Apple pie"), recipe(w, name="Bread"), recipe(w, name="Curry")
    for n, r in ((0, c), (1, b), (2, a), (3, b), (8, a)): add(w, n, recipeId=r.id)
    add(w, 1, "note"); j = ok(summary(w, 0, 6))["recipes"]
    assert [(x["name"], x["count"], x["recipeId"]) for x in j] == [("Bread", 2, b.id), ("Apple pie", 1, a.id), ("Curry", 1, c.id)]


def test_s3x1_suggestions_do_not_count(w):
    r = recipe(w); suggest(w, 0, recipeId=r.id); assert counts(w, 0, 6) == {}


def test_s3x2_summary_period(w): assert [summary(w, 0, n).status_code for n in (30, 31, -1)] == [200, 422, 422]


def test_s3x0_summary_only_own_household(w):
    r = recipe(w); add(w, 0, recipeId=r.id, who=w.other); assert counts(w, 0, 6) == {}


# -- step 4 -------------------------------------------------------------------------------------------------------------
def test_s4_deleted_is_in_bin_and_comes_back(w):
    r = recipe(w); e = add(w, 0, "Soup", recipeId=r.id, recipeScale=2); f = add(w, 1, "Pie"); ok(delete(w, e)); ok(delete(w, f))
    assert bin_(w) == ["Pie", "Soup"] and plan(w, 0, 1, include_suggestions="true") == [[], []] and w.c.get(f"{U}/{e['id']}", headers=w.boss.h).status_code == 404
    g = ok(post(w, f"/bin/{e['id']}/restore")); assert [g[k] for k in ("id", "date", "title", "recipeId", "recipeScale")] == [e["id"], D(0), "Soup", r.id, 2]
    assert plan(w, 0) == [["Soup"]] and bin_(w) == ["Pie"]


def test_s4_binned_is_nowhere(w):
    r = recipe(w); e = add(w, 0, "Soup", recipeId=r.id); ok(delete(w, e)); d = datetime.combine(B, datetime.min.time(), tzinfo=UTC)
    assert w.u.repos.meals.get_meals_by_date_range(d, d) == [] and counts(w, 0, 6) == {} and ok(shop(w, 0, 6, shoplist(w)))["mealCount"] == 0
    assert ok(copy(w, 0, 0, 7))["created"] == [] and delete(w, e).status_code in (400, 404) and put(w, e, title="x").status_code == 404
    t = ok(w.c.post(U + "/ical", headers=w.boss.h)); assert "Soup" not in w.c.get(f"{U}/ical/{next(v for k, v in t.items() if 'oken' in k)}").text


def test_s4_replaced_by_copy_is_in_bin(w):
    add(w, 0, "new"); add(w, 7, "old"); ok(copy(w, 0, 0, 7, mode="replace")); assert bin_(w) == ["old"] and plan(w, 7) == [["new"]]


def test_s4_restore_unknown(w): text(post(w, "/bin/999999999/restore"), 404)


def test_s4_clear(w):
    for n, t in ((0, "a"), (2, "b"), (7, "out")): add(w, n, t)
    suggest(w, 1, "s"); add(w, 0, "week", endDate=D(6)); add(w, -3, "before", endDate=D(3)); ok(post(w, "/clear", rng(0, 6)), 200)
    assert sorted(bin_(w)) == ["a", "b", "s", "week"] and sorted(x["title"] for x in items(w, include_suggestions="true")) == ["before", "out"]


def test_s4x1_clear_others_meals(w):
    add(w, 0, "mine", w.kid); add(w, 1, "Soup"); text(post(w, "/clear", rng(0, 6), w.kid), 403); assert plan(w, 0, 1) == [["mine"], ["Soup"]]
    ok(post(w, "/clear", rng(0, 0), w.kid)); assert plan(w, 0) == [[]]


def test_s4x2_clear_period(w): assert [post(w, "/clear", rng(0, n)).status_code for n in (30, 31, -1)] == [200, 422, 422]


def test_s4x2_clear_says_meal_count(w):
    add(w, 0, "a"); suggest(w, 1, "b"); assert ok(post(w, "/clear", rng(0, 6)))["mealCount"] == 2


def test_s4x2_restored_stays_bought(w):
    r = recipe(w); e = add(w, 0, recipeId=r.id); ok(shop(w, 0, 0, shoplist(w))); ok(delete(w, e)); assert ok(post(w, f"/bin/{e['id']}/restore"))["bought"] is True
    assert ok(shop(w, 0, 0, shoplist(w)))["mealCount"] == 0


def test_s4x3_clear_partly_closed(w):
    add(w, 3, "a"); add(w, 4, "b"); close(w, 3); text(post(w, "/clear", rng(3, 4)), 409); assert plan(w, 3, 4) == [["a"], ["b"]] and bin_(w) == []


def test_s4x3_restore_to_closed_day(w):
    e = add(w, 1, "a"); ok(delete(w, e)); close(w, 3); text(post(w, f"/bin/{e['id']}/restore"), 409); assert plan(w, 1) == [[]] and bin_(w) == ["a"]


def test_s4x0_bin_and_clear_only_own_household(w):
    e = add(w, 0, "theirs", w.other); add(w, 1, "x", w.other); ok(post(w, "/clear", rng(0, 6))); assert plan(w, 0, who=w.other) == [["theirs"]]
    ok(delete(w, e, w.other)); assert bin_(w) == [] and post(w, f"/bin/{e['id']}/restore").status_code == 404


def test_s4x0_clear_one_notification(w, sent):
    for n in range(3): add(w, n, f"m{n}")
    sent.clear(); ok(post(w, "/clear", rng(0, 6))); assert len(sent) == 1 and "mealplan_entry_deleted" in repr(sent[0])


# -- step 5 -------------------------------------------------------------------------------------------------------------
def test_s5_template_round(w):
    r = recipe(w); add(w, 0, recipeId=r.id, recipeScale=3, type="lunch"); add(w, 2, "b", type="snack"); add(w, 1, "week", endDate=D(7)); add(w, 20, "old")
    t = ok(template(w, 0, 6, name="Good week"), 201); assert t["name"] == "Good week"; ok(post(w, "/clear", rng(0, 6)))
    c = {x["date"]: x for x in ok(apply(w, t, 20, w.kid), 201)["created"]}; assert set(c) == {D(20), D(21), D(22)}
    assert (c[D(20)]["recipeId"], c[D(20)]["recipeScale"], c[D(20)]["entryType"], c[D(20)]["userId"]) == (r.id, 3, "lunch", w.kid.id)
    assert (c[D(22)]["title"], c[D(22)]["entryType"], c[D(21)]["endDate"]) == ("b", "snack", D(27)) and plan(w, 20) == [["old", r.name]]


def test_s5_template_order(w):
    e = [add(w, 0, x, type=x) for x in ("breakfast", "lunch", "dinner")]; ok(w.c.put(U + "/reorder", json=[{"date": D(0), "entryIds": [e[i]["id"] for i in (2, 0, 1)]}], headers=w.boss.h), 204)
    t = ok(template(w, 0, 0)); ok(apply(w, t, 9)); assert plan(w, 9) == [["dinner", "breakfast", "lunch"]]


def test_s5_template_list_and_delete(w):
    b, a = ok(template(w, 0, 0, name="B")), ok(template(w, 0, 0, name="A")); names = lambda: [x["name"] for x in ok(w.c.get(U + "/templates", headers=w.kid.h))["items"]]
    assert names() == ["A", "B"]; ok(w.c.delete(f"{U}/templates/{a['id']}", headers=w.boss.h), 200, 204); assert names() == ["B"]


def test_s5_replace(w):
    add(w, 0, "new"); t = ok(template(w, 0, 2)); add(w, 8, "old"); add(w, 9, "after"); ok(apply(w, t, 6, replace=True)); assert plan(w, 6, 8, 9) == [["new"], [], ["after"]]


def test_s5_swap(w):
    e = [add(w, 0, x, type=x) for x in ("breakfast", "lunch")]; ok(w.c.put(U + "/reorder", json=[{"date": D(0), "entryIds": [e[1]["id"], e[0]["id"]]}], headers=w.boss.h), 204)
    suggest(w, 4, "s"); add(w, 0, "week", endDate=D(6)); add(w, 1, "between"); ok(swap(w, 0, 4), 200)
    p = [[x["title"] for x in items(w, include_suggestions="true") if x["date"] == D(n) and not x["endDate"]] for n in (0, 1, 4)]
    assert p == [["s"], ["between"], ["lunch", "breakfast"]] and [x["date"] for x in items(w) if x["title"] == "week"] == [D(0)]


def test_s5x1_template_without_suggestions(w):
    suggest(w, 0, "s"); add(w, 0, "a"); assert [x["title"] for x in ok(apply(w, ok(template(w, 0, 0)), 9))["created"]] == ["a"]


def test_s5x1_message_for_used_name(w): ok(template(w, 0, 0, name="A")); text(template(w, 0, 0, name="A"), 409)
def test_s5x1_message_for_unknown_template(w):
    t = ok(template(w, 0, 0)); ok(w.c.delete(f"{U}/templates/{t['id']}", headers=w.boss.h), 200, 204); text(apply(w, t, 9), 404)


def test_s5x1_replace_others_meals(w):
    add(w, 0, "new"); t = ok(template(w, 0, 0)); add(w, 9, "Soup"); text(apply(w, t, 9, w.kid, replace=True), 403); assert plan(w, 9) == [["Soup"]]


def test_s5x1_swap_others_meals(w):
    add(w, 0, "mine", w.kid); add(w, 1, "Soup"); text(swap(w, 0, 1, w.kid), 403); assert plan(w, 0, 1) == [["mine"], ["Soup"]]


def test_s5x2_template_period(w): assert [template(w, 0, n).status_code for n in (30, 31, -1)] == [201, 422, 422]
def test_s5x2_apply_says_meal_count(w): add(w, 0, "a"); add(w, 1, "b"); assert ok(apply(w, ok(template(w, 0, 6)), 9))["mealCount"] == 2
def test_s5x2_swap_says_meal_count(w): add(w, 0, "a"); add(w, 1, "b"); add(w, 1, "c"); assert ok(swap(w, 0, 1))["mealCount"] == 3


def test_s5x2_from_template_not_bought(w):
    r = recipe(w); add(w, 0, recipeId=r.id); ok(shop(w, 0, 0, shoplist(w))); assert ok(apply(w, ok(template(w, 0, 0)), 9))["created"][0]["bought"] is False


def test_s5x2_swapped_stays_bought(w):
    r = recipe(w); add(w, 0, recipeId=r.id); ok(shop(w, 0, 0, shoplist(w))); ok(swap(w, 0, 1)); assert [(x["date"], x["bought"]) for x in items(w)] == [(D(1), True)]


def test_s5x3_apply_partly_closed(w):
    for n in (10, 11): add(w, n, f"s{n}")
    t = ok(template(w, 10, 11)); close(w, 3); text(apply(w, t, 3), 409); assert plan(w, 3, 4) == [[], []]


def test_s5x3_swap_with_closed_day(w):
    add(w, 3, "a"); add(w, 4, "b"); close(w, 3)
    for a, b in ((3, 4), (4, 3)): text(swap(w, a, b), 409)
    assert plan(w, 3, 4) == [["a"], ["b"]]


def test_s5x4_replaced_by_template_is_in_bin(w):
    add(w, 0, "new"); t = ok(template(w, 0, 0)); add(w, 9, "old"); ok(apply(w, t, 9, replace=True)); assert bin_(w) == ["old"]


def test_s5x4_binned_not_in_template(w):
    ok(delete(w, add(w, 0, "gone"))); add(w, 0, "a"); assert [x["title"] for x in ok(apply(w, ok(template(w, 0, 0)), 9))["created"]] == ["a"]


def test_s5x4_binned_not_swapped(w):
    ok(delete(w, add(w, 0, "gone"))); add(w, 0, "a"); assert ok(swap(w, 0, 1)) is not None and plan(w, 0, 1) == [[], ["a"]] and bin_(w) == ["gone"]


def test_s5x0_templates_only_own_household(w):
    add(w, 0, "a"); add(w, 0, "theirs", w.other); t = ok(template(w, 0, 0, name="A")); assert apply(w, t, 9, w.other).status_code == 404
    assert ok(w.c.get(U + "/templates", headers=w.other.h))["items"] == []; ok(template(w, 0, 0, w.other, name="A"), 201)
    assert [x["title"] for x in ok(apply(w, t, 9))["created"]] == ["a"]


def test_s5x0_swap_only_own_household(w):
    add(w, 0, "a"); add(w, 0, "theirs", w.other); ok(swap(w, 0, 1)); assert plan(w, 0, who=w.other) == [["theirs"]]


def test_s5x0_one_notification(w, sent):
    for n in range(3): add(w, n, f"m{n}")
    t = ok(template(w, 0, 6)); sent.clear(); ok(apply(w, t, 9)); assert len(sent) == 1 and "mealplan_entry_created" in repr(sent[0])
    sent.clear(); ok(swap(w, 0, 1)); assert len(sent) == 1 and "mealplan_entry_updated" in repr(sent[0])
