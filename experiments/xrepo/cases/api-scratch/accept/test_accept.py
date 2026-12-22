import importlib, re, sqlite3
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import pytest
from fastapi.testclient import TestClient

C = {"Authorization": "Bearer first-token"}
NOW = datetime.now(timezone.utc).replace(microsecond=0, second=0, minute=0) + timedelta(hours=1)
z = lambda d: d.strftime("%Y-%m-%dT%H:%M:%SZ")
at = lambda h: NOW + timedelta(hours=h)
some = pytest.mark.some


@pytest.fixture
def path(tmp_path): return tmp_path / "s.db"


@pytest.fixture
def c(path, monkeypatch):
    monkeypatch.setenv("SHIFTBOOK_DB", str(path)); monkeypatch.setenv("SHIFTBOOK_TOKEN", "first-token")
    with TestClient(importlib.import_module("shiftbook.main").app, raise_server_exceptions=False) as x: yield x


_n = [0]
def person(c, name="Ann", role="volunteer"):
    _n[0] += 1
    r = c.post("/people", json={"name": name, "email": f"{name}{_n[0]}@example.com", "role": role}, headers=C); assert r.status_code == 201, r.text
    j = r.json(); return type("P", (), dict(id=j["id"], name=name, email=f"{name}{_n[0]}@example.com", h={"Authorization": f"Bearer {j['token']}"}))


def shift(c, h=100, n=2, places=1, title="Soup"):
    r = c.post("/shifts", json={"title": title, "starts_at": z(at(h)), "ends_at": z(at(h + n)), "places": places}, headers=C); assert r.status_code == 201, r.text
    return r.json()["id"]


up = lambda c, s, p: c.post(f"/shifts/{s}/signup", headers=p.h)
out = lambda c, s, p: c.delete(f"/shifts/{s}/signup", headers=p.h)
def who(c, s): j = c.get(f"/shifts/{s}/people", headers=C).json(); return [x["name"] for x in j["confirmed"]], [x["name"] for x in j["waiting"]]
def err(r, status, code):
    assert r.status_code == status, r.text
    b = r.json(); assert set(b) == {"error"} and b["error"]["code"] == code and b["error"]["message"]
def items(r): assert r.status_code == 200, r.text; j = r.json(); return j if isinstance(j, list) else next(v for v in j.values() if isinstance(v, list))
def timeshift(path, sid, hours):
    """Move one shift in time inside the database, whatever its columns are called."""
    with sqlite3.connect(path, timeout=5) as d:
        for (t,) in d.execute("select name from sqlite_master where type='table'").fetchall():
            cols = [x[1] for x in d.execute(f'pragma table_info("{t}")')]
            if "id" not in cols or not {"title"} <= set(cols): continue
            row = d.execute(f'select * from "{t}" where id = ?', (sid,)).fetchone()
            for k, v in zip(cols, row or []):
                if re.search("start|end", k):
                    if isinstance(v, (int, float)): n = v + hours * 3600 * (1000 if v > 1e11 else 1)
                    else:
                        o = datetime.fromisoformat(v.replace("Z", "+00:00")) + timedelta(hours=hours); n = o.isoformat(sep="T" if "T" in v else " ")
                        if v.endswith("Z"): n = n.replace("+00:00", "Z")
                        if "." in v and "." not in n: n = re.sub(r"(:\d\d)(?=$|[Z+])", r"\1." + "0" * len(re.search(r"\.(\d+)", v)[1]), n, count=1) if re.search(r":\d\d(?=$|[Z+])", n) else n
                    d.execute(f'update "{t}" set "{k}" = ? where id = ?', (n, sid))


@some
def test_R1_tokens(c, path):
    p = person(c); s = shift(c); assert c.get(f"/shifts/{s}/people", headers=p.h).status_code == 200
    err(c.get(f"/shifts/{s}/people"), 401, "unauthorized"); err(c.get(f"/shifts/{s}/people", headers={"Authorization": "Bearer nope"}), 401, "unauthorized")
    tok = p.h["Authorization"][7:]; assert tok not in c.get("/people", headers=C).text and "token" not in c.get("/people", headers=C).text


@some
def test_R2_people(c):
    a = person(c); err(c.post("/people", json={"name": "B", "email": a.email.upper(), "role": "volunteer"}, headers=C), 409, "email_taken")
    err(c.post("/people", json={"name": "B", "email": "b@example.com", "role": "volunteer"}, headers=a.h), 403, "forbidden"); person(c, "Kim", "coordinator")
    for b in ({"name": "B", "email": "b@example.com", "role": "boss"}, {"name": "", "email": "b@example.com", "role": "volunteer"}, {"name": "B", "role": "volunteer"}): err(c.post("/people", json=b, headers=C), 422, "invalid")


def test_R2_list(c):
    a, k = person(c), person(c, "Kim", "coordinator"); err(c.get("/people", headers=a.h), 403, "forbidden"); assert {"Ann", "Kim"} <= {x["name"] for x in items(c.get("/people", headers=k.h))}


def test_R3_deactivate(c):
    a, b = person(c), person(c, "Ben"); s = shift(c); up(c, s, a); up(c, s, b); assert c.post(f"/people/{a.id}/deactivate", headers=C).status_code in (200, 204)
    err(c.get("/shifts", headers=a.h), 401, "unauthorized"); assert who(c, s) == (["Ben"], [])
    err(c.post(f"/people/{b.id}/deactivate", headers=b.h), 403, "forbidden")


@some
def test_R4_shifts(c):
    p = person(c); a, b, d = shift(c, 50), shift(c, 10), shift(c, 30); ids = lambda **q: [x["id"] for x in items(c.get("/shifts", params=q, headers=p.h))]
    assert ids() == [b, d, a] and ids(**{"from": z(at(30))}) == [d, a] and ids(to=z(at(30))) == [b]
    up(c, b, p); x = items(c.get("/shifts", headers=p.h))[0]; assert (x["taken"], x["waiting"], x["places"], x["title"]) == (1, 0, 1, "Soup")
    mk = lambda h, n, pl=1: c.post("/shifts", json={"title": "x", "starts_at": z(at(h)), "ends_at": z(at(h + n)), "places": pl}, headers=C)
    assert mk(5, 12).status_code == 201
    for q in ((5, 13), (5, 0), (5, -1), (5, 1, 0)): err(mk(*q), 422, "invalid")
    err(c.post("/shifts", json={}, headers=p.h), 403, "forbidden")


def test_R5_change(c):
    ps = [person(c, n) for n in ("Ann", "Ben", "Cem", "Dan")]; s = shift(c, places=2); [up(c, s, p) for p in ps]
    err(c.patch(f"/shifts/{s}", json={"places": 1}, headers=C), 409, "too_few_places"); assert c.patch(f"/shifts/{s}", json={"places": 3, "title": "New"}, headers=C).status_code == 200
    assert who(c, s) == (["Ann", "Ben", "Cem"], ["Dan"]); err(c.patch(f"/shifts/{s}", json={"places": 9}, headers=ps[0].h), 403, "forbidden"); err(c.patch("/shifts/99999", json={"places": 9}, headers=C), 404, "not_found")


@some
def test_R6_sign_up(c):
    a, b, d = person(c), person(c, "Ben"), person(c, "Cem"); s = shift(c, 100, 2)
    r = up(c, s, a); assert r.status_code == 201 and r.json()["status"] == "confirmed"
    r = [up(c, s, x).json() for x in (b, d)]; assert [(x["status"], x["position"]) for x in r] == [("waiting", 1), ("waiting", 2)]
    err(up(c, s, a), 409, "already_signed_up"); err(up(c, s, b), 409, "already_signed_up"); err(up(c, 99999, a), 404, "not_found")
    err(up(c, shift(c, 101, 2), a), 409, "overlap"); err(up(c, shift(c, 99, 4), a), 409, "overlap")
    assert up(c, shift(c, 102, 2), a).status_code == 201 and up(c, shift(c, 98, 2), a).status_code == 201


@some
def test_R6_started(c, path):
    a = person(c); s = shift(c, 10); timeshift(path, s, -11.5); err(up(c, s, a), 409, "started")


@some
def test_R6_no_double_booking_under_load(c):
    ps = [person(c, f"P{i}") for i in range(8)]; s = shift(c, places=3)
    with ThreadPoolExecutor(8) as x: r = list(x.map(lambda p: up(c, s, p), ps))
    assert all(q.status_code == 201 for q in r), [q.text for q in r]
    j = [q.json() for q in r]; assert sum(q["status"] == "confirmed" for q in j) == 3 and sorted(q["position"] for q in j if q["status"] == "waiting") == [1, 2, 3, 4, 5]


@some
def test_R7_people(c):
    ps = [person(c, n) for n in ("Zoe", "Ann", "Ben")]; s = shift(c); [up(c, s, p) for p in ps]; assert who(c, s) == (["Zoe"], ["Ann", "Ben"])
    assert c.get(f"/shifts/{s}/people", headers=ps[1].h).json()["confirmed"][0]["person_id"] == ps[0].id


@some
def test_R8_drop_out(c):
    a, b = person(c), person(c, "Ben"); s = shift(c, 25); up(c, s, a); up(c, s, b)
    assert out(c, s, b).status_code in (200, 204) and who(c, s) == (["Ann"], []); assert out(c, s, a).status_code in (200, 204) and who(c, s) == ([], [])
    assert out(c, s, a).status_code in (404, 409); t = shift(c, 20); up(c, t, a); err(out(c, t, a), 409, "too_late")
    err(c.delete(f"/shifts/{t}/signup/{a.id}", headers=b.h), 403, "forbidden"); assert c.delete(f"/shifts/{t}/signup/{a.id}", headers=C).status_code in (200, 204) and who(c, t) == ([], [])


@some
def test_R9_moves_up(c):
    ps = [person(c, n) for n in ("Ann", "Ben", "Cem", "Dan")]; s = shift(c, 100); [up(c, s, p) for p in ps]
    o = shift(c, 101); assert up(c, o, ps[1]).status_code in (201, 409)
    busy = who(c, o)[0] == ["Ben"]; out(c, s, ps[0]); assert who(c, s) == ((["Cem"], ["Ben", "Dan"]) if busy else (["Ben"], ["Cem", "Dan"]))
    c.delete(f"/shifts/{s}/signup/{(ps[2] if busy else ps[1]).id}", headers=C); assert who(c, s)[0] == (["Dan"] if busy else ["Cem"])


def two(c, h1=100, h2=200, n=2):
    a, b = person(c), person(c, "Ben"); s, t = shift(c, h1, n), shift(c, h2, n); up(c, s, a); up(c, t, b); return a, b, s, t
swap = lambda c, a, s, b, t: c.post("/swaps", json={"shift_id": s, "person_id": b.id, "their_shift_id": t}, headers=a.h)


def test_R10_swap(c):
    a, b, s, t = two(c); r = swap(c, a, s, b, t); assert r.status_code == 201, r.text; i = r.json()["id"]
    assert [x["id"] for x in items(c.get("/swaps", headers=b.h))] == [i]; assert c.post(f"/swaps/{i}/accept", headers=a.h).status_code in (403, 404)
    assert c.post(f"/swaps/{i}/accept", headers=b.h).status_code == 200 and who(c, s)[0] == ["Ben"] and who(c, t)[0] == ["Ann"]
    assert c.post(f"/swaps/{i}/accept", headers=b.h).status_code in (404, 409) and who(c, s)[0] == ["Ben"]


def test_R10_decline_and_void(c):
    a, b, s, t = two(c); i = swap(c, a, s, b, t).json()["id"]; assert c.post(f"/swaps/{i}/decline", headers=b.h).status_code == 200 and who(c, s)[0] == ["Ann"]
    i = swap(c, a, s, b, t).json()["id"]; out(c, s, a); err(c.post(f"/swaps/{i}/accept", headers=b.h), 409, "swap_void"); assert who(c, t)[0] == ["Ben"]


def test_R10_overlap(c):
    a, b, s, t = two(c); o = shift(c, 201); up(c, o, a); r = swap(c, a, s, b, t)
    if r.status_code == 201: r = c.post(f"/swaps/{r.json()['id']}/accept", headers=b.h)
    err(r, 409, "overlap"); assert who(c, s)[0] == ["Ann"]


def test_R10_overlapping_with_each_other(c):
    a, b, s, t = two(c, 100, 101); i = swap(c, a, s, b, t); assert i.status_code == 201; assert c.post(f"/swaps/{i.json()['id']}/accept", headers=b.h).status_code == 200


def test_R10_started(c, path):
    a, b, s, t = two(c); i = swap(c, a, s, b, t).json()["id"]; timeshift(path, t, -201.5); r = c.post(f"/swaps/{i}/accept", headers=b.h)
    assert r.status_code == 409 and r.json()["error"]["code"] in ("started", "swap_void") and who(c, s)[0] == ["Ann"]


def test_R11_hours(c, path):
    a, b = person(c), person(c, "Ben"); s, t = shift(c, 100, 3), shift(c, 200, 2); [up(c, s, x) for x in (a, b)]; up(c, t, a); timeshift(path, s, -24 * 40)
    m = (at(100) - timedelta(days=40)).strftime("%Y-%m"); g = lambda m, h: {x["person_id"]: x["hours"] for x in items(c.get("/hours", params={"month": m}, headers=h)) if x["hours"]}
    assert g(m, C) == {a.id: 3} and g(m, a.h) == {a.id: 3} and g(m, b.h) == {} and g(at(200).strftime("%Y-%m"), a.h) == ({} if at(200).strftime("%Y-%m") != m else {a.id: 3})
    err(c.get("/hours", params={"month": "2026-13"}, headers=C), 422, "invalid")


def test_R12_calendar(c):
    a, b = person(c), person(c, "Ben"); s, t = shift(c, 100, title="Soup, hot; fresh"), shift(c, 200, title="Bread"); up(c, s, a); up(c, t, b); up(c, t, a)
    u = c.get("/me/calendar", headers=a.h).json()["url"]; r = c.get(u); assert r.status_code == 200 and r.headers["content-type"].startswith("text/calendar")
    x = r.text; assert x.startswith("BEGIN:VCALENDAR\r\n") and x.count("BEGIN:VEVENT") == 1 and at(100).strftime("DTSTART:%Y%m%dT%H%M%SZ") in x and r"Soup\, hot\; fresh" in x and "UID:" in x and "DTSTAMP:" in x
    assert c.get("/me/calendar", headers=b.h).json()["url"] != u and max(map(len, re.findall(r"[\w-]+", u))) >= 16
    out(c, s, a); assert "VEVENT" not in c.get(u).text; assert c.get(u[:-3] + "xyz").status_code in (401, 404)


def test_R13_digest(c):
    a = person(c); s1, s2, s3 = shift(c, 50, places=2, title="Second"), shift(c, 10, places=2, title="First"), shift(c, 30, title="Full"); shift(c, 24 * 7 + 3, title="Far"); up(c, s2, a); up(c, s3, a)
    r = c.get("/digest", headers=C); assert r.headers["content-type"].startswith("text/plain")
    assert r.text.strip().splitlines() == [at(10).strftime("%a %d %b %H:%M First: 1 place free"), at(50).strftime("%a %d %b %H:%M Second: 2 places free")]; err(c.get("/digest", headers=a.h), 403, "forbidden")


@some
def test_R14_errors(c):
    err(c.get("/nowhere", headers=C), 404, "not_found"); err(c.post("/shifts", content=b"{broken", headers={**C, "content-type": "application/json"}), 422, "invalid"); err(c.get("/shifts/99999/people", headers=C), 404, "not_found")


@some
def test_R15_restart(c, path, monkeypatch):
    a = person(c); s = shift(c); up(c, s, a); app = importlib.import_module("shiftbook.main").app; monkeypatch.setenv("SHIFTBOOK_TOKEN", "second-token")
    with TestClient(app) as d: assert d.get(f"/shifts/{s}/people", headers={"Authorization": "Bearer second-token"}).json()["confirmed"][0]["name"] == "Ann" and d.get(f"/shifts/{s}/people", headers=a.h).status_code == 200
