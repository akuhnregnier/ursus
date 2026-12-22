# 3 / build-U1


**1. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md; git log --oneline|head -8; git status --short; ls . specgraph backend/app backend/app/api/routes backend/tests/api/routes backend/app/alembic/versions /work/handoff
````
<details><summary>result, 4496 chars</summary>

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
... [1996 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/routes/item_shares.py app/api/routes/items.py app/api/main.py app/utils.py
````
<details><summary>result, 24316 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr
from sqlmodel import Field, Relationship, SQLModel, String


def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


# Shared properties
class UserBase(SQLModel):
    email: EmailStr = Field(unique=True, index=True, max_length=255)
    is_active: bool = True
    is_superuser: bool = False
    full_name: str | None = Field(default=None, max_length=255)


# Properties to receive via API on creation
class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=128)


class UserRegister(SQLModel):
    email: EmailStr = Field(max_length=255)
    password: str = Field(min_length=8, max_length=128)
    full_name: str | None = Field(default=None, max_length=255)


# Properties to receive via API on update, all are optional
class UserUpdate(SQLModel):
    email: EmailStr | None = Field(default=None, max_length=255)
    is_active: bool | None = None
    is_superuser: bool | None = None
    full_name: str | None = Field(default=None, max_length=255)
    password: str | None = Field(default=None, min_length=8, max_length=128)


class UserUpdateMe(SQLModel):
    full_name: str | None = Field(default=None, max_length=255)
    email: EmailStr | None = Field(default=None, max_length=255)


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)


# Properties to return via API, id is always required
class UserPublic(UserBase):
    id: uuid.UUID
    created_at: datetime | None = None


class UsersPublic(SQLModel):
    data: list[UserPublic]
    count: int


# Shared properties
class ItemBase(SQLModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)


# Properties to receive on item creation
class ItemCreate(ItemBase):
    pass


# Properties to receive on item update
class ItemUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)


#
... [21816 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py; cat app/alembic/versions/c7da77eb8a43*.py; ls tests tests/*; cat tests/conftest.py
````
<details><summary>result, 2217 chars</summary>

````
<persisted-output>
Output too large (32KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/ea06232b-0bad-4154-b670-ecb9ef472ed3/tool-results/buljuyf21.txt

Preview (start and end):
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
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
[… 30.1KB omitted …]
    op.drop_table('itemshare')
tests/__init__.py
tests/conftest.py

tests:
__init__.py
api
conftest.py
crud
scripts
utils

tests/api:
__init__.py
routes

tests/crud:
__init__.py
test_user.py

tests/scripts:
__init__.py

tests/utils:
__init__.py
item.py
user.py
utils.py
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, delete

from app.core.config import settings
from app.core.db import engine, init_db
from app.main import app
from app.models import Item, User
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import get_superuser_token_headers


@pytest.fixture(scope="session", autouse=True)
def db() -> Generator[Session]:
    with Session(engine) as session:
        init_db(session)
        yield session
        statement = delete(Item)
        session.execute(statement)
        statement = delete(User)
        session.execute(statement)
        session.commit()


@pytest.fixture(scope="module")
def client() -> Generator[TestClient]:
    with TestClient(app) as c:
        yield c


@pytest.fixture(scope="module")
def superuser_token_headers(client: TestClient) -> dict[str, str]:
    return get_superuser_token_headers(client)


@pytest.fixture(scope="module")
def normal_user_token_headers(client: TestClient, db: Session) -> dict[str, str]:
    return authentication_token_from_email(
        client=client, email=settings.EMAIL_TEST_USER, db=db
    )
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs; cat packages/react-email/emails/item_shared.tsx packages/react-email/package.json package.json; cat backend/app/email-templates/item_shared.html; ls packages/react-email packages/react-email/emails
````
<details><summary>result, 13850 chars</summary>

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
... [11350 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/full-stack-fastapi-template/backend/tests/api/routes/test_item_shares.py"
}
````
<details><summary>result, 18847 chars</summary>

````
1	import uuid
2	from collections.abc import Generator
3	from concurrent.futures import ThreadPoolExecutor
4	from datetime import timedelta
5	from threading import Barrier
6	from unittest.mock import MagicMock, patch
7	
8	import pytest
9	from fastapi.testclient import TestClient
10	from sqlmodel import Session, select
11	
12	from app import crud
13	from app.core.config import settings
14	from app.core.db import engine
15	from app.models import (
16	    Item,
17	    ItemShare,
18	    SharePermission,
19	    User,
20	    UserCreate,
21	    get_datetime_utc,
22	)
23	from tests.utils.item import create_random_item
24	from tests.utils.user import authentication_token_from_email, create_random_user
25	from tests.utils.utils import random_email, random_lower_string
26	
27	ITEMS = f"{settings.API_V1_STR}/items"
28	
29	
30	@pytest.fixture(autouse=True)
31	def send_email() -> Generator[MagicMock]:
32	    """No test may reach SMTP; emails count as enabled unless a test says not."""
33	    with (
34	        patch("app.api.routes.item_shares.send_email") as mock,
35	        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
36	        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
37	    ):
38	        yield mock
39	
40	
41	def make_user(
42	    db: Session,
43	    *,
44	    full_name: str | None = None,
45	    is_active: bool = True,
46	    is_superuser: bool = False,
47	) -> User:
48	    user_in = UserCreate(
49	        email=random_email(),
50	        password=random_lower_string(),
51	        full_name=full_name,
52	        is_active=is_active,
53	        is_superuser=is_superuser,
54	    )
55	    return crud.create_user(session=db, user_create=user_in)
56	
57	
58	def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
59	    return authentication_token_from_email(client=client, email=user.email, db=db)
60	
61	
62	def make_item(db: Session) -> tuple[Item, User]:
63	    item = create_random_item(db)
64	    return item, db.get_one(User, item.owner_id)
65	
66	
67	def add_share(
68	    db: Session,
69	    item: Item,
70	    user: User,
71	    permission: SharePermission = SharePermission.view,
72	) -> None:
73	    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
74	    db.commit()
75	
76	
77	def shares_of(db: Session, item: Item) -> dict[uuid.UUID, str]:
78	    db.expire_all()
79	    statement = select(ItemShare).where(ItemShare.item_id == item.id)
80	    return {share.user_id: shar
... [16347 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_items_sharing.py; cat app/alembic/versions/c7da77eb8a43*.py; cat tests/utils/*.py; cat pyproject.toml
````
<details><summary>result, 19240 chars</summary>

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
    share_item(db, item, create_random_user(db), SharePermission.edit)

    response = client.delete(
        f"{ITEMS}/{item_id}", headers=headers_for(cli
... [16740 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/graph.json | head -80; ls specgraph/nodes; cat /opt/ursus/docs/workflow.md; ursus check --strict; ursus sync --code backend | tail -30; grep -rn "itemshare\|ItemShare" backend/app backend/tests --include=*.py -il; cat .pre-commit-config.yaml
````
<details><summary>result, 13855 chars</summary>

````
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
behaviors
data-models
decisions
domain
features
policies
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** W
... [11355 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python -c "
from app.models import ItemShare,Item
print(ItemShare.__table__.c.created_at.type.__dict__, Item.__table__.c.created_at.type.__dict__)"; which bun; bun --version; ls .git ../.git/hooks | grep -v sample; grep -n node_modules ../.gitignore; cat app/api/routes/users.py | grep -n -B3 -A25 "def delete_user"
````
<details><summary>result, 2295 chars</summary>

````
{'impl': DateTime(timezone=True), 'dispatch': <sqlalchemy.event.base.DDLEventsDispatch object at 0x7fcc60ad7610>, 'impl_instance': DateTime(timezone=True)} {'impl': DateTime(timezone=True), 'dispatch': <sqlalchemy.event.base.DDLEventsDispatch object at 0x7fcc60ae1f30>, 'impl_instance': DateTime(timezone=True)}
/root/.bun/bin/bun
1.4.4
ls: cannot access '.git': No such file or directory
../.git/hooks:
3:node_modules/
130-
131-
132-@router.delete("/me", response_model=Message)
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
--
212-
213-
214-@router.delete("/{user_id}", dependencies=[Depends(get_current_active_superuser)])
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

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(f, old, new, count=1):
    p = pathlib.Path(f); s = p.read_text()
    assert s.count(old) == count, (f, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "app/models.py"
sub(m, "from pydantic import EmailStr\n", "from pydantic import EmailStr, computed_field\n")
sub(m, "# What a user may do with an item", '''# State of a share: pending is an invitation that has not been accepted yet
class ShareStatus(StrEnum):
    pending = "pending"
    accepted = "accepted"


# What a user may do with an item''')
sub(m, '''    created_at: datetime = Field(default_factory=get_datetime_utc)


# Properties to receive when''', '''    created_at: datetime = Field(default_factory=get_datetime_utc)
    # Null: accepted. Otherwise an invitation, open until this time
    expires_at: datetime | None = None
    # Who sent the invitation; null once that account is deleted
    invited_by_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", ondelete="SET NULL"
    )


# Properties to receive when''')
sub(m, '''    permission: SharePermission


class ItemSharesPublic(SQLModel):''', '''    permission: SharePermission
    expires_at: datetime | None

    @computed_field  # type: ignore[prop-decorator]
    @property
    def status(self) -> ShareStatus:
        return ShareStatus.accepted if self.expires_at is None else ShareStatus.pending


class ItemSharesPublic(SQLModel):''')
sub(m, "# Properties to return via API, id is always required\nclass ItemPublic", '''# An open invitation, as the invited person sees it
class InvitationPublic(SQLModel):
    item_id: uuid.UUID
    item_title: str
    permission: SharePermission
    invited_by: EmailStr
    expires_at: datetime


class InvitationsPublic(SQLModel):
    data: list[InvitationPublic]
    count: int


# Properties to return via API, id is always required
class ItemPublic''')

c = "app/crud.py"
sub(c, "from collections.abc import Sequence\nfrom typing import Any\n", "from collections.abc import Sequence\nfrom datetime import datetime, timedelta\nfrom typing import Any\n")
sub(c, "from sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, select, update\n", "from sqlalchemy import ColumnElement\nfrom sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, delete, or_, select, update\n")
sub(c, "def _item_access(", '''INVITATION_LIFETIME = timedelta(days=14)


def is_accepted_share() -> ColumnElement[bool]:
    return col(ItemShare.expires_at).is_(None)


def is_open_invitation(now: datetime) -> ColumnElement[bool]:
    return col(ItemShare.expires_at) > now


def is_live_share(now: datetime) -> ColumnElement[bool]:
    """Accepted or open: everything but a lapsed invitation."""
    return or_(is_accepted_share(), is_open_invitation(now))


def _item_access(''')
sub(c, '''    share = session.get(ItemShare, (item.id, user.id))
    return _item_access(u
... [12966 more characters]
````
<details><summary>result, 1868 chars</summary>

````
INFO  [alembic.autogenerate.compare.constraints] Detected added foreign key (invited_by_id)(id) on table itemshare
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/alembic/autogenerate/render.py:488: UserWarning: Autogenerate rendered a drop_constraint() directive for an unnamed constraint on table 'itemshare'; the migration will fail unless a constraint name is added to the directive.  Consider using a naming convention so that constraint names are known ahead of time.
  util.warn(
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/bb84bf8c6d59_add_invitation_columns_to_itemshare.py ...  done
"""Add invitation columns to itemshare

Revision ID: bb84bf8c6d59
Revises: c7da77eb8a43
Create Date: 2026-12-22 18:05:34.289752

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = 'bb84bf8c6d59'
down_revision = 'c7da77eb8a43'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('itemshare', sa.Column('expires_at', sqlmodel.sql.sqltypes.UTCDateTime(), nullable=True))
    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
    op.create_foreign_key(None, 'itemshare', 'user', ['invited_by_id'], ['id'], ondelete='SET NULL')
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    # WARNING: constraint name is None; this directive will fail as
    # rendered.  Add a name, or use a naming convention; see
    # https://alembic.sqlalchemy.org/en/latest/naming.html
    op.drop_constraint(None, 'itemshare', type_='foreignkey')
    op.drop_column('itemshare', 'invited_by_id')
    op.drop_column('itemshare', 'expires_at')
    # ### end Alembic commands ###
````
</details>

Code for invitations is in place; next I'm finishing the migration, then the email template and tests.


**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > app/alembic/versions/bb84bf8c6d59_add_invitation_columns_to_itemshare.py <<'EOF'
"""Add invitation columns to itemshare

Revision ID: bb84bf8c6d59
Revises: c7da77eb8a43
Create Date: 2026-12-22 18:05:34.289752

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'bb84bf8c6d59'
down_revision = 'c7da77eb8a43'
branch_labels = None
depends_on = None


def upgrade():
    # Both nullable without a default: existing shares stay accepted
    op.add_column('itemshare', sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True))
    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
    op.create_foreign_key('itemshare_invited_by_id_fkey', 'itemshare', 'user', ['invited_by_id'], ['id'], ondelete='SET NULL')


def downgrade():
    # Older code would treat invitations nobody accepted as shares
    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
    op.drop_constraint('itemshare_invited_by_id_fkey', 'itemshare', type_='foreignkey')
    op.drop_column('itemshare', 'invited_by_id')
    op.drop_column('itemshare', 'expires_at')
EOF
alembic upgrade head 2>&1 | tail -3; alembic check 2>&1 | tail -3
cd ..; git status --short; bun install 2>&1 | tail -5; bun run email:export 2>&1 | tail -8; git status --short
````
<details><summary>result, 1594 chars</summary>

````
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> bb84bf8c6d59, Add invitation columns to itemshare
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M packages/react-email/emails/item_shared.tsx
?? backend/app/alembic/versions/bb84bf8c6d59_add_invitation_columns_to_itemshare.py
?? backend/app/api/routes/invitations.py
[0.03ms] ".env"
bun install v1.4.4 (38afee6c8)

437 packages installed [414.00ms]
emails export: ✔ Copying static files
emails export: email-templates
emails export: ├── item_shared.html
emails export: ├── new_account.html
emails export: ├── reset_password.html
emails export: └── test_email.html
emails export: [32m√[39m Successfully exported emails
emails export: Exited with code 0
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/email-templates/item_shared.html
 M backend/app/models.py
 M backend/app/utils.py
 M packages/react-email/emails/item_shared.tsx
?? backend/app/alembic/versions/bb84bf8c6d59_add_invitation_columns_to_itemshare.py
?? backend/app/api/routes/invitations.py
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit2.py <<'EOF'
import pathlib
f = "tests/api/routes/test_item_shares.py"
p = pathlib.Path(f); s = p.read_text()
def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)

sub("from datetime import timedelta\n", "from datetime import UTC, datetime, timedelta\n")
sub('''    permission: SharePermission = SharePermission.view,
) -> None:
    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
    db.commit()
''', '''    permission: SharePermission = SharePermission.view,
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
''')

# MANAGE-01
sub('''    response = client.post(
        shares_url(item),
        headers=headers_for(client, db, owner),
        json=share_body(recipient, "edit"),
    )
    assert response.status_code == 200
    assert response.json() == {
        "item_id": str(item.id),
        "user_id": str(recipient.id),
        "email": recipient.email,
        "permission": "edit",
    }
    assert shares_of(db, item) == {recipient.id: "edit"}

    read = client.get(f"{ITEMS}/{item.id}", headers=headers_for(client, db, recipient))
    assert read.status_code == 200
    assert read.json()["access"] == "edit"
''', '''    headers = headers_for(client, db, owner)
    start = get_datetime_utc()
    response = client.post(
        shares_url(item), headers=headers, json=share_body(recipient, "edit")
    )
    assert response.status_code == 200
    content = response.json()
    assert_expires_in_14_days(content["expires_at"], start)
    assert content == {
        "item_id": str(item.id),
        "user_id": str(recipient.id),
        "email": recipient.email,
        "permission": "edit",
        "status": "pending",
        "expires_at": content["expires_at"],
    }
    assert shares_of(db, item) == {recipient.id: "edit"}
    assert row_of(db, item, recipient).invited_by_id == owner.id

    read = client.get(f"{ITEMS}/{item.id}", headers=headers_for(client, db, recipient))
    assert read.status_code == 403
''')
... [25381 more characters]
````
<details><summary>result, 3057 chars</summary>

````
tests/api/routes/test_item_shares.py: 28 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

tests/api/routes/test_invitations.py::test_accept_without_open_invitation[none]
tests/api/routes/test_invitations.py::test_accept_without_open_invitation[lapsed]
tests/api/routes/test_invitations.py::test_accept_without_open_invitation[accepted]
tests/api/routes/test_invitations.py::test_accept_without_open_invitation[withdrawn]
tests/api/routes/test_invitations.py::test_accept_without_open_invitation[declined]
tests/api/routes/test_invitations.py::test_accept_without_open_invitation[unknown item]
tests/api/routes/test_invitations.py::test_decline_invitation
tests/api/routes/test_invitations.py::test_invitation_gives_no_access[view-pending]
tests/api/routes/test_invitations.py::test_invitation_gives_no_access[view-lapsed]
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/pydantic/main.py:520: UserWarning: Pydantic serializer warnings:
    PydanticSerializationUnexpectedValue(Expected `enum` - serialized value may not be as expected [field_name='permission', input_value='view', input_type=str])
    return self.__pydantic_serializer__.to_python(

tests/api/routes/test_invitations.py::test_invitation_gives_no_access[edit-pending]
tests/api/routes/test_invitations.py::test_invitation_gives_no_access[edit-lapsed]
tests/api/routes/test_invitations.py::test_inviter_account_deleted
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/pydantic/main.py:520: UserWarning: Pydantic serializer warnings:
    PydanticSerializationUnexpectedValue(Expected `enum` - serialized value may not be as expected [field_name='permission', input_value='edit', input_type=str])
    return self.__pydantic_serializer__.to_python(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
123 passed, 187 warnings in 51.07s
2 files reformatted, 38 files left unchanged
All checks passed!
app/crud.py:117: error: Argument 3 to "_item_access" has incompatible type "str | None"; expected "SharePermission | None"  [arg-type]
Found 1 error 
... [557 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib
p=pathlib.Path("app/crud.py"); s=p.read_text()
old='''    statement = select(ItemShare.permission).where(
        ItemShare.item_id == item.id,
        ItemShare.user_id == user.id,
        is_accepted_share(),
    )
    return _item_access(user, item, session.exec(statement).first())
'''
assert old in s
s=s.replace(old,'''    statement = select(ItemShare).where(
        ItemShare.item_id == item.id,
        ItemShare.user_id == user.id,
        is_accepted_share(),
    )
    share = session.exec(statement).first()
    return _item_access(user, item, share.permission if share else None)
''')
p.write_text(s)
p=pathlib.Path("tests/api/routes/test_invitations.py"); s=p.read_text()
s=s.replace("share.model_dump() for share","share.model_dump(warnings=False) for share")
p.write_text(s)
EOF
pytest -q -W "default" 2>&1 | grep -c PydanticSerialization; pytest -q 2>&1 | tail -2; mypy app; ty check app; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -1
git diff app/email-templates | grep -o '{{ [a-z_]* }}' | sort | uniq -c
````
<details><summary>result, 372 chars</summary>

````
0
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
123 passed, 175 warnings in 52.53s
Success: no issues found in 21 source files
All checks passed!
All checks passed!
40 files already formatted
No new upgrade operations detected.
      1 {{ accept_by }}
      2 {{ item_title }}
      6 {{ link }}
     10 {{ project_name }}
      2 {{ shared_by }}
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; (alembic upgrade head && python -c "import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')" && alembic downgrade fe56fa70289e && python -c "import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')" && alembic upgrade head && alembic check) 2>&1 | tail -3
alembic downgrade c7da77eb8a43 >/dev/null 2>&1; git stash push -u -- app >/dev/null && pytest -q -p no:warnings tests/api tests/scripts 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed" | cut -c1-150; git stash pop >/dev/null; alembic upgrade head >/dev/null 2>&1; git status --short
````

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mutate.py <<'EOF'
import pathlib, subprocess
T="tests/api/routes/"
C="app/crud.py"; R="app/api/routes/item_shares.py"; V="app/api/routes/invitations.py"; M="app/models.py"
I=T+"test_invitations.py"; S=T+"test_item_shares.py"
mig="app/alembic/versions/bb84bf8c6d59_add_invitation_columns_to_itemshare.py"
muts=[
 ("lifetime",C,"timedelta(days=14)","timedelta(days=13)",S),
 ("access counts invitations",C,"        is_accepted_share(),\n    )\n    share","    )\n    share",I),
 ("accesses count invitations",C,"        is_accepted_share(),\n    )\n    permissions","    )\n    permissions",I),
 ("list filter counts invitations","app/api/routes/items.py","        crud.is_accepted_share(),\n","",I),
 ("upsert replaces anything",C,"            where=col(ItemShare.expires_at) <= now,\n","",S),
 ("upsert keeps created_at",C,'                "created_at": new.created_at,\n','',S),
 ("upsert keeps inviter",C,'                "invited_by_id": new.invited_by_id,\n','',S),
 ("upsert never replaces",C,"col(ItemShare.expires_at) <= now","col(ItemShare.expires_at) == None",S),
 ("repeat extends",C,".values(permission=permission)\n",".values(permission=permission, expires_at=now + INVITATION_LIFETIME)\n",S),
 ("accept lapsed",C,"            is_open_invitation(get_datetime_utc()),\n        )\n        .values","        )\n        .values",I),
 ("decline any",C,"            is_open_invitation(get_datetime_utc()),\n        )\n        .returning","        )\n        .returning",I),
 ("delete lapsed",C,"            is_live_share(get_datetime_utc()),\n","",S),
 ("shares list lapsed",R,", crud.is_live_share(get_datetime_utc()))",",)",S),
 ("list lapsed invites",V,"crud.is_open_invitation(get_datetime_utc()),","col(ItemShare.expires_at).is_not(None),",I),
 ("list order",V,"col(ItemShare.created_at).desc(), col(ItemShare.item_id)","col(ItemShare.created_at), col(ItemShare.item_id)",I),
 ("list tiebreak",V,"col(ItemShare.created_at).desc(), col(ItemShare.item_id)","col(ItemShare.created_at).desc(), col(ItemShare.item_id).desc()",I),
 ("list skip",V,"        .offset(skip)\n","",I),
 ("count page",V,"count=count)","count=len(invitations))",I),
 ("inviter always owner",V,"func.coalesce(inviter.email, owner.email)","owner.email",I),
 ("list everyone",V,"        col(ItemShare.user_id) == current_user.id,\n","",I),
 ("no mail escape","app/utils.py",'"item_title": html.escape(item_title)','"item_title": item_title',S),
 ("mail every time",R,"if is_new and expires_at and","if expires_at and",S),
 ("accept_by local",R,'"%Y-%m-%d %H:%M UTC"','"%Y-%m-%d %H:%M"',S),
 ("cascade set null",mig,"ondelete='SET NULL'","ondelete='CASCADE'",I+"::test_inviter_account_deleted"),
 ("downgrade keeps pending",mig,"    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')\n","","tests/scripts"),
 ("upgrade default",mig,"sa.DateTime(timezone=True), nullable=True)","sa.DateTime(timezone=True), nullable=True, server_default=sa.func.now())",
... [913 more characters]
````
<details><summary>result, 3226 chars</summary>

````
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
FAILED tests/api/routes/test_invitations.py::test_read_invitations - assert 4...
FAILED tests/api/routes/test_invitations.py::test_accept_invitation[view] - a...
FAILED tests/api/routes/test_invitations.py::test_accept_invitation[edit] - a...
FAILED tests/api/routes/test_invitations.py::test_accept_without_open_invitation[none]
FAILED tests/api/routes/test_invitations.py::test_accept_without_open_invitation[lapsed]
FAILED tests/api/routes/test_invitations.py::test_accept_without_open_invitation[accepted]
FAILED tests/api/routes/test_invitations.py::test_accept_without_open_invitation[withdrawn]
FAILED tests/api/routes/test_invitations.py::test_accept_without_open_invitation[declined]
FAILED tests/api/routes/test_invitations.py::test_accept_without_open_invitation[unknown item]
FAILED tests/api/routes/test_invitations.py::test_decline_invitation - KeyErr...
FAILED tests/api/routes/test_invitations.py::test_invitation_gives_no_access[view-pending]
FAILED tests/api/routes/test_invitations.py::test_invitation_gives_no_access[view-lapsed]
FAILED tests/api/routes/test_invitations.py::test_invitation_gives_no_access[edit-pending]
FAILED tests/api/routes/test_invitations.py::test_invitation_gives_no_access[edit-lapsed]
FAILED tests/api/routes/test_invitations.py::test_inviter_account_deleted - a...
FAILED tests/api/routes/test_item_shares.py::test_create_share - KeyError: 'e...
FAILED tests/api/routes/test_item_shares.py::test_create_share_as_superuser
FAILED tests/api/routes/test_item_shares.py::test_create_share_again_updates_permission
FAILED tests/api/routes/test_item_shares.py::test_create_share_again_keeps_invitation
FAILED tests/api/routes/test_item_shares.py::test_concurrent_first_shares_insert_once[False]
FAILED tests/api/routes/test_item_shares.py::test_concurrent_first_shares_insert_once[True]
FAILED tests/api/routes/test_item_shares.py::test_share_again_after_lapse - V...
FAILED tests/api/routes/test_item_shares.py::test_read_shares - AttributeErro...
FAILED tests/api/routes/test_item_shares.py::test_delete_share_not_found - as...
FAILED tests/api/routes/test_item_shares.py::test_withdraw_invitation - Asser...
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_once_per_invitation[Ada Lovelace]
FAILED tests/api/routes/t
... [726 more characters]
````
</details>
<details><summary>result, 1447 chars</summary>

````
lifetime -> 2 failed, 28 passed in 23.91s
access counts invitations -> 4 failed, 11 passed in 14.58s
accesses count invitations -> 15 passed in 16.17s
list filter counts invitations -> 4 failed, 11 passed in 19.20s
upsert replaces anything -> 6 failed, 24 passed in 17.68s
upsert keeps created_at -> 1 failed, 29 passed in 19.71s
upsert keeps inviter -> 1 failed, 29 passed in 19.39s
upsert never replaces -> .......F..
repeat extends -> 2 failed, 28 passed in 21.69s
accept lapsed -> 2 failed, 13 passed in 15.08s
decline any -> 1 failed, 14 passed in 13.89s
delete lapsed -> 1 failed, 29 passed in 16.72s
shares list lapsed -> 1 failed, 29 passed in 16.20s
list lapsed invites -> 1 failed, 14 passed in 15.67s
list order -> 1 failed, 14 passed in 14.78s
list tiebreak -> 1 failed, 14 passed in 9.98s
list skip -> 1 failed, 14 passed in 14.22s
count page -> 1 failed, 14 passed in 13.70s
inviter always owner -> 2 failed, 13 passed in 13.71s
list everyone -> 3 failed, 12 passed in 15.12s
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/email-templates/item_shared.html
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_shares.py
 M ../packages/react-email/emails/item_shared.tsx
?? app/alembic/versions/bb84bf8c6d59_add_invitation_columns_to_itemshare.py
?? app/api/routes/invitations.py
?? tests/api/routes/test_invitations.py
?? tests/scripts/test_share_invitation_migration.py
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git diff app/utils.py; python - <<'EOF'
import pathlib
p=pathlib.Path("tests/api/routes/test_invitations.py"); s=p.read_text()
s=s.replace('''    body = {"email": create_random_user(db).email, "permission": "view"}

    for response''','''    body = {"email": create_random_user(db).email, "permission": "view"}

    assert crud.get_item_access(session=db, user=user, item=item) is None
    assert crud.get_item_accesses(session=db, user=user, items=[item]) == {}
    for response''')
s=s.replace("from app.core.config import settings\n","from app import crud\nfrom app.core.config import settings\n")
p.write_text(s)
s=pathlib.Path("/tmp/mutate.py").read_text()
a=s.index(' ("lifetime"'); b=s.index(' ("no mail escape"')
s=s[:a]+''' ("accesses count invitations",C,"        is_accepted_share(),\\n    )\\n    permissions","    )\\n    permissions",I),
'''+s[b:]
pathlib.Path("/tmp/mutate.py").write_text(s)
EOF
timeout 590 python /tmp/mutate.py; git status --short; git diff app/utils.py | grep '^[+-]'; alembic current 2>&1 | tail -1
````
<details><summary>result, 2263 chars</summary>

````
diff --git a/backend/app/utils.py b/backend/app/utils.py
index 4aa1310..1340b08 100644
--- a/backend/app/utils.py
+++ b/backend/app/utils.py
@@ -104,17 +104,18 @@ def generate_new_account_email(
 
 
 def generate_item_shared_email(
-    *, email_to: str, item_title: str, shared_by: str
+    *, email_to: str, item_title: str, shared_by: str, accept_by: str
 ) -> EmailData:
     project_name = settings.PROJECT_NAME
-    subject = f'{project_name} - {shared_by} shared "{item_title}" with you'
+    subject = f'{project_name} - {shared_by} invited you to "{item_title}"'
     # The template is not autoescaped, and title and name are user input
     html_content = render_email_template(
         template_name="item_shared.html",
         context={
             "project_name": settings.PROJECT_NAME,
-            "item_title": html.escape(item_title),
+            "item_title": item_title,
             "shared_by": html.escape(shared_by),
+            "accept_by": accept_by,
             "email": email_to,
             "link": settings.FRONTEND_HOST,
         },
accesses count invitations -> 4 failed, 11 passed in 12.06s
Traceback (most recent call last):
  File "/tmp/mutate.py", line 17, in <module>
    assert s.count(old)==1,(name,s.count(old))
           ^^^^^^^^^^^^^^^
AssertionError: ('no mail escape', 0)
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/email-templates/item_shared.html
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_shares.py
 M ../packages/react-email/emails/item_shared.tsx
?? app/alembic/versions/bb84bf8c6d59_add_invitation_columns_to_itemshare.py
?? app/api/routes/invitations.py
?? tests/api/routes/test_invitations.py
?? tests/scripts/test_share_invitation_migration.py
--- a/backend/app/utils.py
+++ b/backend/app/utils.py
-    *, email_to: str, item_title: str, shared_by: str
+    *, email_to: str, item_title: str, shared_by: str, accept_by: str
-    subject = f'{project_name} - {shared_by} shared "{item_title}" with you'
+    subject = f'{project_name} - {shared_by} invited you to "{item_title}"'
-            "item_title": html.escape(item_title),
+            "item_title": item_title,
+            "accept_by": accept_by,
bb84bf8c6d59 (head)
````
</details>

The earlier mutation run was killed by the timeout and left one deliberate break in `app/utils.py`. I'm restoring it, then running the remaining checks.


**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/"item_title": item_title,/"item_title": html.escape(item_title),/' app/utils.py; grep -n 'html.escape' app/utils.py
python - <<'EOF'
import pathlib
s=pathlib.Path("/tmp/mutate.py").read_text()
a=s.index("muts=[")+len("muts=["); b=s.index(' ("no mail escape"') if ' ("no mail escape"' in s else None
orig=s
s=s[:a]+"\n"+''' ("no mail escape","app/utils.py",'"item_title": html.escape(item_title)','"item_title": item_title',S),
 ("mail every time",R,"if is_new and expires_at and","if expires_at and",S),
 ("accept_by local",R,'"%Y-%m-%d %H:%M UTC"','"%Y-%m-%d %H:%M"',S),
 ("cascade set null",mig,"ondelete='SET NULL'","ondelete='CASCADE'",I+"::test_inviter_account_deleted"),
 ("downgrade keeps pending",mig,"    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')\\n","","tests/scripts"),
 ("upgrade default",mig,"sa.DateTime(timezone=True), nullable=True)","sa.DateTime(timezone=True), nullable=True, server_default=sa.func.now())","tests/scripts"),
]'''+s[s.index("\nfor name,f,old,new,test"):]
pathlib.Path("/tmp/mutate2.py").write_text(s)
EOF
timeout 500 python /tmp/mutate2.py; git status --short; grep -c html.escape app/utils.py; alembic current 2>&1 | tail -1; grep -n "SET NULL\|DELETE FROM\|nullable=True" app/alembic/versions/bb84*.py
````
<details><summary>result, 1245 chars</summary>

````
116:            "item_title": html.escape(item_title),
117:            "shared_by": html.escape(shared_by),
no mail escape -> 1 failed, 29 passed in 12.83s
mail every time -> 3 failed, 27 passed in 13.94s
accept_by local -> 2 failed, 28 passed in 13.66s
cascade set null -> 1 failed in 1.10s
downgrade keeps pending -> 1 failed in 7.60s
upgrade default -> 1 failed in 5.65s
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/email-templates/item_shared.html
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_shares.py
 M ../packages/react-email/emails/item_shared.tsx
?? app/alembic/versions/bb84bf8c6d59_add_invitation_columns_to_itemshare.py
?? app/api/routes/invitations.py
?? tests/api/routes/test_invitations.py
?? tests/scripts/test_share_invitation_migration.py
2
bb84bf8c6d59 (head)
21:    op.add_column('itemshare', sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True))
22:    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
23:    op.create_foreign_key('itemshare_invited_by_id_fkey', 'itemshare', 'user', ['invited_by_id'], ['id'], ondelete='SET NULL')
28:    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'EOF'
import json,pathlib,subprocess
p=pathlib.Path("specgraph/nodes/behaviors/ITEM-08.json"); d=json.loads(p.read_text())
d["verification"][0]["asserts"].append("crud.get_item_access gives None and crud.get_item_accesses leaves the item out")
p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
EOF
ursus fmt; ursus pin; ursus check --strict; ursus fmt --check; echo fmt=$?; ursus affected ITEM-08; git diff --stat -- specgraph
python - <<'EOF'
import json,pathlib,subprocess
seen=set()
for f in sorted(pathlib.Path("specgraph/nodes").rglob("*.json")):
    d=json.loads(f.read_text())
    for v in d.get("verification",[]):
        c=v.get("command")
        if not c: continue
        r=subprocess.run(c if c.startswith("cd ") or not v.get("cwd") else f"cd {v['cwd']} && {c}",shell=True,capture_output=True,text=True)
        if not c.startswith("cd ") and not v.get("cwd"): print("nocwd",c)
        print(f.stem, r.returncode, (r.stdout.strip().splitlines() or [""])[-1][:100])
EOF
cd backend; alembic current 2>&1|tail -1; alembic check 2>&1|tail -1
````
<details><summary>result, 2792 chars</summary>

````
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
fmt=0
 specgraph/nodes/behaviors/ITEM-08.json | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
DATA-01 0 No new upgrade operations detected.
DATA-02 0 ======================== 5 passed, 12 warnings in 2.25s ========================
DATA-03 0 No new upgrade operations detected.
DATA-04 0 ======================== 1 passed, 7 warnings in 1.12s =========================
INVITE-01 0 ======================== 1 passed, 6 warnings in 1.45s =========================
INVITE-02 0 ======================== 8 passed, 21 warnings in 8.23s ========================
INVITE-03 0 ======================== 1 passed, 7 warnings in 0.97s =========================
INVITE-04 0 ======================== 1 passed, 8 warnings in 1.13s =========================
ITEM-01 0 ======================== 2 passed, 8 warnings in 1.03s =========================
ITEM-02 0 ======================== 2 passed, 8 warnings in 0.93s =========================
ITEM-03 0 ======================== 2 passed, 8 warnings in 1.00s =========================
ITEM-04 0 ======================== 1 passed, 7 warnings in 1.46s =========================
ITEM-05 0 ======================== 2 passed, 8 warnings in 0.79s =========================
ITEM-06 0 ======================== 1 passed, 7 warnings in 1.10s =========================
ITEM-07 0 ======================== 2 passed, 8 warnings in 1.98s =========================
ITEM-08 0 ======================== 4 passed, 14 warnings in 5.31s ========================
MAIL-01 0 ======================== 3 passed, 12 warnings in 2.64s ========================
MAIL-02 0 ======================== 3 passed, 10 warnings in 1.88s ========================
MANAGE-01 0 ======================== 7 passed, 19 warnings in 4.41s ========================
MANAGE-02 0 ======================== 4 passed, 8 warnings in 2.06s =========================
MANAGE-03 0 ======================== 3 passed, 11 warnings in 2.81s ========================
MANAGE-04 0 ======================== 2 passed, 8 warnings in 2.23s =========================
MANAGE-05 0 ======================== 3 passed, 13 warnings in 2.57s ========================
MANAGE-06 0 ======================== 2 passed, 8 warnings in 1.14s =========================
MANAGE-07 0 ======================== 2 passed, 9 warnings in 1.85s =========================
DM-SHARE 0 No new upgrade operations detected.
DEC-MAIL 0 ======================== 2 passed, 8 warnings in 1.06s ==================
... [292 more characters]
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- ITEM-08 verification (minor): it asks only for API checks, which cannot see whether `get_item_accesses` skips unaccepted rows (the list filter already leaves those items out), although its constraint requires it. Found by removing the filter: all tests still passed. Added a direct assertion to the test and an `asserts` entry to the node.
EOF
git add -A backend packages specgraph && git status --short && git commit -q -F - <<'EOF'
Sharing becomes an invitation

A share now starts as a pending invitation that lapses after 14 days and
gives no access until the invited person accepts it.

- itemshare gains expires_at and invited_by_id (revision bb84bf8c6d59);
  existing shares stay accepted
- GET /invitations/, POST /invitations/{item_id}/accept and /decline
- share responses gain status and expires_at
- the share email is now an invitation with an accept-by time
- ITEM-08: assert that get_item_access(es) ignore invitations

Open decisions: none
EOF
ursus sync --code backend/app backend/tests packages; git log --oneline | head -2; git status --short
````
<details><summary>result, 806 chars</summary>

````
A  backend/app/alembic/versions/bb84bf8c6d59_add_invitation_columns_to_itemshare.py
M  backend/app/api/main.py
A  backend/app/api/routes/invitations.py
M  backend/app/api/routes/item_shares.py
M  backend/app/api/routes/items.py
M  backend/app/crud.py
M  backend/app/email-templates/item_shared.html
M  backend/app/models.py
M  backend/app/utils.py
A  backend/tests/api/routes/test_invitations.py
M  backend/tests/api/routes/test_item_shares.py
A  backend/tests/scripts/test_share_invitation_migration.py
M  packages/react-email/emails/item_shared.tsx
M  specgraph/nodes/behaviors/ITEM-08.json
error: unexpected argument 'packages' found

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

For more information, try '--help'.
5c526d7 Sharing becomes an invitation
1a7a693 Spec: sharing becomes an invitation
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template; ursus sync --code backend/app --code backend/tests --code packages; git status --short
````
<details><summary>result, 45 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

Sharing is now an invitation, committed as one commit (`Sharing becomes an invitation`). The full test suite passes (123 tests).

**What I built**
- A new share is pending, lapses after 14 days and gives no access until the person accepts it.
- New endpoints: `GET /invitations/`, and `POST /invitations/{item_id}/accept` and `/decline`.
- Share responses now include `status` and `expires_at`. Sharing again after a lapse sends a new invitation.
- Migration `bb84bf8c6d59` adds `expires_at` and `invited_by_id`. Existing shares stay accepted, and downgrading deletes pending and lapsed rows.
- The share email is now an invitation with an accept-by time. I edited the `.tsx` source and re-exported the HTML; only `item_shared.html` changed.

**Checks**
- `pytest` (123 passed), `mypy app`, `ty check app`, `ruff check` and `ruff format --check` are clean.
- Every `verification` command in the spec nodes exits 0.
- `alembic check`, `ursus check --strict`, `ursus fmt --check` and `ursus sync` pass.
- With the old source and the new tests, 29 tests failed.
- I also broke individual lines on purpose to confirm a test catches each one. One break survived: `get_item_accesses` counting unaccepted invitations. I added a direct assertion for it.
- One of those runs hit a timeout and left a deliberate break in `app/utils.py`. I restored it before the final checks and the commit.

**Nodes changed:** only `ITEM-08`, which gained one `asserts` entry for that new assertion.

**Spec not followed:** nothing, and there are no open decisions. The one gap I found, in `ITEM-08`'s verification, is noted in `/work/handoff/worklog.md`.
