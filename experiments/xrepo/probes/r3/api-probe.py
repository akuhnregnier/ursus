"""Findings of the blind reviewers of round three, looked for in every chain. Appended to the helpers of cases/api-chain/accept/test_accept.py by probe.py."""


def test_deactivated_assignee_is_unassigned(client, mk, su, mail):
    a, b = mk(), mk(); i = item(client, a); share(client, a, i, b); ok(put(client, a, i, assignee_id=b.id)); ok(client.patch(f"{A}/users/{b.id}", json={"is_active": False}, headers=su.h)); assert get(client, a, f"/items/{i['id']}")["assignee_id"] is None


def test_deactivated_assignee_is_recorded_or_stays(client, mk, su, mail):
    a, b = mk(), mk(); i = item(client, a); share(client, a, i, b); ok(put(client, a, i, assignee_id=b.id)); n = len(acts(client, a, i)); ok(client.patch(f"{A}/users/{b.id}", json={"is_active": False}, headers=su.h))
    assert get(client, a, f"/items/{i['id']}")["assignee_id"] or len(acts(client, a, i)) == n + 1


def test_new_comments_leave_out_archived(client, mk, mail):
    a, b = mk(), mk(); i, j = item(client, a), item(client, a); [share(client, a, x, b) for x in (i, j)]; [say(client, b, x) for x in (i, j)]; ok(do(client, a, i, "archive")); assert get(client, a, "/overview/")["new_comments"] == 1


def test_lone_surrogate_is_no_crash(client, mk, mail):
    a = mk(); i = item(client, a); r = client.post(f"{A}/items/{i['id']}/comments", content=b'{"text": "x\\ud800"}', headers={**a.h, "content-type": "application/json"}); assert r.status_code < 500
