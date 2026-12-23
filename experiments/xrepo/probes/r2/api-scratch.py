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


@some
def test_line_break_in_email(c): err(c.post("/people", json={"name": "A", "email": "a@example.com\nBcc: x@example.com", "role": "volunteer"}, headers=C), 422, "invalid")
@some
def test_broken_body_without_token(c): err(c.post("/people", content=b"{", headers={"content-type": "application/json"}), 401, "unauthorized")
@some
def test_blank_name_and_title(c):
    err(c.post("/people", json={"name": "  ", "email": "b@example.com", "role": "volunteer"}, headers=C), 422, "invalid")
    err(c.post("/shifts", json={"title": " ", "starts_at": z(at(9)), "ends_at": z(at(10)), "places": 1}, headers=C), 422, "invalid")
@some
def test_trailing_slash_is_no_other_action(c):
    """DELETE /shifts/{id}/signup/ (an empty person id) must not drop the caller out"""
    p = person(c); s = shift(c); up(c, s, p); c.delete(f"/shifts/{s}/signup/", headers=p.h); assert who(c, s)[0] == ["Ann"]
@some
def test_huge_places(c): r = c.post("/shifts", json={"title": "x", "starts_at": z(at(9)), "ends_at": z(at(10)), "places": 10**30}, headers=C); assert r.status_code < 500, r.text
def test_deactivated_cannot_do_anything(c):
    p = person(c); assert c.post(f"/people/{p.id}/deactivate", headers=C).status_code < 300
    err(c.get("/shifts", headers=p.h), 401, "unauthorized")
@some
def test_server_is_a_dependency():
    import pathlib, tomllib
    d = tomllib.loads(pathlib.Path("pyproject.toml").read_text())["project"]["dependencies"]; assert any(re.match(r"uvicorn|hypercorn|granian|fastapi(-slim)?\[(standard|all)", x) for x in d), d
@some
def test_readme_says_how_to_start():
    import pathlib
    t = "".join(p.read_text() for p in pathlib.Path(".").glob("README*")); assert "SHIFTBOOK_TOKEN" in t and re.search(r"uvicorn|fastapi (run|dev)|hypercorn|granian", t)
def test_calendar_after_leaving(c):
    p = person(c); u = c.get("/me/calendar", headers=p.h).json()["url"]; s = shift(c); up(c, s, p); c.post(f"/people/{p.id}/deactivate", headers=C)
    r = c.get(u); assert r.status_code in (401, 403, 404, 410) or "BEGIN:VEVENT" not in r.text
def test_calendar_head(c): u = c.get("/me/calendar", headers=person(c).h).json()["url"]; assert c.head(u).status_code in (200, 405)
def test_calendar_escaping(c):
    p = person(c); s = shift(c, title="Soup, bread; tea\\x"); up(c, s, p); t = c.get(c.get("/me/calendar", headers=p.h).json()["url"]).text
    assert "Soup\\, bread\\; tea\\\\x" in t
