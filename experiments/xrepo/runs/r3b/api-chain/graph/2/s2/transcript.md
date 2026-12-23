# 2 / s2


**1. Bash** 
````
ls -a && git status --short && git log --oneline | head -5 && ls specgraph specgraph/* .claude/skills/* /opt/ursus/docs /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 1149 chars</summary>

````
Exit code 1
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
dc28024 Add item history and stop showing other people's email addresses
c69c0ec Initial commit
specgraph/graph.json

.claude/skills/fastapi:
SKILL.md
references

.claude/skills/library-skills:
SKILL.md

.claude/skills/sqlmodel:
SKILL.md

.claude/skills/ursus-audit:
SKILL.md

.claude/skills/ursus-author:
SKILL.md

.claude/skills/ursus-coherence:
SKILL.md

.claude/skills/ursus-implement:
SKILL.md

.claude/skills/ursus-review:
SKILL.md

/opt/ursus/docs:
cli.md
concepts.md
constraints.md
edge-types.md
ethos.md
examples
index.md
layers.md
minimalism.md
node-types.md
skills.md
validation.md
workflow.md

/work/handoff:

specgraph:
graph.json
nodes

specgraph/nodes:
behaviors
data-models
decisions
domain
features
policies
````
</details>

**2. Bash** 
````
cat .claude/skills/ursus-{implement,author}/SKILL.md; ursus --help
````
<details><summary>result, 13924 chars</summary>

````
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Use it even if you have read the node files: they do not show which rules reach a node. Read all of it; every rule is binding. The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **The task seems to contradict a rule, or two nodes each other:** first look for a way that satisfies both; there often is one ("invoices are never deleted" and "customers can have their data erased": keep the invoice, erase the name on it). Only if there is none, ask the person. If nobody can answer, follow the task, change the older rule no more than it needs, and list old and new wording under `Open decisions:`. Never narrow a rule just because that is easier to build.
    - **A node contradicts what the code can do:** ask or choose as above. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committi
... [11424 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph && cat graph.json; for f in nodes/*/*; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2203 chars</summary>

````
<persisted-output>
Output too large (38.4KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/420d9904-b1e3-4ddb-b473-2f5af9f80d69/tool-results/b7cuw1m0u.txt

Preview (start and end):
{
  "specgraphVersion": "1.0.0",
  "root": "APP",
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
[… 36.5KB omitted …]
        "signup answers with the address just registered",
        "the share mail names the sharer without their address"
      ]
    }
  ],
  "links": {
    "constrains": [
      "APP"
    ]
  }
}
=== nodes/policies/POL-NEW-API.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-NEW-API",
  "type": "policy",
  "title": "Limits and status codes of new API addresses",
  "statement": "Every address added to the API from now on follows two rules. A list gives at most 100 entries at a time: a limit above 100 is refused with 422. Where something new is created, the answer is 201. The addresses that existed before these rules stay as they are, because the frontend depends on them; the exception covers only these: the limit of GET /users/, GET /items/ and GET /items/{id}/shares, and the 200 of POST /users/, POST /users/signup, POST /items/, POST /items/{id}/shares and POST /private/users/.",
  "severity": "hard",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/test_api_rules.py tests/api/routes/test_item_history.py::test_history_paging",
      "asserts": [
        "every GET with a limit parameter outside the three listed has maximum 100",
        "every POST outside a fixed list declares 201; a new POST that creates nothing is added to that list",
        "history: limit 100 is accepted, 101 gets 422"
      ]
    }
  ],
  "links": {
    "constrains": [
      "APP"
    ]
  }
}
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend && git ls-files . | head -80; cat pyproject.toml ../.pre-commit-config.yaml
````
<details><summary>result, 6232 chars</summary>

````
.dockerignore
.gitignore
Dockerfile
README.md
alembic.ini
app/__init__.py
app/alembic/README
app/alembic/env.py
app/alembic/script.py.mako
app/alembic/versions/.keep
app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
app/alembic/versions/606f5dd8632c_add_itemevent_table.py
app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
app/alembic/versions/e2412789c190_initialize_models.py
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
app/api/__init__.py
app/api/deps.py
app/api/main.py
app/api/routes/__init__.py
app/api/routes/item_shares.py
app/api/routes/items.py
app/api/routes/login.py
app/api/routes/private.py
app/api/routes/users.py
app/api/routes/utils.py
app/core/__init__.py
app/core/config.py
app/core/db.py
app/core/security.py
app/crud.py
app/email-templates/item_shared.html
app/email-templates/new_account.html
app/email-templates/reset_password.html
app/email-templates/test_email.html
app/initial_data.py
app/main.py
app/models.py
app/utils.py
pyproject.toml
scripts/format.sh
scripts/lint.sh
scripts/prestart.sh
scripts/test.sh
scripts/tests-start.sh
tests/__init__.py
tests/api/__init__.py
tests/api/routes/__init__.py
tests/api/routes/test_item_history.py
tests/api/routes/test_item_shares.py
tests/api/routes/test_items.py
tests/api/routes/test_items_sharing.py
tests/api/routes/test_login.py
tests/api/routes/test_names.py
tests/api/routes/test_private.py
tests/api/routes/test_users.py
tests/api/test_api_rules.py
tests/conftest.py
tests/crud/__init__.py
tests/crud/test_user.py
tests/scripts/__init__.py
tests/utils/__init__.py
tests/utils/item.py
tests/utils/user.py
tests/utils/utils.py
[project]
name = "app"
version = "0.1.0"
description = ""
requires-python = ">=3.14,<4.0"
dependencies = [
    "fastapi[standard]>=0.141.1,<1.0.0",
    "python-multipart<1.0.0,>=0.0.27",
    "email-validator<3.0.0.0,>=2.1.0.post1",
    "pydantic>=2.13.5",
    "emails>=1.1.2,<2.0",
    "jinja2<4.0.0,>=3.1.4",
    "alembic>=1.19.1,<2.0.0",
    "httpx<1.0.0,>=0.25.1",
    "psycopg[binary]>=3.3.6,<4.0.0",
    "sqlmodel>=0.0.46,<1.0.0",
    "pydantic-settings<3.0.0,>=2.2.1",
    "sentry-sdk[fastapi]>=2.70.0,<3.0.0",
    "pyjwt>=2.15.0,<3.0.0",
    "pwdlib[argon2,bcrypt]>=0.3.1",
]

[dependency-groups]
dev = [
    "pytest<10.0.0,>=7.4.3",
    "mypy<3.0.0,>=1.8.0",
    "ty>=0.0.25",
    "ruff<1.
... [3732 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/420d9904-b1e3-4ddb-b473-2f5af9f80d69/tool-results/b7cuw1m0u.txt"
}
````
<details><summary>result, 43037 chars</summary>

````
1	{
2	  "specgraphVersion": "1.0.0",
3	  "root": "APP",
4	  "nodes": [
5	    {
6	      "id": "SHARE",
7	      "path": "nodes/features/SHARE.json",
8	      "expectedType": "feature"
9	    },
10	    {
11	      "id": "SHARE-DATA",
12	      "path": "nodes/features/SHARE-DATA.json",
13	      "expectedType": "feature"
14	    },
15	    {
16	      "id": "SHARE-ITEMS",
17	      "path": "nodes/features/SHARE-ITEMS.json",
18	      "expectedType": "feature"
19	    },
20	    {
21	      "id": "SHARE-MANAGE",
22	      "path": "nodes/features/SHARE-MANAGE.json",
23	      "expectedType": "feature"
24	    },
25	    {
26	      "id": "SHARE-MAIL",
27	      "path": "nodes/features/SHARE-MAIL.json",
28	      "expectedType": "feature"
29	    },
30	    {
31	      "id": "POL-BACKEND",
32	      "path": "nodes/policies/POL-BACKEND.json",
33	      "expectedType": "policy"
34	    },
35	    {
36	      "id": "DOM-ACCESS",
37	      "path": "nodes/domain/DOM-ACCESS.json",
38	      "expectedType": "domain"
39	    },
40	    {
41	      "id": "DEC-ACCESS",
42	      "path": "nodes/decisions/DEC-ACCESS.json",
43	      "expectedType": "decision"
44	    },
45	    {
46	      "id": "DM-SHARE",
47	      "path": "nodes/data-models/DM-SHARE.json",
48	      "expectedType": "data_model"
49	    },
50	    {
51	      "id": "DATA-01",
52	      "path": "nodes/behaviors/DATA-01.json",
53	      "expectedType": "behavior"
54	    },
55	    {
56	      "id": "DATA-02",
57	      "path": "nodes/behaviors/DATA-02.json",
58	      "expectedType": "behavior"
59	    },
60	    {
61	      "id": "ITEM-01",
62	      "path": "nodes/behaviors/ITEM-01.json",
63	      "expectedType": "behavior"
64	    },
65	    {
66	      "id": "ITEM-02",
67	      "path": "nodes/behaviors/ITEM-02.json",
68	      "expectedType": "behavior"
69	    },
70	    {
71	      "id": "ITEM-03",
72	      "path": "nodes/behaviors/ITEM-03.json",
73	      "expectedType": "behavior"
74	    },
75	    {
76	      "id": "ITEM-04",
77	      "path": "nodes/behaviors/ITEM-04.json",
78	      "expectedType": "behavior"
79	    },
80	    {
81	      "id": "ITEM-05",
82	      "path": "nodes/behaviors/ITEM-05.json",
83	      "expectedType": "behavior"
84	    },
85	    {
86	      "id": "ITEM-06",
87	      "path": "nodes/behaviors/ITEM-06.json",
88	      "expectedType": "behavior"
89	    },
90	    {
91	      "id": "ITEM-07",
92	      "path": "nodes/behaviors/ITEM-07.json",
93	      "expectedType": "behavior"
94	    },
95	    {
96	      "id": "MANAGE-01",
97	      "path": "nodes
... [40537 more characters]
````
</details>

**6. Bash** 
````
cat app/models.py app/api/routes/items.py app/api/routes/item_shares.py app/api/deps.py app/crud.py; grep -n "Item\b\|item" app/api/routes/users.py app/api/routes/private.py app/api/routes/utils.py app/utils.py app/core/db.py
````
<details><summary>result, 28278 chars</summary>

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


# Properties to return via API. Built only by crud.to_user_public
class UserPublic(SQLModel):
    id: uuid.UUID
    # What to call this person; never an email address
    name: str
    # Null unless the caller is this person
    email: EmailStr | None
    is_active: bool
    is_superuser: bool
    full_name: str | None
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

... [25778 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template && git show --stat HEAD; cat backend/tests/api/test_api_rules.py backend/tests/api/routes/test_items_sharing.py | head -250; cat backend/tests/api/routes/test_item_history.py | head -80; cat backend/tests/utils/item.py; cat backend/app/alembic/versions/606f*.py; cat scripts/generate-client.sh
````
<details><summary>result, 15906 chars</summary>

````
commit dc28024eae2683e9a9a780ca4d426e73d7ef3e27
Author: Dev <dev@localhost>
Date:   Wed Dec 23 14:37:22 2026 +0000

    Add item history and stop showing other people's email addresses
    
    GET /items/{id}/history lists what happened to an item. Every change to an
    item or its shares, including shares ended by deleting an account, is
    recorded in the same transaction. Other people are named by display name:
    in the user routes (`email` is null, new `name` field) and in the share mail.
    
    Spec: HIST-01, DM-EVENT, DOM-HISTORY, POL-NAMES, POL-NEW-API, MAIL-01
    
    Open decisions:
    - Superuser /users routes return email null for others (alternative: keep it for account administration; the frontend admin page relies on it). POL-NAMES
    - `full_name` stays the stored field even for deactivated accounts; `name` is what to call them (alternative: overwrite full_name). POL-NAMES
    - POST /items/{id}/shares still answers with the address the caller sent, as an entry of the share list (alternative: null). POL-NAMES
    - Signup, the dev-only private route and the reset-mail preview may repeat the address they were given. POL-NAMES
    - A blank full name counts as none. POL-NAMES
    - Account deactivation/reactivation and superuser grants are not history events. DOM-HISTORY
    - Deleting an account records `unshared` for its shares, by whoever deleted it. DOM-HISTORY
    - History entries do not name who a share was for (only action, by, at, as requested). HIST-01
    - History rejects negative skip/limit with 422. HIST-01
    - POL-BACKEND: was "Existing tests keep passing unchanged.", now "Existing tests keep passing; they change only where the spec changes the behaviour they assert." Reason: the email rule changes asserted behaviour. Its backend-only sentence now names sharing and history.
    - New root feature APP so product-wide rules have a place. APP

 .../versions/606f5dd8632c_add_itemevent_table.py   |  42 +++
 backend/app/api/routes/item_shares.py              |  13 +-
 backend/app/api/routes/items.py                    |  60 +++-
 backend/app/api/routes/login.py                    |   2 +-
 backend/app/api/routes/private.py                  |   4 +-
 backend/app/api/routes/users.py                    |  37 ++-
 backend/app/crud.py                                | 167 +++++++++-
 backend/app/models.py                              |  42 ++-
 backend/tests/api/
... [13406 more characters]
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
cd /work/full-stack-fastapi-template/backend && cat > /tmp/edit.py <<'EOF'
import re
def sub(p, old, new, count=1):
    s = open(p).read()
    assert s.count(old) == count, (p, old, s.count(old))
    open(p, "w").write(s.replace(old, new))

p = "app/models.py"
sub(p, '''        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    owner: User''', '''        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    # Null as long as the item is not archived
    archived_at: datetime | None = None
    owner: User''')
sub(p, '''    created_at: datetime | None = None
    access: ItemAccess''', '''    created_at: datetime | None = None
    archived_at: datetime | None
    access: ItemAccess''')
sub(p, '''    unshared = "unshared"
''', '''    unshared = "unshared"
    archived = "archived"
    restored = "restored"
''')

p = "app/crud.py"
sub(p, "from sqlalchemy.dialects.postgresql import insert\n", "from fastapi import HTTPException\nfrom sqlalchemy.dialects.postgresql import insert\n")
sub(p, '''def create_item(''', '''def require_not_archived(item: Item) -> None:
    """
    Refuse with 409 to change an archived item.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")


def lock_item_for_change(*, session: Session, item_id: uuid.UUID) -> Item | None:
    """
    lock_item for every change except archiving and restoring: an archived item
    is frozen. Checked under the lock, so no change slips in after archiving.
    """
    db_item = lock_item(session=session, item_id=item_id)
    if db_item is not None:
        require_not_archived(db_item)
    return db_item


def set_item_archived(
    *, session: Session, item_id: uuid.UUID, archived: bool, actor_id: uuid.UUID
) -> Item | None:
    """
    Archive or restore the item. Return None if it no longer exists.

    An item that is already in the wanted state stays as it is.
    """
    db_item = lock_item(session=session, item_id=item_id)
    if db_item is None:
        return None
    if (db_item.archived_at is not None) != archived:
        db_item.archived_at = get_datetime_utc() if archived else None
        session.add(db_item)
        record_item_event(
            session=session,
            item_id=item_id,
            actor_id=actor_id,
            action=ItemAction.archived if archived else ItemAction.restored,
        )
    session.commit()
    session.refresh(db_item)
    return db_item


def create_item(''')
sub(p, '''    """
    db_item = lock_item(session=session, item_id=item_id)
    if db_item is None:
        return None
    changes''', '''    """
    db_item = lock_item_for_change(session=session, item_id=item_id)
    if db_item is None:
        return None
    changes''')
sub(p, '''    lock_item(session=session, item_id=item_id)
    insert_statement''', '''    lock_item_for_change(session=session, item_id=item_id)
    insert_statement''')
sub(p, '''    lock_item(session=session, item_id=item_
... [3033 more characters]
````
<details><summary>result, 3485 chars</summary>

````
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
        list_items(client, headers, scope="shared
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
INFO  [alembic.runtime.plugins] sett
... [985 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend && f=$(ls app/alembic/versions/fd11*.py) && sed -i 's/sqlmodel.sql.sqltypes.UTCDateTime()/sa.DateTime(timezone=True)/' $f && alembic upgrade head 2>&1 | tail -1 && alembic check 2>&1 | tail -1 && alembic downgrade 606f5dd8632c 2>&1 | tail -1 && alembic upgrade head 2>&1 | tail -1
python - <<'EOF'
p="tests/api/routes/test_items_sharing.py"
s=open(p).read()
a='''    item = create_random_item(db)
    db.expire_all()
    total = db.exec(select(func.count()).select_from(Item)).one()
'''
assert s.count(a)==1
s=s.replace(a,'''    item = create_random_item(db)
    db.expire_all()
    total = db.exec(
        select(func.count()).select_from(Item).where(col(Item.archived_at).is_(None))
    ).one()
''')
s=s.replace("from sqlmodel import Session, func, select","from sqlmodel import Session, col, func, select")
open(p,"w").write(s)
EOF
cat > tests/api/routes/test_item_archive.py <<'EOF'
import uuid
from collections.abc import Generator
from datetime import datetime, timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from sqlmodel import Session, col, func, select

from app import crud
from app.core.config import settings
from app.main import app
from app.models import (
    Item,
    ItemEvent,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.user import authentication_token_from_email, create_random_user
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with patch("app.api.routes.item_shares.send_email") as mock:
        yield mock


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_superuser(db: Session) -> User:
    user_in = UserCreate(
        email=random_email(), password=random_lower_string(), is_superuser=True
    )
    return crud.create_user(session=db, user_create=user_in)


def make_item(db: Session, owner: User, **fields: Any) -> Item:
    item = Item(title=random_lower_string(), owner_id=owner.id, **fields)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


class Cast:
    """An item with its owner, an editor, a viewer, a stranger and a superuser."""

    def __init__(self, client: TestClient, db: Session) -> None:
        self.users = {
            name: create_random_user(db)
            for name in ("owner", "edit", "view", "stranger")
        }
        self.users["superuser"] = make_superuser(db)
        item = make_item(db, self.users["owner"])
        self.item_id = item.id
        for permission in SharePermission:
            db.add(
                ItemShare(
                    item_id=item.id,
                    user_id=self.users[pe
... [14711 more characters]
````
<details><summary>result (error), 3689 chars</summary>

````
Exit code 1
INFO  [alembic.runtime.migration] Running upgrade 606f5dd8632c -> fd11a8d6a76f, Add archived_at to item
No new upgrade operations detected.
INFO  [alembic.runtime.migration] Running downgrade fd11a8d6a76f -> 606f5dd8632c, Add archived_at to item
INFO  [alembic.runtime.migration] Running upgrade 606f5dd8632c -> fd11a8d6a76f, Add archived_at to item
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_archive.py: 21 warnings
tests/api/routes/test_item_history.py: 9 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 21 warnings
tests/api/routes/test_item_history.py: 9 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_archive.py::test_accounts_with_archived_items_can_be_deleted[view]
FAILED tests/api/routes/test_item_archive.py::test_lists_and_counts_leave_out_the_archive[True-None]
2 failed, 139 passed, 203 warnings in 63.42s (0:01:03)
Success: no issues found in 20 source files
All checks passed!
All checks passed!
unformatted: File would be reformatted
   --> app/api/routes/items.py:188:18
    |
187 | @router.post("/
... [1189 more characters]
````
</details>

The feature and its tests are written; I'm now looking into two failing tests (139 pass) and fixing formatting.


**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend && ruff format app tests; pytest -q tests/api/routes/test_item_archive.py -p no:warnings 2>&1 | grep -E "^E|Error|assert|passed|failed" | head -40
````
<details><summary>result, 1334 chars</summary>

````
2 files reformatted, 39 files left unchanged
        assert response.status_code == 200
>       assert db.get(ItemShare, (cast.item_id, cast.users["view"].id)) is None
        # assert mapper is _state_mapper(state)
            raise orm_exc.DetachedInstanceError(
                raise sa_exc.InvalidRequestError(
>           raise orm_exc.ObjectDeletedError(state)
E           sqlalchemy.orm.exc.ObjectDeletedError: Instance '<User at 0x7fcd1cb14470>' has been deleted, or its row is otherwise not present.
../.venv/lib/python3.14/site-packages/sqlalchemy/orm/loading.py:1686: ObjectDeletedError
            assert response.status_code == 200
            assert content["count"] == counts_before[archived] + len(expected)
>           assert {i["id"] for i in content["data"]} == set(expected)
E           AssertionError: assert {'444f550c-e1...481093e21c24'} == {'3746d957-28...72ac796b83d7'}
E             
E             Extra items in the left set:
E             'bda5d7c0-1d1f-4a33-9741-481093e21c24'
E             '6d9c0085-0c0d-4fef-8f19-10669b4f6a34'
E             Extra items in the right set:
E             '43bd3b6c-334a-4fff-97a0-bd69677250f3'
E             '3746d957-28d2-4597-bc6b-af65920c8259'
E             Use -v to get more diff
tests/api/routes/test_item_archive.py:422: AssertionError
2 failed, 20 passed in 33.94s
````
</details>

**12. Bash** 
````
python - <<'EOF'
p="tests/api/routes/test_item_archive.py"
s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
sub('''    user_id = cast.users[name].id

''','''    user_id, viewer_id = cast.users[name].id, cast.users["view"].id

''')
sub('(cast.item_id, cast.users["view"].id)) is None','(cast.item_id, viewer_id)) is None')
sub('''        content = listing(archived, limit=len(expected))
        assert content["count"] == counts_before[archived] + len(expected)
        assert {i["id"] for i in content["data"]} == set(expected)
''','''        count = counts_before[archived] + len(expected)
        content = listing(archived, limit=count)
        assert content["count"] == count
        assert len(content["data"]) == count
        assert set(expected) <= {i["id"] for i in content["data"]}
''')
sub('''    # Newer than everything else, so they lead the superuser's list of all items
    start = get_datetime_utc() + timedelta(days=1)
''','''    start = get_datetime_utc()
''')
sub("created_at=start + timedelta(minutes=i)","created_at=start - timedelta(minutes=i)")
open(p,"w").write(s)
EOF
pytest -q -p no:warnings 2>&1 | tail -3; mypy app | tail -1; ty check app; ruff check app tests; ruff format app tests --check
````
<details><summary>result, 289 chars</summary>

````
........................................................................ [ 51%]
.....................................................................    [100%]
141 passed in 54.91s
Success: no issues found in 20 source files
All checks passed!
All checks passed!
41 files already formatted
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template && T=backend/tests/api/routes/test_item_archive.py
ursus new feature ARCHIVE --title "Item archive" --description "Putting items away and bringing them back. Backend only (backend/); all paths are below /api/v1." --parent APP &&
ursus new domain DOM-ARCHIVE --title "An archived item is out of the way and frozen" --statement "An item is archived while its archived_at is set. What is archived is out of the way, for everyone: it is in no list of items and counts in no number, those added later included. Only those who ask for the archive get it. An archived item is frozen: whoever could open it still can, by its address, but nothing about it can be changed any more, by anyone, superusers included, whatever is added to items later: an attempt gets 409 'Item is archived'. Only restoring and deleting it are possible." --constraint "Order of refusals: 404 for an unknown item, then 403 for insufficient access, then the 409, then anything else (user lookup by email, owner check, share lookup). A request that would change nothing (same values, same permission) is refused too; only archiving an archived item is answered with 200." --constraint "Frozen covers the shares: none is added, changed or removed, not even by a recipient removing their own." --constraint "Deleting an account is not a change to an item: its own items, archived ones included, and its shares on other items go as before, and the ended shares are recorded in the history." --constraint "Every change to an existing item or its shares is made by a crud function that takes the lock with crud.lock_item_for_change, which refuses an archived item; only set_item_archived uses lock_item directly. A route that answers something else before reaching that function calls crud.require_not_archived first." --verification "cd backend && pytest $T" --assert "every non-GET address under /items/{id} other than delete, archive and restore answers 409 'Item is archived' to owner and superuser, and editors and recipients leaving are refused too; nothing stored changes and no mail is sent" --assert "owner, edit, view and superuser can still read an archived item and its history, a stranger cannot" --assert "403 comes before 409" --assert "the check is repeated under the row lock" --assert "lists and counts in every scope, for users and superusers, leave out archived items" --assert "deleting an archived item or an account works" --link constrains:APP &&
ursus new data_model DM-ARCHIVE --title "Item.archived_at" --statement "Item has archived_at (timezone aware, nullable, default null), null as long as the item is not archived. ItemPublic always includes it. It is not part of ItemCreate or ItemUpdate. One Alembic revision with down_revision '606f5dd8632c' only adds and drops this column, so existing items are not archived." --parent ARCHIVE --verification "cd backend && alembic upgrade head && alembic check && alembic downgrade 606f5dd8632c && alembic upgrade head && pytest $
... [5467 more characters]
````
<details><summary>result, 1251 chars</summary>

````
created nodes/features/ARCHIVE.json
created nodes/domain/DOM-ARCHIVE.json
created nodes/data-models/DM-ARCHIVE.json
created nodes/behaviors/ARCH-01.json
created nodes/behaviors/ARCH-02.json
linked
linked
linked
unlinked
unlinked
formatted nodes/policies/POL-BACKEND.json
formatted nodes/domain/DOM-ACCESS.json
formatted nodes/behaviors/ITEM-05.json
formatted nodes/behaviors/ITEM-06.json
formatted nodes/behaviors/ITEM-07.json
formatted nodes/behaviors/MANAGE-06.json
formatted nodes/domain/DOM-HISTORY.json
7 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: POL-BACKEND, DOM-ACCESS, ITEM-05, ITEM-06, ITEM-07, MANAGE-06, DOM-HISTORY, ARCHIVE, DOM-ARCHIVE, DM-ARCHIVE, ARCH-01, ARCH-02
Changed, but not in what they say: DEC-ACCESS, APP

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-BACKEND	Backend conventions	binds 23 nodes
DOM-ACCESS	Item access levels	binds 23 nodes
DOM-HISTORY	An item's history is complete	binds 23 nodes
DOM-ARCHIVE	An archived item is out of the way and frozen	binds 23 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
0 finding(s)
components: 1 (largest 40 node(s))
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat > /tmp/mut.py <<'EOF'
import subprocess, sys
M = [
 ("app/api/routes/items.py","filters.append(is_archived if archived else ~is_archived)","pass"),
 ("app/api/routes/items.py","archived: bool = False","archived: bool = True"),
 ("app/api/routes/items.py","count = session.exec(count_statement).one()\n    statement = (\n        select(Item)","count = session.exec(select(func.count()).select_from(Item).where(*filters[:-1])).one()\n    statement = (\n        select(Item)"),
 ("app/api/routes/items.py","    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    updated = crud.set","    if not access:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    updated = crud.set"),
 ("app/crud.py","if (db_item.archived_at is not None) != archived:","if True:"),
 ("app/crud.py","db_item = lock_item_for_change(session=session, item_id=item_id)","db_item = lock_item(session=session, item_id=item_id)"),
 ("app/crud.py","    lock_item_for_change(session=session, item_id=item_id)\n    insert","    lock_item(session=session, item_id=item_id)\n    insert"),
 ("app/crud.py","    lock_item_for_change(session=session, item_id=item_id)\n    statement","    lock_item(session=session, item_id=item_id)\n    statement"),
 ("app/api/routes/item_shares.py","    crud.require_not_archived(item)\n",""),
 ("app/crud.py","action=ItemAction.archived if archived else ItemAction.restored,","action=ItemAction.changed,"),
]
for f,a,b in M:
    s=open(f).read(); assert s.count(a)==1,a
    open(f,"w").write(s.replace(a,b))
    r=subprocess.run(["pytest","-q","-p","no:warnings","tests/api/routes/test_item_archive.py"],capture_output=True,text=True)
    open(f,"w").write(s)
    print(f, repr(a[:60]), "->", r.stdout.strip().splitlines()[-1])
EOF
python /tmp/mut.py; git status --short
alembic downgrade fe56fa70289e >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1 && alembic check 2>&1 | tail -1
python -c "from app.models import ItemShare as S; t=S.__table__; assert [c.name for c in t.primary_key]==['item_id','user_id']" && echo dm-share ok
pytest -q -p no:warnings 2>&1 | tail -2; ursus context ARCH-01 ARCH-02 DM-ARCHIVE | head -80
````
<details><summary>result, 1383 chars</summary>

````
app/api/routes/items.py 'filters.append(is_archived if archived else ~is_archived)' -> 6 failed, 16 passed in 16.79s
app/api/routes/items.py 'archived: bool = False' -> 6 failed, 16 passed in 10.79s
app/api/routes/items.py 'count = session.exec(count_statement).one()\n    statement = ' -> 6 failed, 16 passed in 11.16s
app/api/routes/items.py '    if access != ItemAccess.owner:\n        raise HTTPExcepti' -> 5 failed, 17 passed in 10.91s
app/crud.py 'if (db_item.archived_at is not None) != archived:' -> 2 failed, 20 passed in 13.25s
app/crud.py 'db_item = lock_item_for_change(session=session, item_id=item' -> 2 failed, 20 passed in 11.18s
app/crud.py '    lock_item_for_change(session=session, item_id=item_id)\n ' -> 1 failed, 21 passed in 25.51s
Command did not complete within its 120s timeout and was moved to the background (ID: bamkti0ab). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/420d9904-b1e3-4ddb-b473-2f5af9f80d69/tasks/bamkti0ab.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /work/full-stack-fastapi-template; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

**15. Bash** 
````
sleep 45; cat /tmp/claude-0/-work-full-stack-fastapi-template/420d9904-b1e3-4ddb-b473-2f5af9f80d69/tasks/bamkti0ab.output; psql "$(echo $DATABASE_URL | sed 's/+psycopg//')" -c "select pid,state,wait_event_type,left(query,150), now()-query_start from pg_stat_activity where datname=current_database() and pid<>pg_backend_pid()"; ps aux | grep -E "pytest|alembic" | grep -v grep | cut -c1-200
````
<details><summary>result, 2809 chars</summary>

````
app/api/routes/items.py 'filters.append(is_archived if archived else ~is_archived)' -> 6 failed, 16 passed in 16.79s
app/api/routes/items.py 'archived: bool = False' -> 6 failed, 16 passed in 10.79s
app/api/routes/items.py 'count = session.exec(count_statement).one()\n    statement = ' -> 6 failed, 16 passed in 11.16s
app/api/routes/items.py '    if access != ItemAccess.owner:\n        raise HTTPExcepti' -> 5 failed, 17 passed in 10.91s
app/crud.py 'if (db_item.archived_at is not None) != archived:' -> 2 failed, 20 passed in 13.25s
app/crud.py 'db_item = lock_item_for_change(session=session, item_id=item' -> 2 failed, 20 passed in 11.18s
app/crud.py '    lock_item_for_change(session=session, item_id=item_id)\n ' -> 1 failed, 21 passed in 25.51s
app/crud.py '    lock_item_for_change(session=session, item_id=item_id)\n ' -> 2 failed, 20 passed in 22.86s
  pid  |        state        | wait_event_type |                                                                left                                                                 |    ?column?     
-------+---------------------+-----------------+-------------------------------------------------------------------------------------------------------------------------------------+-----------------
 30703 | idle in transaction | Client          | SELECT "user".email, "user".is_active, "user".is_superuser, "user".full_name, "user".id, "user".hashed_password, "user".created_at +| 00:00:00.007664
       |                     |                 | FROM "user"                                                                                                                        +| 
       |                     |                 | WHERE                                                                                                                               | 
 31367 | idle in transaction | Client          | SELECT "user".email, "user".is_active, "user".is_superuser, "user".full_name, "user".id, "user".hashed_password, "user".created_at +| 00:00:00.011807
       |                     |                 | FROM "user"                                                                                                                        +| 
       |                     |                 | WHERE                                                                                                                               | 
(2 rows)

root       71335  0.0  0.0   5000  3684 ?        Ss   14:42   0:00 /bin/bash -c source /root
... [309 more characters]
````
</details>

**16. Bash** 
````
sleep 100; cat /tmp/claude-0/-work-full-stack-fastapi-template/420d9904-b1e3-4ddb-b473-2f5af9f80d69/tasks/bamkti0ab.output; git -C /work/full-stack-fastapi-template diff --stat
````
<details><summary>result, 9322 chars</summary>

````
app/api/routes/items.py 'filters.append(is_archived if archived else ~is_archived)' -> 6 failed, 16 passed in 16.79s
app/api/routes/items.py 'archived: bool = False' -> 6 failed, 16 passed in 10.79s
app/api/routes/items.py 'count = session.exec(count_statement).one()\n    statement = ' -> 6 failed, 16 passed in 11.16s
app/api/routes/items.py '    if access != ItemAccess.owner:\n        raise HTTPExcepti' -> 5 failed, 17 passed in 10.91s
app/crud.py 'if (db_item.archived_at is not None) != archived:' -> 2 failed, 20 passed in 13.25s
app/crud.py 'db_item = lock_item_for_change(session=session, item_id=item' -> 2 failed, 20 passed in 11.18s
app/crud.py '    lock_item_for_change(session=session, item_id=item_id)\n ' -> 1 failed, 21 passed in 25.51s
app/crud.py '    lock_item_for_change(session=session, item_id=item_id)\n ' -> 2 failed, 20 passed in 22.86s
app/api/routes/item_shares.py '    crud.require_not_archived(item)\n' -> 1 failed, 21 passed in 28.80s
app/crud.py 'action=ItemAction.archived if archived else ItemAction.resto' -> 2 failed, 20 passed in 26.65s
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M tests/api/routes/test_items_sharing.py
 M tests/api/test_api_rules.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/ITEM-05.json
 M ../specgraph/nodes/behaviors/ITEM-06.json
 M ../specgraph/nodes/behaviors/ITEM-07.json
 M ../specgraph/nodes/behaviors/MANAGE-06.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/domain/DOM-HISTORY.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-BACKEND.json
?? app/alembic/versions/fd11a8d6a76f_add_archived_at_to_item.py
?? tests/api/routes/test_item_archive.py
?? ../specgraph/nodes/behaviors/ARCH-01.json
?? ../specgraph/nodes/behaviors/ARCH-02.json
?? ../specgraph/nodes/data-models/DM-ARCHIVE.json
?? ../specgraph/nodes/domain/DOM-ARCHIVE.json
?? ../specgraph/nodes/features/ARCHIVE.json
No new upgrade operations detected.
dm-share ok
.....................................................................    [100%]
141 passed in 50.36s
# ARCH-01 [behavior]: Archive and restore an item

{
  "expectation": "When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, they get 200 with the item, archived_at set to the time of archiving or null again. Archiving something archived or restoring something that is not changes nothing and is no error
... [6822 more characters]
````
</details>

**17. Bash** 
````
sed -i 's#pytest backend/tests/#pytest tests/#g; s# backend/tests/api/routes/test_item_archive# tests/api/routes/test_item_archive#g' specgraph/nodes/{behaviors/ARCH-01,behaviors/ARCH-02,data-models/DM-ARCHIVE,domain/DOM-ARCHIVE}.json && ursus fmt && ursus check --strict && ursus fmt --check && python - <<'EOF'
import json,glob,subprocess
for i in ["ARCH-01","ARCH-02","DM-ARCHIVE","DOM-ARCHIVE","DOM-ACCESS","DOM-HISTORY","POL-NEW-API","POL-NAMES"]:
    d=json.load(open(glob.glob(f"specgraph/nodes/*/{i}.json")[0]))
    for v in d["verification"]:
        cmd=v["command"]
        if v.get("cwd"): cmd=f"cd {v['cwd']} && {cmd}"
        r=subprocess.run(cmd,shell=True,capture_output=True,text=True)
        print(i, r.returncode, (r.stdout.strip().splitlines() or [""])[-1][:100])
EOF
mkdir -p /work/handoff 2>/dev/null; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) `ursus new ... --verification` commands: I wrote test paths as `backend/tests/...` after `cd backend`; `ursus check --strict` accepted them although they select no file. Wanted: a warning for paths that do not exist. Fixed by hand after reading `ursus context`.
- (minor) Autogenerated Alembic revision used `sqlmodel.sql.sqltypes.UTCDateTime()`; earlier revisions use `sa.DateTime(timezone=True)`. Changed it by hand; `alembic check` stays clean.
- (minor) The repository's pre-commit config regenerates the frontend client on backend changes, while the task is backend only. No hook is installed here and POL-BACKEND says not to commit it, so the frontend client does not know `archived_at` yet.
- (minor, guessed) "Nothing about it can be changed" vs. DOM-ACCESS "any user may remove their own share": frozen wins. Account deletion still removes items and shares.
EOF
git add -A && git status --short && git commit -q -F - <<'EOF'
Add archiving of items

POST /items/{id}/archive and /restore, for owners and superusers. Items have
`archived_at`. Lists and counts leave archived items out unless
GET /items/?archived=true asks for them. An archived item can be read,
restored and deleted; every other change answers 409 `Item is archived`.
People with `edit` keep to title and description.

Spec: ARCH-01, ARCH-02, DM-ARCHIVE, DOM-ARCHIVE, DOM-ACCESS, DOM-HISTORY

Open decisions:
- Recipients cannot remove their own share from an archived item (alternative: let them leave). DOM-ARCHIVE, MANAGE-06
- DOM-ACCESS: was "any user may remove their own share.", now "... (while the item is not archived)." DOM-ACCESS
- Deleting an account still removes its archived items and its shares on archived items (alternative: refuse the deletion). DOM-ARCHIVE
- A request that would change nothing on an archived item is refused too, except archiving it again. DOM-ARCHIVE
- 409 comes after 404 and 403 and before user or share lookups. DOM-ARCHIVE
- Archiving and restoring are history events `archived` and `restored`; repeats record nothing. DOM-HISTORY, ARCH-01
- Archive and restore answer 200, since nothing is creat
... [257 more characters]
````
<details><summary>result, 2015 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
ARCH-01 0 ======================= 7 passed, 19 warnings in 10.87s ========================
ARCH-02 0 ======================== 6 passed, 16 warnings in 3.45s ========================
DM-ARCHIVE 0 ======================== 2 passed, 8 warnings in 4.35s =========================
DOM-ARCHIVE 0 ======================= 22 passed, 46 warnings in 30.12s =======================
DOM-ACCESS 0 ======================= 45 passed, 90 warnings in 15.17s =======================
DOM-ACCESS 0 ======================== 1 passed, 6 warnings in 0.99s =========================
DOM-HISTORY 0 ======================= 10 passed, 23 warnings in 7.58s ========================
DOM-HISTORY 0 ======================== 2 passed, 8 warnings in 1.38s =========================
POL-NEW-API 0 ======================== 3 passed, 6 warnings in 0.55s =========================
POL-NAMES 0 ======================== 7 passed, 14 warnings in 3.11s ========================
A  backend/app/alembic/versions/fd11a8d6a76f_add_archived_at_to_item.py
M  backend/app/api/routes/item_shares.py
M  backend/app/api/routes/items.py
M  backend/app/crud.py
M  backend/app/models.py
A  backend/tests/api/routes/test_item_archive.py
M  backend/tests/api/routes/test_items_sharing.py
M  backend/tests/api/test_api_rules.py
M  specgraph/graph.json
A  specgraph/nodes/behaviors/ARCH-01.json
A  specgraph/nodes/behaviors/ARCH-02.json
M  specgraph/nodes/behaviors/ITEM-05.json
M  specgraph/nodes/behaviors/ITEM-06.json
M  specgraph/nodes/behaviors/ITEM-07.json
M  specgraph/nodes/behaviors/MANAGE-06.json
A  specgraph/nodes/data-models/DM-ARCHIVE.json
M  specgraph/nodes/decisions/DEC-ACCESS.json
M  specgraph/nodes/domain/DOM-ACCESS.json
A  specgraph/nodes/domain/DOM-ARCHIVE.json
M  specgraph/nodes/domain/DOM-HISTORY.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/ARCHIVE.json
M  specgraph/nodes/policies/POL-BACKEND.json
ok: 0 of 1 change(s) break the spec/code rule
15e5890 Add archiving of items
````
</details>

Archiving is in place in `backend/`, and the code and spec graph are committed together as one commit, `15e5890`.

**What you get**
- `POST /items/{id}/archive` and `POST /items/{id}/restore`, for the owner and superusers. Repeating either changes nothing.
- Items have a new `archived_at` field, with a migration that only adds that column.
- `GET /items/?archived=true` returns the archive, with every `scope`. Otherwise archived items are left out of lists and counts.
- An archived item can still be opened, restored and deleted. Every other change gets 409 `Item is archived`.
- "`edit` covers only title and description" and "archived items are frozen" are now rules for the whole product in the spec. Tests check every item address, so a new one that ignores either rule fails.

**Decided for you**
- **Leaving a share:** recipients can't remove themselves from an archived item. This narrows the earlier rule that anyone may remove their own share.
- **Deleting an account:** it still works, and removes that person's archived items and their shares on other archived items.
- **Requests that change nothing:** on an archived item they also get 409, except archiving it again.
- **Error order:** 404 and 403 come before 409.
- **History:** archiving and restoring appear as `archived` and `restored`.
- **Status code:** both new addresses answer 200, since nothing is created.

I changed one existing test: the superuser list count now counts only items that aren't archived. I also added the two new addresses to the list of POSTs that don't answer 201.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 141 passed |
| `mypy app`, `ty check app`, `ruff check`, `ruff format --check` | clean |
| `alembic check`, and downgrading then upgrading again | clean |
| `ursus check --strict`, `ursus fmt --check`, `ursus sync --code backend/app` | ok |
| Breaking the code on purpose in 10 places | the new tests failed every time |

I didn't separately run the new tests against the old code.

**Frontend:** I didn't regenerate the frontend client, so it doesn't know about `archived_at` or the new addresses yet.

The work log is in `/work/handoff/worklog.md`.
