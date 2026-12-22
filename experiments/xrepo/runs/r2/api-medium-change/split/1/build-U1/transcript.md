# 1 / build-U1


**1. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md; git log --oneline | head; git status; ls; ls specgraph specgraph/nodes backend backend/app backend/app/api/routes backend/tests backend/tests/* /work/handoff
````
<details><summary>result, 4548 chars</summary>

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
... [2048 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/routes/item_shares.py app/api/routes/items.py app/utils.py
````
<details><summary>result, 23850 chars</summary>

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
... [21350 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py tests/conftest.py tests/utils/*.py; ls app/alembic/versions app/email-templates; ls ../packages/react-email ../packages/react-email/emails
````
<details><summary>result, 2233 chars</summary>

````
<persisted-output>
Output too large (34.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/c928fb88-5ded-4d1f-8eb0-ba2684af0f45/tool-results/bjff7p31k.txt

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
[… 32.3KB omitted …]
            raise Exception("User id not set")
        user = crud.update_user(session=db, db_user=user, user_in=user_in_update)

    return user_authentication_headers(client=client, email=email, password=password)
import random
import string

from fastapi.testclient import TestClient

from app.core.config import settings


def random_lower_string() -> str:
    return "".join(random.choices(string.ascii_lowercase, k=32))


def random_email() -> str:
    return f"{random_lower_string()}@{random_lower_string()}.com"


def get_superuser_token_headers(client: TestClient) -> dict[str, str]:
    login_data = {
        "username": settings.FIRST_SUPERUSER,
        "password": settings.FIRST_SUPERUSER_PASSWORD,
    }
    r = client.post(f"{settings.API_V1_STR}/login/access-token", data=login_data)
    tokens = r.json()
    a_token = tokens["access_token"]
    headers = {"Authorization": f"Bearer {a_token}"}
    return headers
app/alembic/versions:
1a31ce608336_add_cascade_delete_relationships.py
9c0a54914c78_add_max_length_for_string_varchar_.py
c7da77eb8a43_add_itemshare_table.py
d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
e2412789c190_initialize_models.py
fe56fa70289e_add_created_at_to_user_and_item.py

app/email-templates:
item_shared.html
new_account.html
reset_password.html
test_email.html
../packages/react-email:
biome.json
emails
package.json
tsconfig.json
ui

../packages/react-email/emails:
item_shared.tsx
new_account.tsx
reset_password.tsx
test_email.tsx
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-author/SKILL.md; cat specgraph/graph.json | head -80; ls specgraph/nodes/*; cat packages/react-email/emails/item_shared.tsx packages/react-email/package.json; cat backend/app/alembic/versions/c7da*; cat backend/app/email-templates/item_shared.html; ursus affected DM-SHARE; which bun
````
<details><summary>result, 18149 chars</summary>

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
... [15649 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/c928fb88-5ded-4d1f-8eb0-ba2684af0f45/tool-results/bjff7p31k.txt"
}
````
<details><summary>result, 39178 chars</summary>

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
... [36678 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; for f in DATA-03 ITEM-08 MANAGE-01 MANAGE-02 MANAGE-06 MANAGE-03 MANAGE-07 MAIL-01 MAIL-02 INV-02 DATA-01 DATA-02; do echo "== $f"; cat nodes/behaviors/$f.json; done; cat nodes/features/SHARE-DATA.json nodes/data-models/DM-SHARE.json
````
<details><summary>result, 19113 chars</summary>

````
== DATA-03
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DATA-03",
  "type": "behavior",
  "title": "Migration keeps existing shares accepted",
  "expectation": "When a database at revision c7da77eb8a43 that holds shares is upgraded to head, every one of them is an accepted share (expires_at NULL); downgrading to c7da77eb8a43 deletes the pending rows, keeps the accepted ones and drops the two new columns.",
  "verification": [
    {
      "command": "cd backend && pytest tests/scripts/test_invitation_migration.py::test_invitation_migration",
      "asserts": [
        "a share inserted at c7da77eb8a43 has expires_at NULL and invited_by_id NULL after upgrade, permission unchanged",
        "after downgrade an open and a lapsed invitation are gone, the accepted share remains and both columns are absent",
        "upgrading again succeeds and `alembic check` reports no difference"
      ]
    }
  ],
  "constraints": [
    "One new Alembic revision with down_revision 'c7da77eb8a43' adds itemshare.expires_at and itemshare.invited_by_id (with its foreign key). It updates no existing rows: invited_by_id stays NULL for them.",
    "Decision: downgrade first deletes all rows with expires_at not NULL (open and lapsed), because the older code would treat them as granted access.",
    "The test drives alembic itself and must leave the database at head, also when it fails. Commit the shared `db` session before altering tables, or the ALTER waits on its locks. Insert the old-revision rows with SQL, not with the models."
  ],
  "links": {
    "depends_on": [
      "DM-SHARE"
    ]
  }
}
== ITEM-08
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "ITEM-08",
  "type": "behavior",
  "title": "An unaccepted invitation gives no access",
  "expectation": "When a user (not a superuser, not the owner) has only a pending invitation to an item, open or lapsed, GET, PUT and DELETE on the item and every call under /items/{id}/shares get 403, and the item appears in none of GET /items/ without scope, scope=shared or scope=all, neither in data nor in count.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access",
      "asserts": [
        "open and lapsed, view and edit, rows inserted directly: 403 on GET, PUT, DELETE item, on POST and GET shares and on DELETE of the own share",
        "item and row unchanged afterwards",
        "absent fro
... [16613 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; cat .pre-commit-config.yaml; ls .git/hooks | grep -v sample; cat backend/alembic.ini backend/app/alembic/env.py; python -c "import sys;sys.path.insert(0,'backend');from app.models import ItemShare,Item;print(ItemShare.__table__.c.created_at.type.timezone, Item.__table__.c.created_at.type.timezone)"; which ty; cat specgraph/nodes/decisions/DEC-MAIL.json
````
<details><summary>result, 7992 chars</summary>

````
# See https://pre-commit.com for more information
# See https://pre-commit.com/hooks.html for more hooks
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: 3e8a8703264a2f4a69428a0aa4dcb512790b2c8c # v6.0.0
    hooks:
      - id: check-added-large-files
      - id: check-toml
      - id: check-yaml
        args:
          - --unsafe
      - id: end-of-file-fixer
        exclude: |
            (?x)^(
                frontend/src/client/.*|
                backend/app/email-templates/.*
            )$
      - id: trailing-whitespace
        exclude: ^frontend/src/client/.*
  - repo: https://github.com/crate-ci/typos
    rev: 276087d9a4f06398b3e04825487805e2d7375888 # frozen: v1.52.2
    hooks:
      - id: typos
        args: [--force-exclude]
  - repo: local
    hooks:
      - id: local-biome-check
        name: biome check
        entry: npm run lint
        pass_filenames: false
        language: system
        types: [text]
        files: ^frontend/

      - id: local-ruff-check
        name: ruff check
        entry: uv run ruff check --force-exclude --fix --exit-non-zero-on-fix
        require_serial: true
        language: unsupported
        types: [python]

      - id: local-ruff-format
        name: ruff format
        entry: uv run ruff format --force-exclude --exit-non-zero-on-format
        require_serial: true
        language: unsupported
        types_or: [python, markdown]

      - id: local-mypy
        name: mypy check
        entry: uv run mypy backend/app
        require_serial: true
        language: unsupported
        pass_filenames: false

      - id: local-ty
        name: ty check
        entry: uv run ty check backend/app
        require_serial: true
        language: unsupported
        pass_filenames: false

      - id: generate-frontend-sdk
        name: Generate Frontend SDK
        entry: bash ./scripts/generate-client.sh
        pass_filenames: false
        language: unsupported
        files: ^backend/app/.*\.py$|^backend/pyproject\.toml$|^uv\.lock$|^frontend/openapi-ts\.config\.ts$|^scripts/generate-client\.sh$

      - id: add-release-date
        language: unsupported
        name: add date to latest release header
        entry: uv run python scripts/add_latest_release_date.py
        files: ^release-notes\.md$
        pass_filenames: false

      - id: zizmor
        name: zizmor
        language: python
        entry: uv run zizmor .
        files: ^\.github\/workflows\/
        require_serial: tr
... [5492 more characters]
````
</details>

**8. MarkChapter** 
````
{
 "title": "Implementation"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**9. Bash** 
````
cat > /tmp/impl.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "backend/app/models.py"
sub(m, "from datetime import UTC, datetime\n", "from datetime import UTC, datetime, timedelta\n")
sub(m, "from sqlmodel import Field, Relationship, SQLModel, String\n",
    "from sqlmodel import DateTime, Field, Relationship, SQLModel, String\n")
sub(m, """    view = "view"


# Database model, no ORM""", """    view = "view"


# How long an invitation can be accepted
INVITATION_LIFETIME = timedelta(days=14)


class ShareStatus(StrEnum):
    pending = "pending"
    accepted = "accepted"


# Database model, no ORM""")
sub(m, """    created_at: datetime = Field(default_factory=get_datetime_utc)


# Properties to receive when sharing""", """    created_at: datetime = Field(default_factory=get_datetime_utc)
    # None: accepted share. Otherwise a pending invitation, lapsed from then on
    expires_at: datetime | None = Field(default=None, sa_type=DateTime(timezone=True))
    # Who sent the invitation
    invited_by_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", ondelete="SET NULL"
    )


# Properties to receive when sharing""")
sub(m, """    permission: SharePermission


class ItemSharesPublic""", """    permission: SharePermission
    status: ShareStatus
    expires_at: datetime | None


class ItemSharesPublic""")

c = "backend/app/crud.py"
sub(c, "from collections.abc import Sequence\nfrom typing import Any\n",
    "from collections.abc import Sequence\nfrom datetime import datetime\nfrom typing import Any\n")
sub(c, "from sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, select, update\n",
    "from sqlalchemy import ColumnElement\nfrom sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, or_, select, update\n")
sub(c, "from app.models import (\n    Item,\n", "from app.models import (\n    INVITATION_LIFETIME,\n    Item,\n")
sub(c, """def get_item_access(*, session: Session, user: User, item: Item) -> ItemAccess | None:
    share = session.get(ItemShare, (item.id, user.id))
    return _item_access(user, item, share.permission if share else None)
""", """def is_accepted_share() -> ColumnElement[bool]:
    \"\"\"Filter for shares that grant access.\"\"\"
    return col(ItemShare.expires_at).is_(None)


def is_current_share(now: datetime) -> ColumnElement[bool]:
    \"\"\"Filter for accepted shares and open invitations, not lapsed ones.\"\"\"
    return or_(is_accepted_share(), col(ItemShare.expires_at) > now)


def get_item_access(*, session: Session, user: User, item: Item) -> ItemAccess | None:
    statement = select(ItemShare.permission).where(
        ItemShare.item_id == item.id,
        ItemShare.user_id == user.id,
        is_accepted_share(),
    )
    return _item_access(user, item, session.exec(statement
... [10441 more characters]
````
<details><summary>result, 3502 chars</summary>

````
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> a3f1c9d27b54, Add invitation columns to itemshare
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.schemas
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.tables
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.types
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.constraints
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M packages/react-email/emails/item_shared.
... [1002 more characters]
````
</details>

Code, migration and email template are in place (the export changed only `item_shared.html`). I'm writing the tests next.


**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat > /tmp/tests.py <<'EOF'
from pathlib import Path
p = Path("tests/api/routes/test_item_shares.py")
s = p.read_text()

def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)

def between(start, end, new):
    global s
    a, b = s.index(start), s.index(end)
    s = s[:a] + new + s[b:]

sub("from datetime import timedelta\n", "from datetime import UTC, datetime, timedelta\n")
sub("from app.models import (\n    Item,\n", "from app.models import (\n    INVITATION_LIFETIME,\n    Item,\n")

sub('''def shares_of(db: Session, item: Item)''', '''def add_invitation(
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


def shares_of(db: Session, item: Item)''')

# create
between("def test_create_share(client", '@pytest.mark.parametrize(\n    "body"', '''def test_create_share(client: TestClient, db: Session) -> None:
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
        "email": recipient.email,
        "permission": "edit",
        "status": "pending",
    }
    assert_expires_in_a_lifetime(expires_at)
    row = row_of(db, item, recipient)
    assert (row.permission, row.expires_at, row.invited_by_id) == (
        "edit",
        expires_at,
        owner.id,
    )

    read = client.get(f"{ITEMS}/{item.id}", headers=headers_for(client, db, recipient))
    assert read.status_code == 403


def test_create_share_as_superuser(client: TestClient, db: Session) -> None:
    item, _ = make_item(db)
    recipient = make_user(db)
    superuser = make_user(db, is_superuser=True)
    headers = headers_for(client, db, superuser)
    for invited in (reci
... [17016 more characters]
````
<details><summary>result, 2793 chars</summary>

````
app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_shares.py: 29 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 20 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_shares.py: 28 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 24 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
114 passed, 155 warnings in 59.92s
app/crud.py:112: error: Argument 3 to "_item_access" has incompatible type "str | None"; expected "SharePermission | None"  [arg-type]
Found 1 error in 1 file (checked 20 source files)
error[invalid-argument-type]: Argument to function `_item_access` is incorrect
   --> app/crud.py:112:37
    |
112 |     return _item_access(user, item, session.exec(statement).first())
    |                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ Expected `SharePermission | None`, found `str | None`
info: element `str` of union `str | None` is not assignable to `SharePermission | None`
info: Function defined here
  -->
... [293 more characters]
````
</details>

**11. Bash** 
````
python - <<'EOF'
from pathlib import Path
p=Path("app/crud.py"); s=p.read_text()
a=s.index("def get_item_access("); b=s.index("def get_item_accesses(")
s=s[:a]+'''def get_item_access(*, session: Session, user: User, item: Item) -> ItemAccess | None:
    share = session.get(ItemShare, (item.id, user.id))
    # A pending invitation grants nothing
    is_accepted = share is not None and share.expires_at is None
    return _item_access(user, item, share.permission if share and is_accepted else None)


'''+s[b:]
s=s.replace("if share and is_accepted else None","if share and is_accepted else None")
s=s.replace('''    is_accepted = share is not None and share.expires_at is None
    return _item_access(user, item, share.permission if share and is_accepted else None)''','''    accepted = share if share and share.expires_at is None else None
    return _item_access(user, item, accepted.permission if accepted else None)''')
p.write_text(s)
EOF
mypy app; ty check app; ruff check app tests; ruff format app tests --check; pytest -q -p no:warnings 2>&1 | tail -4; alembic current 2>&1 | tail -1
for i in DATA-01 DM-SHARE; do python -c "import json;n=json.load(open('$(ls ../specgraph/nodes/*/$i.json)'));print(n['verification'][0]['command'])" > /tmp/$i.sh; bash /tmp/$i.sh >/tmp/$i.log 2>&1; echo $i $?; done
````
<details><summary>result, 340 chars</summary>

````
Success: no issues found in 20 source files
All checks passed!
All checks passed!
38 files already formatted
........................................................................ [ 63%]
..........................................                               [100%]
114 passed in 61.65s (0:01:01)
a3f1c9d27b54 (head)
DATA-01 1
DM-SHARE 0
````
</details>

**12. Bash** 
````
grep -v -i warn /tmp/DATA-01.log | tail -25; alembic current | tail -1; ls tests/scripts; pytest -q -p no:warnings tests/scripts 2>&1 | tail -3
````
<details><summary>result, 1024 chars</summary>

````
/tmp/DATA-01.sh: line 1: cd: backend: No such file or directory
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
a3f1c9d27b54 (head)
__init__.py
test_invitation_migration.py
.                                                                        [100%]
1 passed in 11.23s
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template && bash /tmp/DATA-01.sh >/tmp/DATA-01.log 2>&1; echo DATA-01 $?
cat > /tmp/mut.py <<'EOF'
import subprocess, sys
from pathlib import Path
M="tests/api/routes/test_item_shares.py::"; S="tests/api/routes/test_items_sharing.py::"
R="app/api/routes/item_shares.py"; C="app/crud.py"; I="app/api/routes/items.py"; U="app/utils.py"; G="app/alembic/versions/a3f1c9d27b54_add_invitation_columns_to_itemshare.py"
mig="tests/scripts/test_invitation_migration.py"
muts=[
 ("access ignores pending",C,"share if share and share.expires_at is None else None","share",S+"test_pending_invitation_gives_no_access"),
 ("scope filter",I,"        crud.is_accepted_share(),\n","",S+"test_pending_invitation_gives_no_access"),
 ("bulk access filter",C,"        is_accepted_share(),\n    )\n    permissions","    )\n    permissions",S+"test_pending_invitation_gives_no_access"),
 ("lifetime","app/models.py","days=14)","days=13)",M+"test_create_share"),
 ("inviter",C,'"invited_by_id": invited_by_id,','"invited_by_id": None,',M+"test_create_share"),
 ("renew",C,"(renew_statement, True),","",M+"test_reinvite_after_lapse"),
 ("renew created_at",C,'.values(**invitation)\n','.values(**{k: v for k, v in invitation.items() if k != "created_at"})\n',M+"test_reinvite_after_lapse"),
 ("renew cond",C,"col(ItemShare.expires_at) <= now","col(ItemShare.expires_at) != None",M+"test_reshare_keeps_pending_invitation"),
 ("renew not counted",C,"(renew_statement, True)","(renew_statement, False)",M+"test_concurrent_reinvites_renew_once"),
 ("change counted",C,"(change_statement, False)","(change_statement, True)",M+"test_concurrent_first_shares_insert_once"),
 ("change sends",C,"(change_statement, False)","(change_statement, True)",M+"test_share_email_sent_on_first_share_only"),
 ("list filter",R,"crud.is_current_share(get_datetime_utc()))\n    count","col(ItemShare.item_id) == id)\n    count",M+"test_read_shares"),
 ("delete filter",R,"            crud.is_current_share(get_datetime_utc()),\n","",M+"test_delete_share_not_found"),
 ("delete only accepted",R,"            crud.is_current_share(get_datetime_utc()),\n","            crud.is_accepted_share(),\n",M+"test_withdraw_invitation"),
 ("status",R,"accepted if expires_at is None else","pending if expires_at is None else",M+"test_read_shares"),
 ("utc",U,"expires_at.astimezone(UTC)","expires_at",M+"test_email_deadline_is_given_in_utc"),
 ("escape title",U,"html.escape(item_title)","item_title",M+"test_share_email_escapes_html"),
 ("subject collapse",U,'" ".join(subject.split())',"subject",M+"test_share_email_escapes_html"),
 ("html deadline","app/email-templates/item_shared.html","{{ expires_at }}","soon",M+"test_share_email_sent_on_first_share_only"),
 ("downgrade delete",G,"    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')\n","",mig),
 ("downgrade drop",G,"    op.drop_column('itemshare', 'expires_at')\n","",mig),
 ("upgrade touches rows",G,"ondelete='SET NULL')\n","ondelete='SET NULL')\n    op.e
... [618 more characters]
````
<details><summary>result, 2021 chars</summary>

````
DATA-01 0
access ignores pending CAUGHT 4 failed in 2.29s
scope filter CAUGHT 4 failed in 2.11s
bulk access filter SURVIVED 4 passed in 3.80s
lifetime CAUGHT 1 failed in 0.21s
inviter CAUGHT 1 failed in 0.47s
Traceback (most recent call last):
  File "/tmp/mut.py", line 35, in <module>
    r=subprocess.run(["pytest","-q","-p","no:warnings",test],capture_output=True,text=True,timeout=200)
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 557, in run
    stdout, stderr = process.communicate(input, timeout=timeout)
                     ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 1221, in communicate
    stdout, stderr = self._communicate(input, endtime, timeout)
                     ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 2154, in _communicate
    self._check_timeout(endtime, orig_timeout, stdout, stderr)
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 1268, in _check_timeout
    raise TimeoutExpired(
    ...<2 lines>...
            stderr=b''.join(stderr_seq) if stderr_seq else None)
subprocess.TimeoutExpired: Command '['pytest', '-q', '-p', 'no:warnings', 'tests/api/routes/test_item_shares.py::test_reinvite_after_lapse']' timed out after 200 seconds
INFO  [alembic.runtime.migration] Will assume transactional DDL.
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/email-templates/item_shared.html
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_shares.py
 M tests/api/routes/test_items_sharing.py
 M ../packages/react-email/emails/item_shared.tsx
?? app/alembic/versions/a3f1c9d27b54_add_invitation_columns_to_itemshare.py
?? tests/scripts/test_invitation_migration.py
````
</details>

**14. Bash** 
````
python - <<'EOF'
from pathlib import Path
p=Path("tests/api/routes/test_items_sharing.py"); s=p.read_text()
old='''    # A superuser stays owner, but the invitation does not list the item
'''
assert old in s
s=s.replace(old,'''    # Listings select in SQL; the per-page lookup must ignore invitations too
    stored = db.get_one(Item, item_id)
    assert crud.get_item_accesses(session=db, user=user, items=[stored]) == {}

'''+old)
p.write_text(s)
p=Path("/tmp/mut.py"); s=p.read_text()
s=s.replace('''        r=subprocess.run(["pytest","-q","-p","no:warnings",test],capture_output=True,text=True,timeout=200)
        print(name,"CAUGHT" if r.returncode else "SURVIVED", r.stdout.strip().splitlines()[-1][:100])''','''        try:
            r=subprocess.run(["pytest","-q","-p","no:warnings",test],capture_output=True,text=True,timeout=60)
            print(name,"CAUGHT" if r.returncode else "SURVIVED", r.stdout.strip().splitlines()[-1][:100],flush=True)
        except subprocess.TimeoutExpired:
            print(name,"HUNG",flush=True)''')
p.write_text(s)
EOF
python /tmp/mut.py; alembic upgrade head 2>&1 | tail -1; alembic check 2>&1 | tail -1; git status --short ..
````
<details><summary>result, 1379 chars</summary>

````
access ignores pending CAUGHT 4 failed in 2.35s
scope filter CAUGHT 4 failed in 2.43s
bulk access filter CAUGHT 4 failed in 2.51s
lifetime CAUGHT 1 failed in 0.23s
inviter CAUGHT 1 failed in 0.74s
renew HUNG
renew created_at CAUGHT 1 failed in 0.43s
renew cond CAUGHT 1 failed in 0.48s
renew not counted CAUGHT 1 failed in 0.39s
change counted CAUGHT 1 failed in 0.31s
change sends CAUGHT 2 failed in 0.93s
list filter CAUGHT 1 failed in 0.80s
delete filter CAUGHT 1 failed in 0.47s
delete only accepted CAUGHT 1 failed in 0.52s
status CAUGHT 1 failed in 0.84s
utc CAUGHT 1 failed in 0.17s
escape title CAUGHT 1 failed in 0.44s
subject collapse CAUGHT 1 failed in 0.48s
html deadline CAUGHT 2 failed in 0.78s
downgrade delete CAUGHT 1 failed in 6.67s
downgrade drop CAUGHT 1 failed in 4.95s
upgrade touches rows CAUGHT 1 failed in 5.28s
fk set null CAUGHT 1 failed in 4.97s
(Background on this error at: https://sqlalche.me/e/20/f405)
FAILED: Target database is not up to date.
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/email-templates/item_shared.html
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_shares.py
 M tests/api/routes/test_items_sharing.py
 M ../packages/react-email/emails/item_shared.tsx
?? app/alembic/versions/a3f1c9d27b54_add_invitation_columns_to_itemshare.py
?? tests/scripts/test_invitation_migration.py
````
</details>

The source files are restored, but the migration mutations left my test database out of step. I'll repair it and check the schema.


**15. Bash** 
````
git diff --stat; alembic current 2>&1 | tail -1; python -c "
from sqlalchemy import inspect; from app.core.db import engine
i=inspect(engine); print([c['name'] for c in i.get_columns('itemshare')]); print([(f['name'],f.get('options')) for f in i.get_foreign_keys('itemshare')])" 2>&1 | tail -2
````
<details><summary>result, 793 chars</summary>

````
 backend/app/api/routes/item_shares.py          | 104 +++++++---
 backend/app/api/routes/items.py                |   1 +
 backend/app/crud.py                            |  90 +++++---
 backend/app/email-templates/item_shared.html   |   2 +-
 backend/app/models.py                          |  21 +-
 backend/app/utils.py                           |   5 +-
 backend/tests/api/routes/test_item_shares.py   | 273 +++++++++++++++++++++----
 backend/tests/api/routes/test_items_sharing.py |  83 ++++++++
 packages/react-email/emails/item_shared.tsx    |  17 +-
 9 files changed, 488 insertions(+), 108 deletions(-)
c7da77eb8a43
['item_id', 'user_id', 'permission', 'created_at', 'expires_at']
[('itemshare_item_id_fkey', {'ondelete': 'CASCADE'}), ('itemshare_user_id_fkey', {'ondelete': 'CASCADE'})]
````
</details>

**16. Bash** 
````
python -c "
from sqlalchemy import text; from app.core.db import engine
with engine.begin() as c:
    c.execute(text('DELETE FROM itemshare WHERE expires_at IS NOT NULL'))
    c.execute(text('ALTER TABLE itemshare DROP COLUMN expires_at'))
" 2>/dev/null; alembic upgrade head 2>&1 | tail -1; alembic check 2>&1 | tail -1; pytest -q -p no:warnings 2>&1 | tail -2
# base-revision check: old sources, new tests
git stash push -q -- app/api app/crud.py app/utils.py app/email-templates
pytest -q -p no:warnings --timeout=60 tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py 2>&1 | tail -30
git stash pop -q; git status --short
````
<details><summary>result, 1566 chars</summary>

````
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> a3f1c9d27b54, Add invitation columns to itemshare
No new upgrade operations detected.
..........................................                               [100%]
114 passed in 35.62s
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
ERROR: usage: pytest [options] [file_or_dir] [file_or_dir] [...]
pytest: error: unrecognized arguments: --timeout=60
  inifile: /work/full-stack-fastapi-template/backend/pyproject.toml
  rootdir: /work/full-stack-fastapi-template/backend

 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/email-templates/item_shared.html
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_shares.py
 M tests/api/routes/test_items_sharing.py
 M ../packages/react-email/emails/item_shared.tsx
?? app/alembic/versions/a3f1c9d27b54_add_invitation_columns_to_itemshare.py
?? tests/scripts/test_invitation_migration.py
````
</details>

**17. Bash** 
````
git stash push -q -- app/api app/crud.py app/utils.py app/email-templates && timeout 300 pytest -q -p no:warnings tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py 2>&1 | grep -E "^(FAILED|[0-9]+ )|passed|failed" | cut -c1-150 | tail -30; git stash pop -q; git status --short
````
<details><summary>result, 2357 chars</summary>

````
FAILED tests/api/routes/test_item_shares.py::test_create_share - pydantic_cor...
FAILED tests/api/routes/test_item_shares.py::test_create_share_as_superuser
FAILED tests/api/routes/test_item_shares.py::test_create_share_again_updates_permission
FAILED tests/api/routes/test_item_shares.py::test_reshare_keeps_pending_invitation
FAILED tests/api/routes/test_item_shares.py::test_concurrent_first_shares_insert_once
FAILED tests/api/routes/test_item_shares.py::test_reinvite_after_lapse - pyda...
FAILED tests/api/routes/test_item_shares.py::test_concurrent_reinvites_renew_once
FAILED tests/api/routes/test_item_shares.py::test_read_shares - pydantic_core...
FAILED tests/api/routes/test_item_shares.py::test_read_shares_paging - pydant...
FAILED tests/api/routes/test_item_shares.py::test_delete_share_not_found - as...
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only[Ada Lovelace]
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only[None]
FAILED tests/api/routes/test_item_shares.py::test_email_deadline_is_given_in_utc
FAILED tests/api/routes/test_item_shares.py::test_share_email_escapes_html - ...
FAILED tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share[app.api.routes.item_shares.send_email]
FAILED tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share[app.api.routes.item_shares.generate_item_shared_email]
FAILED tests/api/routes/test_item_shares.py::test_share_without_email_configured
FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[view-False]
FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[view-True]
FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[edit-False]
FAILED tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access[edit-True]
21 failed, 34 passed in 21.74s
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/email-templates/item_shared.html
 M app/models.py
 M app/utils.py
 M tests/api/routes/test_item_shares.py
 M tests/api/routes/test_items_sharing.py
 M ../packages/react-email/emails/item_shared.tsx
?? app/alembic/versions/a3f1c9d27b54_add_invitation_columns_to_itemshare.py
?? tests/scripts/test_invitation_migration.py
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template && python - <<'EOF'
import json
from pathlib import Path
def edit(path, fn):
    p=Path(path); n=json.loads(p.read_text()); fn(n); p.write_text(json.dumps(n,indent=2,ensure_ascii=False)+"\n")
def mail(n):
    old="The task gets plain strings (never"
    assert old in n["statement"]
    n["statement"]=n["statement"].replace(old,"The task gets plain values, strings and the expiry datetime (never")
edit("specgraph/nodes/decisions/DEC-MAIL.json",mail)
def dm(n):
    n["verification"].append({"kind":"command","cwd":"backend","command":"pytest tests/api/routes/test_items_sharing.py::test_inviter_deletion_keeps_share","asserts":["deleting the inviter's account keeps the share and sets invited_by_id to NULL"]})
edit("specgraph/nodes/data-models/DM-SHARE.json",dm)
def mail01(n):
    v=n["verification"][0]
    v["command"]+=" tests/api/routes/test_item_shares.py::test_email_deadline_is_given_in_utc"
    v["asserts"].append("an expires_at with another UTC offset is given converted to UTC")
edit("specgraph/nodes/behaviors/MAIL-01.json",mail01)
def item08(n):
    n["verification"][0]["asserts"].append("crud.get_item_accesses leaves out an item with only a pending invitation")
edit("specgraph/nodes/behaviors/ITEM-08.json",item08)
EOF
ursus fmt; ursus pin; for n in DEC-MAIL DM-SHARE MAIL-01 ITEM-08; do echo "== $n"; ursus affected $n; done; ursus check --strict; ursus fmt --check; echo $?; git diff --stat specgraph; grep -rn "shared with you\|set_item_share\|generate_item_shared_email" --include=*.md --include=*.py . 2>/dev/null | grep -v node_modules | grep -v "\.venv\|tests/\|specgraph"
````
<details><summary>result, 2849 chars</summary>

````
0 file(s) changed
0 pin(s) set
== DEC-MAIL
constrained	SHARE-MAIL	0	Share notification email
constrained	MAIL-01	0	Each new invitation sends one email
constrained	MAIL-02	0	A mail problem never fails sharing
constrained	SHARE-INVITE	0	Invitations
constrained	DOM-INVITE	0	A share starts as an invitation
constrained	DEC-INVITE	0	An invitation is a pending itemshare row
constrained	INV-01	0	Invited person lists open invitations
constrained	INV-02	0	Accepting an invitation makes the share take effect
constrained	INV-03	0	Declining an invitation discards it
== DM-SHARE
dependents	DATA-01	1	Migration adds the share table and is reversible
dependents	DATA-02	1	Shares disappear with the item or either account
dependents	DATA-03	1	Migration keeps existing shares accepted
dependents	ITEM-01	1	Shared users can read the item
dependents	ITEM-02	1	Edit permission allows changing the item
dependents	ITEM-03	1	Shared users cannot delete the item
dependents	ITEM-04	1	Every returned item says what the caller may do
dependents	ITEM-05	1	Listing without scope is unchanged
dependents	ITEM-06	1	scope=shared lists items others shared with me
dependents	ITEM-07	1	scope=all lists own and shared items together
dependents	ITEM-08	1	An unaccepted invitation gives no access
dependents	MANAGE-01	1	Owner invites a person to an item by email
dependents	INV-01	2	Invited person lists open invitations
dependents	MAIL-02	2	A mail problem never fails sharing
dependents	MANAGE-02	2	Sharing again changes the permission
dependents	MANAGE-03	2	Sharing with the owner or an unknown person is refused
dependents	MANAGE-04	2	List an item's shares
dependents	MANAGE-05	2	Owner ends a share or withdraws an invitation
dependents	MANAGE-08	2	A lapsed invitation can be sent anew
dependents	INV-02	3	Accepting an invitation makes the share take effect
dependents	INV-03	3	Declining an invitation discards it
dependents	MAIL-01	3	Each new invitation sends one email
dependents	MANAGE-06	3	Recipients can remove themselves
dependents	MANAGE-07	3	Others cannot manage shares
== MAIL-01
== ITEM-08
ok: 0 error(s), 0 warning(s)
0
 specgraph/nodes/behaviors/ITEM-08.json    | 3 ++-
 specgraph/nodes/behaviors/MAIL-01.json    | 5 +++--
 specgraph/nodes/data-models/DM-SHARE.json | 8 ++++++++
 specgraph/nodes/decisions/DEC-MAIL.json   | 2 +-
 4 files changed, 14 insertions(+), 4 deletions(-)
./backend/app/crud.py:137:def set_item_share(
./backend/app/api/routes/item_shares.py:25:from app.utils import generate_item_shared_emai
... [349 more characters]
````
</details>

**19. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log, U1

- DEC-MAIL vs MAIL-01: DEC-MAIL says the background task "gets plain strings", but MAIL-01 gives `generate_item_shared_email` an `expires_at: datetime`. Wanted the two to agree. Source: own assumption (a datetime is as safe to hand over as a string). Passed the datetime and reworded DEC-MAIL. Minor.
EOF
cd backend && pytest -q -p no:warnings 2>&1 | tail -1; mypy app; ty check app; ruff check app; ruff format app --check; alembic check 2>&1 | tail -1; cd ..
git add -A && git status --short && git commit -q -F - <<'EOF'
Sharing creates an invitation: storage, access, owner endpoints, email

itemshare gets expires_at and invited_by_id. POST /items/{id}/shares now
creates a pending invitation that grants no access until accepted; the
share responses report status and expires_at; the email is an invitation.
Accepting and declining (/invitations) are not part of this change.

Open decisions:
- The background mail task gets the expiry as a datetime, not a string; alternative: format it in the route (DEC-MAIL)

Spec: DATA-03, ITEM-08, MANAGE-01, MANAGE-02, MANAGE-04, MANAGE-05, MANAGE-08, MAIL-01
EOF
ursus sync --code backend packages; git status --short; git log --oneline | head -1
````
<details><summary>result, 1731 chars</summary>

````
114 passed in 38.60s
Success: no issues found in 20 source files
All checks passed!
All checks passed!
20 files already formatted
No new upgrade operations detected.
A  backend/app/alembic/versions/a3f1c9d27b54_add_invitation_columns_to_itemshare.py
M  backend/app/api/routes/item_shares.py
M  backend/app/api/routes/items.py
M  backend/app/crud.py
M  backend/app/email-templates/item_shared.html
M  backend/app/models.py
M  backend/app/utils.py
M  backend/tests/api/routes/test_item_shares.py
M  backend/tests/api/routes/test_items_sharing.py
A  backend/tests/scripts/test_invitation_migration.py
M  packages/react-email/emails/item_shared.tsx
M  specgraph/nodes/behaviors/ITEM-08.json
M  specgraph/nodes/behaviors/MAIL-01.json
M  specgraph/nodes/data-models/DM-SHARE.json
M  specgraph/nodes/decisions/DEC-MAIL.json
error: git rev-list --no-merges --reverse packages: usage: git rev-list [<options>] <commit>... [--] [<path>...]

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
1ddd8f5 Sharing creates an invitation: storage, access, owner endpoints, email
````
</details>

**20. Bash** 
````
ursus sync --code backend --code packages 2>&1 | tail -15; git status --short
````
<details><summary>result, 45 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

The commit is in and the sync check passes. I'm adding one tool issue to the work log, then I'll summarize.


**21. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
- `ursus sync --code PATH...` (as written in the ursus-implement skill): `--code backend packages` failed with a raw `git rev-list` usage error that read `packages` as something else. Wanted both paths accepted, or a clear message. Source: own guess; repeating the flag (`--code backend --code packages`) worked. Minor.
EOF
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

U1 is implemented and committed (`1ddd8f5`). Sharing now creates a 14-day pending invitation that gives no access, and the email says it is an invitation.

**What's built**
- **Storage:** `itemshare` has new `expires_at` and `invited_by_id` columns, added by migration `a3f1c9d27b54`. Existing shares stay accepted, and downgrading deletes pending rows.
- **Access:** only accepted shares count, both for single items and for the shared and all listings.
- **Owner endpoints:**
  - Inviting returns `status` and `expires_at`.
  - Sharing again only changes the permission.
  - A lapsed invitation is renewed, and simultaneous requests create it only once.
  - Listing and deleting ignore lapsed invitations.
- **Email:** new subject and text with the accept-by time in UTC. I edited the React template and exported the HTML with `bun`.

**Until the `/invitations` endpoints are built, nobody can accept a new invitation**, so new shares give no access. They are not part of this unit, so don't release it on its own.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 114 passed |
| `mypy app`, `ty check app`, `ruff check app`, `ruff format app --check` | clean |
| `alembic check` | no differences |
| `ursus check --strict`, `ursus fmt --check`, `ursus sync` | ok |

To check that the tests catch real faults:
- **Old code:** with the old routes, CRUD helpers and email code put back, 21 tests in the two sharing test files failed.
- **Deliberately broken lines:** each break made a test fail, except removing lapsed-invitation renewal, which makes the test hang instead.

**Graph nodes changed**
- `DEC-MAIL`: the background task now gets strings plus the expiry datetime, where it said strings only. This is the one choice you might want to overrule, and it's listed under `Open decisions:` in the commit.
- `DM-SHARE`: added a test that deleting the inviter's account keeps the share.
- `MAIL-01`: added a test that the email deadline is converted to UTC.
- `ITEM-08`: added a check on the bulk access lookup, which no test covered before.

I followed every part of the spec in this unit. The work log in `/work/handoff/worklog.md` has two minor entries: the `DEC-MAIL` wording, and `ursus sync --code` rejecting two paths after one flag.
