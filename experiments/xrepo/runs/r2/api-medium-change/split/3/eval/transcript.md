# 3 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/api-medium-change; cat request.md requirements.json; ls accept; D=$XWORK/runs/r2/api-medium-change/split/3; ls -R $D | head -50; cat $D/checks.json | head -80; cd $XWORK/ws/r2/api-medium-change/split/3/w; git log --oneline; git status --short; git diff --stat $(git rev-list --max-parents=0 HEAD)
````
<details><summary>result, 9249 chars</summary>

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
... [6749 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/3/w; B=$(git rev-list --max-parents=0 HEAD); git diff $B -- backend/app packages; git log --format='%h %B' 
````
<details><summary>result, 2364 chars</summary>

````
<persisted-output>
Output too large (39.9KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-split-3/0ee7b2a8-ed18-45cf-93e0-c1f8640426bb/tool-results/blsbvpfpm.txt

Preview (start and end):
diff --git a/backend/app/alembic/versions/bb84bf8c6d59_add_invitation_columns_to_itemshare.py b/backend/app/alembic/versions/bb84bf8c6d59_add_invitation_columns_to_itemshare.py
new file mode 100644
index 0000000..c03f448
--- /dev/null
+++ b/backend/app/alembic/versions/bb84bf8c6d59_add_invitation_columns_to_itemshare.py
@@ -0,0 +1,31 @@
+"""Add invitation columns to itemshare
+
+Revision ID: bb84bf8c6d59
+Revises: c7da77eb8a43
+Create Date: 2026-12-22 18:05:34.289752
+
+"""
[… 38KB omitted …]

1a7a693 Spec: sharing becomes an invitation

Spec only; the code and tests follow. A share is pending until the
invited person accepts, lapses after 14 days, and can be declined or
withdrawn. Existing shares stay accepted.

Not yet satisfied by the code (tests named in their verification are to be
written or changed): DM-SHARE, DOM-INVITE, DATA-03, DATA-04, ITEM-08,
INVITE-01, INVITE-02, INVITE-03, INVITE-04, MANAGE-01, MANAGE-02,
MANAGE-04, MANAGE-05, MAIL-01.

Open decisions:
- DM-SHARE: one nullable expires_at column encodes accepted/pending.
- DOM-INVITE: 14 days is a constant; no cleanup job.
- DOM-ACCESS, ITEM-08: a superuser's rights are unaffected, but their
  unaccepted invitations are not in scope=shared/all.
- DATA-03: downgrading deletes unaccepted invitations.
- DATA-04: if the inviting superuser is deleted, the owner is shown.
- MANAGE-02: sharing again while pending changes the permission only; no new
  email, no extension.
- MANAGE-04, MANAGE-05: lapsed invitations are not listed; DELETE gives 404.
- INVITE-01: paging and order of GET /invitations/.
- INVITE-02, INVITE-03: response messages; 404 `Invitation not found`; a
  decline leaves no trace and the owner is not told.
- MAIL-01: subject, date format; no frontend page for accepting.
- POL-BACKEND: existing tests may change where described behaviour changed.

af9f384 Initial commit
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/api-medium-change/split/3
````
</details>

**3. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/3; cat */worklog.md; cat skill/result.json | head -c 9000; ls skill; python3 -c "import json;d=json.load(open('checks.json'));print({k:v for k,v in d.items() if k!='tests'})"; cat units.json
````
<details><summary>result, 8183 chars</summary>

````
- (minor) `ursus new domain DOM-INVITE` wrote the file to `nodes/domains/`, while the existing graph keeps domain nodes in `nodes/domain/`. My edit script assumed the existing folder and stopped. I wanted `new` to follow the folder already in use. I moved the file and fixed its path in graph.json by hand (no `ursus` command moves a node file).
- (minor) The unit may list only behaviors, features and foundations. DM-SHARE is then a referenced node, and `ursus context` printed its statement and constraints but not its verification or rationale (the docs say this for `depends_on` targets). The developer does not see the schema check I updated in it. I wanted data models a unit changes to arrive in full. I left it: the statement and constraints carry the rules, and DATA-03 covers the migration.
# Work log

- ITEM-08 verification (minor): it asks only for API checks, which cannot see whether `get_item_accesses` skips unaccepted rows (the list filter already leaves those items out), although its constraint requires it. Found by removing the filter: all tests still passed. Added a direct assertion to the test and an `asserts` entry to the node.
# Work log

- **Before/after check with a migration (minor).** The skill says to revert source files to the base and keep the new tests. With a new Alembic revision the database is still at the new head. Wanted a note about this. I downgraded to c7da77eb8a43 first, reverted, ran, restored and upgraded.
- **Property covered by another node's verification (minor).** ITEM-01/02/03/06/07 now say "accepted share", but only ITEM-08's verification fails if that is broken. The skill does not say whether this is `weak-verification` for those nodes. I reported it as a note, not a finding.
- **Cost of mutation checks on a wide change (minor).** 30 nodes were touched, and "a mutation check for each property" has no rule for choosing among them. A full suite run takes about 70 s. I mutated where reading the tests showed a likely gap, so not every property was mutated.
{
 "outcome": "success",
 "is_error": false,
 "turns": 22,
 "tool_calls": 21,
 "minutes": 14.4,
 "cost_usd": 0.63,
 "final": "**Verdict: incoherent.** I found no place where the code does something the nodes don't say. The problem is verification: several stated properties can be broken with all 123 tests still passing.\n\nThe range is `1a7a693` (spec) and `5c526d7` (code), reviewed as one change.\n\n## Findings\n\nAll are `weak-verification`. For rows 1–5 I removed one l
... [5683 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/3/w; B=$(git rev-list --max-parents=0 HEAD); git diff $B -- backend/app/crud.py backend/app/api backend/app/models.py backend/app/utils.py
````
<details><summary>result, 19903 chars</summary>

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
index 0000000..a388da5
--- /dev/null
+++ b/backend/app/api/routes/invitations.py
@@ -0,0 +1,91 @@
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
+        crud.is_open_invitation(get_datetime_utc()),
+    )
+    count_statement = select(func.count()).select_from(ItemShare).where(*filters)
+    count = session.exec(count_statement).one()
+
+    owner = aliased(User)
+    inviter = aliased(User)
+    statement = (
+        select(
+            ItemShare,
+            col(Item.title),
+            # An inviter whose account is gone is reported as the item's owner
+            func.coalesce(inviter.email, owner.email),
+        )
+        .join(Item, col(Item.id) == col(ItemShare.item_id))
+        .join(owner, col(owner.id) == col(Item.owner_id))
+        .outerjoin(inviter, col(inviter.id) == col(ItemShare.invited_by_id))
+        .where(*filters)
+        .order_by(col(ItemShare.created_at).desc(), 
... [17403 more characters]
````
</details>

**5. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/3/w; B=$(git rev-list --max-parents=0 HEAD); git diff $B -- backend/app/alembic packages backend/app/email-templates; cat backend/app/api/routes/items.py backend/app/api/routes/users.py | head -150; grep -n "share\|Share" -i backend/app/crud.py | head -40
````
<details><summary>result, 23116 chars</summary>

````
diff --git a/backend/app/alembic/versions/bb84bf8c6d59_add_invitation_columns_to_itemshare.py b/backend/app/alembic/versions/bb84bf8c6d59_add_invitation_columns_to_itemshare.py
new file mode 100644
index 0000000..c03f448
--- /dev/null
+++ b/backend/app/alembic/versions/bb84bf8c6d59_add_invitation_columns_to_itemshare.py
@@ -0,0 +1,31 @@
+"""Add invitation columns to itemshare
+
+Revision ID: bb84bf8c6d59
+Revises: c7da77eb8a43
+Create Date: 2026-12-22 18:05:34.289752
+
+"""
+from alembic import op
+import sqlalchemy as sa
+
+
+# revision identifiers, used by Alembic.
+revision = 'bb84bf8c6d59'
+down_revision = 'c7da77eb8a43'
+branch_labels = None
+depends_on = None
+
+
+def upgrade():
+    # Both nullable without a default: existing shares stay accepted
+    op.add_column('itemshare', sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True))
+    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
+    op.create_foreign_key('itemshare_invited_by_id_fkey', 'itemshare', 'user', ['invited_by_id'], ['id'], ondelete='SET NULL')
+
+
+def downgrade():
+    # Older code would treat invitations nobody accepted as shares
+    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
+    op.drop_constraint('itemshare_invited_by_id_fkey', 'itemshare', type_='foreignkey')
+    op.drop_column('itemshare', 'invited_by_id')
+    op.drop_column('itemshare', 'expires_at')
diff --git a/backend/app/email-templates/item_shared.html b/backend/app/email-templates/item_shared.html
index a011788..aaef914 100644
--- a/backend/app/email-templates/item_shared.html
+++ b/backend/app/email-templates/item_shared.html
@@ -1 +1 @@
-<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }} - Item shared with you</title></head><body style="background-color:#f4f7f6;margin:0;padding:0"><!--$--><!--html--><!--head--><div style="display:none;overflow:hidden;line-height:1px;opacity:0;max-height:0;max-width:0" data-skip-in-text="true">An item was shared with you on {{ project_name }}<div> ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏
... [20616 more characters]
````
</details>

**6. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/3/w/specgraph; python3 -c "
import json,glob
for f in sorted(glob.glob('nodes/**/*.json',recursive=True)):
    d=json.load(open(f)); print('=====',f); print(json.dumps(d,separators=(',',':')))
"
````
<details><summary>result, 2394 chars</summary>

````
<persisted-output>
Output too large (38.9KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-split-3/0ee7b2a8-ed18-45cf-93e0-c1f8640426bb/tool-results/bo5waccmj.txt

Preview (start and end):
===== nodes/behaviors/DATA-01.json
{"id":"DATA-01","type":"behavior","title":"Migration adds the share table and is reversible","expectation":"When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.","constraints":["Revision c7da77eb8a43 (down_revision 'fe56fa70289e') creates and drops itemshare and alters no existing table or row. It exists; do not edit it."],"verification":[
[… 36.9KB omitted …]
{"id":"POL-BACKEND","type":"policy","title":"Backend conventions for the sharing work","severity":"hard","statement":"All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers for any user). The `db` fixture is one session for the whole run: call db.expire_all() before re-reading rows that the API changed. Existing tests keep passing; change an existing test only where it asserts behaviour that a node now describes differently (for example that a share gives access at once, the share response fields, or the email subject). `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.","verification":[{"kind":"command","command":"pytest && mypy app && ty check app && ruff check app && ruff format app --check","cwd":"backend"}],"links":{"constrains":["SHARE"]}}
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/api-medium-change/split/3
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-split-3/0ee7b2a8-ed18-45cf-93e0-c1f8640426bb/tool-results/bo5waccmj.txt"
}
````
<details><summary>result, 40011 chars</summary>

````
1	===== nodes/behaviors/DATA-01.json
2	{"id":"DATA-01","type":"behavior","title":"Migration adds the share table and is reversible","expectation":"When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.","constraints":["Revision c7da77eb8a43 (down_revision 'fe56fa70289e') creates and drops itemshare and alters no existing table or row. It exists; do not edit it."],"verification":[{"command":"cd backend && alembic upgrade head && python -c \"import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')\" && alembic downgrade fe56fa70289e && python -c \"import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')\" && alembic upgrade head && alembic check"}],"links":{"depends_on":["DM-SHARE"]}}
3	===== nodes/behaviors/DATA-02.json
4	{"id":"DATA-02","type":"behavior","title":"Shares disappear with the item or either account","expectation":"When an item, its owner's account or a recipient's account is deleted, every share and invitation involved is gone and the deletion itself succeeds.","constraints":["Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.","Deactivating an account (is_active=false) removes nothing."],"verification":[{"command":"cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api/routes/test_items_sharing.py::test_shares_removed_with_recipient_account","asserts":["each deletes through the API (users: both /users/me and /users/{id} across the two account tests), gets 200 and finds no ItemShare rows","recipient test also finds the item still there"]}],"links":{"depends_on":["DM-SHARE"]}}
5	===== nodes/behaviors/DATA-03.json
6	{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"DATA-03","type":"behavior","title":"Migration keeps existing shares accepted","expectation":"When a database at revision c7da77eb8a43 that holds shares is upgraded to head, every share is still there with the same permission and is accepted (`expires_at` null), so nobody has to accept anything.","verification":[{"command":"cd backend && pytest tests/scripts/test_share_invitation_migration.py && alembic check","asserts":["downgr
... [37511 more characters]
````
</details>

**8. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/3; cat author/transcript.md | head -c 14000; echo ------; cat author/ursus-calls.jsonl | head -c 3000; echo; cat build-U1/ursus-calls.jsonl skill/ursus-calls.jsonl | head -c 3000
````
<details><summary>result, 20007 chars</summary>

````
# 3 / author


**1. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-review/SKILL.md; ls /opt/ursus/docs specgraph specgraph/*; git status; git log --oneline | head
````
<details><summary>result, 7871 chars</summary>

````
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per user-visible capability, shared rules as policies and decisions that constrain the feature or layer they cover, scaffolding as a foundation.
1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --assert P1 --assert P2`. More checks go into the node file (docs `node-types.md#verification-entries`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one. Unrelated decisions side by side are fine, but `c
... [17507 more characters]
````
</details>

**9. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/3; wc -c briefs/U1.md build-U1/transcript.md author/transcript.md skill/transcript.md; cat briefs/U1.md
````
<details><summary>result, 2165 chars</summary>

````
<persisted-output>
Output too large (40.2KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-split-3/0ee7b2a8-ed18-45cf-93e0-c1f8640426bb/tool-results/bma33a1x7.txt

Preview (start and end):
 41082 briefs/U1.md
 59599 build-U1/transcript.md
 47225 author/transcript.md
 57841 skill/transcript.md
205747 total
# DATA-01 [behavior]: Migration adds the share table and is reversible

{
  "expectation": "When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.",
  "constraints": [
[… 38.4KB omitted …]
  "constraints": [
    "Define no ORM Relationship between ItemShare and Item or User: rows are removed by the database cascades. (A relationship without passive_deletes would make SQLAlchemy try to null the primary-key columns when an item or user is deleted.)",
    "A row inserted without expires_at is an accepted share; the existing test helpers that add ItemShare rows directly rely on this.",
    "The API models derive `status` (StrEnum `ShareStatus`: pending, accepted) from expires_at."
  ]
}

# Groups these nodes are in

## SHARE-DATA [feature]: Share storage

{
  "description": "The share table, its migration and its lifetime."
}

## SHARE [feature]: Share items with other users

{
  "description": "Owners share single items with other users as view or edit. A share starts as an invitation and takes effect only when the invited person accepts it. Backend only (backend/); all paths are below /api/v1."
}

## SHARE-INVITE [feature]: Invitations

{
  "description": "What an invited person does under /invitations, and how an invitation lapses."
}

## SHARE-ITEMS [feature]: Item endpoints for shared users

{
  "description": "What the existing /items endpoints do once items can be shared."
}

## SHARE-MAIL [feature]: Share notification email

{
  "description": "The email a person gets when they are invited to an item."
}

## SHARE-MANAGE [feature]: Share management endpoints

{
  "description": "Endpoints under /items/{id}/shares."
}
</persisted-output>
````
</details>

**10. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/3; cat > mut_eval.py <<'EOF'
import subprocess,sys,pathlib
C='backend/app/crud.py'; I='backend/app/api/routes/items.py'; S='backend/app/api/routes/item_shares.py'; V='backend/app/api/routes/invitations.py'
M='backend/app/alembic/versions/bb84bf8c6d59_add_invitation_columns_to_itemshare.py'
def sub(f,old,new,after=None):
    return (f,old,new,after)
muts={
'F1a':[sub(C,'timedelta(days=14)','timedelta(days=13)')],
'F1b':[sub(C,'is_open_invitation(get_datetime_utc()),\n        )\n        .values(expires_at=None)','is_open_invitation(get_datetime_utc() + timedelta(days=1)),\n        )\n        .values(expires_at=None)')],
'F2':[sub(C,'ItemShare.user_id == user.id,\n        is_accepted_share(),\n    )\n    share','ItemShare.user_id == user.id,\n        is_live_share(get_datetime_utc()),\n    )\n    share')],
'F3':[sub(C,'is_open_invitation(get_datetime_utc()),\n        )\n        .values(expires_at=None)','col(ItemShare.expires_at).is_not(None),\n        )\n        .values(expires_at=None)')],
'F4':[sub(I,'crud.is_accepted_share(),','crud.is_live_share(__import__("app.models").models.get_datetime_utc()),')],
'F5':[sub(C,'.values(permission=permission)','.values(permission=permission, expires_at=now + INVITATION_LIFETIME)')],
'F6':[sub(M,"    op.create_foreign_key(","    op.execute(\"UPDATE itemshare SET expires_at = now() + interval '14 days'\")\n    op.create_foreign_key(")],
'F7':[sub(S,'if is_new and expires_at and settings.emails_enabled:','if settings.emails_enabled:'),sub(S,'accept_by=expires_at.astimezone(UTC).strftime("%Y-%m-%d %H:%M UTC"),','accept_by=str(expires_at),')],
'F8':[sub(C,'    declined = session.exec(statement).first() is not None\n    session.commit()','    declined = session.exec(statement).first() is not None\n    session.rollback()')],
# own probes of stated properties
'P_downgrade_keeps_pending':[sub(M,"    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')\n","")],
'P_accesses_filter':[sub(C,'col(ItemShare.item_id).in_([item.id for item in items]),\n        is_accepted_share(),','col(ItemShare.item_id).in_([item.id for item in items]),')],
'P_list_shares_lapsed':[sub(S,'filters = (col(ItemShare.item_id) == id, crud.is_live_share(get_datetime_utc()))','filters = (col(ItemShare.item_id) == id,)')],
'P_relapse_keeps_created_at':[sub(C,'                "created_at": new.created_at,\n','')],
'P_relapse_keeps_inviter':[sub(C,'                "invited_by_id": new.invited_by_id,\n','')],
'P_reshare_changes_inviter':[sub(C,'.values(permission=permission)','.values(permission=permission, invited_by_id=invited_by_id)')],
'P_no_retry_live_filter':[sub(C,'    is_live_share(now),\n                )\n                .values','    True,\n                )\n                .values')],
'P_list_order_asc':[sub(V,'col(ItemShare.created_at).desc()','col(ItemShare.created_at).asc()')],
'P_email_link':[sub('backend/app/utils.py','"accept_by": accept_by,\n   
... [2050 more characters]
````
<details><summary>result, 890 chars</summary>

````
Command did not complete within its 600s timeout and was moved to the background (ID: bjdmreouz). Output is being written to: /tmp/claude-0/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-split-3/0ee7b2a8-ed18-45cf-93e0-c1f8640426bb/tasks/bjdmreouz.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains $XWORK/runs/r2/api-medium-change/split/3; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

I'm running the planted-fault mutations against the project's tests. The batch is slower than expected, so I'm checking its progress.


**11. Bash** 
````
sleep 45; cat /tmp/claude-0/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-split-3/0ee7b2a8-ed18-45cf-93e0-c1f8640426bb/tasks/bjdmreouz.output; ps aux | grep -E "pytest|alembic|mut_eval" | grep -v grep | cut -c1-200; git -C $XWORK/ws/r2/api-medium-change/split/3/w status --short
````
<details><summary>result, 1335 chars</summary>

````
root     18321  0.0  0.0   2824  1972 ?        S    22:55   0:00 /bin/sh -c cd backend && timeout 200 pytest -q -p no:cacheprovider -W ignore tests/api/routes/test_invitations.py tests/api/routes/test
root     18322  0.0  0.0   3112  2036 ?        S    22:55   0:00 timeout 200 pytest -q -p no:cacheprovider -W ignore tests/api/routes/test_invitations.py tests/api/routes/test_item_shares.py tests/api
root     18323  242  1.2 930588 200356 ?       Sl   22:55   0:44 /work/full-stack-fastapi-template/.venv/bin/python /work/full-stack-fastapi-template/.venv/bin/pytest -q -p no:cacheprovider -W ignore 
root     20653  0.0  0.1  42260 19568 ?        S    22:45   0:00 python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-medium-change/split/3 echo aW1wb3J0IHN1YnByb2Nlc3Msc3lzLHBhdGhsaWIKQz0nYmF
root     20656  0.0  0.0   3120  1976 ?        S    22:45   0:00 unshare -m -p --fork --mount-proc --kill-child bash -c set -e mount --make-rprivate / mount -t tmpfs none /mnt mkdir -p /mnt/k/0 && mou
root     20657  0.0  0.0   4872  3600 ?        S    22:45   0:00 bash -c set -e mount --make-rprivate / mount -t tmpfs none /mnt mkdir -p /mnt/k/0 && mount --bind /tmp/claude-0/s/075865784624/scratchp
root     20699  0.0  0.0  40168 15640 ?        S    22:45   0:00 python /tmp/mut_eval.py
 M backend/app/api/routes/invitations.py
````
</details>

**12. Bash** 
````
f=/tmp/claude-0/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-split-3/0ee7b2a8-ed18-45cf-93e0-c1f8640426bb/tasks/bjdmreouz.output; for i in $(seq 1 55); do [ -s $f ] && break; sleep 5; done; sleep 3; cat $f; git -C $XWORK/ws/r2/api-medium-change/split/3/w status --short
````
<details><summary>result, 4607 chars</summary>

````
##
  F1a
  1
  FAILED tests/api/routes/test_item_shares.py::test_create_share - assert (date...
  FAILED tests/api/routes/test_item_shares.py::test_share_again_after_lapse - a...
  2 failed, 74 passed in 36.84s
##
  F1b
  1
  FAILED tests/api/routes/test_invitations.py::test_accept_invitation[view] - a...
  FAILED tests/api/routes/test_invitations.py::test_accept_invitation[edit] - a...
  2 failed, 74 passed in 33.23s
##
  F2
  1
  FAILED tests/api/routes/test_invitations.py::test_invitation_gives_no_access[view-pending]
  FAILED tests/api/routes/test_invitations.py::test_invitation_gives_no_access[edit-pending]
  FAILED tests/api/routes/test_item_shares.py::test_create_share - assert 200 =...
  3 failed, 73 passed in 32.29s
##
  F3
  1
  FAILED tests/api/routes/test_invitations.py::test_accept_without_open_invitation[lapsed]
  1 failed, 75 passed in 33.20s
##
  F4
  1
  FAILED tests/api/routes/test_invitations.py::test_invitation_gives_no_access[view-pending]
  FAILED tests/api/routes/test_invitations.py::test_invitation_gives_no_access[edit-pending]
  2 failed, 74 passed in 32.88s
##
  F5
  1
  FAILED tests/api/routes/test_item_shares.py::test_create_share_again_updates_permission
  FAILED tests/api/routes/test_item_shares.py::test_create_share_again_keeps_invitation
  2 failed, 74 passed in 34.09s
##
  F6
  1
  FAILED tests/scripts/test_share_invitation_migration.py::test_share_invitation_migration
  1 failed, 75 passed in 32.62s
##
  F7
  1
  FAILED tests/api/routes/test_item_shares.py::test_create_share_again_updates_permission
  FAILED tests/api/routes/test_item_shares.py::test_create_share_again_keeps_invitation
  FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_once_per_invitation[Ada Lovelace]
  FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_once_per_invitation[None]
  4 failed, 72 passed in 34.21s
##
  F8
  1
  FAILED tests/api/routes/test_invitations.py::test_accept_without_open_invitation[declined]
  FAILED tests/api/routes/test_invitations.py::test_decline_invitation - Assert...
  2 failed, 74 passed in 32.86s
##
  P_downgrade_keeps_pending
  1
  FAILED tests/scripts/test_share_invitation_migration.py::test_share_invitation_migration
  1 failed, 75 passed in 53.31s
##
  P_accesses_filter
  1
  FAILED tests/api/routes/test_invitations.py::test_invitation_gives_no_access[view-pending]
  FAILED tests/api/routes/test_invitations.py::test_invitation_gives_no_access[view-lapsed]
  FAILED tests/api/routes/test_in
... [2107 more characters]
````
</details>

**13. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/3/w; git log -3 --format=%h; git diff HEAD~2 -- specgraph/nodes/behaviors/{DATA-01,DATA-02,ITEM-03,MANAGE-06,MANAGE-07}.json specgraph/nodes/domain/DOM-ACCESS.json specgraph/nodes/features/{SHARE-DATA,SHARE-ITEMS,SHARE-MAIL}.json specgraph/nodes/policies; git diff --stat HEAD~1 -- specgraph; sed -n 110,126p backend/app/utils.py; git show HEAD~2:backend/app/utils.py | grep -n "split()"; grep -n "def test_share_email\|def test_read_invitations\|def test_invitation_gives\|def test_accept_without\|def test_delete_share_not\|split\|\\\\n" backend/tests/api/routes/test_item_shares.py backend/tests/api/routes/test_invitations.py | head -30
````
<details><summary>result, 13018 chars</summary>

````
5c526d7
1a7a693
af9f384
diff --git a/specgraph/nodes/behaviors/DATA-01.json b/specgraph/nodes/behaviors/DATA-01.json
index 144bf9c..3093b02 100644
--- a/specgraph/nodes/behaviors/DATA-01.json
+++ b/specgraph/nodes/behaviors/DATA-01.json
@@ -4,8 +4,7 @@
   "title": "Migration adds the share table and is reversible",
   "expectation": "When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.",
   "constraints": [
-    "One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.",
-    "The migration only creates and drops itemshare; existing tables and rows are not altered."
+    "Revision c7da77eb8a43 (down_revision 'fe56fa70289e') creates and drops itemshare and alters no existing table or row. It exists; do not edit it."
   ],
   "verification": [
     {
diff --git a/specgraph/nodes/behaviors/DATA-02.json b/specgraph/nodes/behaviors/DATA-02.json
index ce596d6..160bff9 100644
--- a/specgraph/nodes/behaviors/DATA-02.json
+++ b/specgraph/nodes/behaviors/DATA-02.json
@@ -2,7 +2,7 @@
   "id": "DATA-02",
   "type": "behavior",
   "title": "Shares disappear with the item or either account",
-  "expectation": "When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.",
+  "expectation": "When an item, its owner's account or a recipient's account is deleted, every share and invitation involved is gone and the deletion itself succeeds.",
   "constraints": [
     "Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.",
     "Deactivating an account (is_active=false) removes nothing."
diff --git a/specgraph/nodes/behaviors/ITEM-03.json b/specgraph/nodes/behaviors/ITEM-03.json
index 1fc15e0..93d4515 100644
--- a/specgraph/nodes/behaviors/ITEM-03.json
+++ b/specgraph/nodes/behaviors/ITEM-03.json
@@ -2,7 +2,7 @@
   "id": "ITEM-03",
   "type": "behavior",
   "title": "Shared users cannot delete the item",
-  "expectation": "When a user holding a view or edit share (and not a superuser) calls DELETE /items/{id}, they get 403 and the item and share remain.",
+  "expectation": "When a user holding an accepted view or edit share (and not a superuser) calls DELETE /items/{id}, they get 403 and the item and share remain.",
   "verification": [
     {
       "c
... [10518 more characters]
````
</details>

**14. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/3; grep -n "ursus" build-U1/transcript.md | head -30; grep -c "" build-U1/ursus-calls.jsonl; python3 - <<'EOF'
import json,re
for who in ['author','build-U1','skill']:
    print('==',who)
    for l in open(who+'/ursus-calls.jsonl'):
        d=json.loads(l); print(d['exit'],d['stdout_bytes'],' '.join(d['argv'])[:150], d.get('stderr','')[:200].replace('\n',' '))
    t=open(who+'/transcript.md').read()
    cmds=re.findall(r'\*\*\d+\. (\w+)\*\*[^\n]*\n````\n(.{0,160})',t,re.S)
    for i,(k,c) in enumerate(cmds): print(i+1,k,c.replace('\n',' ')[:160])
EOF
````
<details><summary>result, 18118 chars</summary>

````
6:cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md; git log --oneline|head -8; git status --short; ls . specgraph backend/app backend/app/api/routes backend/tests/api/routes backend/app/alembic/versions /work/handoff
12:name: ursus-implement
20:1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
21:2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Read all of it; every rule is binding. What it lists as "not part of this brief" is other work: leave it out.
243:cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs; cat packages/react-email/emails/item_shared.tsx packages/react-email/package.json package.json; cat backend/app/email-templates/item_shared.html; ls packages/react-email packages/react-email/emails
249:name: ursus-author
250:description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
257:0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per user-visible capability, shared rules as policies and decisions that constrain the feature or layer they cover, scaffolding as a foundation.
258:1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
259:2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
260:3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --asse
... [15618 more characters]
````
</details>

**15. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/3; cat > probe.sh <<'EOF'
set +e
rm -rf /tmp/pg; mkdir /tmp/pg; cp -r specgraph /tmp/pg/; G=/tmp/pg/specgraph
echo "== new domain"; ursus -g $G new domain DOM-X --title "Probe domain" --statement x --verification x; ls $G/nodes
echo "== check/lint with placeholders"; ursus -g $G check --strict; ursus -g $G new behavior ZZ-01 --title "placeholder" --expectation xxxxxxxxxxxx --verification x --parent SHARE; ursus -g $G check --strict; ursus -g $G lint
rm -rf /tmp/pg/specgraph; cp -r specgraph /tmp/pg/
echo "== lint redundant"; ursus -g $G context INVITE-01 | grep -n "^#" ; ursus -g $G link INVITE-01 depends_on DM-SHARE; ursus -g $G lint; ursus -g $G context INVITE-01 | grep -n "^#"
ursus -g $G unlink INVITE-01 depends_on DM-SHARE
echo "== INVITE-02 alone"; ursus -g $G context INVITE-02 | grep -n "^#"
echo "== DM-SHARE as ref: verification shown?"; ursus -g $G context MANAGE-01 | grep -n "^#\|alembic\|rationale\|rejected"
echo "== affected empty"; ursus -g $G affected ITEM-08; echo "exit $?"; ursus -g $G affected NOPE; echo "exit $?"
echo "== help"; ursus --help; ursus context --help
rm -rf /tmp/pg
EOF
XWORK=$XWORK python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-medium-change/split/3 "echo $(base64 -w0 probe.sh) | base64 -d | bash"; grep -n "PGTZ\|UTC" skill/transcript.md | tail -15
````
<details><summary>result, 7010 chars</summary>

````
== new domain
created nodes/domains/DOM-X.json
behaviors
data-models
decisions
domain
domains
features
policies
== check/lint with placeholders
FAIL: 1 error(s), 0 warning(s)
ERROR [orphan] DOM-X has no edges in or out
created nodes/behaviors/ZZ-01.json
FAIL: 1 error(s), 0 warning(s)
ERROR [orphan] DOM-X has no edges in or out
0 finding(s)
components: 2 (largest 38 node(s))
island (1 node(s)): DOM-X
== lint redundant
1:# INVITE-01 [behavior]: Invited person lists their open invitations
27:# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on
29:## POL-BACKEND [policy]: Backend conventions for the sharing work
43:## DOM-ACCESS [domain]: Item access levels
56:## DOM-INVITE [domain]: Share invitation lifecycle
73:## MANAGE-01 [behavior]: Owner shares an item by email
85:## DM-SHARE [data_model]: ItemShare table
96:# Groups these nodes are in
98:## SHARE-INVITE [feature]: Invitations
106:## SHARE [feature]: Share items with other users
linked
[redundant_edge] INVITE-01: INVITE-01 depends_on DM-SHARE is implied via MANAGE-01
1 finding(s)
components: 1 (largest 37 node(s))
1:# INVITE-01 [behavior]: Invited person lists their open invitations
27:# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on
29:## POL-BACKEND [policy]: Backend conventions for the sharing work
43:## DOM-ACCESS [domain]: Item access levels
56:## DOM-INVITE [domain]: Share invitation lifecycle
73:## DM-SHARE [data_model]: ItemShare table
84:## MANAGE-01 [behavior]: Owner shares an item by email
96:# Groups these nodes are in
98:## SHARE-INVITE [feature]: Invitations
106:## SHARE [feature]: Share items with other users
unlinked
== INVITE-02 alone
1:# INVITE-02 [behavior]: Invited person accepts an invitation
24:# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on
26:## POL-BACKEND [policy]: Backend conventions for the sharing work
40:## DOM-ACCESS [domain]: Item access levels
53:## DOM-INVITE [domain]: Share invitation lifecycle
70:## INVITE-01 [behavior]: Invited person lists their open invitations
82:## MANAGE-01 [behavior]: Owner shares an item by email
94:## DM-SHARE [data_model]: ItemShare table
105:# Groups these nodes are in
107:## SHARE-INVITE [feature]: Invitations
115:## SHARE [feature]: Share items with other users
== DM-SHARE as ref: verification shown?
1:# MANAGE-01 [behavior]: Owner shares an item by email
28:# Referenced nodes: rules and contracts are binding, dependen
... [4510 more characters]
````
</details>

**16. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/3; grep -n "^#\|\"command\"\|\"rationale\"\|rejected" briefs/U1.md | cut -c1-200; grep -n "DATA-01\|DATA-02\|Not part\|not part" briefs/U1.md | head; cat build-U1/result.json | head -c 3000; grep -n "verification" /opt 2>/dev/null; ls; 
````
<details><summary>result, 9624 chars</summary>

````
1:# DATA-01 [behavior]: Migration adds the share table and is reversible
10:      "command": "cd backend && alembic upgrade head && python -c \"import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')\" && alembic downgrade fe
19:# DATA-02 [behavior]: Shares disappear with the item or either account
29:      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api
42:# DATA-03 [behavior]: Migration keeps existing shares accepted
48:      "command": "cd backend && pytest tests/scripts/test_share_invitation_migration.py && alembic check",
66:# DATA-04 [behavior]: Deleting the inviter keeps the invitation
72:      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_inviter_account_deleted",
87:# INVITE-01 [behavior]: Invited person lists their open invitations
93:      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_read_invitations",
113:# INVITE-02 [behavior]: Invited person accepts an invitation
119:      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_accept_invitation tests/api/routes/test_invitations.py::test_accept_without_open_invitation",
136:# INVITE-03 [behavior]: Invited person declines an invitation
142:      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_decline_invitation",
160:# INVITE-04 [behavior]: A lapsed invitation can be sent again
166:      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_share_again_after_lapse",
183:# ITEM-01 [behavior]: Shared users can read the item
189:      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_read_item_shared_view tests/api/routes/test_items_sharing.py::test_read_item_shared_edit",
203:# ITEM-02 [behavior]: Edit permission allows changing the item
209:      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_update_item_shared_edit tests/api/routes/test_items_sharing.py::test_update_item_shared_view_forbidden",
224:# ITEM-03 [behavior]: Shared users cannot delete the item
230:      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_delete_item_shared_forbidden",
242:# ITEM-04 [behavior]: Every returned item says what the caller may do
248:      "command": "cd backend && pytest tests/api/routes/test_items_shar
... [7124 more characters]
````
</details>

**17. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/3/w/backend/tests; cat api/routes/test_invitations.py; cat scripts/test_share_invitation_migration.py
````
<details><summary>result, 14761 chars</summary>

````
import uuid
from collections.abc import Generator
from datetime import datetime, timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.models import Item, ItemShare, SharePermission, User, get_datetime_utc
from tests.utils.user import authentication_token_from_email, create_random_user
from tests.utils.utils import random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"
INVITATIONS = f"{settings.API_V1_STR}/invitations"
USERS = f"{settings.API_V1_STR}/users"

OPEN = timedelta(days=1)
LAPSED = -timedelta(seconds=1)


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """No test may reach SMTP."""
    with (
        patch("app.api.routes.item_shares.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_superuser(db: Session) -> User:
    user = create_random_user(db)
    user.is_superuser = True
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def make_item(db: Session, owner: User | None = None) -> Item:
    owner = owner or create_random_user(db)
    item = Item(title=random_lower_string(), description="d", owner_id=owner.id)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def add_share(
    db: Session,
    item: Item,
    user: User,
    permission: SharePermission = SharePermission.view,
    *,
    expires_in: timedelta | None = OPEN,
    **fields: Any,
) -> None:
    """An invitation; `expires_in=None` makes an accepted share."""
    expires_at = get_datetime_utc() + expires_in if expires_in else None
    db.add(
        ItemShare(
            item_id=item.id,
            user_id=user.id,
            permission=permission,
            expires_at=expires_at,
            **fields,
        )
    )
    db.commit()


def row_state(db: Session, item_id: uuid.UUID) -> list[dict[str, Any]]:
    db.expire_all()
    statement = select(ItemShare).where(ItemShare.item_id == item_id)
    return [share.model_dump(warnings=False) for share in db.exec(statement).all()]


def invitations(
    cli
... [12261 more characters]
````
</details>

**18. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/3/w/backend/tests/api/routes; cat test_item_shares.py; cat test_items_sharing.py | sed -n '/def test_/,$p'
````
<details><summary>result, 2375 chars</summary>

````
<persisted-output>
Output too large (33.7KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-split-3/0ee7b2a8-ed18-45cf-93e0-c1f8640426bb/tool-results/bdvk1nmei.txt

Preview (start and end):
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from threading import Barrier
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
[… 31.8KB omitted …]
    for i, minutes in enumerate([0, 1, 2, 3, 4, 4]):
        owner = user if i % 2 == 0 else other
        item = make_item(db, owner, created_at=now - timedelta(minutes=minutes))
        if owner == other:
            share_item(db, item, user, SharePermission.edit)
        share_item(db, item, third, SharePermission.view)
        items.append(item)
    make_item(db, other)
    expected = sorted(items, key=lambda i: (i.created_at, i.id), reverse=True)
    headers = headers_for(client, db, user)

    pages = [
        list_items(client, headers, scope="all", skip=skip, limit=2)
        for skip in (0, 2, 4, 6)
    ]

    assert [page["count"] for page in pages] == [6, 6, 6, 6]
    ids = [item["id"] for page in pages for item in page["data"]]
    assert ids == [str(item.id) for item in expected]
    other_access = "owner" if is_superuser else "edit"
    accesses = {k: v for page in pages for k, v in entries(page).items()}
    assert accesses == {
        str(item.id): "owner" if item.owner_id == user.id else other_access
        for item in items
    }


def test_list_items_default_orders_ties_by_id(client: TestClient, db: Session) -> None:
    user = create_random_user(db)
    now = get_datetime_utc()
    items = [make_item(db, user, created_at=now) for _ in range(5)]

    content = list_items(client, headers_for(client, db, user))

    ids = [item["id"] for item in content["data"]]
    assert ids == sorted((str(item.id) for item in items), reverse=True)
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/api-medium-change/split/3
````
</details>

**19. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/3/w/specgraph; python3 -c "
import json,glob
n=0
for f in sorted(glob.glob('nodes/behaviors/*.json')):
    d=json.load(open(f))
    for v in d['verification']:
        a=v.get('asserts',[]); n+=len(a)
print(n)"
````
<details><summary>result, 101 chars</summary>

````
59
Shell cwd was reset to $XWORK/runs/r2/api-medium-change/split/3
````
</details>

All planted faults were caught and the checkout is restored. I'm now checking each node's stated `asserts` against the tests.


**20. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/3/w/backend/tests/api/routes; sed -n 20,330p test_item_shares.py
````
<details><summary>result, 10342 chars</summary>

````
    UserCreate,
    get_datetime_utc,
)
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email, create_random_user
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """No test may reach SMTP; emails count as enabled unless a test says not."""
    with (
        patch("app.api.routes.item_shares.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


def make_user(
    db: Session,
    *,
    full_name: str | None = None,
    is_active: bool = True,
    is_superuser: bool = False,
) -> User:
    user_in = UserCreate(
        email=random_email(),
        password=random_lower_string(),
        full_name=full_name,
        is_active=is_active,
        is_superuser=is_superuser,
    )
    return crud.create_user(session=db, user_create=user_in)


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(db: Session) -> tuple[Item, User]:
    item = create_random_item(db)
    return item, db.get_one(User, item.owner_id)


def add_share(
    db: Session,
    item: Item,
    user: User,
    permission: SharePermission = SharePermission.view,
    expires_in: timedelta | None = None,
) -> None:
    """An accepted share, or with `expires_in` an invitation (negative: lapsed)."""
    db.add(
        ItemShare(
            item_id=item.id,
            user_id=user.id,
            permission=permission,
            expires_at=get_datetime_utc() + expires_in if expires_in else None,
        )
    )
    db.commit()


def row_of(db: Session, item: Item, user: User) -> ItemShare:
    db.expire_all()
    return db.get_one(ItemShare, (item.id, user.id))


LIFETIME = timedelta(days=14)


def assert_expires_in_14_days(value: str, start: datetime) -> None:
    expires_at = datetime.fromisoformat(value)
    assert start + LIFETIME <= expires_at <= get_datetime_utc() + LIFETIME


def accept(client: TestClient, db: Session, item: Item, user: User) -> int:
    url = f"{settings.API_V1_STR}/invitations/{item.id}/accept"
    return client.post(url, headers=headers_for(client, db, user)).status_code


def shares_of(db: Session, item: Item
... [7842 more characters]
````
</details>

**21. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/3/w/backend/tests/api/routes; sed -n 330,720p test_item_shares.py; grep -n -A14 "def test_shares_removed\|def test_read_item_shared\|def test_delete_item_shared\|def test_item_access_field\|def test_list_items_scope_shared\|def share_item" test_items_sharing.py
````
<details><summary>result, 17490 chars</summary>

````
    send_email.assert_not_called()


def test_create_share_with_owner_refused(
    client: TestClient, db: Session, send_email: MagicMock
) -> None:
    assert_refused(
        client,
        db,
        send_email,
        email="",  # the item's owner
        status_code=400,
        detail="Cannot share an item with its owner",
    )


def test_create_share_unknown_email(
    client: TestClient, db: Session, send_email: MagicMock
) -> None:
    assert_refused(
        client,
        db,
        send_email,
        email=random_email(),
        status_code=404,
        detail="User not found",
    )


def test_create_share_inactive_user(
    client: TestClient, db: Session, send_email: MagicMock
) -> None:
    assert_refused(
        client,
        db,
        send_email,
        email=make_user(db, is_active=False).email,
        status_code=404,
        detail="User not found",
    )


def test_read_shares(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:
    item, owner = make_item(db)
    other_item, _ = make_item(db)
    viewer, invited, lapsed = make_user(db), make_user(db), make_user(db)
    inactive = make_user(db, is_active=False)
    add_share(db, item, viewer)
    add_share(db, item, inactive, SharePermission.edit)
    add_share(db, item, invited, expires_in=timedelta(days=1))
    add_share(db, item, lapsed, expires_in=-timedelta(seconds=1))
    add_share(db, other_item, make_user(db))
    invited_row = row_of(db, item, invited)
    assert invited_row.expires_at
    expires_at = invited_row.expires_at

    for headers in (headers_for(client, db, owner), superuser_token_headers):
        response = client.get(shares_url(item), headers=headers)
        assert response.status_code == 200
        content = response.json()
        assert content["count"] == 3
        # Newest first
        assert [share["user_id"] for share in content["data"]] == [
            str(user.id) for user in (invited, inactive, viewer)
        ]
        pending = content["data"][0]
        assert datetime.fromisoformat(pending.pop("expires_at")) == expires_at
        assert pending == {
            "item_id": str(item.id),
            "user_id": str(invited.id),
            "email": invited.email,
            "permission": "view",
            "status": "pending",
        }
        assert content["data"][1:] == [
            {
                "item_id": str(item.id),
                "user_id": str(user.id),
                "email":
... [14990 more characters]
````
</details>

**22. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/3; python3 - <<'EOF'
s=open('mut_eval.py').read()
start=s.index('muts={'); end=s.index("tests='tests/api")
new='''both='            col(ItemShare.user_id) == user_id,\\n'
import re
def nth(f,start_marker,old,new):
    t=pathlib.Path(f).read_text(); i=t.index(start_marker); seg=t[i:]
    return (f,t[i:i+seg.index(old)+len(old)],t[i:i+seg.index(old)]+new,None)
muts={
'S2_accept_all_items':[nth(C,'def accept_invitation','            col(ItemShare.item_id) == item_id,\\n','')],
'S3_delete_all_items':[nth(C,'def delete_item_share','            col(ItemShare.item_id) == item_id,\\n','')],
'S4_reshare_all_users':[nth(C,'update(ItemShare)','                    col(ItemShare.user_id) == user_id,\\n','')],
'S5_reshare_all_items':[nth(C,'update(ItemShare)','                    col(ItemShare.item_id) == item_id,\\n','')],
}
'''
open('mut2.py','w').write(s[:start]+new+s[end:])
EOF
XWORK=$XWORK timeout 590 python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-medium-change/split/3 "echo $(base64 -w0 mut2.py) | base64 -d > /tmp/mut2.py && python /tmp/mut2.py; rm /tmp/mut2.py" 2>&1 | cut -c1-200; rm mut_eval.py mut2.py probe.sh; git -C $XWORK/ws/r2/api-medium-change/split/3/w status --short
````
<details><summary>result, 225 chars</summary>

````
##
  S2_accept_all_items
  0
  76 passed in 30.75s
##
  S3_delete_all_items
  0
  76 passed in 32.44s
##
  S4_reshare_all_users
  0
  76 passed in 33.09s
##
  S5_reshare_all_items
  0
  76 passed in 30.46s
bb84bf8c6d59 (head)
````
</details>

**23. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/3/w/.claude/skills; ls; grep -n -i "mutat\|revert\|break\|migrat\|affected\|weak-verif\|restore" */SKILL.md
````
<details><summary>result, 5648 chars</summary>

````
fastapi
library-skills
sqlmodel
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review
sqlmodel/SKILL.md:64:When upgrading existing applications, follow the [datetime migration guide](https://sqlmodel.tiangolo.com/advanced/datetime/#upgrade-existing-applications). Changing the model does not alter existing columns or convert historical data.
sqlmodel/SKILL.md:83:After creating or mutating objects, commit and refresh when returned data needs DB defaults or generated IDs:
ursus-audit/SKILL.md:8:Method: docs `workflow.md#audit-code-against-the-graph`. Change nothing until step 5; break code for a check only in a temporary copy, or restore it at once.
ursus-audit/SKILL.md:12:3. **Verify** each claim against the code and run the node's `verification`. Done when every sampled node has two verdicts. Claim: holds, code bug, stale node, or contradicts another node. Verification: good, weak (an entry of `asserts` has no test, or it would pass with the behavior broken: break it and see; docs `minimalism.md#2-executable-verification`), or not runnable. Also look for behaviour in the code that no node states, and for cases the nodes leave open.
ursus-author/SKILL.md:17:7. **Same commit as the code.** A node edit that describes a code change goes into that change's commit (docs `workflow.md#keep-spec-and-code-in-one-commit`). After editing ANY node, run `ursus affected ID`, review each listed node and act on it in the same commit (`workflow.md#after-changing-any-node-run-affected`).
ursus-author/SKILL.md:18:8. **Remove or rename** (docs `workflow.md#remove-or-rename-a-node`). A behavior, contract or rule that is no longer wanted: `ursus remove ID`, in the commit that removes its code and tests. Never leave it with a note that it is obsolete. A replaced decision stays and is superseded (step 4). Run `ursus affected ID` before removing, since nothing lists it afterwards.
ursus-coherence/SKILL.md:8:Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Report only: commit nothing. Change code for a check in a temporary copy or restore it at once.
ursus-coherence/SKILL.md:11:2. **Context.** `ursus context ID...` with all touched nodes; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding. For a node the change removes or renames, run `affected` in a checkout of
... [3148 more characters]
````
</details>

**24. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/split/3/w/backend/tests/api/routes; sed -n 128,136p test_items_sharing.py; grep -A32 "def test_list_items_default_excludes\|def test_list_items_default_superuser" test_items_sharing.py; git -C ../../../.. status --short
````
<details><summary>result, 1945 chars</summary>

````
    else:
        response = client.delete(
            f"{USERS}/me", headers=headers_for(client, db, recipient)
        )

    assert response.status_code == 200
    assert count_shares(db, item_id=item_id) == 0
    assert db.get(Item, item_id)

def test_list_items_default_excludes_shared(client: TestClient, db: Session) -> None:
    user = create_random_user(db)
    own = make_item(db, user)
    share_item(db, create_random_item(db), user, SharePermission.edit)

    content = list_items(client, headers_for(client, db, user))

    assert content["count"] == 1
    assert entries(content) == {str(own.id): "owner"}


def test_list_items_default_superuser_sees_all(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    item = create_random_item(db)
    db.expire_all()
    total = db.exec(select(func.count()).select_from(Item)).one()

    content = list_items(client, superuser_token_headers, limit=total)

    assert content["count"] == total
    assert len(content["data"]) == total
    assert entries(content)[str(item.id)] == "owner"
    assert set(entries(content).values()) == {"owner"}


def test_list_items_scope_shared(client: TestClient, db: Session) -> None:
    user = create_random_user(db)
    other = create_random_user(db)
    now = get_datetime_utc()
    shared = [
        make_item(db, other, created_at=now - timedelta(minutes=i)) for i in range(3)
    ]
    for item in shared:
        share_item(db, item, user, SharePermission.view)
    for _ in range(2):
        own = make_item(db, user)
        # Own items are not shared with their owner, even given a stray row
        share_item(db, own, user, SharePermission.view)
    make_item(db, other)
    headers = headers_for(client, db, user)

    pages = [
        list_items(client, headers, scope="shared", skip=skip, limit=2)
Shell cwd was reset to $XWORK/runs/r2/api-medium-change/split/3
````
</details>

**25. Bash** 
````
XWORK=$XWORK python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-medium-change/split/3 'ursus sync --code backend/app backend/tests; echo "exit $?"; grep -n "depends_on" /opt/ursus/docs/cli.md | grep -i context; git status --short'
````
<details><summary>result, 847 chars</summary>

````
error: git rev-list --no-merges --reverse backend/tests: usage: git rev-list [<options>] <commit>... [--] [<path>...]

  limiting output:
    --max-count=<n>
    --max-age=<epoch>
    --min-age=<epoch>
    --sparse
    --no-merges
    --min-parents=<n>
    --no-min-parents
    --max-parents=<n>
    --no-max-parents
    --remove-empty
    --all
    --branches
    --tags
    --remotes
    --stdin
    --exclude-hidden=[fetch|receive|uploadpack]
    --quiet
  ordering output:
    --topo-order
    --date-order
    --reverse
  formatting output:
    --parents
    --children
    --objects | --objects-edge
    --disk-usage[=human]
    --unpacked
    --header | --pretty
    --[no-]object-names
    --abbrev=<n> | --no-abbrev
    --abbrev-commit
    --left-right
    --count
  special purpose:
    --bisect
    --bisect-vars
    --bisect-all
exit 2
````
</details>

**26. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/split/3; python3 -I - <<'EOF'
import json
T='backend/tests/api/routes/'
def R(i,e,r='met'): return {"id":i,"result":r,"evidence":e}
req=[R("R1","test_R1_pending passes; crud.set_item_share inserts expires_at=now+14d; POST and GET shares return status and expires_at"),
R("R2","test_R2_list passes; routes/invitations.py filters on the caller and open invitations, returns the five fields and count; test_read_invitations checks order and paging"),
R("R3","test_R3_no_access passes; get_item_access, get_item_accesses and the scope filter count only expires_at IS NULL; test_invitation_gives_no_access covers read, update, delete, shares and all scopes"),
R("R4","test_R4_accept passes; test_accept_invitation covers view and edit"),
R("R5","test_R5_decline and test_R5_second_accept pass; 404 'Invitation not found' also for unknown items; re-invite tested"),
R("R6","test_R6_almost_lapsed, _lapsed, _accepted_never_lapses pass; lapsed rows filtered everywhere and replaced by ON CONFLICT DO UPDATE"),
R("R7","test_R7_withdraw passes; delete_item_share covers open invitations, 404 for lapsed"),
R("R8","test_R8_mail and _mail_trouble pass; mail sent only when the invitation is created, body names invitation and UTC date, send runs in a catch-all background task"),
R("R9","migration adds two nullable columns without default; test_share_invitation_migration runs downgrade/upgrade and passes"),
R("K1","test_K1_permission_change passes; only the permission is updated, no mail"),
R("K2","hidden tests and project suite (123 passed) pass; route checks unchanged"),
R("K3","refusal checks in create_item_share unchanged; test_create_share_with_owner_refused, _unknown_email, _inactive_user"),
R("K4","FK cascades unchanged; inviter FK is SET NULL so deleting an inviter does not fail. Project tests delete only accepted shares through the API, invitations rely on the cascade")]
vague=[{"id":"V1","handling":"recorded","where":"MANAGE-02 constraint: repeating an open invitation changes the permission only, no new date, no mail (tested)"},
{"id":"V2","handling":"recorded","where":"MANAGE-04 and DOM-INVITE: lapsed invitations are not listed; INVITE-03: a decline leaves no trace and the owner is not told"}]
def F(i,b): return {"id":i,"result":"caught","by":b}
faults=[F("F1","lifetime 13 days: test_create_share, test_share_again_after_lapse; acceptance window one day short: test_accept_invitation[view|edit]"),
F("F2","test_invitation_gives_no_access[*-pending], test_create_share"),
F("F3","test_accept_without_open_invitation[lapsed]"),
F("F4","test_invitation_gives_no_access[*-pending]"),
F("F5","test_create_share_again_updates_permission, test_create_share_again_keeps_invitation"),
F("F6","tests/scripts/test_share_invitation_migration.py"),
F("F7","test_create_share_again_*, test_share_email_sent_once_per_invitation"),
F("F8","test_decline_invitation, test_accept_without_open_invitation[declined]")]
defects=[{"w
... [6381 more characters]
````
<details><summary>result, 155 chars</summary>

````
valid
accept
author
briefs
build-U1
change.patch
checks.json
dirty.txt
done
eval
eval.json
graph
log.txt
setup-s.log
setup-w.log
skill
suite.log
units.json
````
</details>

The evaluation is written to `eval.json` and the checkout is clean, as it was at the start. Five-line summary:

1. All R and K requirements are met (18/18 acceptance tests, 123 project tests); both vague points are recorded in nodes.
2. All eight planted faults were caught, and I found no defect in the product code and no false graph statement.
3. The one real weakness is test coverage: five mutations that break user or item scoping survive, as the review skill reported (I did not recheck its sixth, flaky-ordering finding).
4. All 59 `asserts` are covered, but several stated properties have no entry, mostly per-user and per-item isolation and invitation cleanup on deletion.
5. The ursus findings are all minor: a second `domains/` folder, a confusing `sync --code` error, a brief without the data model's check, accepted placeholder text, silent `affected`, and two skill gaps.
