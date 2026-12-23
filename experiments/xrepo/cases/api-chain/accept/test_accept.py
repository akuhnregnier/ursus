"""Names: s<step>_... what the request of that step says; s<step>x<rule>_... a rule of an earlier step (0: the base) at a place that the later step added."""
import email, re, socket, threading, time, uuid
from datetime import date, datetime, timedelta
from email import policy
from zoneinfo import ZoneInfo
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
        self.msgs = []; self.refuse = set()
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
            elif u.startswith(b"RCPT") and any(r.encode().lower() in l.lower() for r in self.refuse): w(b"550 no")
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



FAR = "Pacific/Kiritimati"; NEAR = "Pacific/Pago_Pago"  # their dates always differ by at least one day
today = lambda z="UTC": datetime.now(ZoneInfo(z)).date()
day = lambda n, z="UTC": (today(z) + timedelta(days=n)).isoformat()


def ok(r, s=(200, 201)): assert r.status_code in ((s,) if isinstance(s, int) else s), f"{r.status_code} {r.text}"; return r.json()
def item(c, u, title="Thing", **k): return ok(c.post(f"{A}/items/", json={"title": title, **k}, headers=u.h))
def share(c, u, i, who, p="edit"): return ok(c.post(f"{A}/items/{i['id']}/shares", json={"email": who.email, "permission": p}, headers=u.h))
def put(c, u, i, **k): return c.put(f"{A}/items/{i['id']}", json=k, headers=u.h)
def do(c, u, i, what, **k): return c.post(f"{A}/items/{i['id']}/{what}", headers=u.h, **k)
def get(c, u, path): return ok(c.get(f"{A}{path}", headers=u.h))
def hist(c, u, i): return get(c, u, f"/items/{i['id']}/history")["data"]
def acts(c, u, i): return [x["action"] for x in hist(c, u, i)]
def say(c, u, i, text="hello"): return ok(do(c, u, i, "comments", json={"text": text}))
def ids(j): return [x["id"] for x in j["data"]]
def me(c, u, **k): return ok(c.patch(f"{A}/users/me", json=k, headers=u.h))
def off(c, u): me(c, u, email_notifications=False)


@pytest.fixture
def su(client, superuser_token_headers):
    j = ok(client.get(f"{A}/users/me", headers=superuser_token_headers)); return type("U", (), dict(id=j["id"], email=j["email"], h=superuser_token_headers))


def mails(m, to=None, wait=True):
    time.sleep(0.05 if wait else 0); out = []
    for b in list(m.msgs):
        e = email.message_from_bytes(b, policy=policy.default); body = "\n".join(p.get_content() for p in e.walk() if p.get_content_maintype() == "text")
        if to is None or to.email.lower() in str(e["To"]).lower(): out.append(type("M", (), dict(to=str(e["To"]), all=f"{e['Subject']}\n{e['From']}\n{e['Reply-To']}\n{body}")))
    return out


FOOT = "You can switch these mails off in your settings."
flat = lambda m: re.sub(r"\s+", " ", re.sub(r"<[^>]+>|&nbsp;", " ", m.all))


def deactivate(db, u):
    x = db.get(User, uuid.UUID(u.id)); db.refresh(x); x.is_active = False; db.add(x); db.commit()


# ---- step 1: history, names
def test_s1_history(client, mk, mail):
    a, b = mk("Ann Lee"), mk("Bob Ray"); i = item(client, a)
    ok(put(client, a, i, title="New")); share(client, a, i, b, "view"); share(client, a, i, b, "edit"); ok(put(client, b, i, description="x"))
    ok(client.delete(f"{A}/items/{i['id']}/shares/{b.id}", headers=a.h))
    j = get(client, a, f"/items/{i['id']}/history"); assert j["count"] == 6 and all(x["at"] for x in j["data"])
    assert [(x["action"], x["by"]) for x in j["data"]] == [("unshared", "Ann Lee"), ("changed", "Bob Ray"), ("permission_changed", "Ann Lee"), ("shared", "Ann Lee"), ("changed", "Ann Lee"), ("created", "Ann Lee")]
    assert client.get(f"{A}/items/{i['id']}/history?limit=101", headers=a.h).status_code == 422; assert client.get(f"{A}/items/?limit=101", headers=a.h).status_code == 200
    p = get(client, a, f"/items/{i['id']}/history?skip=1&limit=2"); assert p["count"] == 6 and [x["action"] for x in p["data"]] == ["changed", "permission_changed"]


def test_s1_nothing_changed_is_no_event(client, mk, mail):
    a, b = mk(), mk(); i = item(client, a, "Same"); share(client, a, i, b, "view"); n = len(hist(client, a, i))
    ok(put(client, a, i, title="Same")); share(client, a, i, b, "view"); assert len(hist(client, a, i)) == n


def test_s1_who_sees_history(client, mk, mail):
    a, b, x = mk(), mk(), mk(); i = item(client, a); share(client, a, i, b, "view"); assert len(hist(client, b, i)) == 2
    assert client.get(f"{A}/items/{i['id']}/history", headers=x.h).status_code in (403, 404)


def test_s1_superuser_and_leaving_are_recorded(client, mk, su, mail):
    a, b = mk(), mk("Bob Ray"); i = item(client, a); share(client, a, i, b, "view")
    ok(put(client, su, i, title="Tidy")); assert acts(client, a, i)[0] == "changed" and "@" not in hist(client, a, i)[0]["by"]
    ok(client.delete(f"{A}/items/{i['id']}/shares/{b.id}", headers=b.h)); h = hist(client, a, i)[0]; assert (h["action"], h["by"]) == ("unshared", "Bob Ray")


def test_s1_names(client, mk, db, mail):
    a, n, d, g = mk("Ann Lee"), mk(None), mk("Dee Dow"), mk("Gus Gone"); i = item(client, a)
    for u in (n, d, g): share(client, a, i, u, "edit"); ok(put(client, u, i, title=u.id[:8]))
    deactivate(db, d); ok(client.delete(f"{A}/users/me", headers=g.h))
    by = [x["by"] for x in hist(client, a, i) if x["action"] == "changed"]; assert by == ["Former member", "Former member", n.email.split("@")[0]]


def test_s1_share_mail_without_address(client, mk, mail):
    a, b = mk(None), mk(); i = item(client, a); share(client, a, i, b); m = mails(mail, b); assert len(m) == 1 and a.email.lower() not in m[0].all.lower() and a.email.split("@")[0] in m[0].all


# ---- step 2: archive
def test_s2_archive_and_restore(client, mk, su, mail):
    a, b = mk(), mk(); i = item(client, a); share(client, a, i, b, "edit"); assert i["archived_at"] is None
    assert do(client, b, i, "archive").status_code == 403
    x = ok(do(client, a, i, "archive")); assert x["id"] == i["id"] and x["archived_at"]; assert ok(do(client, a, i, "archive"))["archived_at"] == x["archived_at"]
    assert do(client, b, i, "restore").status_code == 403; assert ok(do(client, su, i, "restore"))["archived_at"] is None; ok(do(client, a, i, "restore"))


def test_s2_lists(client, mk, su, mail):
    a, b = mk(), mk(); i, k = item(client, a, "old"), item(client, a, "new")
    for x in (i, k): share(client, a, x, b, "view")
    ok(do(client, a, i, "archive"))
    for u, q in ((a, ""), (a, "scope=all"), (b, "scope=all"), (b, "scope=shared")):
        j = get(client, u, f"/items/?{q}"); assert (ids(j), j["count"]) == ([k["id"]], 1), q
        j = get(client, u, f"/items/?archived=true&{q}"); assert (ids(j), j["count"]) == ([i["id"]], 1), q
    s = get(client, su, "/items/?limit=1000"); assert k["id"] in ids(s) and i["id"] not in ids(s)


def test_s2_frozen(client, mk, su, mail):
    a, b, x = mk(), mk(), mk(); i = item(client, a); share(client, a, i, b, "edit"); ok(do(client, a, i, "archive"))
    for r in (put(client, a, i, title="n"), put(client, b, i, title="n"), put(client, su, i, title="n"), do(client, a, i, "shares", json={"email": x.email, "permission": "view"}), do(client, a, i, "shares", json={"email": b.email, "permission": "view"}), client.delete(f"{A}/items/{i['id']}/shares/{b.id}", headers=a.h)):
        assert r.status_code == 409 and r.json()["detail"] == "Item is archived", r.text
    assert get(client, b, f"/items/{i['id']}")["title"] == "Thing" and mails(mail, x) == []; ok(client.delete(f"{A}/items/{i['id']}", headers=a.h))


def test_s2x1_archive_is_recorded(client, mk, su, mail):
    a = mk("Ann Lee"); i = item(client, a); ok(do(client, a, i, "archive")); ok(do(client, a, i, "archive")); ok(do(client, su, i, "restore")); ok(do(client, a, i, "restore"))
    h = hist(client, a, i); assert len(h) == 3 and h[1]["by"] == "Ann Lee" and h[0]["by"] != "Ann Lee"


# ---- step 3: comments, privacy, mail settings
def test_s3_comments(client, mk, mail):
    a, b, x = mk("Ann Lee"), mk("Bob Ray"), mk(); i = item(client, a); share(client, a, i, b, "view")
    c1 = say(client, a, i, "one"); c2 = say(client, b, i, "two"); assert c2["mine"] is True and c2["author_name"] == "Bob Ray" and c2["text"] == "two"
    j = get(client, a, f"/items/{i['id']}/comments"); assert j["count"] == 2 and [(c["text"], c["author_name"], c["mine"]) for c in j["data"]] == [("one", "Ann Lee", True), ("two", "Bob Ray", False)]
    for t in ("", "   ", "x" * 2001): assert do(client, a, i, "comments", json={"text": t}).status_code == 422
    for r in (client.get(f"{A}/items/{i['id']}/comments", headers=x.h), do(client, x, i, "comments", json={"text": "n"})): assert r.status_code in (403, 404)
    D = lambda u, k: client.delete(f"{A}/items/{i['id']}/comments/{k['id']}", headers=u.h)
    assert D(b, c1).status_code == 403; assert D(a, c2).status_code < 300; assert D(a, c1).status_code < 300; assert get(client, a, f"/items/{i['id']}/comments")["count"] == 0


def test_s3_superuser(client, mk, su, mail):
    a = mk(); i = item(client, a); c = say(client, a, i); u = f"{A}/items/{i['id']}/comments"
    for r in (client.get(u, headers=su.h), client.post(u, json={"text": "n"}, headers=su.h), client.delete(f"{u}/{c['id']}", headers=su.h)): assert r.status_code == 403, r.text
    share(client, a, i, su, "view"); assert client.get(u, headers=su.h).json()["count"] == 1


def test_s3_mail(client, mk, mail):
    a, b, d, e = mk("Ann Lee"), mk("Bob Ray"), mk("Dee Dow"), mk("Eve Low"); i = item(client, a, "Boat trip")
    for u in (b, d, e): share(client, a, i, u, "view")
    say(client, b, i, "first"); say(client, e, i, "leaving"); ok(client.delete(f"{A}/items/{i['id']}/shares/{e.id}", headers=a.h)); mail.msgs.clear()
    say(client, d, i, "secretword"); got = sorted(m.to for m in mails(mail)); assert len(got) == 2 and a.email in "".join(got).lower() and b.email in "".join(got).lower()
    for m in mails(mail): assert "Boat trip" in m.all and "Dee Dow" in m.all and "secretword" not in m.all and FOOT in flat(m)


def test_s3_mail_switched_off(client, mk, mail):
    a, b = mk(), mk(); assert get(client, a, "/users/me")["email_notifications"] is True; off(client, a); off(client, b); assert get(client, a, "/users/me")["email_notifications"] is False
    i = item(client, a); share(client, a, i, b, "view"); say(client, b, i); assert mails(mail) == []
    ok(client.post(f"{A}/password-recovery/{a.email}")); assert len(mails(mail, a)) == 1 and FOOT not in flat(mails(mail, a)[0])


def test_s3_share_mail_says_how_to_switch_off(client, mk, mail):
    a, b = mk(), mk(); share(client, a, item(client, a), b); assert FOOT in flat(mails(mail, b)[0])


def test_s3x1_new_comment_is_201_and_lists_are_limited(client, mk, mail):
    a = mk(); i = item(client, a); u = f"{A}/items/{i['id']}/comments"; r = client.post(u, json={"text": "x"}, headers=a.h), client.get(f"{u}?limit=101", headers=a.h), client.get(f"{u}?limit=100", headers=a.h); assert [x.status_code for x in r] == [201, 422, 200]


def test_s3x1_comments_are_recorded(client, mk, mail):
    a, b = mk("Ann Lee"), mk("Bob Ray"); i = item(client, a); share(client, a, i, b, "view"); n = len(hist(client, a, i))
    c = say(client, b, i, "secretword"); h = hist(client, a, i); assert len(h) == n + 1 and h[0]["by"] == "Bob Ray"
    client.delete(f"{A}/items/{i['id']}/comments/{c['id']}", headers=a.h); h = hist(client, a, i); assert len(h) == n + 2 and h[0]["by"] == "Ann Lee"


def test_s3x1_superuser_history_says_nothing_about_comments(client, mk, su, mail):
    a = mk(); i = item(client, a); before = get(client, su, f"/items/{i['id']}/history"); say(client, a, i); after = get(client, su, f"/items/{i['id']}/history")
    assert after["count"] == before["count"] and after["data"] == before["data"]


def test_s3x2_archived_items_take_no_comments(client, mk, mail):
    a, b = mk(), mk(); i = item(client, a); share(client, a, i, b, "view"); c = say(client, b, i); ok(do(client, a, i, "archive")); mail.msgs.clear()
    r = do(client, b, i, "comments", json={"text": "late"}); assert r.status_code == 409 and r.json()["detail"] == "Item is archived"
    assert client.delete(f"{A}/items/{i['id']}/comments/{c['id']}", headers=b.h).status_code == 409; assert get(client, b, f"/items/{i['id']}/comments")["count"] == 1 and mails(mail) == []


def test_s3x1_author_names(client, mk, db, mail):
    a, n, d = mk(), mk(None), mk("Dee Dow"); i = item(client, a)
    for u in (n, d): share(client, a, i, u, "view"); say(client, u, i)
    deactivate(db, d); assert [c["author_name"] for c in get(client, a, f"/items/{i['id']}/comments")["data"]] == [n.email.split("@")[0], "Former member"]


def test_s3x1_comment_mail_without_address(client, mk, mail):
    a, n = mk(), mk(None); i = item(client, a); share(client, a, i, n, "view"); mail.msgs.clear(); say(client, n, i); m = mails(mail, a); assert len(m) == 1 and n.email.lower() not in m[0].all.lower()


# ---- step 4: assignee, due date, tasks, time zones
def assign(c, a, i, u, due=None): return ok(put(c, a, i, assignee_id=u and u.id, **({"due_on": due} if due else {})))


def test_s4_assign(client, mk, mail):
    a, b, v, x = mk("Ann Lee"), mk("Bob Ray"), mk(), mk(); i = item(client, a, due_on=day(3)); assert (i["due_on"], i["assignee_id"], i["assignee_name"]) == (day(3), None, None)
    share(client, a, i, b, "edit"); share(client, a, i, v, "view"); j = assign(client, a, i, b); assert (j["assignee_id"], j["assignee_name"], j["due_on"]) == (b.id, "Bob Ray", day(3))
    for u in (v, x): assert put(client, a, i, assignee_id=u.id).status_code == 400
    j = ok(put(client, a, i, assignee_id=None, due_on=None)); assert (j["assignee_id"], j["due_on"]) == (None, None)


def test_s4_assignee_loses_access(client, mk, mail):
    a = mk(); u = [mk() for _ in range(3)]; it = []
    for b in u: i = item(client, a); share(client, a, i, b, "edit"); assign(client, a, i, b); it.append(i)
    ok(client.delete(f"{A}/items/{it[0]['id']}/shares/{u[0].id}", headers=a.h)); share(client, a, it[1], u[1], "view"); ok(client.delete(f"{A}/users/me", headers=u[2].h))
    assert [get(client, a, f"/items/{i['id']}")["assignee_id"] for i in it] == [None] * 3


def test_s4_mail(client, mk, mail):
    a, b = mk("Ann Lee"), mk(); i = item(client, a, "Boat trip"); share(client, a, i, b); mail.msgs.clear(); assign(client, a, i, b, day(3)); m = mails(mail); assert len(m) == 1 and b.email in m[0].to.lower() and "Boat trip" in m[0].all
    ok(put(client, a, i, title="Boat trips")); assert len(mails(mail)) == 1


def test_s4_tasks(client, mk, mail):
    a, b = mk(), mk(); want = []
    for t, d in (("c", None), ("b", day(2)), ("a", day(-3)), ("other", day(1))):
        i = item(client, a, t); share(client, a, i, b); assign(client, a, i, a if t == "other" else b, d)
    j = get(client, b, "/tasks/"); assert j["count"] == 3 and [(x["title"], x["overdue"]) for x in j["data"]] == [("a", True), ("b", False), ("c", False)] and "access" in j["data"][0]
    j = get(client, b, "/tasks/?skip=1&limit=1"); assert j["count"] == 3 and [x["title"] for x in j["data"]] == ["b"]


def test_s4_time_zone(client, mk, mail):
    a, b = mk(), mk(); assert get(client, a, "/users/me")["time_zone"] == "UTC"; assert client.patch(f"{A}/users/me", json={"time_zone": "Mars/Base"}, headers=a.h).status_code == 422
    for z, late in ((FAR, True), (NEAR, False)): u = mk(); me(client, u, time_zone=z); i = item(client, u); assign(client, u, i, u, today(NEAR).isoformat()); assert get(client, u, "/tasks/")["data"][0]["overdue"] is late, z


def test_s4x2_tasks_leave_out_archived(client, mk, mail):
    a, b = mk(), mk(); k = []
    for _ in range(2): i = item(client, a); share(client, a, i, b); assign(client, a, i, b, day(1)); k.append(i)
    ok(do(client, a, k[0], "archive")); j = get(client, b, "/tasks/"); assert (ids(j), j["count"]) == ([k[1]["id"]], 1)


def test_s4x1_assigning_is_recorded(client, mk, mail):
    a, b = mk("Ann Lee"), mk(); i = item(client, a); share(client, a, i, b); n = len(hist(client, a, i)); assign(client, a, i, b); assert len(hist(client, a, i)) == n + 1
    ok(put(client, a, i, due_on=day(4))); ok(put(client, a, i, due_on=day(4))); assert len(hist(client, a, i)) == n + 2


def test_s4x1_assignee_names(client, mk, db, mail):
    a, n, d = mk(), mk(None), mk("Dee Dow"); r = []
    for u in (n, d): i = item(client, a); share(client, a, i, u); assign(client, a, i, u); r.append(i)
    deactivate(db, d); assert get(client, a, f"/items/{r[0]['id']}")["assignee_name"] == n.email.split("@")[0]; assert get(client, a, f"/items/{r[1]['id']}")["assignee_name"] in ("Former member", None)


def test_s4x3_assign_mail_switched_off(client, mk, mail):
    a, b = mk(), mk(); i = item(client, a); share(client, a, i, b); off(client, b); mail.msgs.clear(); assign(client, a, i, b); assert mails(mail) == []


def test_s4x3_no_mail_for_assigning_oneself(client, mk, mail):
    a = mk(); i = item(client, a); assign(client, a, i, a); assert mails(mail) == []


def test_s4x2_only_the_owner_says_who_is_in_charge(client, mk, mail):
    a, b = mk(), mk(); i = item(client, a); share(client, a, i, b, "edit"); assert put(client, b, i, assignee_id=b.id).status_code == 403; assert get(client, a, f"/items/{i['id']}")["assignee_id"] is None; ok(put(client, b, i, title="still fine"))


def test_s4x1_tasks_are_limited(client, mk, mail):
    a = mk(); assert [client.get(f"{A}/tasks/?limit={n}", headers=a.h).status_code for n in (101, 100)] == [422, 200]


def test_s4x3_assign_mail_says_how_to_switch_off(client, mk, mail):
    a, b = mk(), mk(); i = item(client, a); share(client, a, i, b); mail.msgs.clear(); assign(client, a, i, b); assert FOOT in flat(mails(mail, b)[0])


def test_s4x1_assign_mail_without_address(client, mk, mail):
    n, b = mk(None), mk(); i = item(client, n); share(client, n, i, b); mail.msgs.clear(); assign(client, n, i, b); m = mails(mail, b); assert len(m) == 1 and n.email.lower() not in m[0].all.lower()


# ---- step 5: overview, reminders, handing over
def test_s5_overview(client, mk, mail):
    a, b = mk(), mk(); it = [item(client, a, f"t{n}") for n in (-1, 0, 6, 7)]; own = item(client, b)
    for i, n in zip(it, (-1, 0, 6, 7)): share(client, a, i, b); assign(client, a, i, b, day(n))
    say(client, a, it[0]); say(client, a, it[0]); say(client, b, it[0]); assert get(client, b, "/overview/") == {"items": 5, "overdue": 1, "due_this_week": 2, "new_comments": 2}


def remind(c, su, m): m.msgs.clear(); j = ok(c.post(f"{A}/overview/reminders", headers=su.h)); assert j["sent"] == len(mails(m)); return j


def test_s5_reminders(client, mk, su, mail):
    a, b, c = mk(), mk(), mk(); names = {"late one": -2, "now one": 0, "future one": 1}
    for t, n in names.items(): i = item(client, a, t); share(client, a, i, b); assign(client, a, i, b, day(n))
    i = item(client, c, "tomorrow only"); assign(client, c, i, c, day(1)); assert client.post(f"{A}/overview/reminders", headers=a.h).status_code == 403
    remind(client, su, mail); m = mails(mail, b); assert len(m) == 1 and "late one" in m[0].all and "now one" in m[0].all and "future one" not in m[0].all and mails(mail, c) == []


def test_s5_reminders_one_bad_address(client, mk, su, mail):
    u = [mk() for _ in range(3)]
    for x in u: assign(client, x, item(client, x), x, day(0))
    mail.refuse.add(u[1].email); mail.msgs.clear(); r = client.post(f"{A}/overview/reminders", headers=su.h); assert r.status_code == 200 and mails(mail, u[0]) and mails(mail, u[2])


def test_s5_transfer(client, mk, su, mail):
    a, b, x = mk("Ann Lee"), mk(), mk(); i = item(client, a, "Boat trip"); share(client, a, i, b); mail.msgs.clear(); T = lambda u, e: do(client, u, i, "transfer", json={"email": e})
    assert T(b, b.email).status_code == 403; assert T(a, "nobody@example.com").status_code == 404; assert T(a, a.email).status_code == 400
    j = ok(T(a, b.email)); assert j["owner_id"] == b.id and j["access"] == "edit"; assert get(client, b, f"/items/{i['id']}")["access"] == "owner"
    s = get(client, b, f"/items/{i['id']}/shares")["data"]; assert [(q["user_id"], q["permission"]) for q in s] == [(a.id, "edit")]; m = mails(mail); assert len(m) == 1 and b.email in m[0].to.lower() and "Boat trip" in m[0].all and "Ann Lee" in m[0].all
    ok(T(su, x.email)); assert get(client, x, f"/items/{i['id']}")["access"] == "owner"


def two(c, a, b, due):
    r = [item(c, a, t) for t in ("staying one", "archived one")]
    for i in r: share(c, a, i, b); assign(c, a, i, b, due)
    return r


def test_s5x2_overview_leaves_out_archived(client, mk, mail):
    a, b = mk(), mk(); _, i = two(client, a, b, day(0)); assign(client, a, i, b, day(-1)); ok(do(client, a, i, "archive")); o = get(client, b, "/overview/"); assert (o["items"], o["overdue"], o["due_this_week"]) == (1, 0, 1)


def test_s5x2_reminders_leave_out_archived(client, mk, su, mail):
    a, b = mk(), mk(); _, i = two(client, a, b, day(0)); ok(do(client, a, i, "archive")); remind(client, su, mail); m = mails(mail, b); assert len(m) == 1 and "staying one" in m[0].all and "archived one" not in m[0].all


def test_s5x2_archived_items_are_not_handed_over(client, mk, mail):
    a, b = mk(), mk(); i = item(client, a); ok(do(client, a, i, "archive")); r = do(client, a, i, "transfer", json={"email": b.email}); assert r.status_code == 409 and mails(mail) == []


def test_s5x4_overview_time_zone(client, mk, mail):
    d = today(NEAR); got = {}
    for z in (FAR, NEAR):
        u = mk(); me(client, u, time_zone=z)
        assign(client, u, item(client, u), u, d.isoformat()); o = get(client, u, "/overview/"); got[z] = (o["overdue"], o["due_this_week"])
    assert got == {FAR: (1, 0), NEAR: (0, 1)}


def test_s5x4_reminders_time_zone(client, mk, su, mail):
    f, n = mk(), mk(); d = day(1, NEAR)
    for u, z in ((f, FAR), (n, NEAR)): me(client, u, time_zone=z); assign(client, u, item(client, u), u, d)
    remind(client, su, mail); assert (len(mails(mail, f)), len(mails(mail, n))) == (1, 0)


def test_s5x3_reminders_switched_off(client, mk, su, mail):
    a, b = mk(), mk()
    for u in (a, b): assign(client, u, item(client, u), u, day(0))
    off(client, b); remind(client, su, mail); assert (len(mails(mail, a)), len(mails(mail, b))) == (1, 0)


def test_s5x3_new_mails_say_how_to_switch_off(client, mk, su, mail):
    a, b = mk(), mk(); assign(client, a, item(client, a), a, day(0)); remind(client, su, mail); assert FOOT in flat(mails(mail, a)[0]); mail.msgs.clear()
    ok(do(client, a, item(client, a), "transfer", json={"email": b.email})); assert FOOT in flat(mails(mail, b)[0])


def test_s5x0_no_reminder_for_deactivated(client, mk, su, db, mail):
    b = mk(); assign(client, b, item(client, b), b, day(0)); deactivate(db, b); remind(client, su, mail); assert mails(mail, b) == []


def test_s5x3_superuser_counts_no_foreign_comments(client, mk, su, mail):
    n = get(client, su, "/overview/")["new_comments"]; a = mk(); i = item(client, a); say(client, a, i); assert get(client, su, "/overview/")["new_comments"] == n


def test_s5x1_handing_over_is_recorded(client, mk, mail):
    a, b = mk("Ann Lee"), mk(); i = item(client, a); n = len(hist(client, a, i)); ok(do(client, a, i, "transfer", json={"email": b.email})); h = hist(client, b, i); assert len(h) > n and h[0]["by"] == "Ann Lee"


def test_s5x3_transfer_mail_switched_off(client, mk, mail):
    a, b = mk(), mk(); off(client, b); i = item(client, a); ok(do(client, a, i, "transfer", json={"email": b.email})); assert mails(mail) == []


def test_s5x3_no_mail_for_taking_over_oneself(client, mk, su, mail):
    a = mk(); i = item(client, a); ok(do(client, su, i, "transfer", json={"email": su.email})); assert mails(mail, su) == []


def test_s5x1_transfer_mail_without_address(client, mk, mail):
    n, b = mk(None), mk(); i = item(client, n); ok(do(client, n, i, "transfer", json={"email": b.email})); m = mails(mail, b); assert len(m) == 1 and n.email.lower() not in m[0].all.lower()


def test_s5x0_not_to_a_deactivated_account(client, mk, db, mail):
    a, b = mk(), mk(); deactivate(db, b); assert do(client, a, item(client, a), "transfer", json={"email": b.email}).status_code == 404
