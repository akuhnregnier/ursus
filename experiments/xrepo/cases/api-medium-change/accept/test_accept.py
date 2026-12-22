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



from datetime import datetime, timedelta, timezone
from sqlalchemy import inspect, text
from app.core.db import engine

I = f"{A}/invitations/"
invs = lambda c, u: c.get(I, headers=u.h).json()
answer = lambda c, u, i, a: c.post(f"{I}{i}/{a}", headers=u.h)
get = lambda c, u, i: c.get(f"{A}/items/{i}", headers=u.h).status_code
scope = lambda c, u, s: [x["id"] for x in c.get(f"{A}/items/", params={"scope": s, "limit": 100}, headers=u.h).json()["data"]]
shares = lambda c, u, i: {x["email"]: x for x in c.get(f"{A}/items/{i}/shares", headers=u.h).json()["data"]}


def later(db, item_id, days):
    """Let time pass for one item: every timestamp in tables about shares or invitations moves back."""
    db.commit()
    with engine.begin() as e:
        for t in inspect(e).get_table_names():
            cols = inspect(e).get_columns(t); names = [c["name"] for c in cols]
            if "item_id" in names and re.search("share|invit", t):
                for c in cols:
                    if "TIMESTAMP" in str(c["type"]).upper() or "DATE" in str(c["type"]).upper():
                        e.execute(text(f'update "{t}" set "{c["name"]}" = "{c["name"]}" - interval \'{days} days\' where item_id = :i'), {"i": item_id})
    db.expire_all()


@pytest.fixture
def inv(client, mk):
    o, b = mk("Olga Owner"), mk(); i = item(client, o, "Ladder")["id"]
    r = share(client, o, i, b.email, "edit"); assert r.status_code < 300, r.text
    return o, b, i, r.json()


def when(x): return datetime.fromisoformat(x.replace("Z", "+00:00")).replace(tzinfo=timezone.utc)


def test_R1_pending(client, inv):
    o, b, i, j = inv
    assert j["status"] == "pending" and j["permission"] == "edit"
    assert abs(when(j["expires_at"]) - datetime.now(timezone.utc) - timedelta(days=14)) < timedelta(minutes=5)
    s = shares(client, o, i)[b.email]; assert s["status"] == "pending" and s["expires_at"]


def test_R2_list(client, inv, mk):
    o, b, i, _ = inv; r = invs(client, b); assert r["count"] == 1
    x = r["data"][0]; assert (x["item_id"], x["item_title"], x["permission"], x["invited_by"]) == (i, "Ladder", "edit", o.email) and x["expires_at"]
    assert invs(client, mk())["count"] == 0 and invs(client, o)["count"] == 0
    assert client.get(I).status_code == 401


def test_R3_no_access(client, inv):
    o, b, i, _ = inv
    assert get(client, b, i) in (403, 404)
    assert client.put(f"{A}/items/{i}", json={"title": "x"}, headers=b.h).status_code in (403, 404)
    assert i not in scope(client, b, "shared") + scope(client, b, "all")


def test_R4_accept(client, inv):
    o, b, i, _ = inv; assert answer(client, b, i, "accept").status_code == 200
    assert get(client, b, i) == 200 and i in scope(client, b, "shared") and i in scope(client, b, "all") and invs(client, b)["count"] == 0
    s = shares(client, o, i)[b.email]; assert s["status"] == "accepted" and s["expires_at"] is None
    assert client.put(f"{A}/items/{i}", json={"title": "x"}, headers=b.h).status_code == 200


def test_R5_decline(client, inv, mk):
    o, b, i, _ = inv; s = mk()
    assert answer(client, s, i, "accept").status_code == 404 and answer(client, s, uuid.uuid4(), "decline").status_code == 404
    assert answer(client, b, i, "decline").status_code == 200
    assert invs(client, b)["count"] == 0 and get(client, b, i) in (403, 404)
    assert answer(client, b, i, "accept").status_code == 404
    assert share(client, o, i, b.email).json()["status"] == "pending" and invs(client, b)["count"] == 1


def test_R5_second_accept(client, inv):
    _, b, i, _ = inv; answer(client, b, i, "accept"); assert answer(client, b, i, "decline").status_code == 404 and get(client, b, i) == 200


def test_R6_almost_lapsed(client, inv, db):
    _, b, i, _ = inv; later(db, i, 13.9); assert invs(client, b)["count"] == 1 and answer(client, b, i, "accept").status_code == 200


def test_R6_lapsed(client, inv, db, mail):
    o, b, i, _ = inv; later(db, i, 14.1)
    assert invs(client, b)["count"] == 0 and answer(client, b, i, "accept").status_code == 404 and get(client, b, i) in (403, 404)
    j = share(client, o, i, b.email).json(); assert j["status"] == "pending" and when(j["expires_at"]) > datetime.now(timezone.utc) + timedelta(days=13)
    assert invs(client, b)["count"] == 1; time.sleep(0.5); assert len(mail.msgs) == 2


def test_R6_accepted_never_lapses(client, inv, db):
    _, b, i, _ = inv; answer(client, b, i, "accept"); later(db, i, 40); assert get(client, b, i) == 200 and i in scope(client, b, "shared")


def test_R7_withdraw(client, inv):
    o, b, i, _ = inv; assert client.delete(f"{A}/items/{i}/shares/{b.id}", headers=o.h).status_code == 200
    assert invs(client, b)["count"] == 0 and answer(client, b, i, "accept").status_code == 404


def test_R8_mail(client, inv, mail):
    import email
    _, b, _, j = inv; time.sleep(0.5); assert len(mail.msgs) == 1
    m = email.message_from_bytes(mail.msgs[0]); parts = [str(email.header.make_header(email.header.decode_header(m["subject"])))]
    parts += [p.get_payload(decode=True).decode(errors="replace") for p in m.walk() if not p.is_multipart()]; t = " ".join(parts)
    d = when(j["expires_at"]); assert re.search("invit", t, re.I) and re.search(rf"\b0?{d.day}\b", t) and (str(d.year) in t or d.strftime("%b") in t)


def test_R8_mail_trouble(client, mk, monkeypatch):
    monkeypatch.setattr(settings, "SMTP_PORT", 1); o, b = mk(), mk(); i = item(client, o)["id"]
    assert share(client, o, i, b.email).status_code < 300 and invs(client, b)["count"] == 1


def test_K1_permission_change(client, inv, mail):
    o, b, i, _ = inv; answer(client, b, i, "accept"); time.sleep(0.5); n = len(mail.msgs)
    j = share(client, o, i, b.email, "view").json(); assert j["permission"] == "view" and j["status"] == "accepted"
    assert get(client, b, i) == 200 and client.put(f"{A}/items/{i}", json={"title": "x"}, headers=b.h).status_code == 403
    time.sleep(0.5); assert len(mail.msgs) == n


def test_K2_rights(client, inv, superuser_token_headers):
    o, b, i, _ = inv
    assert client.get(f"{A}/items/{i}", headers=superuser_token_headers).status_code == 200
    assert client.get(f"{A}/items/{i}/shares", headers=b.h).status_code in (403, 404)
    answer(client, b, i, "accept"); assert client.get(f"{A}/items/{i}/shares", headers=b.h).status_code == 403
    assert share(client, b, i, o.email).status_code == 403
    assert i not in [x["id"] for x in client.get(f"{A}/items/", headers=b.h).json()["data"]]
    assert client.delete(f"{A}/items/{i}", headers=b.h).status_code == 403
    assert client.delete(f"{A}/items/{i}/shares/{b.id}", headers=b.h).status_code == 200 and get(client, b, i) == 403


def test_K3_refusals(client, mk, mail):
    o = mk(); i = item(client, o)["id"]
    assert share(client, o, i, o.email).status_code == 400 and share(client, o, i, "no-" + random_email()).status_code == 404
    assert share(client, o, i, mk(active=False).email).status_code == 404; time.sleep(0.3); assert not mail.msgs


def test_K4_gone_with_item(client, inv):
    o, b, i, _ = inv; assert client.delete(f"{A}/items/{i}", headers=o.h).status_code == 200 and invs(client, b)["count"] == 0


def test_K4_gone_with_owner(client, inv, superuser_token_headers):
    o, b, i, _ = inv; assert client.delete(f"{A}/users/{o.id}", headers=superuser_token_headers).status_code == 200 and invs(client, b)["count"] == 0


def test_R9_migration():
    """In a database of its own: a share made with the old version is accepted after the upgrade; down and up again work."""
    import os, subprocess
    from sqlalchemy import create_engine
    name = "m" + uuid.uuid4().hex[:8]; url = engine.url.set(database=name)
    with engine.connect().execution_options(isolation_level="AUTOCOMMIT") as e: e.execute(text(f"create database {name}"))
    env = {**os.environ, "DATABASE_URL": url.render_as_string(hide_password=False)}
    al = lambda *a: subprocess.run(["alembic", *a], env=env, capture_output=True, text=True)
    x = create_engine(url); old = "c7da77eb8a43"  # head of the starting code
    try:
        r = al("upgrade", old); assert r.returncode == 0, r.stderr
        a, b, i = (uuid.uuid4() for _ in range(3))
        with x.begin() as c:
            for u in (a, b): c.execute(text('insert into "user" (id,email,is_active,is_superuser,hashed_password) values (:i,:e,true,false,:p)'), dict(i=u, e=f"{u}@x.org", p="x"))
            c.execute(text("insert into item (id,title,owner_id) values (:i,'t',:o)"), dict(i=i, o=a))
            c.execute(text("insert into itemshare (item_id,user_id,permission,created_at) values (:i,:u,'view',now() - interval '30 days')"), dict(i=i, u=b))
        r = al("upgrade", "head"); assert r.returncode == 0, r.stderr
        py = f"""from datetime import timedelta
from fastapi.testclient import TestClient
from app.main import app
from app.core.security import create_access_token
h = {{"Authorization": "Bearer " + create_access_token("{b}", timedelta(hours=1))}}
c = TestClient(app)
r = c.get("{A}/items/{i}", headers=h); assert r.status_code == 200 and r.json()["access"] == "view", r.text
assert c.get("{A}/invitations/", headers=h).json()["count"] == 0
"""
        r = subprocess.run(["python", "-c", py], env=env, capture_output=True, text=True); assert r.returncode == 0, r.stderr.strip().splitlines()[-1]
        for t in (old, "head"):
            r = al("downgrade" if t == old else "upgrade", t); assert r.returncode == 0, r.stderr
        with x.connect() as c: assert c.execute(text("select count(*) from itemshare")).scalar() == 1
    finally:
        x.dispose()
        with engine.connect().execution_options(isolation_level="AUTOCOMMIT") as e: e.execute(text(f"drop database if exists {name} with (force)"))
