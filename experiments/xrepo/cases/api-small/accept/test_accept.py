import importlib, sys
from datetime import date, timedelta
import pytest
from fastapi.testclient import TestClient

K = {"X-Staff-Key": "sekret"}


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("KITPOOL_DB", str(tmp_path / "k.db"))
    monkeypatch.setenv("KITPOOL_STAFF_KEY", "sekret")
    app = importlib.import_module("kitpool.main").app
    with TestClient(app, raise_server_exceptions=False) as c:
        yield c


def eq(c, fee=1000, cat="saw", name="Saw"):
    r = c.post("/equipment", json={"name": name, "category": cat, "daily_fee_cents": fee}, headers=K)
    assert r.status_code == 201, r.text
    return r.json()["id"]


def loan(c, e, start, due, who="ann@example.com"):
    return c.post("/loans", json={"equipment_id": e, "member_email": who, "start": start, "due": due}, headers=K)


def ret(c, lid, on):
    return c.post(f"/loans/{lid}/return", json={"returned_on": on}, headers=K)


def err(r, status, code):
    assert r.status_code == status, r.text
    b = r.json()
    assert set(b) == {"error"} and b["error"]["code"] == code and b["error"]["message"]


def test_R1_env_read_at_startup(client, tmp_path, monkeypatch):
    eq(client)
    monkeypatch.setenv("KITPOOL_DB", str(tmp_path / "other.db"))
    monkeypatch.setenv("KITPOOL_STAFF_KEY", "new")
    with TestClient(sys.modules["kitpool.main"].app) as c2:
        assert c2.get("/equipment").json() == []
        assert c2.post("/equipment", json={"name": "Saw", "category": "a", "daily_fee_cents": 1}, headers={"X-Staff-Key": "new"}).status_code == 201


@pytest.mark.parametrize("fee", [-1, 1.5, "x", None])
def test_R2_fee_validation(client, fee):
    err(client.post("/equipment", json={"name": "Saw", "category": "a", "daily_fee_cents": fee}, headers=K), 422, "invalid")


def test_R2_zero_fee(client):
    eq(client, fee=0)


def test_R3_list_filter(client):
    a, b = eq(client, cat="saw"), eq(client, cat="drill")
    assert {x["id"] for x in client.get("/equipment").json()} == {a, b}
    assert [x["id"] for x in client.get("/equipment", params={"category": "drill"}).json()] == [b]


def test_R4_retired(client):
    e = eq(client)
    l = loan(client, e, "2026-01-01", "2026-01-03").json()["id"]
    ret(client, l, "2026-01-03")
    assert client.post(f"/equipment/{e}/retire", headers=K).status_code < 300
    err(loan(client, e, "2026-02-01", "2026-02-03"), 409, "retired")
    assert client.get("/members/ann@example.com/statement").json()["total_charged_cents"] == 2000


@pytest.mark.parametrize("s,d", [("2026-01-05", "2026-01-08"), ("2026-01-09", "2026-01-12"), ("2026-01-06", "2026-01-07"), ("2026-01-01", "2026-01-14")])
def test_R5_overlap(client, s, d):
    e = eq(client)
    assert loan(client, e, "2026-01-05", "2026-01-10").status_code == 201
    err(loan(client, e, s, d, "bob@example.com"), 409, "overlap")


def test_R5_same_day_handover(client):
    # future dates: a loan past its due day and not returned may rightly keep the item blocked
    e, day = eq(client), lambda n: str(date.today() + timedelta(days=n))
    assert loan(client, e, day(10), day(15)).status_code == 201
    assert loan(client, e, day(15), day(17)).status_code == 201
    assert loan(client, e, day(8), day(10)).status_code == 201


@pytest.mark.parametrize("d,ok", [("2026-01-01", False), ("2025-12-31", False), ("2026-01-02", True), ("2026-01-15", True), ("2026-01-16", False)])
def test_R6_length(client, d, ok):
    r = loan(client, eq(client), "2026-01-01", d)
    assert r.status_code == 201 if ok else (err(r, 422, "invalid") is None)


def test_R7_R8_limit_case_insensitive(client):
    ids = [loan(client, eq(client), "2026-01-01", "2026-01-03", w).json()["id"] for w in ("Ann@Example.com", "ann@example.com", "ANN@EXAMPLE.COM")]
    err(loan(client, eq(client), "2026-01-01", "2026-01-03", "aNN@example.com"), 409, "loan_limit")
    ret(client, ids[0], "2026-01-02")
    assert loan(client, eq(client), "2026-01-01", "2026-01-03").status_code == 201


@pytest.mark.parametrize("fee,on,charge", [(1000, "2026-01-04", 3000), (1000, "2026-01-02", 3000), (1000, "2026-01-06", 6000), (333, "2026-01-06", 999 + 2 * 500), (0, "2026-01-09", 0)])
def test_R9_charge(client, fee, on, charge):
    l = loan(client, eq(client, fee=fee), "2026-01-01", "2026-01-04").json()["id"]
    r = ret(client, l, on)
    assert r.status_code < 300 and r.json()["charge_cents"] == charge


def test_R10_return_once(client):
    l = loan(client, eq(client), "2026-01-01", "2026-01-04").json()["id"]
    ret(client, l, "2026-01-04")
    err(ret(client, l, "2026-01-04"), 409, "already_returned")


def test_R10_free_from_return_date(client):
    e = eq(client)
    l = loan(client, e, "2026-01-01", "2026-01-10").json()["id"]
    ret(client, l, "2026-01-04")
    assert loan(client, e, "2026-01-04", "2026-01-06", "bob@example.com").status_code == 201


def test_R10_late_return_blocks_until_return(client):
    e = eq(client)
    l = loan(client, e, "2026-01-01", "2026-01-04").json()["id"]
    ret(client, l, "2026-01-08")
    err(loan(client, e, "2026-01-06", "2026-01-07", "bob@example.com"), 409, "overlap")


def test_R11_statement(client):
    l1 = loan(client, eq(client), "2026-01-01", "2026-01-03", "Ann@Example.com").json()["id"]
    l2 = loan(client, eq(client), "2026-01-01", "2026-01-03").json()["id"]
    ret(client, l1, "2026-01-03")
    s = client.get("/members/ANN@example.com/statement").json()
    assert [x["id"] for x in s["open_loans"]] == [l2] and s["total_charged_cents"] == 2000


def test_R12_auth(client):
    e = eq(client)
    body = {"name": "S", "category": "a", "daily_fee_cents": 1}
    err(client.post("/equipment", json=body), 401, "unauthorized")
    err(client.post("/equipment", json=body, headers={"X-Staff-Key": "no"}), 401, "unauthorized")
    err(client.post(f"/equipment/{e}/retire"), 401, "unauthorized")
    err(client.post("/loans", json={"equipment_id": e, "member_email": "a@b.co", "start": "2026-01-01", "due": "2026-01-02"}), 401, "unauthorized")
    assert client.get("/equipment").status_code == 200


def test_R13_envelope(client):
    err(client.post("/equipment", json={}, headers=K), 422, "invalid")
    err(ret(client, 999999, "2026-01-01"), 404, "not_found")
    err(client.get("/nope"), 404, "not_found")
    err(loan(client, 999999, "2026-01-01", "2026-01-02"), 404, "not_found")
    assert set(client.delete("/equipment").json()) == {"error"}
