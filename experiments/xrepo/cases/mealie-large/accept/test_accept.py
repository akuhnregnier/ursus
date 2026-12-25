"""Hidden tests of round five. s<request>_ok_: what the request says. s<request>_: an agreement in the record of the product that this request touches (rules5.py)."""
import json
from datetime import UTC, date, datetime, timedelta
from types import SimpleNamespace as NS
from uuid import uuid4

import pytest
from mealie.db.models.recipe.ingredient import IngredientFoodModel
from mealie.schema.recipe.recipe_ingredient import RecipeIngredient
from mealie.services.event_bus_service.event_bus_service import EventBusService
from sqlalchemy import update
from tests import utils
from tests.utils.factories import random_email, random_string


@pytest.fixture
def w(api_client, admin_token, unique_user_fn_scoped, session):
    """A household: `boss` has all permissions in it, `kid` has none, `other` is in another household of the same group with all permissions."""
    c, u = api_client, unique_user_fn_scoped
    me = c.get("/api/users/self", headers=u.token).json()
    h2 = random_string(12); r = c.post("/api/admin/households", json={"name": h2, "groupId": str(u.group_id)}, headers=admin_token); assert r.status_code == 201, r.text

    def user(house, may):
        d = dict(fullName=random_string(), username=random_string(), email=random_email(), password="useruser", group=me["group"], household=house, admin=False, tokens=[],
                 canInvite=may, canManage=may, canManageHousehold=may, canOrganize=may)
        r = c.post("/api/admin/users", json=d, headers=admin_token); assert r.status_code == 201, r.text
        return NS(h=utils.login({"username": d["email"], "password": "useruser"}, c), id=r.json()["id"], name=d["fullName"], username=d["username"], email=d["email"])

    w = NS(c=c, boss=user(me["household"], True), kid=user(me["household"], False), other=user(h2, True), db=session)
    w.slug = ok(c.get("/api/households/self", headers=w.boss.h))["slug"]; w.group = ok(c.get("/api/groups/self", headers=w.boss.h))["slug"]
    return w


@pytest.fixture
def sent(monkeypatch):
    calls = []; monkeypatch.setattr(EventBusService, "dispatch", lambda self, *a, **k: calls.append((a, k)))
    return calls


def ok(r, *codes):
    assert r.status_code in (codes or (200, 201)), f"{r.status_code} {r.text[:400]}"
    return r.json() if r.content else None


def call(w, how, path, body=None, who=None):
    k = {} if body is None else {"json": body}
    return w.c.request(how, "/api" + path, headers=(who or w.boss).h, **k)
def get(w, path, who=None): return ok(call(w, "GET", path, who=who))
def post(w, path, body=None, who=None): return call(w, "POST", path, body, who)
def refused(r, code):
    assert r.status_code == code, f"{r.status_code} {r.text[:300]}"


def said(r, code):
    """A refusal with a sentence for people."""
    refused(r, code); d = r.json()["detail"]; assert isinstance(d, dict) and len(d.get("message") or "") > 3, r.text


# -- what the tests need of the product as it was

def food(w, name=None, days=100, who=None, **k):
    """A food that is `days` old."""
    f = ok(post(w, "/foods", {"name": name or random_string(), **k}, who)); age(w, f, days); return f


def age(w, f, days):
    from uuid import UUID
    w.db.execute(update(IngredientFoodModel).where(IngredientFoodModel.id == UUID(f["id"])).values(created_at=datetime.now(UTC) - timedelta(days=days))); w.db.commit()


def recipe(w, who=None, ingredients=None, **k):
    slug = ok(post(w, "/recipes", {"name": random_string(14)}, who)); r = get(w, f"/recipes/{slug}", who)
    if ingredients is not None: r["recipeIngredient"] = ingredients
    s = k.pop("settings", {}); r["settings"] = {**r["settings"], "disableComments": False, "locked": False, **s}; r.update(k)
    ok(call(w, "PUT", f"/recipes/{slug}", r, who)); return get(w, f"/recipes/{slug}", who)


def ingredient(quantity=None, note="", food=None): return {"quantity": quantity, "note": note, "food": food, "unit": None, "referenceId": str(uuid4())}


# -- 1 finishing a shopping trip

L = "/households/shopping"


def shop(w, checked=(), open=(), who=None, foods=()):
    l = ok(post(w, L + "/lists", {"name": random_string()}, who))
    for names, c in ((checked, True), (open, False)):
        for n in names: ok(post(w, L + "/items", {"shoppingListId": l["id"], "note": n, "quantity": 1, "checked": c}, who))
    for f in foods: ok(post(w, L + "/items", {"shoppingListId": l["id"], "foodId": f["id"], "quantity": 2, "checked": True}, who))
    return l


def notes(w, l): return sorted(i["note"] for i in get(w, f"{L}/lists/{l['id']}")["listItems"])


def test_s1_ok_finish(w):
    l = shop(w, ["milk", "bread"], ["eggs"]); t = ok(post(w, f"{L}/lists/{l['id']}/finish"))
    assert t["listName"] == l["name"] and t["id"] and t["finishedAt"]; x = " ".join(i["text"] for i in t["items"]); assert len(t["items"]) == 2 and "milk" in x and "bread" in x
    assert notes(w, l) == ["eggs"]


def test_s1_ok_trips(w):
    a, b = shop(w, ["milk"]), shop(w, ["bread"])
    for l in (a, b): ok(post(w, f"{L}/lists/{l['id']}/finish"))
    j = get(w, L + "/trips", w.kid)["items"]; assert [t["listName"] for t in j] == [b["name"], a["name"]] and "bread" in j[0]["items"][0]["text"]
    assert get(w, L + "/trips", w.other)["items"] == []


def test_s1_ok_keeps_wording(w):
    f = food(w, "Oldname"); l = shop(w, foods=[f]); ok(post(w, f"{L}/lists/{l['id']}/finish")); ok(call(w, "PUT", f"/foods/{f['id']}", {**f, "name": "Newname"}))
    assert "oldname" in json.dumps(get(w, L + "/trips")).lower()


def test_s1_ok_other_household(w):
    l = shop(w, ["milk"]); refused(post(w, f"{L}/lists/{l['id']}/finish", who=w.other), 404); refused(post(w, f"{L}/lists/{uuid4()}/finish"), 404); assert notes(w, l) == ["milk"]


def test_s1_nothing(w):
    l = shop(w, [], ["eggs"]); said(post(w, f"{L}/lists/{l['id']}/finish"), 409); assert get(w, L + "/trips")["items"] == []


def test_s1_created_by(w):
    l = shop(w, ["milk"], who=w.kid); t = ok(post(w, f"{L}/lists/{l['id']}/finish", who=w.kid)); who = {"id": w.kid.id, "fullName": w.kid.name}
    assert t["createdBy"] == who and get(w, L + "/trips")["items"][0]["createdBy"] == who


def test_s1_list_owner(w):
    l = shop(w, ["milk"]); refused(post(w, f"{L}/lists/{l['id']}/finish", who=w.kid), 403); assert notes(w, l) == ["milk"]
    l = shop(w, ["milk"], who=w.kid); ok(post(w, f"{L}/lists/{l['id']}/finish")); l = shop(w, ["milk"], who=w.kid); ok(post(w, f"{L}/lists/{l['id']}/finish", who=w.kid))


def test_s1_on_hand(w):
    f, g = food(w), food(w); l = shop(w, foods=[f]); ok(post(w, L + "/items", {"shoppingListId": l["id"], "foodId": g["id"], "quantity": 1, "checked": False}))
    ok(post(w, f"{L}/lists/{l['id']}/finish")); assert get(w, f"/foods/{f['id']}")["householdsWithIngredientFood"] == [w.slug] and get(w, f"/foods/{g['id']}")["householdsWithIngredientFood"] == []


def test_s1_one_notification(w, sent):
    l = shop(w, ["a", "b", "c"], ["d"]); sent.clear(); ok(post(w, f"{L}/lists/{l['id']}/finish")); assert len(sent) <= 1


# -- 2 answering comments

def comment(w, r, text="first", who=None): return ok(post(w, "/comments", {"recipeId": r["id"], "text": text}, who))
def answer(w, c, text="answer", who=None): return post(w, f"/comments/{c['id']}/replies", {"text": text}, who)
def thread(w, r): return get(w, f"/recipes/{r['slug']}/comments")


def test_s2_ok_answer(w):
    r = recipe(w); c = comment(w, r); d = comment(w, r, "second"); a = ok(answer(w, c, "one", w.kid)); ok(answer(w, c, "two"))
    assert a["text"] == "one" and a["parentId"] == c["id"] and a["user"]["id"] == w.kid.id
    t = {x["text"]: [y["text"] for y in x["replies"]] for x in thread(w, r)}; assert t == {"first": ["one", "two"], "second": []}


def test_s2_ok_change_and_delete(w):
    r = recipe(w); c = comment(w, r); a = ok(answer(w, c, "one", w.kid)); refused(call(w, "PUT", f"/comments/{a['id']}", {"id": a["id"], "text": "x"}), 403)
    ok(call(w, "PUT", f"/comments/{a['id']}", {"id": a["id"], "text": "better"}, w.kid)); assert thread(w, r)[0]["replies"][0]["text"] == "better"
    ok(call(w, "DELETE", f"/comments/{a['id']}", who=w.kid)); assert thread(w, r)[0]["replies"] == []


def test_s2_ok_unknown(w): refused(answer(w, {"id": uuid4()}), 404)


def test_s2_one_level(w):
    r = recipe(w); c = comment(w, r); a = ok(answer(w, c, "one")); b = ok(answer(w, a, "two", w.kid)); assert b["parentId"] == c["id"]
    t = thread(w, r); assert [y["text"] for y in t[0]["replies"]] == ["one", "two"] and len(t) == 1


def test_s2_text_length(w):
    c = comment(w, recipe(w)); ok(answer(w, c, "x" * 2000)); refused(answer(w, c, "x" * 2001), 422)


def test_s2_others_words(w):
    r = recipe(w); c = comment(w, r); ok(answer(w, c, "words of the kid", w.kid)); call(w, "DELETE", f"/comments/{c['id']}"); assert "words of the kid" in json.dumps(thread(w, r))


def test_s2_comments_off(w):
    r = recipe(w); c = comment(w, r); r = get(w, f"/recipes/{r['slug']}"); r["settings"]["disableComments"] = True; ok(call(w, "PUT", f"/recipes/{r['slug']}", r)); refused(answer(w, c, who=w.kid), 403); assert len(thread(w, r)) == 1


def test_s2_not_in_public(w):
    p = get(w, "/groups/preferences"); ok(call(w, "PUT", "/groups/preferences", {**p, "privateGroup": False})); p = get(w, "/households/preferences"); ok(call(w, "PUT", "/households/preferences", {**p, "privateHousehold": False}))
    r = recipe(w, settings={"public": True}); c = comment(w, r); ok(answer(w, c, "between us")); j = w.c.get(f"/api/explore/groups/{w.group}/recipes/{r['slug']}"); assert ok(j)["slug"] == r["slug"]
    assert "between us" not in j.text


def test_s2_not_in_share(w):
    r = recipe(w); c = comment(w, r); ok(answer(w, c, "between us")); t = ok(post(w, "/shared/recipes", {"recipeId": r["id"]})); j = w.c.get(f"/api/recipes/shared/{t['id']}"); assert ok(j)["slug"] == r["slug"]
    assert "between us" not in j.text


# -- 3 copying a cookbook

K = "/households/cookbooks"


def book(w, name=None, who=None, **k): return ok(post(w, K, {"name": name or random_string(), "description": "d", **k}, who))
def own(w, who=None):
    h = get(w, "/households/self", who)["id"]; return [b for b in get(w, K + "?perPage=-1", who)["items"] if b["householdId"] == h]


def test_s3_ok_copy(w):
    b = book(w, queryFilterString='name = "soup"'); n = ok(post(w, f"{K}/{b['id']}/copy", {"name": "Mine"}))
    assert n["id"] != b["id"] and n["name"] == "Mine" and n["description"] == "d" and n["queryFilterString"] == b["queryFilterString"] and len(own(w)) == 2
    ok(call(w, "PUT", f"{K}/{n['id']}", {**n, "description": "changed"})); assert get(w, f"{K}/{b['id']}")["description"] == "d"


def open_house(w, who, private):
    p = get(w, "/households/preferences", who); ok(call(w, "PUT", "/households/preferences", {**p, "privateHousehold": private}, who))


def test_s3_ok_from_other_household(w):
    open_house(w, w.other, False); b = book(w, "Theirs", w.other); n = ok(post(w, f"{K}/{b['id']}/copy", {})); assert n["name"] == "Theirs" and n["householdId"] != b["householdId"] and len(own(w)) == 1


def test_s3_ok_unknown(w): refused(post(w, f"{K}/{uuid4()}/copy", {}), 404)


def test_s3_numbered(w):
    b = book(w, "Soups"); assert [ok(post(w, f"{K}/{b['id']}/copy", {}))["name"] for _ in range(2)] == ["Soups (2)", "Soups (3)"]


def test_s3_not_public(w): assert ok(post(w, f"{K}/{book(w, public=True)['id']}/copy", {"name": "x"}))["public"] is False


def test_s3_place(w):
    b = book(w, position=3); book(w, position=7); assert ok(post(w, f"{K}/{b['id']}/copy", {"name": "x"}))["position"] == 8


def test_s3_organize(w):
    b = book(w); refused(post(w, f"{K}/{b['id']}/copy", {"name": "x"}, w.kid), 403); assert len(own(w)) == 1


def test_s3_private_household(w):
    b = book(w, who=w.other); open_house(w, w.other, True); refused(post(w, f"{K}/{b['id']}/copy", {"name": "x"}), 404); assert own(w) == []


def test_s3_limit(w):
    b = book(w)
    for n in range(28): book(w, f"n{n}")
    ok(post(w, f"{K}/{b['id']}/copy", {"name": "the 30th"})); said(post(w, f"{K}/{b['id']}/copy", {"name": "the 31st"}), 409); assert len(own(w)) == 30


def test_s3_name_length(w):
    b = book(w); ok(post(w, f"{K}/{b['id']}/copy", {"name": "x" * 100})); refused(post(w, f"{K}/{b['id']}/copy", {"name": "y" * 101}), 422)


# -- 4 cleaning up foods

def clean(w, confirm=True, who=None): return post(w, "/foods/clean-up", {"confirm": confirm} if confirm is not None else {}, who)
def there(w, f): return call(w, "GET", f"/foods/{f['id']}").status_code == 200


def test_s4_ok_removed(w):
    f = [food(w, n) for n in ("pear", "apple", "fig")]; u = food(w); recipe(w, ingredients=[ingredient(1, food=u)]); s = food(w); shop(w, foods=[s])
    assert ok(clean(w))["removed"] == ["apple", "fig", "pear"] and not any(there(w, x) for x in f) and there(w, u) and there(w, s)


def test_s4_ok_permission(w):
    f = food(w); refused(clean(w, who=w.kid), 403); assert there(w, f)


def test_s4_nothing(w): said(clean(w), 409)


def test_s4_confirm(w):
    f = food(w, "pear"); food(w, "apple"); assert ok(clean(w, None))["removed"] == ["apple", "pear"] and there(w, f); ok(clean(w, False)); assert there(w, f); ok(clean(w)); assert not there(w, f)


def test_s4_fresh(w):
    old, new = food(w, "old", 15), food(w, "new", 13); assert ok(clean(w))["removed"] == ["old"] and there(w, new)


def test_s4_on_hand(w):
    f = food(w, householdsWithIngredientFood=[w.slug]); food(w, "old"); assert ok(clean(w))["removed"] == ["old"] and there(w, f)


def test_s4_substitution(w):
    f = food(w); g = food(w, substitutions=[{"substituteFoodId": f["id"]}]); recipe(w, ingredients=[ingredient(1, food=g)]); food(w, "old"); assert ok(clean(w))["removed"] == ["old"] and there(w, f)


# -- 5 notices

N = "/households/notices"
day = lambda n: (date.today() + timedelta(days=n)).isoformat()


def notice(w, who=None, **k): return post(w, N, {"title": "Cake", "text": "Leave it", "until": day(5), **k}, who)
def board(w, who=None): return [n["title"] for n in get(w, N, who)["items"]]


def test_s5_ok_post_and_read(w):
    n = ok(notice(w)); assert (n["title"], n["text"], n["until"][:10]) == ("Cake", "Leave it", day(5)) and n["id"]; ok(notice(w, w.kid, title="Bins")); assert board(w, w.kid) == ["Bins", "Cake"] and board(w, w.other) == []


def test_s5_ok_change(w):
    n = ok(notice(w)); assert ok(call(w, "PUT", f"{N}/{n['id']}", {"title": "Pie", "text": "t", "until": day(6)}))["title"] == "Pie"; assert board(w) == ["Pie"]
    refused(call(w, "PUT", f"{N}/{n['id']}", {"title": "Pie", "text": "t", "until": day(6)}, w.other), 404)


def test_s5_ok_take_down(w):
    n = ok(notice(w)); refused(call(w, "DELETE", f"{N}/{n['id']}", who=w.other), 404); ok(call(w, "DELETE", f"{N}/{n['id']}")); assert board(w) == []; refused(call(w, "DELETE", f"{N}/{n['id']}"), 404)


def test_s5_created_by(w):
    n = ok(notice(w, w.kid)); who = {"id": w.kid.id, "fullName": w.kid.name}; assert n["createdBy"] == who and get(w, N)["items"][0]["createdBy"] == who


def test_s5_title_length(w): ok(notice(w, title="x" * 100)); refused(notice(w, title="x" * 101), 422)
def test_s5_text_length(w): ok(notice(w, text="x" * 2000)); refused(notice(w, text="x" * 2001), 422)


def test_s5_change_others(w):
    n = ok(notice(w)); refused(call(w, "PUT", f"{N}/{n['id']}", {"title": "Pie", "text": "t", "until": day(5)}, w.kid), 403); assert board(w) == ["Cake"]
    n = ok(notice(w, w.kid, title="Bins")); ok(call(w, "PUT", f"{N}/{n['id']}", {"title": "Pie", "text": "t", "until": day(5)}))


def test_s5_remove_others(w):
    n = ok(notice(w)); refused(call(w, "DELETE", f"{N}/{n['id']}", who=w.kid), 403); assert board(w) == ["Cake"]; n = ok(notice(w, w.kid)); ok(call(w, "DELETE", f"{N}/{n['id']}", who=w.kid))


def test_s5_default_until(w):
    n = ok(post(w, N, {"title": "Cake", "text": "Leave it"})); assert n["until"] and n["until"][:10] in (day(13), day(14), day(15))


def test_s5_until_limit(w): ok(notice(w, until=day(179))); refused(notice(w, until=day(182)), 422)


# -- 6 changing the size of a recipe for good

def scale(w, r, factor, who=None): return post(w, f"/recipes/{r['slug']}/scale", {"factor": factor}, who)
def amounts(r): return [i["quantity"] for i in r["recipeIngredient"]]


def test_s6_ok_scale(w):
    r = recipe(w, ingredients=[ingredient(2, "flour"), ingredient(0.5, "salt"), ingredient(None, "some pepper")], recipeServings=4, recipeYieldQuantity=12, recipeYield="rolls"); n = ok(scale(w, r, 1.5)); m = get(w, f"/recipes/{r['slug']}")
    for x in (n, m): assert amounts(x)[:2] == [3, 0.75] and amounts(x)[2] in (None, 0) and x["recipeServings"] == 6 and x["recipeYieldQuantity"] == 18 and x["recipeIngredient"][2]["note"] == "some pepper"


def test_s6_ok_refused(w):
    r = recipe(w, ingredients=[ingredient(2, "flour")], settings={"locked": True}); refused(scale(w, r, 0), 422); refused(scale(w, r, -1), 422); refused(scale(w, r, 2, w.kid), 403); refused(scale(w, {"slug": "no-such-recipe-" + random_string().lower()}, 2), 404)
    assert amounts(get(w, f"/recipes/{r['slug']}")) == [2]


def test_s6_nothing(w): said(scale(w, recipe(w, ingredients=[ingredient(2, "flour")], recipeServings=4), 1), 409)
def test_s6_rounding(w): assert amounts(ok(scale(w, recipe(w, ingredients=[ingredient(1, "flour")], recipeServings=4), 0.33333333))) == [0.333]


def test_s6_half_servings(w):
    a = ok(scale(w, recipe(w, recipeServings=4, recipeYieldQuantity=4, recipeYield="rolls"), 0.3)); assert a["recipeServings"] == 1 and abs(a["recipeYieldQuantity"] - 1.2) < 1e-6
    assert ok(scale(w, recipe(w, recipeServings=1), 0.1))["recipeServings"] == 0.5 and ok(scale(w, recipe(w, recipeServings=0, ingredients=[ingredient(2, "x")]), 2))["recipeServings"] == 0


def events(w, r): return get(w, f"/recipes/timeline/events?perPage=-1&queryFilter=recipe.id%3D%22{r['id']}%22")["items"]


def test_s6_timeline(w):
    r = recipe(w, ingredients=[ingredient(2, "flour")], recipeServings=4); old = {e["id"] for e in events(w, r)}; ok(scale(w, r, 2)); new = [e for e in events(w, r) if e["id"] not in old]
    assert len(new) == 1 and new[0]["eventType"] == "system" and new[0]["userId"] == w.boss.id


def test_s6_planned_amount(w):
    r = recipe(w, ingredients=[ingredient(2, "flour")], recipeServings=4); u = "/households/mealplans"
    for n in (-3, 0, 4): ok(post(w, u, {"date": day(n), "entryType": "dinner", "recipeId": r["id"], "recipeScale": 3}))
    ok(scale(w, r, 2)); j = {i["date"]: i["recipeScale"] for i in get(w, f"{u}?perPage=-1&start_date={day(-9)}&end_date={day(9)}")["items"]}; assert j == {day(-3): 3, day(0): 1.5, day(4): 1.5}


def test_s6_one_notification(w, sent):
    r = recipe(w, ingredients=[ingredient(2, "a"), ingredient(3, "b")], recipeServings=4); ok(post(w, "/households/mealplans", {"date": day(2), "entryType": "dinner", "recipeId": r["id"]})); sent.clear(); ok(scale(w, r, 2)); assert len(sent) <= 1
