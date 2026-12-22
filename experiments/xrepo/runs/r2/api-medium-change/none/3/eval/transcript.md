# 3 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/api-medium-change; cat request.md requirements.json; ls -R accept; R=$XWORK/runs/r2/api-medium-change/none/3; ls -R $R; cat $R/checks.json | head -c 6000
````
<details><summary>result, 8005 chars</summary>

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
... [5505 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/none/3/w; git status --short; git log --stat --format='--- %h %s%n%b'; 
````
<details><summary>result, 17749 chars</summary>

````
--- 44b8304 ✨ Make sharing an item an invitation
Sharing an item now creates an invitation that grants no access until the
invited user accepts it, and that lapses after 14 days.

- Add GET /invitations/ and POST /invitations/{item_id}/accept and /decline
- Add `status` and `expires_at` to the share responses
- Add itemshare.expires_at (empty means accepted) and invited_by_id;
  existing shares stay accepted. Downgrading deletes unaccepted invitations
- Reword the email as an invitation with its deadline


 ...d7b5fb23_add_invitation_columns_to_itemshare.py |  33 ++
 backend/app/api/main.py                            |   3 +-
 backend/app/api/routes/invitations.py              |  85 ++++++
 backend/app/api/routes/item_shares.py              |  74 +++--
 backend/app/api/routes/items.py                    |   1 +
 backend/app/crud.py                                | 133 ++++++--
 backend/app/email-templates/item_shared.html       |   2 +-
 backend/app/models.py                              |  30 +-
 backend/app/utils.py                               |   5 +-
 backend/tests/api/routes/test_invitations.py       | 340 +++++++++++++++++++++
 backend/tests/api/routes/test_item_shares.py       |  27 +-
 frontend/src/client/index.ts                       |   4 +-
 frontend/src/client/sdk.gen.ts                     |  96 +++++-
 frontend/src/client/types.gen.ts                   | 303 ++++++++++++++++++
 packages/react-email/emails/item_shared.tsx        |  16 +-
 15 files changed, 1079 insertions(+), 73 deletions(-)
--- 011cac1 Initial commit


 .agents/skills/fastapi                             |    1 +
 .agents/skills/library-skills/.library-skills.json |    4 +
 .agents/skills/library-skills/SKILL.md             |   37 +
 .agents/skills/sqlmodel                            |    1 +
 .claude/skills/fastapi                             |    1 +
 .claude/skills/library-skills/.library-skills.json |    4 +
 .claude/skills/library-skills/SKILL.md             |   37 +
 .claude/skills/sqlmodel                            |    1 +
 .dockerignore                                      |   10 +
 .env                                               |   18 +
 .fastapicloudignore                                |    2 +
 .gitattributes                                     |    2 +
 .github/artifact-viewer.yml                        |    4 +
 .github/dependabot.yml                             |   77 +
 .github/latest-changes.y
... [15249 more characters]
````
</details>

**3. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/none/3/w; git diff 011cac1 HEAD -- backend/app backend/tests/api/routes/test_item_shares.py packages
````
<details><summary>result, 2358 chars</summary>

````
<persisted-output>
Output too large (41.1KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-none-3/e7bdedd0-98c0-4c67-8190-58280860ec83/tool-results/b0a3qvej0.txt

Preview (first 2KB):
diff --git a/backend/app/alembic/versions/65bdd7b5fb23_add_invitation_columns_to_itemshare.py b/backend/app/alembic/versions/65bdd7b5fb23_add_invitation_columns_to_itemshare.py
new file mode 100644
index 0000000..a060eb4
--- /dev/null
+++ b/backend/app/alembic/versions/65bdd7b5fb23_add_invitation_columns_to_itemshare.py
@@ -0,0 +1,33 @@
+"""Add invitation columns to itemshare
+
+Revision ID: 65bdd7b5fb23
+Revises: c7da77eb8a43
+Create Date: 2026-12-22 18:37:05.660001
+
+"""
+from alembic import op
+import sqlalchemy as sa
+
+
+# revision identifiers, used by Alembic.
+revision = '65bdd7b5fb23'
+down_revision = 'c7da77eb8a43'
+branch_labels = None
+depends_on = None
+
+
+def upgrade():
+    # Existing shares get no expires_at, which means they are accepted
+    op.add_column('itemshare', sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True))
+    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
+    op.create_index(op.f('ix_itemshare_invited_by_id'), 'itemshare', ['invited_by_id'], unique=False)
+    op.create_foreign_key('itemshare_invited_by_id_fkey', 'itemshare', 'user', ['invited_by_id'], ['id'], ondelete='SET NULL')
+
+
+def downgrade():
+    # Without expires_at, an unaccepted invitation would turn into a share
+    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
+    op.drop_constraint('itemshare_invited_by_id_fkey', 'itemshare', type_='foreignkey')
+    op.drop_index(op.f('ix_itemshare_invited_by_id'), table_name='itemshare')
+    op.drop_column('itemshare', 'invited_by_id')
+    op.drop_column('itemshare', 'expires_at')
diff --git a/backend/app/api/main.py b/backend/app/api/main.py
index 79b468f..6cdd0af 100644
--- a/backend/app/api/main.py
+++ b/backend/app/api/main.py
@@ -1,6 +1,6 @@
 from fastapi import APIRouter
 
-from app.api.routes import item_shares, items, login, private, users, utils
+from app.api.routes import invitations, item_shares, items, login, private, users, utils
...
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/api-medium-change/none/3
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r2/api-medium-change/none/3/w; cat backend/app/crud.py backend/tests/api/routes/test_invitations.py; cat /home/user/ursus/experiments/xrepo/cases/api-medium-change/accept/test_accept.py
````
<details><summary>result, 2301 chars</summary>

````
<persisted-output>
Output too large (31.3KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-none-3/e7bdedd0-98c0-4c67-8190-58280860ec83/tool-results/bb69409m5.txt

Preview (first 2KB):
import uuid
from collections.abc import Sequence
from datetime import datetime, timedelta
from typing import Any

from sqlalchemy import ColumnElement
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemCreate,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
    UserUpdate,
    get_datetime_utc,
)


def create_user(*, session: Session, user_create: UserCreate) -> User:
    db_obj = User.model_validate(
        user_create, update={"hashed_password": get_password_hash(user_create.password)}
    )
    session.add(db_obj)
    session.commit()
    session.refresh(db_obj)
    return db_obj


def update_user(*, session: Session, db_user: User, user_in: UserUpdate) -> Any:
    user_data = user_in.model_dump(exclude_unset=True)
    extra_data = {}
    if "password" in user_data:
        password = user_data["password"]
        hashed_password = get_password_hash(password)
        extra_data["hashed_password"] = hashed_password
    db_user.sqlmodel_update(user_data, update=extra_data)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user


def get_user_by_email(*, session: Session, email: str) -> User | None:
    statement = select(User).where(User.email == email)
    session_user = session.exec(statement).first()
    return session_user


# Dummy hash to use for timing attack prevention when user is not found
# This is an Argon2 hash of a random password, used to ensure constant-time comparison
DUMMY_HASH = "$argon2id$v=19$m=65536,t=3,p=4$MjQyZWE1MzBjYjJlZTI0Yw$YTU4NGM5ZTZmYjE2NzZlZjY0ZWY3ZGRkY2U2OWFjNjk"


def authenticate(*, session: Session, email: str, password: str) -> User | None:
    db_user = get_user_by_email(session=session, email=email)
    if not db_user:
...
</persisted-output>
Shell cwd was reset to $XWORK/runs/r2/api-medium-change/none/3
````
</details>

**5. Bash** 
````
R=$XWORK/runs/r2/api-medium-change/none/3; cat $R/build/worklog.md | head -200; tail -60 $R/build/transcript.md; cat $R/dirty.txt
````
<details><summary>result, 4365 chars</summary>

````
# Work log: sharing becomes an invitation

- **pytest from the repository root** (minor): ran `pytest` at the root for a baseline; collection failed with missing settings (FIRST_SUPERUSER etc.). Wanted it to run or to say where to run it. Ran it from `backend/`, as the workstation notes say.
- **Frontend dependencies missing** (minor): there was no `node_modules`, although dependencies were described as installed. It is needed to export the email template and generate the client. `bun install --frozen-lockfile` installed them and left the lockfile unchanged.
- **Autogenerated migration** (minor): `alembic revision --autogenerate` produced `sqlmodel.sql.sqltypes.UTCDateTime()` (earlier migration uses `sa.DateTime(timezone=True)`), an unnamed foreign key whose downgrade would fail, and a downgrade that would have turned pending invitations into shares. Rewrote it by hand.
- **No sharing UI** (major, a guess about scope): the frontend has no screen for shares or invitations, yet the email links to the dashboard. The request only describes API endpoints, so I built no UI. The invited person cannot accept from the web app.
EOF
git commit -q -F - <<'EOF'
✨ Make sharing an item an invitation

Sharing an item now creates an invitation that grants no access until the
invited user accepts it, and that lapses after 14 days.

- Add GET /invitations/ and POST /invitations/{item_id}/accept and /decline
- Add `status` and `expires_at` to the share responses
- Add itemshare.expires_at (empty means accepted) and invited_by_id;
  existing shares stay accepted. Downgrading deletes unaccepted invitations
- Reword the email as an invitation with its deadline
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 73 chars</summary>

````
tsc 0
44b8304 ✨ Make sharing an item an invitation
011cac1 Initial commit
````
</details>

Sharing is now an invitation: the invited person gets no access until they accept, and invitations lapse after 14 days. It's committed as one commit (`44b8304`).

**Before you release this:** people can only accept through the API. The web app has no screens for sharing or invitations, and you didn't ask for any, so I built none. The email's button still opens the dashboard, where the invited person finds nothing to accept. You'll probably want an invitations page, or a client that calls these endpoints, before real users get these emails.

**What I built**
- `GET /invi
... [1865 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-none-3/e7bdedd0-98c0-4c67-8190-58280860ec83/tool-results/b0a3qvej0.txt"
}
````
<details><summary>result, 42218 chars</summary>

````
1	diff --git a/backend/app/alembic/versions/65bdd7b5fb23_add_invitation_columns_to_itemshare.py b/backend/app/alembic/versions/65bdd7b5fb23_add_invitation_columns_to_itemshare.py
2	new file mode 100644
3	index 0000000..a060eb4
4	--- /dev/null
5	+++ b/backend/app/alembic/versions/65bdd7b5fb23_add_invitation_columns_to_itemshare.py
6	@@ -0,0 +1,33 @@
7	+"""Add invitation columns to itemshare
8	+
9	+Revision ID: 65bdd7b5fb23
10	+Revises: c7da77eb8a43
11	+Create Date: 2026-12-22 18:37:05.660001
12	+
13	+"""
14	+from alembic import op
15	+import sqlalchemy as sa
16	+
17	+
18	+# revision identifiers, used by Alembic.
19	+revision = '65bdd7b5fb23'
20	+down_revision = 'c7da77eb8a43'
21	+branch_labels = None
22	+depends_on = None
23	+
24	+
25	+def upgrade():
26	+    # Existing shares get no expires_at, which means they are accepted
27	+    op.add_column('itemshare', sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True))
28	+    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
29	+    op.create_index(op.f('ix_itemshare_invited_by_id'), 'itemshare', ['invited_by_id'], unique=False)
30	+    op.create_foreign_key('itemshare_invited_by_id_fkey', 'itemshare', 'user', ['invited_by_id'], ['id'], ondelete='SET NULL')
31	+
32	+
33	+def downgrade():
34	+    # Without expires_at, an unaccepted invitation would turn into a share
35	+    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
36	+    op.drop_constraint('itemshare_invited_by_id_fkey', 'itemshare', type_='foreignkey')
37	+    op.drop_index(op.f('ix_itemshare_invited_by_id'), table_name='itemshare')
38	+    op.drop_column('itemshare', 'invited_by_id')
39	+    op.drop_column('itemshare', 'expires_at')
40	diff --git a/backend/app/api/main.py b/backend/app/api/main.py
41	index 79b468f..6cdd0af 100644
42	--- a/backend/app/api/main.py
43	+++ b/backend/app/api/main.py
44	@@ -1,6 +1,6 @@
45	 from fastapi import APIRouter
46	 
47	-from app.api.routes import item_shares, items, login, private, users, utils
48	+from app.api.routes import invitations, item_shares, items, login, private, users, utils
49	 from app.core.config import settings
50	 
51	 api_router = APIRouter()
52	@@ -9,6 +9,7 @@ api_router.include_router(users.router)
53	 api_router.include_router(utils.router)
54	 api_router.include_router(items.router)
55	 api_router.include_router(item_shares.router)
56	+api_router.include_router(invitations.router)
57	 
58	 
59	 if settings.FASTAPI_ENV == "development":
60
... [39718 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-medium-change-none-3/e7bdedd0-98c0-4c67-8190-58280860ec83/tool-results/bb69409m5.txt"
}
````
<details><summary>result, 35188 chars</summary>

````
1	import uuid
2	from collections.abc import Sequence
3	from datetime import datetime, timedelta
4	from typing import Any
5	
6	from sqlalchemy import ColumnElement
7	from sqlalchemy.dialects.postgresql import insert
8	from sqlmodel import Session, col, delete, or_, select, update
9	
10	from app.core.security import get_password_hash, verify_password
11	from app.models import (
12	    Item,
13	    ItemAccess,
14	    ItemCreate,
15	    ItemShare,
16	    SharePermission,
17	    User,
18	    UserCreate,
19	    UserUpdate,
20	    get_datetime_utc,
21	)
22	
23	
24	def create_user(*, session: Session, user_create: UserCreate) -> User:
25	    db_obj = User.model_validate(
26	        user_create, update={"hashed_password": get_password_hash(user_create.password)}
27	    )
28	    session.add(db_obj)
29	    session.commit()
30	    session.refresh(db_obj)
31	    return db_obj
32	
33	
34	def update_user(*, session: Session, db_user: User, user_in: UserUpdate) -> Any:
35	    user_data = user_in.model_dump(exclude_unset=True)
36	    extra_data = {}
37	    if "password" in user_data:
38	        password = user_data["password"]
39	        hashed_password = get_password_hash(password)
40	        extra_data["hashed_password"] = hashed_password
41	    db_user.sqlmodel_update(user_data, update=extra_data)
42	    session.add(db_user)
43	    session.commit()
44	    session.refresh(db_user)
45	    return db_user
46	
47	
48	def get_user_by_email(*, session: Session, email: str) -> User | None:
49	    statement = select(User).where(User.email == email)
50	    session_user = session.exec(statement).first()
51	    return session_user
52	
53	
54	# Dummy hash to use for timing attack prevention when user is not found
55	# This is an Argon2 hash of a random password, used to ensure constant-time comparison
56	DUMMY_HASH = "$argon2id$v=19$m=65536,t=3,p=4$MjQyZWE1MzBjYjJlZTI0Yw$YTU4NGM5ZTZmYjE2NzZlZjY0ZWY3ZGRkY2U2OWFjNjk"
57	
58	
59	def authenticate(*, session: Session, email: str, password: str) -> User | None:
60	    db_user = get_user_by_email(session=session, email=email)
61	    if not db_user:
62	        # Prevent timing attacks by running password verification even when user doesn't exist
63	        # This ensures the response time is similar whether or not the email exists
64	        verify_password(password, DUMMY_HASH)
65	        return None
66	    verified, updated_password_hash = verify_password(password, db_user.hashed_password)
67	    if not verified:
68	        return None
69
... [32688 more characters]
````
</details>

**8. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/none/3
cat > eval/faults.py <<'EOF'
import subprocess,pathlib,os
os.chdir('/work')
top=subprocess.run('git rev-parse --show-toplevel',shell=True,capture_output=True,text=True).stdout.strip()
os.chdir(top)
if not os.path.isdir('backend'): os.chdir(next(p for p in pathlib.Path('.').iterdir() if (p/'backend').is_dir()))
C='backend/app/crud.py'; I='backend/app/api/routes/items.py'; S='backend/app/api/routes/item_shares.py'
M='backend/app/alembic/versions/65bdd7b5fb23_add_invitation_columns_to_itemshare.py'
F={
'F1':[(C,'timedelta(days=14)','timedelta(days=13)',1)],
'F1b':[(C,'            invitation_is_open(get_datetime_utc()),\n        )\n        .values(expires_at=None)','            invitation_is_open(get_datetime_utc() + timedelta(days=1)),\n        )\n        .values(expires_at=None)',1)],
'F2':[(C,'        share_is_accepted(),\n    )\n    share = session','        share_exists(get_datetime_utc()),\n    )\n    share = session',1)],
'F3':[(C,'            invitation_is_open(get_datetime_utc()),\n        )\n        .values(expires_at=None)','            col(ItemShare.expires_at).is_not(None),\n        )\n        .values(expires_at=None)',1)],
'F4':[(I,'        crud.share_is_accepted(),\n','',1)],
'F5':[(C,'.values(permission=permission)\n','.values(permission=permission, expires_at=func.coalesce(col(ItemShare.expires_at), now + INVITATION_LIFETIME))\n',1),(C,'from sqlalchemy import ColumnElement\n','from sqlalchemy import ColumnElement, func\n',1)],
'F6':[(M,"    op.add_column('itemshare', sa.Column('invited_by_id'","    op.execute(\"UPDATE itemshare SET expires_at = now() + interval '14 days'\")\n    op.add_column('itemshare', sa.Column('invited_by_id'",1)],
'F7':[(S,'if is_new and expires_at and settings.emails_enabled:','if (is_new or not expires_at) and settings.emails_enabled:',1),(S,'expires_at=expires_at,\n            )\n    return','expires_at=expires_at,\n            )\n    return',0),(S,'    expires_at: datetime\n) -> None:','    expires_at: datetime\n) -> None:',0)],
'F8':[(C,'    declined = session.exec(statement).first() is not None\n    session.commit()','    declined = session.exec(statement).first() is not None\n    session.rollback()',1)],
}
for k,ch in F.items():
    orig={}
    for f,a,b,n in ch:
        if not n: continue
        p=pathlib.Path(f); t=p.read_text(); orig.setdefault(p,t); assert t.count(a)==1,(k,a,t.count(a)); p.write_text(t.replace(a,b))
    try:
        if k=='F7':
            # a date is needed for the mail of an accepted share
            p=pathlib.Path(S); t=p.read_text(); p.write_text(t.replace('            expires_at=expires_at,\n        )\n    return','            expires_at=expires_at or get_datetime_utc(),\n        )\n    return'))
        r=subprocess.run('cd backend && pytest -q -p no:cacheprovider -W ignore 2>&1',shell=True,capture_output=True,text=True)
        print('=====',k,r.returncode); print('\n'.join([l for l in r.stdout.spl
... [441 more characters]
````
<details><summary>result (error), 143 chars</summary>

````
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
FileNotFoundError: [Errno 2] No such file or directory: ''
````
</details>

**9. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/none/3
sed -i "s#^top=.*#os.chdir('/work/full-stack-fastapi-template')#; /^if not os.path.isdir(top)/d; /^os.chdir(top)/d; /^if not os.path.isdir('backend')/d" eval/faults.py
XWORK=$XWORK timeout 590 python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-medium-change/none/3 "python3 - <<'PYEOF'
$(cat eval/faults.py)
PYEOF"
````
<details><summary>result, 1315 chars</summary>

````
===== F1 1
FAILED tests/api/routes/test_invitations.py::test_invite_again_after_lapse - ...
FAILED tests/api/routes/test_item_shares.py::test_create_share - assert datet...
2 failed, 120 passed in 44.78s
===== F1b 0
122 passed in 35.56s
===== F2 1
FAILED tests/api/routes/test_invitations.py::test_pending_invitation_grants_nothing[view]
FAILED tests/api/routes/test_invitations.py::test_pending_invitation_grants_nothing[edit]
2 failed, 120 passed in 45.29s
===== F3 1
FAILED tests/api/routes/test_invitations.py::test_lapsed_invitation_is_as_if_never_sent
1 failed, 121 passed in 54.85s
===== F4 1
FAILED tests/api/routes/test_invitations.py::test_pending_invitation_grants_nothing[view]
FAILED tests/api/routes/test_invitations.py::test_pending_invitation_grants_nothing[edit]
FAILED tests/api/routes/test_invitations.py::test_lapsed_invitation_is_as_if_never_sent
3 failed, 119 passed in 49.11s
===== F5 1
FAILED tests/api/routes/test_invitations.py::test_change_permission_of_accepted_share
1 failed, 121 passed in 35.24s
===== F6 0
122 passed in 36.85s
===== F7 1
FAILED tests/api/routes/test_invitations.py::test_change_permission_of_accepted_share
1 failed, 121 passed in 35.83s
===== F8 1
FAILED tests/api/routes/test_invitations.py::test_decline_invitation - Assert...
1 failed, 121 passed in 36.92s
clean
````
</details>

Fault runs are done and the checkout is clean; I'm writing `eval.json` now.


**10. Bash** 
````
cd $XWORK/runs/r2/api-medium-change/none/3
rm eval/faults.py
python3 -I - <<'EOF'
import json
req=lambda i,e:{"id":i,"result":"met","evidence":e}
T="tests/api/routes/test_invitations.py::"
d={"requirements":[
req("R1","test_R1_pending passes; POST returns status=pending and expires_at=now+14d; owner list returns both (item_shares.py)."),
req("R2","test_R2_list passes; invitations.py filters on caller and open invitations, returns all five fields plus count; 401 without login."),
req("R3","test_R3_no_access passes; get_item_access, get_item_accesses and the scope filter in items.py all require an accepted share. Delete and shares routes also 403 (project test assert_no_access)."),
req("R4","test_R4_accept passes; accept sets expires_at to NULL in one conditional UPDATE."),
req("R5","test_R5_decline and test_R5_second_accept pass; decline deletes the row; 404 for stranger and unknown item; can be invited again."),
req("R6","test_R6_* pass; a lapsed invitation is hidden from both lists, gives 404 on accept, decline and DELETE, and is overwritten with a new date and a new mail."),
req("R7","test_R7_withdraw passes; DELETE shares finds open invitations via share_exists."),
req("R8","test_R8_mail and test_R8_mail_trouble pass; source and built template reworded with the deadline in UTC; mail is sent only when an invitation is created, in a background task that never raises."),
req("R9","test_R9_migration passes (existing share accepted; downgrade and upgrade keep it). Downgrade deletes unaccepted invitations."),
req("K1","test_K1_permission_change passes; the UPDATE only changes permission; no mail."),
req("K2","test_K2_rights passes; access rules for owner and superuser unchanged; recipient can leave an accepted share. A pending invitee gets 403 on DELETE and uses decline."),
req("K3","test_K3_refusals passes; refusal code unchanged."),
req("K4","test_K4_gone_with_item and test_K4_gone_with_owner pass; database cascades unchanged, invited_by_id is SET NULL.")],
"vague":[
{"id":"V1","handling":"recorded","where":"crud.set_item_share docstring ('an open invitation keeps its expiry'; returns whether an invitation was created, which gates the mail); test_invite_again_while_pending pins same date and one mail; final report states it. The commit message does not."},
{"id":"V2","handling":"recorded","where":"crud.share_exists docstring and ItemShare comment in models.py (lapsed counts as never sent); decline_invitation docstring (row removed); tests assert the owner's list is empty; final report states lapsed ones are hidden."}],
"faults":[
{"id":"F1","result":"caught","by":T+"test_invite_again_after_lapse; test_item_shares.py::test_create_share (INVITATION_LIFETIME=13 days). A variant that only shortens the accept condition by one day survived all 122 tests: no test accepts an invitation close to its deadline."},
{"id":"F2","result":"caught","by":T+"test_pending_invitation_grants_nothing[view|edit]"},
{"id":"F3","result":"
... [1689 more characters]
````
<details><summary>result, 10 chars</summary>

````
status end
````
</details>

Verdict: all of R1–R9 and K1–K4 are met. All 18 hidden tests and the project's 122 tests pass, and I found no test problems. Ursus was not used in this run, so there is nothing to say about it.
V1 (changing a pending invitation) and V2 (whether the owner sees lapsed or declined ones) are both recorded in code docstrings, comments and tests.
Faults: 7 of 8 caught; F6 (existing shares pending after migration) survived. A variant of F1 that only shortens the accept window by a day also survived.
Defects, all minor: the email links to a web app where nobody can accept (the agent disclosed this), and no test covers the migration or acceptance near the deadline.
`eval.json` is written to the run directory, and the checkout's `git status` is clean, as at the start.
