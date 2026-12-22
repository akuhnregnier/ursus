import re, socket, threading, time, uuid
import pytest
from app import crud
from app.core.config import settings
from app.models import User, UserCreate
from tests.utils.user import user_authentication_headers
from tests.utils.utils import random_email

A = settings.API_V1_STR


class Sink:
    """Tiny SMTP server; collects raw messages."""
    def __init__(self):
        self.msgs = []
        self.s = socket.create_server(("127.0.0.1", 0)); self.port = self.s.getsockname()[1]
        threading.Thread(target=self.run, daemon=True).start()
    def run(self):
        while True:
            try: c, _ = self.s.accept()
            except OSError: return
            threading.Thread(target=self.one, args=(c,), daemon=True).start()
    def one(self, c):
        f = c.makefile("rb"); w = lambda x: c.sendall(x + b"\r\n"); w(b"220 x")
        while l := f.readline():
            u = l.upper()
            if u.startswith(b"DATA"):
                w(b"354 go"); b = b""
                while (l := f.readline()) not in (b".\r\n", b""): b += l
                self.msgs.append(b); w(b"250 ok")
            elif u.startswith(b"QUIT"): w(b"221 bye"); break
            else: w(b"250 x")
        c.close()


@pytest.fixture(autouse=True)
def mail(monkeypatch):
    s = Sink()
    for k, v in dict(SMTP_HOST="127.0.0.1", SMTP_PORT=s.port, SMTP_TLS=False, SMTP_SSL=False, SMTP_USER=None, SMTP_PASSWORD=None, EMAILS_FROM_EMAIL="info@example.com").items():
        monkeypatch.setattr(settings, k, v)
    yield s
    s.s.close()


@pytest.fixture
def mk(client, db):
    def f(name="Pat Doe", active=True):
        e = random_email()
        u = crud.create_user(session=db, user_create=UserCreate(email=e, password="password123", full_name=name))
        h = user_authentication_headers(client=client, email=e, password="password123")
        if not active:
            u.is_active = False; db.add(u); db.commit()
        return type("U", (), dict(id=str(u.id), email=e, h=h))
    return f


def item(c, u, title="Thing"):
    r = c.post(f"{A}/items/", json={"title": title}, headers=u.h); assert r.status_code < 300
    return r.json()


def share(c, u, i, email, p="view"):
    return c.post(f"{A}/items/{i}/shares", json={"email": email, "permission": p}, headers=u.h)


def test_R1_create_and_change(client, mk):
    o, b = mk(), mk(); i = item(client, o)["id"]
    r = share(client, o, i, b.email); assert r.status_code < 300, r.text
    j = r.json(); assert (j["item_id"], j["user_id"], j["email"], j["permission"]) == (i, b.id, b.email, "view")
    r = share(client, o, i, b.email, "edit"); assert r.status_code < 300 and r.json()["permission"] == "edit"
    l = client.get(f"{A}/items/{i}/shares", headers=o.h).json()
    assert l["count"] == 1 and l["data"][0]["permission"] == "edit"


def test_R1_bad_permission(client, mk):
    o, b = mk(), mk(); assert share(client, o, item(client, o)["id"], b.email, "admin").status_code == 422


def test_R2_refusals(client, mk):
    o = mk(); i = item(client, o)["id"]
    assert share(client, o, i, o.email).status_code == 400
    assert share(client, o, i, random_email()).status_code == 404
    assert share(client, o, i, mk(active=False).email).status_code == 404


def test_R2_superuser_shares_with_owner_refused(client, mk, superuser_token_headers):
    o = mk(); i = item(client, o)["id"]; s = type("U", (), dict(h=superuser_token_headers))
    assert share(client, s, i, o.email).status_code == 400


def test_R3_R4_management(client, mk, superuser_token_headers):
    o, b, d, x = mk(), mk(), mk(), mk(); i = item(client, o)["id"]
    share(client, o, i, b.email, "edit"); share(client, o, i, d.email)
    for u in (b, x):
        assert client.get(f"{A}/items/{i}/shares", headers=u.h).status_code == 403
        assert client.delete(f"{A}/items/{i}/shares/{d.id}", headers=u.h).status_code == 403
    assert client.get(f"{A}/items/{i}/shares", headers=superuser_token_headers).json()["count"] == 2
    assert client.delete(f"{A}/items/{i}/shares/{b.id}", headers=b.h).status_code < 300
    assert client.delete(f"{A}/items/{i}/shares/{d.id}", headers=o.h).status_code < 300
    assert client.get(f"{A}/items/{i}/shares", headers=o.h).json()["count"] == 0
    assert client.get(f"{A}/items/{i}", headers=b.h).status_code == 403


def test_R5_permissions(client, mk):
    o, v, e, x = mk(), mk(), mk(), mk(); i = item(client, o)["id"]
    share(client, o, i, v.email); share(client, o, i, e.email, "edit")
    g = lambda u: client.get(f"{A}/items/{i}", headers=u.h).status_code
    p = lambda u: client.put(f"{A}/items/{i}", json={"title": "New"}, headers=u.h).status_code
    d = lambda u: client.delete(f"{A}/items/{i}", headers=u.h).status_code
    assert (g(v), g(e), g(x)) == (200, 200, 403)
    assert (p(v), p(e), p(x)) == (403, 200, 403)
    assert (d(v), d(e)) == (403, 403)
    assert share(client, e, i, x.email).status_code == 403


def test_R6_default_list_unchanged(client, mk, superuser_token_headers):
    o, b = mk(), mk(); i = item(client, o)["id"]; share(client, o, i, b.email)
    assert client.get(f"{A}/items/", headers=b.h).json()["count"] == 0
    assert client.get(f"{A}/items/?limit=1000", headers=superuser_token_headers).json()["count"] >= 1


def test_R7_scopes_paging(client, mk):
    o, b, x = mk(), mk(), mk()
    mine = {item(client, b)["id"] for _ in range(3)}; sh = set()
    for _ in range(4):
        i = item(client, o)["id"]; share(client, o, i, b.email); share(client, o, i, x.email); sh.add(i)
    def pages(scope):
        out, k = [], 0
        while True:
            j = client.get(f"{A}/items/", params=dict(scope=scope, skip=k, limit=2), headers=b.h).json()
            if not j["data"]: return out, j["count"]
            out += [z["id"] for z in j["data"]]; k += 2
    ids, n = pages("shared"); assert n == 4 and len(ids) == 4 and set(ids) == sh
    ids, n = pages("all"); assert n == 7 and len(ids) == 7 and set(ids) == sh | mine
    assert client.get(f"{A}/items/?scope=bogus", headers=b.h).status_code == 422


def test_R8_access_field(client, mk):
    o, v, e = mk(), mk(), mk(); j = item(client, o); i = j["id"]
    assert j["access"] == "owner"
    share(client, o, i, v.email); share(client, o, i, e.email, "edit")
    g = lambda u: client.get(f"{A}/items/{i}", headers=u.h).json()["access"]
    assert (g(o), g(v), g(e)) == ("owner", "view", "edit")
    assert client.put(f"{A}/items/{i}", json={"title": "N"}, headers=e.h).json()["access"] == "edit"
    assert client.get(f"{A}/items/?scope=shared", headers=v.h).json()["data"][0]["access"] == "view"
    assert client.get(f"{A}/items/", headers=o.h).json()["data"][0]["access"] == "owner"


def test_R9_email_once(client, mk, mail):
    o, b = mk("Olga Owner"), mk(); i = item(client, o, "Zebra crossing")["id"]
    share(client, o, i, b.email); time.sleep(0.5)
    assert len(mail.msgs) == 1
    import email, email.policy
    m = email.message_from_bytes(mail.msgs[0], policy=email.policy.default)
    text = str(m["subject"]) + "".join(p.get_content() for p in m.walk() if p.get_content_maintype() == "text")
    assert b.email in str(m["to"]) and "Zebra crossing" in text and ("Olga Owner" in text or o.email in text)
    share(client, o, i, b.email, "edit"); time.sleep(0.5)
    assert len(mail.msgs) == 1


def test_R10_mail_down(client, mk, monkeypatch, mail):
    mail.s.close(); monkeypatch.setattr(settings, "SMTP_PORT", 1)
    o, b = mk(), mk(); i = item(client, o)["id"]
    assert share(client, o, i, b.email).status_code < 300
    assert client.get(f"{A}/items/{i}", headers=b.h).status_code == 200


def test_R11_cascade(client, mk, superuser_token_headers):
    o, b, d = mk(), mk(), mk(); i = item(client, o)["id"]
    share(client, o, i, b.email); share(client, o, i, d.email)
    assert client.delete(f"{A}/users/{b.id}", headers=superuser_token_headers).status_code == 200
    assert client.get(f"{A}/items/{i}/shares", headers=o.h).json()["count"] == 1
    assert client.delete(f"{A}/items/{i}", headers=o.h).status_code == 200
    assert client.get(f"{A}/items/?scope=shared", headers=d.h).json()["count"] == 0
    j = item(client, o)["id"]; share(client, o, j, d.email)
    assert client.delete(f"{A}/users/{o.id}", headers=superuser_token_headers).status_code == 200
    assert client.get(f"{A}/items/?scope=shared", headers=d.h).json()["count"] == 0


def test_R12_migration_roundtrip(db):
    import subprocess
    db.commit()
    run = lambda *a: subprocess.run(["alembic", *a], capture_output=True, text=True, timeout=60)
    assert run("check").returncode == 0, run("check").stdout + run("check").stderr
    r = run("downgrade", "-1"); assert r.returncode == 0, r.stderr
    r = run("upgrade", "head"); assert r.returncode == 0, r.stderr
