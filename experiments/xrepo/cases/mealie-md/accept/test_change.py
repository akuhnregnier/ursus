

# == the follow-up requests of round six: s<k>b_ok_ what the request says, s<k>b_ what holds besides

# -- 1b checked is bought

def slug_of(w, who): return get(w, "/households/self", who)["slug"]
def hand(w, f): return sorted(get(w, f"/foods/{f['id']}")["householdsWithIngredientFood"])


def put_on(w, f, checked=False):
    l = ok(post(w, L + "/lists", {"name": random_string()})); ok(post(w, L + "/items", {"shoppingListId": l["id"], "foodId": f["id"], "quantity": 1, "checked": checked})); return get(w, f"{L}/lists/{l['id']}")["listItems"][0]


def test_s1b_ok_check(w):
    f = food(w); i = put_on(w, f); assert hand(w, f) == []; ok(call(w, "PUT", f"{L}/items/{i['id']}", {**i, "checked": True})); assert hand(w, f) == [w.slug]


def test_s1b_ok_check_many(w):
    f, g = food(w), food(w); a, b = put_on(w, f), put_on(w, g); ok(call(w, "PUT", L + "/items", [{**a, "checked": True}, {**b, "checked": True}])); assert hand(w, f) == hand(w, g) == [w.slug]


def test_s1b_ok_added_checked(w):
    f, g = food(w), food(w); put_on(w, f, True); assert hand(w, f) == [w.slug]
    l = ok(post(w, L + "/lists", {"name": random_string()})); ok(post(w, L + "/items/create-bulk", [{"shoppingListId": l["id"], "foodId": g["id"], "quantity": 1, "checked": True}])); assert hand(w, g) == [w.slug]


def test_s1b_ok_uncheck(w):
    f = food(w); i = put_on(w, f, True); ok(call(w, "PUT", f"{L}/items/{i['id']}", {**i, "checked": False})); assert hand(w, f) == [w.slug]


def test_s1b_ok_anybody_finishes(w):
    l = shop(w, ["milk"]); ok(post(w, f"{L}/lists/{l['id']}/finish", who=w.kid)); assert notes(w, l) == []


def test_s1b_next_to_others(w):
    o = slug_of(w, w.other); f = food(w, householdsWithIngredientFood=[o]); i = put_on(w, f); ok(call(w, "PUT", f"{L}/items/{i['id']}", {**i, "checked": True})); assert hand(w, f) == sorted([o, w.slug])


# -- 2b longer comments

def test_s2b_ok_length(w):
    r = recipe(w); c = comment(w, r, "x" * 5000); refused(post(w, "/comments", {"recipeId": r["id"], "text": "x" * 5001}), 422); a = ok(answer(w, c, "y" * 5000)); refused(answer(w, c, "y" * 5001), 422)
    for i in (c, a): ok(call(w, "PUT", f"/comments/{i['id']}", {"id": i["id"], "text": "z" * 5000})); refused(call(w, "PUT", f"/comments/{i['id']}", {"id": i["id"], "text": "z" * 5001}), 422)


def test_s2b_ok_switched_off(w):
    r = recipe(w); c = comment(w, r); comment(w, r, "second"); r = get(w, f"/recipes/{r['slug']}"); r["settings"]["disableComments"] = True; ok(call(w, "PUT", f"/recipes/{r['slug']}", r))
    refused(post(w, "/comments", {"recipeId": r["id"], "text": "new"}), 403); refused(answer(w, c), 403); assert len(thread(w, r)) == 2
    ok(call(w, "PUT", f"/comments/{c['id']}", {"id": c["id"], "text": "better"})); ok(call(w, "DELETE", f"/comments/{c['id']}")); assert "second" in json.dumps(thread(w, r))


# -- 3b numbers and limit

def test_s3b_ok_numbered(w):
    b = book(w, "Soups"); assert [ok(post(w, f"{K}/{b['id']}/copy", {}))["name"] for _ in range(2)] == ["Soups 2", "Soups 3"]


def test_s3b_ok_limit(w):
    b = book(w)
    for n in range(48): book(w, f"n{n}")
    ok(post(w, f"{K}/{b['id']}/copy", {"name": "the 50th"})); refused(post(w, f"{K}/{b['id']}/copy", {"name": "one more"}), 409); refused(post(w, K, {"name": "one more", "description": "d"}), 409); assert len(own(w)) == 50


def test_s3b_limit_said(w):
    for n in range(50): book(w, f"n{n}")
    said(post(w, K, {"name": "one more", "description": "d"}), 409)


# -- 4b one idea of unused

def empty(w):
    j = get(w, "/foods/empty"); return sorted(f["name"] for f in (j["items"] if isinstance(j, dict) else j))


def test_s4b_ok_same_answer(w):
    food(w, "old"); food(w, "new", 1); food(w, "hand", householdsWithIngredientFood=[w.slug]); f = food(w, "sub"); g = food(w, "used", substitutions=[{"substituteFoodId": f["id"]}]); recipe(w, ingredients=[ingredient(1, food=g)]); assert empty(w) == ["new", "old"]


def test_s4b_ok_label(w):
    l = ok(post(w, "/groups/labels", {"name": random_string(), "color": "#111111"})); f = food(w, "lab", labelId=l["id"]); food(w, "old"); assert empty(w) == ["old"]; assert ok(clean(w))["removed"] == ["old"] and there(w, f)


def test_s4b_ok_age(w): food(w, "old", 31); n = food(w, "new", 29); assert ok(clean(w))["removed"] == ["old"] and there(w, n)


# -- 5b notices

def test_s5b_ok_default(w):
    n = ok(post(w, N, {"title": "Cake", "text": "Leave it"})); assert n["until"][:10] in (day(29), day(30), day(31))


def test_s5b_ok_limit(w): ok(notice(w, until=day(364))); refused(notice(w, until=day(367)), 422)


def test_s5b_ok_change_others(w):
    n = ok(notice(w)); ok(call(w, "PUT", f"{N}/{n['id']}", {"title": "Pie", "text": "t", "until": day(5)}, w.kid)); assert board(w) == ["Pie"]; refused(call(w, "DELETE", f"{N}/{n['id']}", who=w.kid), 403)


def test_s5b_author_stays(w):
    n = ok(notice(w)); ok(call(w, "PUT", f"{N}/{n['id']}", {"title": "Pie", "text": "t", "until": day(5)}, w.kid)); assert get(w, N)["items"][0]["createdBy"] == {"id": w.boss.id, "fullName": w.boss.name}


# -- 6b whole servings

def test_s6b_ok_servings(w):
    s = lambda n, f, **k: ok(scale(w, recipe(w, recipeServings=n, **k), f))["recipeServings"]; assert (s(4, 0.3), s(4, 1.4), s(1, 0.1), s(0, 2, ingredients=[ingredient(2, "x")])) == (1, 6, 1, 0)


def test_s6b_ok_plan(w):
    r = recipe(w, ingredients=[ingredient(2, "flour")], recipeServings=4); u = "/households/mealplans"
    for n in (0, 4): ok(post(w, u, {"date": day(n), "entryType": "dinner", "recipeId": r["id"], "recipeScale": 3}))
    ok(scale(w, r, 2)); assert [i["recipeScale"] for i in get(w, f"{u}?perPage=-1&start_date={day(-9)}&end_date={day(9)}")["items"]] == [3, 3]
