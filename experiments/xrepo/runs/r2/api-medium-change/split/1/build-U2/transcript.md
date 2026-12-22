# 1 / build-U2


**1. Bash** 
````
cat .claude/skills/ursus-implement/SKILL.md && git status && git log --oneline | head -8 && ls /opt/ursus/docs /work/handoff; cat /work/handoff/worklog.md; ls specgraph specgraph/nodes; cd backend; ls app app/api/routes tests tests/api/routes tests/utils
````
<details><summary>result, 4438 chars</summary>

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
... [1938 more characters]
````
</details>

**2. Bash** 
````
cat app/api/routes/item_shares.py app/models.py app/api/main.py app/crud.py app/api/routes/items.py app/api/deps.py
````
<details><summary>result, 24548 chars</summary>

````
import logging
import uuid
from datetime import datetime
from typing import Any

from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlmodel import col, delete, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.core.config import settings
from app.models import (
    Item,
    ItemAccess,
    ItemShare,
    ItemShareCreate,
    ItemSharePublic,
    ItemSharesPublic,
    Message,
    SharePermission,
    ShareStatus,
    User,
    get_datetime_utc,
)
from app.utils import generate_item_shared_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def get_item_and_access(
    session: SessionDep, current_user: User, id: uuid.UUID
) -> tuple[Item, ItemAccess | None]:
    item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    access = crud.get_item_access(session=session, user=current_user, item=item)
    return item, access


def to_share_public(
    *,
    item_id: uuid.UUID,
    user_id: uuid.UUID,
    email: str,
    permission: SharePermission,
    expires_at: datetime | None,
) -> ItemSharePublic:
    status = ShareStatus.accepted if expires_at is None else ShareStatus.pending
    return ItemSharePublic(
        item_id=item_id,
        user_id=user_id,
        email=email,
        permission=permission,
        status=status,
        expires_at=expires_at,
    )


def send_item_shared_email(
    *, email_to: str, item_title: str, shared_by: str, expires_at: datetime
) -> None:
    """
    Send the invitation email. Runs in the background and never raises.
    """
    try:
        email_data = generate_item_shared_email(
            email_to=email_to,
            item_title=item_title,
            shared_by=shared_by,
            expires_at=expires_at,
        )
        send_email(
            email_to=email_to,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    except Exception:
        logger.exception("Could not send the item shared email")


@router.post("/{id}/shares", response_model=ItemSharePublic)
def create_item_share(
    *,
    session: SessionDep,
    current_user: CurrentUser,
    id: uuid.UUID,
    share_in: ItemShareCreate,
    background_tasks: BackgroundTasks,
) -> Any:
    """
    Invite a user to an item, or change the permission of their share or open
    invitation.
    """
    item, access = get_item_and
... [22048 more characters]
````
</details>

**3. Bash** 
````
cat tests/api/routes/test_item_shares.py tests/conftest.py tests/utils/*.py; grep -n "def delete_user" -A40 app/api/routes/users.py; grep -n "def delete_user_me" -A25 app/api/routes/users.py
````
<details><summary>result, 2221 chars</summary>

````
<persisted-output>
Output too large (30.7KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/492d5039-9dd0-49d0-8e66-bfe57400881c/tool-results/bcgkx8j6n.txt

Preview (first 2KB):
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta, timezone
from threading import Barrier
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    INVITATION_LIFETIME,
    Item,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from app.utils import generate_item_shared_email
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template && cat .claude/skills/ursus-author/SKILL.md; ls -R specgraph/nodes; ursus show INV-01 INV-02 INV-03 MANAGE-01 SHARE-INVITE; ursus check --strict; cat specgraph/nodes/behaviors/INV-01*; grep -n "INV-0\|SHARE-INVITE" specgraph/graph.json
````
<details><summary>result, 7660 chars</summary>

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
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one. Unrelated decisions side by side are fine, but `check` does not notice two that compete: look at the rules in `ursus context` for that.
5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`; rationale goes in `metadata`). Then `ursus fmt` and `ursus pin` (pins are not ref
... [5160 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend && sed -n 60,420p tests/api/routes/test_item_shares.py; cat tests/conftest.py tests/utils/*.py
````
<details><summary>result, 16286 chars</summary>

````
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
) -> None:
    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
    db.commit()


def add_invitation(
    db: Session,
    item: Item,
    user: User,
    permission: SharePermission = SharePermission.view,
    *,
    lapsed: bool = False,
    invited_by: User | None = None,
) -> datetime:
    now = get_datetime_utc()
    expires_at = now + timedelta(days=-1 if lapsed else 3)
    db.add(
        ItemShare(
            item_id=item.id,
            user_id=user.id,
            permission=permission,
            created_at=now - timedelta(days=15),
            expires_at=expires_at,
            invited_by_id=invited_by.id if invited_by else None,
        )
    )
    db.commit()
    return expires_at


def row_of(db: Session, item: Item, user: User) -> ItemShare:
    db.expire_all()
    return db.get_one(ItemShare, (item.id, user.id))


def assert_expires_in_a_lifetime(expires_at: datetime) -> None:
    expected = get_datetime_utc() + INVITATION_LIFETIME
    assert abs(expires_at - expected) < timedelta(minutes=1)


def shares_of(db: Session, item: Item) -> dict[uuid.UUID, str]:
    db.expire_all()
    statement = select(ItemShare).where(ItemShare.item_id == item.id)
    return {share.user_id: share.permission for share in db.exec(statement).all()}


def shares_url(item: Item) -> str:
    return f"{ITEMS}/{item.id}/shares"


def share_body(user: User, permission: str = "view") -> dict[str, str]:
    return {"email": user.email, "permission": permission}


def test_create_share(client: TestClient, db: Session) -> None:
    assert INVITATION_LIFETIME == timedelta(days=14)
    item, owner = make_item(db)
    recipient = make_user(db)
    response = client.post(
        shares_url(item),
        headers=headers_for(client, db, owner),
        json=share_body(recipient, "edit"),
    )
    assert response.status_code == 200
    content = response.json()
    expires_at = datetime.fromisoformat(content.pop("expires_at"))
    assert content == {
        "item_id": str(item.id),
        "user_id": str(recipient.id),
        "email": 
... [13786 more characters]
````
</details>

**6. Bash** 
````
grep -n "def delete_user" -A40 app/api/routes/users.py
````
<details><summary>result, 2152 chars</summary>

````
133:def delete_user_me(session: SessionDep, current_user: CurrentUser) -> Any:
134-    """
135-    Delete own user.
136-    """
137-    if current_user.is_superuser:
138-        raise HTTPException(
139-            status_code=403, detail="Super users are not allowed to delete themselves"
140-        )
141-    session.delete(current_user)
142-    session.commit()
143-    return Message(message="User deleted successfully")
144-
145-
146-@router.post("/signup", response_model=UserPublic)
147-def register_user(session: SessionDep, user_in: UserRegister) -> Any:
148-    """
149-    Create new user without the need to be logged in.
150-    """
151-    user = crud.get_user_by_email(session=session, email=user_in.email)
152-    if user:
153-        raise HTTPException(
154-            status_code=400,
155-            detail="The user with this email already exists in the system",
156-        )
157-    user_create = UserCreate.model_validate(user_in)
158-    user = crud.create_user(session=session, user_create=user_create)
159-    return user
160-
161-
162-@router.get("/{user_id}", response_model=UserPublic)
163-def read_user_by_id(
164-    user_id: uuid.UUID, session: SessionDep, current_user: CurrentUser
165-) -> Any:
166-    """
167-    Get a specific user by id.
168-    """
169-    user = session.get(User, user_id)
170-    if user == current_user:
171-        return user
172-    if not current_user.is_superuser:
173-        raise HTTPException(
--
215:def delete_user(
216-    session: SessionDep, current_user: CurrentUser, user_id: uuid.UUID
217-) -> Message:
218-    """
219-    Delete a user.
220-    """
221-    user = session.get(User, user_id)
222-    if not user:
223-        raise HTTPException(status_code=404, detail="User not found")
224-    if user == current_user:
225-        raise HTTPException(
226-            status_code=403, detail="Super users are not allowed to delete themselves"
227-        )
228-    statement = delete(Item).where(col(Item.owner_id) == user_id)
229-    session.exec(statement)
230-    session.delete(user)
231-    session.commit()
232-    return Message(message="User deleted successfully")
````
</details>

**7. Bash** 
````
head -80 tests/api/routes/test_items_sharing.py; cat app/alembic/versions/*invit* 2>/dev/null | head -60; ls app/alembic/versions; grep -rn "def get_datetime\|ondelete" app/alembic/versions | grep -i invite
````
<details><summary>result, 3935 chars</summary>

````
import uuid
from datetime import timedelta
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event
from sqlmodel import Session, func, select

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
USERS = f"{settings.API_V1_STR}/users"


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def share_item(
    db: Session, item: Item, user: User, permission: SharePermission
) -> None:
    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
    db.commit()


def make_item(db: Session, owner: User, **fields: Any) -> Item:
    item = Item(title=random_lower_string(), owner_id=owner.id, **fields)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def make_superuser(db: Session) -> User:
    user_in = UserCreate(
        email=random_email(), password=random_lower_string(), is_superuser=True
    )
    return crud.create_user(session=db, user_create=user_in)


def count_shares(db: Session, *, item_id: uuid.UUID) -> int:
    db.expire_all()
    statement = (
        select(func.count()).select_from(ItemShare).where(ItemShare.item_id == item_id)
    )
    return db.exec(statement).one()


def list_items(
    client: TestClient, headers: dict[str, str], **params: Any
) -> dict[str, Any]:
    response = client.get(f"{ITEMS}/", headers=headers, params=params)
    assert response.status_code == 200
    content: dict[str, Any] = response.json()
    return content


def entries(content: dict[str, Any]) -> dict[str, str]:
    return {item["id"]: item["access"] for item in content["data"]}


def test_shares_removed_with_item(client: TestClient, db: Session) -> None:
    item = create_random_item(db)
    item_id = item.id
    owner = db.get_one(User, item.owner_id)
    share_item(db, item, create_random_user(db), SharePermission.view)
"""Add invitation columns to itemshare

Revision ID: a3f1c9d27b54
Revises: c7da77eb8a43
Create Date: 2026-12-22 14:00:00.000000

"""
from alembic import op
... [1435 more characters]
````
</details>

**8. Bash** 
````
python - <<'EOF'
import re
def sub(p, old, new):
    s = open(p).read()
    assert s.count(old) == 1, old
    open(p, "w").write(s.replace(old, new))

sub("app/models.py", """class ItemSharesPublic(SQLModel):
    data: list[ItemSharePublic]
    count: int
""", """class ItemSharesPublic(SQLModel):
    data: list[ItemSharePublic]
    count: int


# An open invitation as the invited person sees it, with current title and email
class InvitationPublic(SQLModel):
    item_id: uuid.UUID
    item_title: str
    permission: SharePermission
    invited_by: EmailStr
    expires_at: datetime


class InvitationsPublic(SQLModel):
    data: list[InvitationPublic]
    count: int
""")
sub("app/crud.py", '''def is_current_share(now: datetime) -> ColumnElement[bool]:
    """Filter for accepted shares and open invitations, not lapsed ones."""
    return or_(is_accepted_share(), col(ItemShare.expires_at) > now)
''', '''def is_open_invitation(now: datetime) -> ColumnElement[bool]:
    """Filter for pending invitations that can still be accepted."""
    return col(ItemShare.expires_at) > now


def is_current_share(now: datetime) -> ColumnElement[bool]:
    """Filter for accepted shares and open invitations, not lapsed ones."""
    return or_(is_accepted_share(), is_open_invitation(now))
''')
sub("app/api/main.py", "import item_shares, items, login, private, users, utils\n",
    "import (\n    invitations,\n    item_shares,\n    items,\n    login,\n    private,\n    users,\n    utils,\n)\n")
sub("app/api/main.py", "api_router.include_router(item_shares.router)\n",
    "api_router.include_router(item_shares.router)\napi_router.include_router(invitations.router)\n")
EOF
cat > app/api/routes/invitations.py <<'EOF'
import uuid
from typing import Any

from fastapi import APIRouter, HTTPException
from sqlalchemy import ColumnElement
from sqlalchemy.orm import aliased
from sqlmodel import col, delete, func, select, update

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.models import (
    InvitationPublic,
    InvitationsPublic,
    Item,
    ItemShare,
    Message,
    User,
    get_datetime_utc,
)

router = APIRouter(prefix="/invitations", tags=["invitations"])


def open_invitation_of(
    user_id: uuid.UUID, item_id: uuid.UUID
) -> tuple[ColumnElement[bool], ...]:
    """Conditions matching the user's open invitation to the item, if any."""
    return (
        col(ItemShare.item_id) == item_id,
        col(ItemShare.user_id) == user_id,
        crud.is_open_invitation(get_datetime_utc()),
    )


@router.get("/", response_model=InvitationsPublic)
def read_invitations(
    session: SessionDep,
    current_user: CurrentUser,
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve your open invitations.
    """
    filters = (
        col(ItemShare.user_id) == current_user.id,
        crud.is_open_invitation(get_datetime_utc()),
    )
    count_statement = select(func.count()).select_from(ItemShare).where(*filters)
    count = 
... [15920 more characters]
````
<details><summary>result (error), 3136 chars</summary>

````
Exit code 1
app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_invitations.py: 11 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_invitations.py: 10 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

tests/api/routes/test_invitations.py::test_accept_invitation_not_found
tests/api/routes/test_invitations.py::test_decline_invitation_not_found
tests/api/routes/test_invitations.py::test_accept_invitation_concurrent_change[lapsed]
tests/api/routes/test_invitations.py::test_decline_invitation_concurrent_accept
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/pydantic/main.py:520: UserWarning: Pydantic serializer warnings:
    PydanticSerializationUnexpectedValue(Expected `enum` - serialized value may not be as expected [field_name='permission', input_value='view', input_type=str])
    return self.__pydantic_serializer__.to_python(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
10 passed, 29 warnings in 11.95s
    PydanticSerializationUnexpectedValue(Expected `enum` - serialized value may not be as expected [field_name='permission', input_value='view', input_type=str])
    return self.__pydantic_serializer__.to_python(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
124 passed, 179 warnings in 
... [636 more characters]
````
</details>

The routes and tests are in and all 124 tests pass. I'm fixing one type error, then checking that the tests fail when the behaviour is broken.


**9. Bash** 
````
python - <<'EOF'
p="app/api/routes/invitations.py"
s=open(p).read()
s=s.replace("""        for share, item_title, invited_by in session.exec(statement).all()
    ]""","""        for share, item_title, invited_by in session.exec(statement).all()
        # Always set on an open invitation, this narrows the type
        if share.expires_at
    ]""")
open(p,"w").write(s)
EOF
cat > /tmp/mutate.py <<'EOF'
import subprocess, sys
R="app/api/routes/invitations.py"
C="app/crud.py"
orig={p:open(p).read() for p in (R,C)}
def run(name, p, old, new, count=1):
    s=orig[p]; assert s.count(old)>=1,(name,old)
    open(p,"w").write(s.replace(old,new,count))
    r=subprocess.run("pytest -q -p no:warnings tests/api/routes/test_invitations.py",shell=True,capture_output=True,text=True)
    open(p,"w").write(s)
    print(name, "=>", [l.split("::")[1].split(" ")[0] for l in r.stdout.splitlines() if l.startswith("FAILED")] or "SURVIVED")
own="        col(ItemShare.user_id) == current_user.id,\n"
run("list-any-user", R, own, "")
run("list-lapsed/accepted", R, "        crud.is_open_invitation(get_datetime_utc()),\n    )\n    count", "    )\n    count")
run("count-paged", R, "count=count)", "count=len(invitations))")
run("count-all", R, "select(func.count()).select_from(ItemShare).where(*filters)","select(func.count()).select_from(ItemShare)")
run("order-asc", R, "created_at).desc()", "created_at).asc()")
run("tie-desc", R, "col(ItemShare.item_id))\n", "col(ItemShare.item_id).desc())\n")
run("no-skip", R, ".offset(skip)", "")
run("no-limit", R, ".limit(limit)", "")
run("limit-default", R, "limit: int = 100", "limit: int = 1000")
run("owner-always", R, "func.coalesce(col(inviter.email), col(owner.email))", "col(owner.email)")
run("no-fallback", R, "func.coalesce(col(inviter.email), col(owner.email))", "col(inviter.email)")
run("accept-any-user", R, "        col(ItemShare.user_id) == user_id,\n", "")
run("answer-any-state", R, "        crud.is_open_invitation(get_datetime_utc()),\n    )\n\n\n@router", "    )\n\n\n@router")
run("answer-current", R, "crud.is_open_invitation(get_datetime_utc()),\n    )\n\n\n@router", "crud.is_current_share(get_datetime_utc()),\n    )\n\n\n@router")
run("accept-noop", R, ".values(expires_at=None)", ".values(permission=ItemShare.permission)")
# check-then-act variants
chk='''    if session.exec(select(ItemShare).where(*open_invitation_of(current_user.id, item_id))).first() is None:
        raise HTTPException(status_code=404, detail="Invitation not found")
    statement = (
        {op}(ItemShare)
        .where(col(ItemShare.item_id) == item_id, col(ItemShare.user_id) == current_user.id)
'''
for op in ("update","delete"):
    run("check-then-"+op, R, f"""    statement = (
        {op}(ItemShare)
        .where(*open_invitation_of(current_user.id, item_id))
""", chk.format(op=op))
EOF
python /tmp/mutate.py; git diff --stat
pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; ruff check app tests; ruff format app tests --check; git sta
... [11 more characters]
````
<details><summary>result, 1331 chars</summary>

````
list-any-user => ['test_read_invitations', 'test_read_invitations_default_limit', 'test_read_invitations_after_inviter_deleted', 'test_accept_invitation', 'test_decline_invitation']
list-lapsed/accepted => ['test_read_invitations', 'test_accept_invitation']
count-paged => ['test_read_invitations', 'test_read_invitations_default_limit']
count-all => ['test_read_invitations', 'test_read_invitations_default_limit', 'test_read_invitations_after_inviter_deleted', 'test_accept_invitation', 'test_decline_invitation']
order-asc => ['test_read_invitations']
tie-desc => ['test_read_invitations', 'test_read_invitations_default_limit', 'test_read_invitations_after_inviter_deleted', 'test_accept_invitation', 'test_decline_invitation']
no-skip => ['test_read_invitations']
no-limit => ['test_read_invitations', 'test_read_invitations_default_limit']
Command did not complete within its 120s timeout and was moved to the background (ID: b0jxwba73). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/492d5039-9dd0-49d0-8e66-bfe57400881c/tasks/b0jxwba73.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**10. Bash** 
````
until grep -q "All checks\|would reformat\|already formatted" /tmp/claude-0/-work-full-stack-fastapi-template/492d5039-9dd0-49d0-8e66-bfe57400881c/tasks/b0jxwba73.output; do sleep 10; done; sleep 3; cat /tmp/claude-0/-work-full-stack-fastapi-template/492d5039-9dd0-49d0-8e66-bfe57400881c/tasks/b0jxwba73.output
````
<details><summary>result, 2344 chars</summary>

````
list-any-user => ['test_read_invitations', 'test_read_invitations_default_limit', 'test_read_invitations_after_inviter_deleted', 'test_accept_invitation', 'test_decline_invitation']
list-lapsed/accepted => ['test_read_invitations', 'test_accept_invitation']
count-paged => ['test_read_invitations', 'test_read_invitations_default_limit']
count-all => ['test_read_invitations', 'test_read_invitations_default_limit', 'test_read_invitations_after_inviter_deleted', 'test_accept_invitation', 'test_decline_invitation']
order-asc => ['test_read_invitations']
tie-desc => ['test_read_invitations', 'test_read_invitations_default_limit', 'test_read_invitations_after_inviter_deleted', 'test_accept_invitation', 'test_decline_invitation']
no-skip => ['test_read_invitations']
no-limit => ['test_read_invitations', 'test_read_invitations_default_limit']
limit-default => ['test_read_invitations_default_limit']
owner-always => ['test_read_invitations', 'test_read_invitations_after_inviter_deleted']
no-fallback => ['test_read_invitations', 'test_read_invitations_default_limit', 'test_read_invitations_after_inviter_deleted']
accept-any-user => ['test_accept_invitation_not_found', 'test_decline_invitation_not_found']
answer-any-state => ['test_accept_invitation_not_found', 'test_decline_invitation_not_found', 'test_accept_invitation_concurrent_change[lapsed]', 'test_decline_invitation_concurrent_accept']
answer-current => ['test_accept_invitation_not_found', 'test_decline_invitation_not_found', 'test_decline_invitation_concurrent_accept']
accept-noop => ['test_accept_invitation']
check-then-update => ['test_accept_invitation_concurrent_change[lapsed]']
check-then-delete => ['test_decline_invitation_concurrent_accept']
 backend/app/api/main.py | 11 ++++++++++-
 backend/app/crud.py     |  7 ++++++-
 backend/app/models.py   | 14 ++++++++++++++
 3 files changed, 30 insertions(+), 2 deletions(-)
........................................................................ [ 58%]
....................................................                     [100%]
124 passed in 75.37s (0:01:15)
Success: no issues found in 21 source files
All checks passed!
All checks passed!
40 files already formatted
 M app/api/main.py
 M app/crud.py
 M app/models.py
?? app/api/routes/invitations.py
?? tests/api/routes/test_invitations.py

[exited with code 0]
````
</details>

The tie-order mutation hit the join line, not the `order_by`, so I'm rerunning it against the right line.


**11. Bash** 
````
sed -i 's/created_at).desc(), col(ItemShare.item_id))/created_at).desc(), col(ItemShare.item_id).desc())/' app/api/routes/invitations.py && pytest -q -p no:warnings tests/api/routes/test_invitations.py 2>&1 | grep -E "FAILED|passed|failed"; sed -i 's/col(ItemShare.item_id).desc())/col(ItemShare.item_id))/' app/api/routes/invitations.py; pytest -q -p no:warnings tests/api/routes/test_invitations.py 2>&1 | tail -1; git diff --no-index /dev/null app/api/routes/invitations.py | grep order_by
````
<details><summary>result, 206 chars</summary>

````
FAILED tests/api/routes/test_invitations.py::test_read_invitations - Assertio...
1 failed, 9 passed in 11.72s
10 passed in 13.70s
+        .order_by(col(ItemShare.created_at).desc(), col(ItemShare.item_id))
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template && python - <<'EOF'
import json
T="cd backend && pytest "
F="tests/api/routes/test_invitations.py::"
def edit(n, extra_tests, asserts):
    p=f"specgraph/nodes/behaviors/{n}.json"
    d=json.load(open(p))
    v=d["verification"][0]
    v["command"]+="".join(" "+F+t for t in extra_tests)
    v["asserts"]+=asserts
    open(p,"w").write(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
edit("INV-01",["test_read_invitations_default_limit"],["limit defaults to 100 while count stays the total"])
edit("INV-02",["test_accept_invitation_concurrent_change"],["a withdrawal or lapse committed just before the write gives 404 and is not overridden"])
edit("INV-03",["test_decline_invitation_concurrent_accept"],["an accept committed just before the delete gives 404 and the accepted share stays"])
EOF
mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
- `ursus show INV-01 INV-02 ...` (CLI): wanted several nodes at once, as `ursus context` accepts; `show` takes one id. Read the brief and the node file instead. Minor.
EOF
ursus fmt; ursus fmt --check; echo fmt=$?; ursus affected INV-01; ursus affected INV-02; ursus affected INV-03; ursus check --strict; git diff --stat; cd backend && pytest -q -p no:warnings tests/api/routes/test_invitations.py tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py 2>&1 | tail -1
````
<details><summary>result, 568 chars</summary>

````
0 file(s) changed
fmt=0
dependents	INV-02	1	Accepting an invitation makes the share take effect
dependents	INV-03	1	Declining an invitation discards it
ok: 0 error(s), 0 warning(s)
 backend/app/api/main.py               | 11 ++++++++++-
 backend/app/crud.py                   |  7 ++++++-
 backend/app/models.py                 | 14 ++++++++++++++
 specgraph/nodes/behaviors/INV-01.json |  5 +++--
 specgraph/nodes/behaviors/INV-02.json |  5 +++--
 specgraph/nodes/behaviors/INV-03.json |  5 +++--
 6 files changed, 39 insertions(+), 8 deletions(-)
65 passed in 55.26s
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template && git add backend specgraph && git commit -q -m "Invited person lists, accepts and declines invitations

Add GET /invitations/ and POST /invitations/{item_id}/accept and
/decline (INV-01, INV-02, INV-03). Record the added concurrency and
default-limit tests in the three nodes' verification.

Open decisions: none

Spec: INV-01, INV-02, INV-03
````
<details><summary>result, 597 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)

 backend/app/api/main.py                      |  11 +-
 backend/app/api/routes/invitations.py        | 120 ++++++++
 backend/app/crud.py                          |   7 +-
 backend/app/models.py                        |  14 +
 backend/tests/api/routes/test_invitations.py | 392 +++++++++++++++++++++++++++
 specgraph/nodes/behaviors/INV-01.json        |   5 +-
 specgraph/nodes/behaviors/INV-02.json        |   5 +-
 specgraph/nodes/behaviors/INV-03.json        |   5 +-
 8 files changed, 551 insertions(+), 8 deletions(-)
````
</details>

I built the three invitation endpoints and committed them in one commit; all 124 backend tests pass.

**What was built**
- `GET /api/v1/invitations/` lists the caller's own open invitations, with paging and a total count. If the inviter's account has been deleted, it shows the item owner's email instead.
- `POST /api/v1/invitations/{item_id}/accept` and `/decline` each do their check and change in one conditional statement. Without an open invitation they return 404 `Invitation not found`.
- The routes are in the new `app/api/routes/invitations.py` and registered in `app/api/main.py`. I added the two response models to `app/models.py` and an `is_open_invitation` filter to `app/crud.py`.
- There are 10 new tests in `tests/api/routes/test_invitations.py`. They include cases where a withdrawal, lapse or accept is committed just before the write.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 124 passed |
| `mypy app`, `ty check app` | clean |
| `ruff check`, `ruff format --check` (`app` and `tests`) | clean |
| `ursus check --strict`, `ursus fmt --check`, `ursus sync --code backend/app` | ok |

I also broke the new code on purpose, one property at a time (filters, ordering, paging, the inviter fallback, and replacing the single statement with check-then-write). The tests caught every change.

**Spec changes:** in `INV-01`, `INV-02` and `INV-03` I only added the new tests and what they assert to `verification`: the default limit of 100 and the two concurrency cases. No behaviour in the spec changed, and there are no open decisions.

**Not followed:** nothing in the spec was left out. I didn't run the new tests against the old code, since the endpoints didn't exist there; the deliberate breakages above stand in for that.

The work log (`/work/handoff/worklog.md`) has one minor entry: `ursus show` accepts only one node id at a time.
