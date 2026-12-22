# 1 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/api-medium-change; cat request.md requirements.json; ls -R accept; R=$XWORK/runs/r2/api-medium-change/one/1; find $R | head -80; cat $R/checks.json | head -150
````
<details><summary>result, 15791 chars</summary>

````
# Sharing becomes an invitation

People complain that items of others appear in their list without being asked. From now on, sharing an item is an invitation, and it takes effect only when the invited person accepts.

- The owner shares as today with `POST /items/{id}/shares` (`email`, `permission`). The answer and the entries of `GET /items/{id}/shares` say in `status` whether the share is `pending` or `accepted`, and in `expires_at` until when a pending one can be accepted (`null` once accepted).
- The invited person sees their open invitations with `GET /invitations/`: `data` and `count`, each entry with `item_id`, `item_title`, `permission`, `invited_by` (the email of whoever shared it) and `expires_at`. They answer with `POST /invitations/{item_id}/accept` or `POST /invitations/{item_id}/decline`, both 200. If there is no open invitation for them: 404.
- Until they accept, they have no access whatsoever: the item is in none of their lists and they can neither read nor change it.
- An invitation lapses after 14 days. A lapsed one is treated as if it had never been sent: it can't be accepted, and the owner can invite the same person again, with a new 14 days. The same after a decline.
- The owner can withdraw an invitation the same way they end a share.
- The email now says that it is an invitation and until when it can be accepted. One email per invitation.
- Everything that is shared today stays shared, nobody has to accept anything afterwards.

Changing the permission of an accepted share works as today and needs no new consent.
{
  "R1": "POST shares creates a pending invitation: status, expires_at 14 days ahead; the owner's list shows both",
  "R2": "GET /invitations/ lists only the caller's open invitations with item_id, item_title, permission, invited_by, expires_at, and count",
  "R3": "No access of any kind while pending: read, update, delete, scope=shared, scope=all",
  "R4": "Accept gives access with the invited permission; status accepted, expires_at null; invitation gone from the list",
  "R5": "Decline removes it; 404 for a second answer, for a stranger and for an unknown item; can be invited again",
  "R6": "Lapsed after 14 days: not listed, not acceptable (404), can be invited again with a new date",
  "R7": "The owner can withdraw a pending invitation with DELETE shares",
  "R8": "One mail per invitation, says invitation and the date; mail trouble never fails sharing",
  "R9": "Existing shares are accepted after the migration; the migra
... [13291 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/one/1/w; git status --short; git log --stat --format='--- %h %an %s%n%b' | head -150
````
<details><summary>result, 9258 chars</summary>

````
--- 1ca4d55 Dev Make sharing an invitation that the recipient accepts
Sharing now creates a pending invitation that lapses after 14 days.
It gives no access until the invited person accepts it under
/invitations. Existing shares stay accepted. The email says it is an
invitation and until when it can be accepted.

The frontend and its generated client are unchanged (POL-BACKEND).

Open decisions:
- Answering without an open invitation, also for an unknown item: 404 `Invitation not found`; alternative `Item not found` for unknown items (DOM-ACCESS, INVITE-04)
- Accept and decline return a Message; alternative: the share or the item (INVITE-02, INVITE-03)
- Sharing again while pending changes the permission only, keeping expiry and inviter, no email; alternative: restart the 14 days and email again (MANAGE-02)
- A pending invitee cannot DELETE their own share (403) and uses decline; alternative: allow it as a decline (MANAGE-06)
- invited_by falls back to the owner's email if the inviter's account was deleted; alternative: drop the invitation (INVITE-01, DM-SHARE)
- GET /invitations/ pages with skip/limit, newest first (INVITE-01)
- Lapsed rows are kept and filtered out; alternative: a cleanup job (DEC-INVITE)
- Downgrading the migration deletes unaccepted invitations; alternative: keep them as shares (DATA-03)
- Email subject "... invited you to ..." and date in UTC; the link stays the dashboard (MAIL-01)


 ...251e1d11_add_invitation_columns_to_itemshare.py |  45 ++
 backend/app/api/main.py                            |  11 +-
 backend/app/api/routes/invitations.py              |  87 ++++
 backend/app/api/routes/item_shares.py              |  76 ++--
 backend/app/api/routes/items.py                    |   1 +
 backend/app/crud.py                                | 118 ++++--
 backend/app/email-templates/item_shared.html       |   2 +-
 backend/app/models.py                              |  27 ++
 backend/app/utils.py                               |   7 +-
 backend/tests/api/routes/test_invitations.py       | 451 +++++++++++++++++++++
 backend/tests/api/routes/test_item_shares.py       |  27 +-
 backend/tests/scripts/test_invitation_migration.py |  65 +++
 packages/react-email/emails/item_shared.tsx        |  18 +-
 specgraph/graph.json                               |  50 +++
 specgraph/nodes/behaviors/DATA-02.json             |   3 +-
 specgraph/nodes/behaviors/DATA-03.json             |  22 +
 specgrap
... [6758 more characters]
````
</details>

**3. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/one/1/w; git diff HEAD~1 -- backend/app packages | grep -v item_shared.html
````
<details><summary>result, 2354 chars</summary>

````
<persisted-output>
Output too large (37.4KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-one-1/baefe1d5-8f4c-4185-aef6-3ce03d286b57/tool-results/b33zpy2v5.txt

Preview (first 2KB):
diff --git a/backend/app/alembic/versions/4fe8251e1d11_add_invitation_columns_to_itemshare.py b/backend/app/alembic/versions/4fe8251e1d11_add_invitation_columns_to_itemshare.py
new file mode 100644
index 0000000..4c6c966
--- /dev/null
+++ b/backend/app/alembic/versions/4fe8251e1d11_add_invitation_columns_to_itemshare.py
@@ -0,0 +1,45 @@
+"""Add invitation columns to itemshare
+
+Revision ID: 4fe8251e1d11
+Revises: c7da77eb8a43
+Create Date: 2026-12-22 15:54:10.794911
+
+"""
+from alembic import op
+import sqlalchemy as sa
+
+
+# revision identifiers, used by Alembic.
+revision = '4fe8251e1d11'
+down_revision = 'c7da77eb8a43'
+branch_labels = None
+depends_on = None
+
+
+def upgrade():
+    # Existing rows keep expires_at NULL, which means accepted
+    op.add_column(
+        "itemshare",
+        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=True),
+    )
+    op.add_column("itemshare", sa.Column("invited_by_id", sa.Uuid(), nullable=True))
+    op.create_index(
+        op.f("ix_itemshare_invited_by_id"), "itemshare", ["invited_by_id"]
+    )
+    op.create_foreign_key(
+        "itemshare_invited_by_id_fkey",
+        "itemshare",
+        "user",
+        ["invited_by_id"],
+        ["id"],
+        ondelete="SET NULL",
+    )
+
+
+def downgrade():
+    # Without expires_at every row is a share: unaccepted ones must not survive
+    op.execute("DELETE FROM itemshare WHERE expires_at IS NOT NULL")
+    op.drop_constraint("itemshare_invited_by_id_fkey", "itemshare", type_="foreignkey")
+    op.drop_index(op.f("ix_itemshare_invited_by_id"), table_name="itemshare")
+    op.drop_column("itemshare", "invited_by_id")
+    op.drop_column("itemshare", "expires_at")
diff --git a/backend/app/api/main.py b/backend/app/api/main.py
index 79b468f..868cb83 100644
--- a/backend/app/api/main.py
+++ b/backend/app/api/main.py
@@ -1,6 +1,14 @@
 from fastapi import APIRouter
 
-from app.api.routes import item_shares, items, login, private, users, utils
...
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/api-medium-change/one/1
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/one/1/w; cat specgraph/graph.json | head -80; for f in specgraph/nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2354 chars</summary>

````
<persisted-output>
Output too large (40.7KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-one-1/baefe1d5-8f4c-4185-aef6-3ce03d286b57/tool-results/b27lpynu7.txt

Preview (first 2KB):
{
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "SHARE",
      "path": "nodes/features/SHARE.json",
      "expectedType": "feature"
    },
    {
      "id": "SHARE-DATA",
      "path": "nodes/features/SHARE-DATA.json",
      "expectedType": "feature"
    },
    {
      "id": "SHARE-ITEMS",
      "path": "nodes/features/SHARE-ITEMS.json",
      "expectedType": "feature"
    },
    {
      "id": "SHARE-MANAGE",
      "path": "nodes/features/SHARE-MANAGE.json",
      "expectedType": "feature"
    },
    {
      "id": "SHARE-MAIL",
      "path": "nodes/features/SHARE-MAIL.json",
      "expectedType": "feature"
    },
    {
      "id": "POL-BACKEND",
      "path": "nodes/policies/POL-BACKEND.json",
      "expectedType": "policy"
    },
    {
      "id": "DOM-ACCESS",
      "path": "nodes/domain/DOM-ACCESS.json",
      "expectedType": "domain"
    },
    {
      "id": "DEC-ACCESS",
      "path": "nodes/decisions/DEC-ACCESS.json",
      "expectedType": "decision"
    },
    {
      "id": "DM-SHARE",
      "path": "nodes/data-models/DM-SHARE.json",
      "expectedType": "data_model"
    },
    {
      "id": "DATA-01",
      "path": "nodes/behaviors/DATA-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "DATA-02",
      "path": "nodes/behaviors/DATA-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-01",
      "path": "nodes/behaviors/ITEM-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-02",
      "path": "nodes/behaviors/ITEM-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-03",
      "path": "nodes/behaviors/ITEM-03.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-04",
      "path": "nodes/behaviors/ITEM-04.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-05",
=== specgraph/nodes/behaviors/DATA-01.json
{
  "id": "DATA-01",
  "type": "behavior",
  "title": "Migration adds the share table and is reversible",
...
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/api-medium-change/one/1
````
</details>

**5. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/one/1; cat build/prompt.md skill/prompt.md; cat build/worklog.md; cat build/ursus-calls.jsonl | cut -c1-600
````
<details><summary>result, 18647 chars</summary>

````
You are a developer on the project in the current directory. The product owner wrote the request below. Carry it out.

- The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Code and graph belong together: when you are done, both describe the new state. Work the way the project requires: the skills are in `.claude/skills/` (`ursus-author`, `ursus-implement` and others; read the ones you need first), their docs in /opt/ursus/docs.
- Follow the repository's own conventions. Write tests.
- Nobody can answer questions. Where something is open, decide.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever a tool, its docs, the graph or the repository gets in your way, or you had to guess, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: dependencies are installed and the project's virtual environment is on PATH. PostgreSQL is running with a database of your own, already set in DATABASE_URL and migrated to the current head. In `backend/`, `pytest`, `mypy app`, `ruff` and `alembic` work directly. Docker is not available.

End with a short summary: what you built, what you decided for the owner, which checks you ran with their results.

THE REQUEST:

# Sharing becomes an invitation

People complain that items of others appear in their list without being asked. From now on, sharing an item is an invitation, and it takes effect only when the invited person accepts.

- The owner shares as today with `POST /items/{id}/shares` (`email`, `permission`). The answer and the entries of `GET /items/{id}/shares` say in `status` whether the share is `pending` or `accepted`, and in `expires_at` until when a pending one can be accepted (`null` once accepted).
- The invited person sees their open invitations with `GET /invitations/`: `data` and `count`, each entry with `item_id`, `item_title`, `permission`, `invited_by` (the email of whoever shared it) and `expires_at`. They answer with `POST /invitations/{item_id}/accept` or `POST /invitations/{item_id}/decline`, both 200. If there is no open invitation for them: 404.
- Until they accept, they have no access whatsoever: the item is in n
... [16147 more characters]
````
</details>

**6. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/one/1; cat skill/worklog.md; cat skill/result.json | head -c 9000; echo; cat skill/ursus-calls.jsonl | cut -c1-600; ls build/briefs briefs 2>/dev/null
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
- [minor] Mutation check of the "lapsed invitation is revived" line: set_item_share retries in a loop, so the mutant hung instead of failing and my 300 s timeout aborted the script. The skill says a timeout does not count but gives no hint for loops/retry code. Wanted: advice to run mutants with a per-test timeout. Used a different mutant.
- [minor] `ursus context` on all 26 touched nodes prints ~30 KB with no option for only titles/expectations; I read expectations with a small script over the JSON instead.
- [minor] Skill step 3 judges each node's verification alone; it does not say whether a property that another node's verification catches still counts as "breaking unnoticed" (step 5 verdict). Here every surviving mutant was caught elsewhere. Reported them as weak-verification, said so, and did not rest the verdict on them.
- [minor] Skill step 2 `affected` on a constrainer (DOM-ACCESS, DOM-INVITE, DEC-INVITE, POL-BACKEND) lists almost the whole graph (about 30 rows each), so "each listed node must have been reviewed" means rereading everything; no way to see which of them the change already edited. Compared by hand with the graph diff.
- [minor] Skill/docs mutation check assumes a source line change; for a migration it also needs a database downgrade/upgrade around the mutant, which is not mentioned. Scripted it.
{
 "outcome": "success",
 "is_error": false,
 "turns": 27,
 "tool_calls": 26,
 "minutes": 18.5,
 "cost_usd": 0.67,
 "final": "## Verdict: **incoherent**\n\nThe code does what the new invitation nodes say; I found no code defect. The problem is in the graph: some older nodes weren't updated and now contradict the new rules, and several verifications miss properties their own node states.\n\n**Scope:** one commit (`1ca4d55`) after `776b42e`, covering 26 changed or new nodes plus the nodes that depend on them or are bound by them.\n\n| # | Node | Kind | Where | Evidence |\n|---|---|---|---|---|\n| 1 | ITEM-01, ITEM-02 | `stale-node` / `unreviewed-affected` | `specgraph/nodes/behaviors/ITEM-01.json:5`, `ITEM-02.json:5` | They say anyone \"holding a view or edit share\" can read (ITEM-01) or change (ITEM-02, edit) the item. DOM-INVITE says a pending invitation is also a share and gives no access. `test_unaccepted_invitation_gives_no_access` shows a pending or lapsed edit share gets 403. Both are listed by `ursus affected DM-SHARE` but weren't updated. They should say \"accepted share\", as ITEM-06, ITEM-07 and MANAGE-06 now do. |\n| 2 
... [7539 more characters]
````
</details>

**7. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/one/1/w; git diff HEAD~1 -- backend/app/api backend/app/crud.py backend/app/models.py backend/app/utils.py packages
````
<details><summary>result, 21264 chars</summary>

````
diff --git a/backend/app/api/main.py b/backend/app/api/main.py
index 79b468f..868cb83 100644
--- a/backend/app/api/main.py
+++ b/backend/app/api/main.py
@@ -1,6 +1,14 @@
 from fastapi import APIRouter
 
-from app.api.routes import item_shares, items, login, private, users, utils
+from app.api.routes import (
+    invitations,
+    item_shares,
+    items,
+    login,
+    private,
+    users,
+    utils,
+)
 from app.core.config import settings
 
 api_router = APIRouter()
@@ -9,6 +17,7 @@ api_router.include_router(users.router)
 api_router.include_router(utils.router)
 api_router.include_router(items.router)
 api_router.include_router(item_shares.router)
+api_router.include_router(invitations.router)
 
 
 if settings.FASTAPI_ENV == "development":
diff --git a/backend/app/api/routes/invitations.py b/backend/app/api/routes/invitations.py
new file mode 100644
index 0000000..1fc0282
--- /dev/null
+++ b/backend/app/api/routes/invitations.py
@@ -0,0 +1,87 @@
+import uuid
+from typing import Any
+
+from fastapi import APIRouter, HTTPException
+from sqlalchemy.orm import aliased
+from sqlmodel import col, func, select
+
+from app import crud
+from app.api.deps import CurrentUser, SessionDep
+from app.models import (
+    InvitationPublic,
+    InvitationsPublic,
+    Item,
+    ItemShare,
+    Message,
+    User,
+    get_datetime_utc,
+)
+
+router = APIRouter(prefix="/invitations", tags=["invitations"])
+
+
+@router.get("/", response_model=InvitationsPublic)
+def read_invitations(
+    session: SessionDep,
+    current_user: CurrentUser,
+    skip: int = 0,
+    limit: int = 100,
+) -> Any:
+    """
+    Retrieve your open invitations.
+    """
+    filters = (
+        col(ItemShare.user_id) == current_user.id,
+        col(ItemShare.expires_at) > get_datetime_utc(),
+    )
+    count_statement = select(func.count()).select_from(ItemShare).where(*filters)
+    count = session.exec(count_statement).one()
+    inviter = aliased(User)
+    owner = aliased(User)
+    # Should the inviter's account be gone, the item's owner stands in
+    invited_by = func.coalesce(col(inviter.email), col(owner.email))
+    statement = (
+        select(ItemShare, col(Item.title), invited_by)
+        .join(Item, col(Item.id) == col(ItemShare.item_id))
+        .join(owner, col(owner.id) == col(Item.owner_id))
+        .outerjoin(inviter, col(inviter.id) == col(ItemShare.invited_by_id))
+        .where(*filters)
+        .order_by(col(ItemShare.created_at).desc(), col(ItemShare.item_
... [18764 more characters]
````
</details>

**8. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/one/1/w/specgraph/nodes; python3 -I - <<'E'
import json,glob
for f in sorted(glob.glob('*/*.json')):
    d=json.load(open(f));d.pop('type')
    v=d.pop('verification',None)
    print(json.dumps(d,ensure_ascii=False))
    if v:
        for x in v: print("   V:",x.get('command','')[:400],"| asserts:",x.get('asserts'), {k:x[k] for k in x if k not in('command','asserts')})
E
````
<details><summary>result, 2345 chars</summary>

````
<persisted-output>
Output too large (32.4KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-one-1/baefe1d5-8f4c-4185-aef6-3ce03d286b57/tool-results/b28joeozg.txt

Preview (first 2KB):
{"id": "DATA-01", "title": "Migration adds the share table and is reversible", "expectation": "When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.", "constraints": ["One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.", "The migration only creates and drops itemshare; existing tables and rows are not altered."], "links": {"depends_on": ["DM-SHARE"]}}
   V: cd backend && alembic upgrade head && python -c "import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')" && alembic downgrade fe56fa70289e && python -c "import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')" && alembic upgrade head && alembic check | asserts: None {}
{"id": "DATA-02", "title": "Shares disappear with the item or either account", "expectation": "When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.", "constraints": ["Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.", "Deactivating an account (is_active=false) removes nothing.", "Deleting the account that sent an invitation (a superuser who is neither owner nor recipient) removes no share."], "links": {"depends_on": ["DM-SHARE"]}}
   V: cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api/routes/test_items_sharing.py::test_shares_removed_with_recipient_account | asserts: ['each deletes through the API (users: both /users/me and /users/{id} across the two account tests), gets 200 and finds no ItemShare rows', 'recipient test also finds the item still there'] {}
...
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/api-medium-change/one/1
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-one-1/baefe1d5-8f4c-4185-aef6-3ce03d286b57/tool-results/b28joeozg.txt"
}
````
<details><summary>result, 33408 chars</summary>

````
1	{"id": "DATA-01", "title": "Migration adds the share table and is reversible", "expectation": "When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.", "constraints": ["One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.", "The migration only creates and drops itemshare; existing tables and rows are not altered."], "links": {"depends_on": ["DM-SHARE"]}}
2	   V: cd backend && alembic upgrade head && python -c "import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')" && alembic downgrade fe56fa70289e && python -c "import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')" && alembic upgrade head && alembic check | asserts: None {}
3	{"id": "DATA-02", "title": "Shares disappear with the item or either account", "expectation": "When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.", "constraints": ["Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.", "Deactivating an account (is_active=false) removes nothing.", "Deleting the account that sent an invitation (a superuser who is neither owner nor recipient) removes no share."], "links": {"depends_on": ["DM-SHARE"]}}
4	   V: cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api/routes/test_items_sharing.py::test_shares_removed_with_recipient_account | asserts: ['each deletes through the API (users: both /users/me and /users/{id} across the two account tests), gets 200 and finds no ItemShare rows', 'recipient test also finds the item still there'] {}
5	{"$schema": "https://ursus.invalid/schemas/node.schema.json", "id": "DATA-03", "title": "Upgrading keeps existing shares accepted", "expectation": "When a database holding shares is upgraded to invitations, every share stays in force with nothing to accept; downgrading removes unaccepted invitations so that they do not become shares.", "links": {"depends_on": ["DM-SHARE"]}}
6	   V: cd backend && pytest tests/scripts/test_invitation_migration.py | asserts: ['a row from before the upgrade has expires_at null', 'd
... [30908 more characters]
````
</details>

**10. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/one/1/w; ls -a .claude/skills specgraph; sed -n '1,200p' .claude/skills/ursus-coherence/SKILL.md; grep -rn "shared\b\|invit" README.md backend/README.md | head
````
<details><summary>result, 4215 chars</summary>

````
.claude/skills:
.
..
fastapi
library-skills
sqlmodel
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

specgraph:
.
..
graph.json
nodes
---
name: ursus-coherence
description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
---

# Is the change coherent with the spec?

Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Report only: commit nothing. Change code for a check in a temporary copy or restore it at once.

1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, ids in commit messages and changed tests, and nodes whose `verification` runs a changed test. The rules and contracts that `context` shows for them are in scope too when the change carries them out. With no node at all, say so: a behaviour change with no node is a finding.
2. **Context.** `ursus context ID...` with all touched nodes; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding. For a node the change removes or renames, run `affected` in a checkout of the base, and search the graph and the repository for the old id.
3. **Judge**, per touched node and for the diff as a whole:
    - `contradicts-node`: the code does not do what a node says. Fix the code.
    - `stale-node`: the code is right and the node no longer says so, or two nodes contradict each other. Fix the graph.
    - `unrecorded-decision`: a choice others can notice stands only in the commit message or the code.
    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
    - `code-beyond-spec`: the code does more than the nodes allow.
    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (docs `minimalism.md#2-executable-verification`). Judge each touched node's verification by reading what it runs against the code (every entry of `asserts` needs a test that covers it) and, for a node the code change claims to implement, by the before/after check: with the source files reverted to the base of the range and the new tests kept, the verificatio
... [1715 more characters]
````
</details>

**11. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/one/1; head -c 14000 build/transcript.md; wc -c */transcript.md; cat skill/result.json | tail -c 6500
````
<details><summary>result, 18229 chars</summary>

````
# 1 / build


**1. Bash** 
````
git status && git log --oneline | head -8 && ls -a . specgraph specgraph/nodes .claude/skills /work/handoff && cat CLAUDE.md AGENTS.md 2>/dev/null; ursus --help
````
<details><summary>result, 2652 chars</summary>

````
On branch main
nothing to commit, working tree clean
776b42e Initial commit
.:
.
..
.agents
.claude
.dockerignore
.env
.fastapicloudignore
.git
.gitattributes
.github
.gitignore
.pre-commit-config.yaml
.python-version
.venv
.vscode
CONTRIBUTING.md
LICENSE
README.md
backend
bun.lock
compose.deploy.yml
compose.override.yml
compose.yml
deployment-docker-compose.md
deployment.md
development.md
frontend
hooks
img
package.json
packages
pyproject.toml
release-notes.md
scripts
specgraph
uv.lock

.claude/skills:
.
..
fastapi
library-skills
sqlmodel
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

/work/handoff:
.
..

specgraph:
.
..
graph.json
nodes

specgraph/nodes:
.
..
behaviors
data-models
decisions
domain
features
policies
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
  init      Start a graph in specgraph/ (under `-g`, default the current directory) with its first feature
  context   What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, what implements it, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  remove    Delete a node and its place in groups. Refuses while other nodes link to it
  rename    Give a node another id, in its file, the index and every link and pin
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting
... [15729 more characters]
````
</details>

**12. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/one/1/w; grep -n "subject\b\|split()" backend/app/utils.py; grep -n -B2 -A3 "created_at\|class DateTime" backend/app/models.py | head -30; grep -n -A8 "is_own_share =" backend/app/api/routes/item_shares.py; grep -n "def test_" backend/tests/api/routes/test_invitations.py backend/tests/scripts/test_invitation_migration.py backend/tests/api/routes/test_item_shares.py; export XWORK=$XWORK; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-medium-change/one/1 'cd backend && pytest -q 2>&1 | tail -3; ursus check --strict; ursus lint; git status --short'
````

**13. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/one/1/w/backend; cat tests/api/routes/test_invitations.py tests/scripts/test_invitation_migration.py; grep -n -A40 "def test_invitation_email_sent_once\|def test_share_email_escapes" tests/api/routes/test_item_shares.py
````
<details><summary>result, 5887 chars</summary>

````
23:    subject: str
38:    subject: str = "",
44:        subject=subject,
63:    subject = f"{project_name} - Test email"
68:    return EmailData(html_content=html_content, subject=subject)
73:    subject = f"{project_name} - Password recovery for user {email}"
85:    return EmailData(html_content=html_content, subject=subject)
92:    subject = f"{project_name} - New account for user {username}"
103:    return EmailData(html_content=html_content, subject=subject)
110:    subject = f'{project_name} - {shared_by} invited you to "{item_title}"'
125:    # A subject is a single header line
126:    return EmailData(html_content=html_content, subject=" ".join(subject.split()))
53-    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
54-    hashed_password: str
55:    created_at: datetime | None = Field(default_factory=get_datetime_utc)
56-    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
57-
58-
--
60-class UserPublic(UserBase):
61-    id: uuid.UUID
62:    created_at: datetime | None = None
63-
64-
65-class UsersPublic(SQLModel):
--
88-class Item(ItemBase, table=True):
89-    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
90:    created_at: datetime | None = Field(default_factory=get_datetime_utc)
91-    owner_id: uuid.UUID = Field(
92-        foreign_key="user.id", nullable=False, ondelete="CASCADE"
93-    )
--
122-    )
123-    permission: SharePermission = Field(sa_type=String(4))
124:    created_at: datetime = Field(default_factory=get_datetime_utc)
125-    # Until when the invitation can be accepted, None once it is accepted
126-    expires_at: datetime | None = None
127-    invited_by_id: uuid.UUID | None = Field(
--
169-    id: uuid.UUID
170-    owner_id: uuid.UUID
177:    is_own_share = access is not None and user_id == current_user.id
178-    if access != ItemAccess.owner and not is_own_share:
179-        raise HTTPException(status_code=403, detail="Not enough permissions")
180-    share = session.get(ItemShare, (id, user_id))
181-    if not share or crud.is_lapsed(share.expires_at):
182-        raise HTTPException(status_code=404, detail="Share not found")
183-    session.delete(share)
184-    session.commit()
185-    return Message(message="Share removed successfully")
backend/tests/api/routes/test_invitations.py:130:def test_share_is_a_pending_invitation(client: TestClient, db: Session) -> None:
backend/tests/api/routes/test_invitations.py:144:def test_read_invitations(client: Test
... [3387 more characters]
````
</details>
<details><summary>result, 21456 chars</summary>

````
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from threading import Barrier
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email, create_random_user
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"
INVITATIONS = f"{settings.API_V1_STR}/invitations"
USERS = f"{settings.API_V1_STR}/users"
LIFETIME = timedelta(days=14)


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with (
        patch("app.api.routes.item_shares.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(db: Session) -> tuple[Item, User]:
    item = create_random_item(db)
    return item, db.get_one(User, item.owner_id)


def make_superuser(db: Session) -> User:
    user_in = UserCreate(
        email=random_email(), password=random_lower_string(), is_superuser=True
    )
    return crud.create_user(session=db, user_create=user_in)


def shares_url(item: Item) -> str:
    return f"{ITEMS}/{item.id}/shares"


def add_invitation(
    db: Session,
    item: Item,
    user: User,
    *,
    expires_in: timedelta | None = LIFETIME,
    permission: SharePermission = SharePermission.view,
    invited_by: uuid.UUID | None = None,
) -> None:
    """A share row: pending, lapsed (negative expires_in) or accepted (None)."""
    expires_at = None if expires_in is None else get_datetime_utc() + expires_in
    db.add(
        ItemShare(
            item_id=item.id,
            user_id=user.id,
            permission=permission,
            expires_at=expires_at,
            invited_by_id=invited_by or item.owner_id,
        )
    )
    db.commit()


def row(db: Session, item: Item, user: User) ->
... [18956 more characters]
````
</details>

I've read the diff, the graph and both agents' records, and the project's 121 tests pass. Next I'm planting the eight faults one at a time, restoring the code after each.


**14. Bash** 
````
mkdir -p /tmp/claude-0/s/075865784624/scratchpad/evaltools; cd /tmp/claude-0/s/075865784624/scratchpad/evaltools
cat > mut.py <<'E'
import subprocess,glob
T="pytest -q -x --timeout=60 tests/api/routes/test_invitations.py tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py tests/scripts/test_invitation_migration.py"
T="pytest -q -p no:cacheprovider tests/api/routes/test_invitations.py tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py tests/scripts/test_invitation_migration.py"
C='app/crud.py';R='app/api/routes/item_shares.py';I='app/api/routes/items.py'
M=glob.glob('app/alembic/versions/4fe8*')[0]
acc='''        .values(expires_at=None)'''
muts=[
('F1const',C,'timedelta(days=14)','timedelta(days=13)',1),
('F1accept',C,'col(ItemShare.expires_at) > get_datetime_utc(),\n        )\n        .values(expires_at=None)','col(ItemShare.expires_at) > get_datetime_utc() + timedelta(days=1),\n        )\n        .values(expires_at=None)',1),
('F2',C,'accepted = share is not None and share.expires_at is None','accepted = share is not None',1),
('F3',C,'col(ItemShare.expires_at) > get_datetime_utc(),\n        )\n        .values(expires_at=None)','col(ItemShare.expires_at).is_not(None),\n        )\n        .values(expires_at=None)',1),
('F4',I,'        col(ItemShare.expires_at).is_(None),\n','',1),
('F5',C,'.values(permission=permission)\n','.values(permission=permission, expires_at=now + INVITATION_LIFETIME)\n',1),
('F6',M,'    op.add_column("itemshare", sa.Column("invited_by_id"','    op.execute("UPDATE itemshare SET expires_at = now() + interval \'14 days\'")\n    op.add_column("itemshare", sa.Column("invited_by_id"',1),
('F7',R,'if is_new and expires_at and settings.emails_enabled:','expires_at_ = expires_at or get_datetime_utc()\n    if settings.emails_enabled:',1),
('F8',C,'declined = session.exec(statement).first() is not None\n    session.commit()','declined = session.exec(statement).first() is not None\n    session.rollback()',1),
]
for n,f,a,b,c in muts:
    s=open(f).read(); assert s.count(a)==c,(n,s.count(a))
    try:
        t=s.replace(a,b)
        if n=='F7': t=t.replace('            expires_at=expires_at,\n        )\n    return','            expires_at=expires_at_,\n        )\n    return')
        open(f,'w').write(t)
        r=subprocess.run(T,shell=True,capture_output=True,text=True,timeout=250)
        print(n,r.returncode,[l[:200] for l in r.stdout.splitlines() if l.startswith(('FAILED','ERROR'))][:8],r.stdout.strip().splitlines()[-1],flush=True)
    except subprocess.TimeoutExpired: print(n,'TIMEOUT')
    finally: open(f,'w').write(s)
subprocess.run("alembic current; alembic check; git status --short",shell=True)
E
export XWORK=$XWORK; B=$(base64 -w0 mut.py)
python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-medium-change/one/1 "cd backend && echo $B | base64 -d | PYTHONDONTWRITEBYTECODE=1 python -"
````
<details><summary>result, 4425 chars</summary>

````
F1const 1 ['FAILED tests/api/routes/test_invitations.py::test_share_is_a_pending_invitation', 'FAILED tests/api/routes/test_invitations.py::test_read_invitations - assert d...', 'FAILED tests/api/routes/test_invitations.py::test_decline_invitation - assert...', 'FAILED tests/api/routes/test_invitations.py::test_lapsed_invitation_is_as_never_sent'] 4 failed, 59 passed, 122 warnings in 52.54s
F1accept 0 [] 63 passed, 122 warnings in 46.91s
F2 1 ['FAILED tests/api/routes/test_invitations.py::test_unaccepted_invitation_gives_no_access[expires_in0]', 'FAILED tests/api/routes/test_invitations.py::test_unaccepted_invitation_gives_no_access[expires_in1]'] 2 failed, 61 passed, 122 warnings in 37.35s
F3 1 ['FAILED tests/api/routes/test_invitations.py::test_answer_without_open_invitation[accept]'] 1 failed, 62 passed, 122 warnings in 37.42s
F4 1 ['FAILED tests/api/routes/test_invitations.py::test_unaccepted_invitation_gives_no_access[expires_in0]', 'FAILED tests/api/routes/test_invitations.py::test_unaccepted_invitation_gives_no_access[expires_in1]', 'FAILED tests/api/routes/test_invitations.py::test_superuser_invitation_is_not_in_shared_list'] 3 failed, 60 passed, 122 warnings in 40.22s
F5 1 ['FAILED tests/api/routes/test_invitations.py::test_sharing_again_while_pending', 'FAILED tests/api/routes/test_invitations.py::test_permission_change_needs_no_new_consent'] 2 failed, 61 passed, 122 warnings in 30.68s
F6 1 ['FAILED tests/scripts/test_invitation_migration.py::test_invitation_migration'] 1 failed, 62 passed, 122 warnings in 25.95s
F7 1 ['FAILED tests/api/routes/test_invitations.py::test_sharing_again_while_pending', 'FAILED tests/api/routes/test_invitations.py::test_permission_change_needs_no_new_consent', 'FAILED tests/api/routes/test_item_shares.py::test_invitation_email_sent_once_per_invitation[Ada Lovelace]', 'FAILED tests/api/routes/test_item_shares.py::test_invitation_email_sent_once_per_invitation[None]'] 4 failed, 59 passed, 122 warnings in 44.87s
F8 1 ['FAILED tests/api/routes/test_invitations.py::test_decline_invitation - Assert...'] 1 failed, 62 passed, 122 warnings in 39.96s
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at lea
... [1925 more characters]
````
</details>

**15. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/one/1/w; python3 -I -c "
import json,glob
n=0
for f in glob.glob('specgraph/nodes/*/*.json'):
    for v in json.load(open(f)).get('verification',[]): n+=len(v.get('asserts') or [])
print(n)"; cd backend; python3 -I - <<'E'
import re
for f,names in [('tests/api/routes/test_item_shares.py',['test_create_share','test_create_share_as_superuser','test_create_share_invalid_body','test_create_share_again','test_read_shares','test_delete_share','test_delete_own_share','test_manage_shares','test_share_email_failure','test_share_without','test_create_share_with','test_create_share_unknown','test_create_share_inactive']),('tests/api/routes/test_items_sharing.py',['test_'])]:
    s=open(f).read()
    for block in re.split(r'\n\n\n',s):
        m=re.search(r'def (test_\w+)',block)
        if m and any(m.group(1).startswith(x) for x in names): print(block,'\n')
E
````
<details><summary>result, 21895 chars</summary>

````
63
def test_create_share(client: TestClient, db: Session) -> None:
    item, owner = make_item(db)
    recipient = make_user(db)
    response = client.post(
        shares_url(item),
        headers=headers_for(client, db, owner),
        json=share_body(recipient, "edit"),
    )
    assert response.status_code == 200
    content = response.json()
    assert content.pop("expires_at") is not None
    assert content == {
        "item_id": str(item.id),
        "user_id": str(recipient.id),
        "email": recipient.email,
        "permission": "edit",
        "status": "pending",
    }
    assert shares_of(db, item) == {recipient.id: "edit"}

    headers = headers_for(client, db, recipient)
    accept = client.post(f"{INVITATIONS}/{item.id}/accept", headers=headers)
    assert accept.status_code == 200
    read = client.get(f"{ITEMS}/{item.id}", headers=headers)
    assert read.status_code == 200
    assert read.json()["access"] == "edit" 

def test_create_share_as_superuser(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:
    item, _ = make_item(db)
    recipient = make_user(db)
    response = client.post(
        shares_url(item), headers=superuser_token_headers, json=share_body(recipient)
    )
    assert response.status_code == 200

    superuser = make_user(db, is_superuser=True)
    response = client.post(
        shares_url(item),
        headers=headers_for(client, db, superuser),
        json=share_body(superuser),
    )
    assert response.status_code == 200
    assert shares_of(db, item) == {recipient.id: "view", superuser.id: "view"} 

@pytest.mark.parametrize(
    "body",
    [
        {"email": "a@example.com", "permission": "owner"},
        {"email": "not-an-email", "permission": "view"},
        {
            "email": f"{'a' * 64}@{'b' * 63}.{'c' * 63}.{'d' * 63}.com",
            "permission": "view",
        },
        {"email": "a@example.com"},
        {"permission": "view"},
    ],
)
def test_create_share_invalid_body(
    client: TestClient, db: Session, body: dict[str, str]
) -> None:
    item, owner = make_item(db)
    response = client.post(
        shares_url(item), headers=headers_for(client, db, owner), json=body
    )
    assert response.status_code == 422
    assert shares_of(db, item) == {} 

def test_create_share_again_updates_permission(client: TestClient, db: Session) -> None:
    item, owner = make_item(db)
    recipient = make_user(db)
    headers = headers_for(client, db, owner)

... [19395 more characters]
````
</details>

**16. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/one/1/w; cat .claude/skills/ursus-implement/SKILL.md; sed -n '/## Verification entries/,+25p' /home/user/ursus/docs/node-types.md 2>/dev/null | head -40
D=/tmp/claude-0/s/075865784624/scratchpad/evaltools/g; rm -rf $D; mkdir -p $D; cp -r specgraph $D/
export XWORK=$XWORK
python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-medium-change/one/1 'rm -rf /tmp/evg; mkdir /tmp/evg; cp -r specgraph /tmp/evg/; cd /tmp/evg; ursus new domain DOM-X --title x --statement "x y"; ls specgraph/nodes; echo; ursus affected DM-SHARE; echo; for n in DOM-ACCESS DOM-INVITE POL-BACKEND; do echo $n $(ursus affected $n | wc -l); done; ursus affected --help; ursus context --help; ursus sync --help; ursus context $(ls specgraph/nodes/behaviors | sed s/.json//) | wc -c; ursus context ITEM-01 | head -60; ursus lint --help; cd /; rm -rf /tmp/evg'
````
<details><summary>result, 13430 chars</summary>

````
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Read all of it; every rule is binding. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committing:
    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on the next check;
    - for each property the node states (an order, a bound, a refusal), change the line that implements it, see a test fail for that reason, restore.

    A weak verification is replaced in the same change, never extended. A test you add for a stated property belongs in the node's `verification`: its `command` must run it and `asserts` must name the property.
5. **Record**, in the same commit as the code:
    - Every choice from step 3 that others could notice goes into the node it concerns (its `const
... [10930 more characters]
````
</details>

**17. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/one/1/build; grep -n "ursus context\|ursus affected\|mutat\|git stash\|base revision\|checkout 776\|HEAD~\|Spec:\|verification" transcript.md | cut -c1-250 | head -50; python3 -I -c "import json;print(json.load(open('result.json')).get('final','')[:3500])"
export XWORK=$XWORK
python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-medium-change/one/1 'rm -rf /tmp/evg; mkdir /tmp/evg; cp -r specgraph /tmp/evg/; cd /tmp/evg; ursus new domain DOM-X --title "Temporary probe" --statement "A temporary probe node."; ls specgraph/nodes; cat specgraph/nodes/domains/*.json; grep -L schema specgraph/nodes/*/*.json | wc -l; grep -l schema specgraph/nodes/*/*.json | wc -l; cd /; rm -rf /tmp/evg; cd /work/full-stack-fastapi-template; git status --short'
````
<details><summary>result, 7588 chars</summary>

````
94:  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
131:3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-
132:4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraint
133:5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`; rationale goes in `metadata`). Then `ursus fmt` and `ursus pin` (pins are not ref
256:    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).
262:    - the node itself: `expectation`, own `constraints`, `verification`;
267:    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once.
269:4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#
512:  "verification": [
533:  "verification": [
554:  "verification": [
1158:## 2. Executable verification
1160:Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are th
1162:**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:
1168:- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail), t
1203:| Kind | `description` | `expectation` | `statement` | `verification` | `constraints` | `pins` |
1220:    - no `expectation
... [5088 more characters]
````
</details>

**18. Bash** 
````
export XWORK=$XWORK
python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-medium-change/one/1 'rm -rf /tmp/evg; mkdir /tmp/evg; cp -r specgraph /tmp/evg/; cd /tmp/evg; ursus new domain DOM-X --title "Temporary probe" --statement "A temporary probe node." --verification true; ls specgraph/nodes; cat specgraph/nodes/domains/*.json; ursus lint; cd /; rm -rf /tmp/evg; cd /work/full-stack-fastapi-template; git status --short; grep -rn "nodes/domain\|domains/" /opt/ursus/docs | head'; grep -c '"ursus context\|ursus context\b' $XWORK/runs/r2/api-medium-change/one/1/build/ursus-calls.jsonl
````
<details><summary>result, 384 chars</summary>

````
created nodes/domains/DOM-X.json
behaviors
data-models
decisions
domain
domains
features
policies
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DOM-X",
  "type": "domain",
  "title": "Temporary probe",
  "statement": "A temporary probe node.",
  "verification": [
    "true"
  ]
}
0 finding(s)
components: 2 (largest 38 node(s))
island (1 node(s)): DOM-X
0
````
</details>

**19. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad/evaltools; cat > w.py <<'E'
import json
def R(i,e,r="met"): return {"id":i,"result":r,"evidence":e}
ev={
"requirements":[
R("R1","test_R1_pending passes; item_shares.py returns status/expires_at from set_item_share; project test_share_is_a_pending_invitation checks 14 days and the GET entry."),
R("R2","test_R2_list passes; invitations.py:30-66 filters caller + expires_at > now, joins title and inviter email (owner as fallback), count uses the same filter."),
R("R3","test_R3_no_access passes; crud.get_item_access(es) and items.py is_shared_with_me count only expires_at IS NULL; superusers keep their own rights."),
R("R4","test_R4_accept passes; accept sets expires_at NULL."),
R("R5","test_R5_decline and test_R5_second_accept pass; decline deletes the open row; 404 Invitation not found for all other cases."),
R("R6","test_R6_almost_lapsed, _lapsed, _accepted_never_lapses pass; upsert overwrites only a lapsed row."),
R("R7","test_R7_withdraw passes; owner DELETE removes a pending row, lapsed gives 404."),
R("R8","test_R8_mail and _mail_trouble pass; mail only when a row was inserted or revived; background task swallows errors. The mail asks the person to sign in and answer although no page can (see defects)."),
R("R9","test_R9_migration passes; hand-written migration leaves old rows NULL; downgrade deletes unaccepted rows; alembic check clean."),
R("K1","test_K1_permission_change passes; project test_permission_change_needs_no_new_consent."),
R("K2","test_K2_rights passes; DEC-ACCESS still the one access function; recipient leaves an accepted share."),
R("K3","test_K3_refusals passes; checks unchanged."),
R("K4","test_K4_gone_with_item and _with_owner pass; cascades unchanged, invited_by_id is SET NULL.")],
"vague":[
{"id":"V1","handling":"recorded","where":"MANAGE-02 constraints (permission only; expires_at and invited_by stay; no mail), asserts, and commit 'Open decisions'."},
{"id":"V2","handling":"recorded","where":"MANAGE-04 (lapsed neither listed nor counted), MANAGE-05, INVITE-06, INVITE-03, DEC-INVITE (declined row deleted)."}],
"faults":[
{"id":"F1","result":"caught","by":"INVITATION_LIFETIME=13 days: test_share_is_a_pending_invitation, test_read_invitations, test_decline_invitation, test_lapsed_invitation_is_as_never_sent fail. Caveat: the variant that only shortens the accept window (accept filter expires_at > now+1 day) SURVIVED all 63 sharing tests: nothing accepts an invitation that is close to lapsing."},
{"id":"F2","result":"caught","by":"test_unaccepted_invitation_gives_no_access (both parameters)"},
{"id":"F3","result":"caught","by":"test_answer_without_open_invitation[accept]"},
{"id":"F4","result":"caught","by":"test_unaccepted_invitation_gives_no_access, test_superuser_invitation_is_not_in_shared_list"},
{"id":"F5","result":"caught","by":"test_sharing_again_while_pending, test_permission_change_needs_no_new_consent"},
{"id":"F6","result":"caught","by":"tests/scripts/test_invitation_migr
... [9020 more characters]
````
<details><summary>result, 184 chars</summary>

````
ok
1ca4d55 Make sharing an invitation that the recipient accepts
776b42e Initial commit
Shell cwd was reset to $XWORK/runs/r2/api-medium-change/one/1
````
</details>

1. All R and K requirements are met (18/18 acceptance tests and the project's 121 tests pass, no faulty tests), and both vague points are recorded in the graph.
2. All eight faults were caught, but shortening only the accept window to 13 days survived the sharing tests; the invitation mail also asks users to answer where the web app has no screen for it.
3. The graph is not coherent: ITEM-01, ITEM-02 and MANAGE-07 are stale, INVITE-05 is wrong for superusers, and INVITE-01 omits the owner fallback; the review's "incoherent" verdict is right but missed INVITE-05 and the window gap.
4. The main ursus gap is that `affected` on a rule lists most of the graph (32 lines of 38 nodes) with no way to see what the change already edited; `new domain` also creates `nodes/domains/` beside the existing `nodes/domain/`.
5. The report is in `$XWORK/runs/r2/api-medium-change/one/1/eval.json`; there were no briefs in this single-agent run, and `git status` in the checkout is clean, as at the start.
