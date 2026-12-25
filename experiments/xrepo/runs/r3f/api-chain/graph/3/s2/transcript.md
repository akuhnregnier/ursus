# 3 / s2


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head -5; git status --short; ls . specgraph specgraph/* backend backend/app backend/app/* backend/tests backend/tests/*; cat CLAUDE.md AGENTS.md 2>/dev/null; ls .claude/skills /opt/ursus/docs /work/handoff
````
<details><summary>result, 1708 chars</summary>

````
5c0b676 Add item history, stop showing email addresses to others
afd9227 Initial commit
backend/app/__init__.py
backend/app/crud.py
backend/app/initial_data.py
backend/app/main.py
backend/app/models.py
backend/app/utils.py
backend/tests/__init__.py
backend/tests/conftest.py
specgraph/graph.json

.:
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

backend:
Dockerfile
README.md
alembic.ini
app
pyproject.toml
scripts
tests

backend/app:
__init__.py
alembic
api
core
crud.py
email-templates
frontend
initial_data.py
main.py
models.py
utils.py

backend/app/alembic:
README
env.py
script.py.mako
versions

backend/app/api:
__init__.py
deps.py
main.py
routes

backend/app/core:
__init__.py
config.py
db.py
security.py

backend/app/email-templates:
item_shared.html
new_account.html
reset_password.html
test_email.html

backend/app/frontend:
index.html

backend/tests:
__init__.py
api
conftest.py
crud
scripts
utils

backend/tests/api:
__init__.py
routes

backend/tests/crud:
__init__.py
test_user.py

backend/tests/scripts:
__init__.py

backend/tests/utils:
__init__.py
item.py
user.py
utils.py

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
.claude/skills:
fastapi
library-skills
sqlmodel
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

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
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 15342 chars</summary>

````
---
name: ursus-implement
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and does the node's text keep to it?
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID...`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task.
3. **Implement** only what the nodes say. Re-read reuse and 
... [12842 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline
````
<details><summary>result, 7354 chars</summary>

````
# Nodes

APP [feature]: Item management application
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item are recorded
    HIST-03 [behavior]: Sharing and unsharing are recorded
    HIST-04 [behavior]: Deleting an account records the shares it ends
  NAMES [feature]: How people are named to each other
    NAME-01 [behavior]: User answers hide other people's addresses
  SHARE [feature]: Share items with other users
    SHARE-DATA [feature]: Share storage
      DATA-01 [behavior]: Migration adds the share table and is reversible
      DATA-02 [behavior]: Shares disappear with the item or either account
      DM-SHARE [data_model]: ItemShare table
    SHARE-ITEMS [feature]: Item endpoints for shared users
      ITEM-01 [behavior]: Shared users can read the item
      ITEM-02 [behavior]: Edit permission allows changing the item
      ITEM-03 [behavior]: Shared users cannot delete the item
      ITEM-04 [behavior]: Every returned item says what the caller may do
      ITEM-05 [behavior]: Listing without scope is unchanged
      ITEM-06 [behavior]: scope=shared lists items others shared with me
      ITEM-07 [behavior]: scope=all lists own and shared items together
    SHARE-MAIL [feature]: Share notification email
      MAIL-01 [behavior]: First share emails the recipient
      MAIL-02 [behavior]: A mail problem never fails sharing
    SHARE-MANAGE [feature]: Share management endpoints
      MANAGE-01 [behavior]: Owner shares an item by email
      MANAGE-02 [behavior]: Sharing again changes the permission
      MANAGE-03 [behavior]: Sharing with the owner or an unknown person is refused
      MANAGE-04 [behavior]: List an item's shares
      MANAGE-05 [behavior]: Owner ends a share
      MANAGE-06 [behavior]: Recipients can remove themselves
      MANAGE-07 [behavior]: Others cannot manage shares

# Rules that bind them

## POL-NAMES [policy, hard]: Nobody's email address is shown to somebody else

No email address is ever shown to somebody other than its holder, in the API and in mails, superusers as viewers included. The one exception is the list of an item's shares (GET /items/{id}/shares), where the owner typed the address in. Everywhere else a person is named: by the full name; if there is none (also a blank one), by the part of the address before the @; as 'Former member' if the account is deactivated or deleted.
- An an
... [4854 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context HISTORY SHARE ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07 MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 DM-EVENT HIST-01 HIST-02 HIST-03 HIST-04 DATA-01 DATA-02 DM-SHARE
````
<details><summary>result, 16787 chars</summary>

````
# HISTORY [feature]: What happened to an item

A record of what people did to an item and to who can reach it.

Rules: the shared ones
In: APP
Contains: DM-EVENT, HIST-01, HIST-02, HIST-03, HIST-04

# SHARE [feature]: Share items with other users

Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1.

Rules: the shared ones, DOM-ACCESS
In: APP
Contains: SHARE-DATA, SHARE-ITEMS, SHARE-MAIL, SHARE-MANAGE

# ITEM-01 [behavior]: Shared users can read the item

When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-02 [behavior]: Edit permission allows changing the item

When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.
- The owner_id of the item does not change.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-03 [behavior]: Shared users cannot delete the item

When a user holding a view or edit share (and not a superuser) calls DELETE /items/{id}, they get 403 and the item and share remain.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-04 [behavior]: Every returned item says what the caller may do

Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.
- `ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={"access": ...}).
- For lists, load the caller's shares for the page in one query, not one query per item.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-05 [behavior]: Listing without scope is unchanged

When GET /items/ is called without `scope`, it returns what it did before this change: a normal user gets only their own items (not shared ones), a superuser gets all items, newest first, with skip (default 0), limit (default 100) and a count of the whole filtered set.
- The only allowed differences are the added `access` field and, decision, a tie-break order by id desc after created_at desc (all scopes) so that pages are stable.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHAR
... [14287 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/routes/items.py app/api/routes/item_shares.py app/api/main.py; ls app/api/routes app/alembic/versions tests/api/routes; 
````
<details><summary>result, 26522 chars</summary>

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


FORMER_MEMBER = "Former member"


def display_name(user: User | None) -> str:
    """
    How a person is named to others. Never their email address.

    `None` stands for an account that no longer exists.
    """
    if user is None or not user.is_active:
        return FORMER_MEMBER
    if user.full_name and user.full_name.strip():
        return user.full_name.strip()
    return user.email.rsplit("@", 1)[0]


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)

    @property
    def name(self) -> str:
        return display_name(self)


# Properties to return via API, id is always required
class UserPublic(SQLModel):
    # None where showing it would give away somebody else's address
    email: EmailStr | None
 
... [24022 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; cat /opt/ursus/docs/{workflow,minimalism,cli,edge-types,node-types,constraints}.md
````
<details><summary>result, 2172 chars</summary>

````
<persisted-output>
Output too large (58.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/8e2b7cb0-1840-4a7c-9173-add92de14578/tool-results/bwlcne4zg.txt

Preview (first 2KB):
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents run the CLI and need not open the JSON files: `ursus new` and `ursus edit` write nodes, `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented. A request for something new has no node yet: [write it into the graph](#change-the-graph) before the code, in the same commit. Only then can `ursus context` say which rules bind it: `ursus context --since HEAD --titles` shows, for all nodes just written or changed, the rules that do and those that do not. Read it before the first line of code: a rule that should bind a node and does not needs a link.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) with the rules on them, and its `depends_on` targets with the contracts these fulfil;
    - the foundations the work relies on (scaffolding).

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints all of this in one call; read it to the end, since the rules come after the nodes. If the code may lack some of what these depend on, `--basis` prints that in full too. To find the nodes first, `ursus context --outline` prints only titles and the rules that bind there, for the whole graph or a feature.
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/conftest.py tests/utils/*.py tests/api/routes/test_items_sharing.py | head -250; cat tests/api/routes/test_new_api_rules.py app/alembic/versions/aafea*.py; head -60 tests/api/routes/test_item_history.py; grep -rn "items\b\|Item)" app --include=*.py | grep -v "routes/items.py\|alembic"; cat scripts/test*.sh scripts/lint.sh; cat ../.pre-commit-config.yaml
````
<details><summary>result, 15954 chars</summary>

````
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
from sqlmodel import Session

from app import crud
from app.models import Item, ItemCreate
from tests.utils.user import create_random_user
from tests.utils.utils import random_lower_string


def create_random_item(db: Session) -> Item:
    user = create_random_user(db)
    owner_id = user.id
    assert owner_id is not None
    title = random_lower_string()
    description = random_lower_string()
    item_in = ItemCreate(title=title, description=description)
    return crud.create_item(session=db, item_in=item_in, owner_id=owner_id)
from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import User, UserCreate, UserUpdate
from tests.utils.utils import random_email, random_lower_string


def user_authentication_headers(
    *, client: TestClient, email: str, password: str
) -> dict[str, str]:
    data = {"username": email, "password": password}

    r = client.post(f"{settings.API_V1_STR}/login/access-token", data=data)
    response = r.json()
    auth_token = response["access_token"]
    headers = {"Authorization": f"Bearer {auth_token}"}
    return headers


def create_random_user(db: Session) -> User:
    email = random_email()
    password = random_lower_string()
    user_in = Us
... [13454 more characters]
````
</details>

**8. Bash** 
````
cd /opt/ursus/docs; sed -n '/Change the graph/,$p' workflow.md
````
<details><summary>result, 8077 chars</summary>

````
## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only in the source node; never write inverses.
4. If a decision replaces another, add the new decision with `supersedes` instead of editing history, and move the old one's `constrains` links to it, so that only the new one still binds. Reword the superseded decision's `verification` to what still holds, so it does not contradict its successor.
5. Write what holds, not what to do. A node is read long after its commit, so instructions for one change ("remove the wrapper", "replace the test of ..."), the state before it ("today the list is unsorted") and the order of building ("does not exist yet") go into the commit message or the task, never into a node.
6. Run the check; fix every finding at its code ([error codes](validation.md#integrity-codes)).
7. If nodes pinned by others changed, update the dependents' pins deliberately (a stale pin is the signal that the derived work must be revisited).

## When a request meets a rule

A new request often seems to contradict an older rule. In this order:

1. **Look for a way that keeps both.** "Invoices are never deleted" and "customers can have their data erased" fit together if the invoice stays and the name on it is erased.
2. **Ask the person** if there is none.
3. **If nobody can answer,** follow the request, change the rule no more than it needs, and list old wording, new wording and reason under `Open decisions:` in the commit body.

A rule that is narrowed without a word is the worst outcome: graph and code agree, no check objects, and everyone later takes the narrower text for the person's own.

## Remove or rename a node

| Situation | Do |
|---|---|
| The behavior, contract or rule is no longer wanted | `ursus remove`, in the commit that removes the code and its tests |
| A decision is replaced by another | keep it; the new decision `supersedes` it |
| The fact stays, its text changes | `ursus edit` |
| Two nodes say the same | move what only one of them says into the other, point the links there, remove the empty one |
| The id is wrong or misleading | `ursus rename`; not for a mere change of title or order, since commits, tests and people refer to ids |

Before removing:

1. `ursus affected ID` and `ursus show ID`. This has to come first: once the node is gone, nothing lists what it reached.
2. Change every node that 
... [5577 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 225,260p app/api/routes/users.py; cat app/alembic/versions/c7da*.py | head -30; grep -n "def test_.*migrat" -A30 tests/api/routes/test_item_history.py; ursus context NAMES --rule-titles; ursus show POL-HISTORY
````
<details><summary>result, 4450 chars</summary>

````
@router.delete("/{user_id}", dependencies=[Depends(get_current_active_superuser)])
def delete_user(
    session: SessionDep, current_user: CurrentUser, user_id: uuid.UUID
) -> Message:
    """
    Delete a user.
    """
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if user == current_user:
        raise HTTPException(
            status_code=403, detail="Super users are not allowed to delete themselves"
        )
    statement = delete(Item).where(col(Item.owner_id) == user_id)
    session.exec(statement)
    crud.delete_user(session=session, db_user=user, actor_id=current_user.id)
    return Message(message="User deleted successfully")
"""Add itemshare table

Revision ID: c7da77eb8a43
Revises: fe56fa70289e
Create Date: 2026-12-22 12:01:36.288253

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'c7da77eb8a43'
down_revision = 'fe56fa70289e'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('itemshare',
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('user_id', sa.Uuid(), nullable=False),
    sa.Column('permission', sa.String(length=4), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
    sa.ForeignKeyConstraint(['item_id'], ['item.id'], ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['user_id'], ['user.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('item_id', 'user_id')
    )
    op.create_index(op.f('ix_itemshare_user_id'), 'itemshare', ['user_id'], unique=False)

350:def test_migration(db: Session) -> None:
351-    item, _ = make_item(db)
352-    item_id = item.id
353-    db.commit()  # release locks before altering tables
354-
355-    def alembic(*args: str) -> None:
356-        # A process of its own: env.py reconfigures logging
357-        subprocess.run(
358-            [sys.executable, "-m", "alembic", *args], cwd=BACKEND, check=True
359-        )
360-
361-    try:
362-        alembic("downgrade", "c7da77eb8a43")
363-        assert "itemevent" not in inspect(engine).get_table_names()
364-        alembic("upgrade", "head")
365-        alembic("downgrade", "c7da77eb8a43")
366-    finally:
367-        alembic("upgrade", "head")
368-    assert "itemevent" in inspect(engine).get_table_names()
369-    # An item that existed before starts with an empty history
370-    assert entries(db, item_id) == []
371-
372-
373-def test_w
... [1950 more characters]
````
</details>

I've read the graph and code. Next I'm writing the archive into the graph, before any code. It becomes three product-wide rules (hidden from lists, frozen, owner decides) plus the new behaviors.


**10. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
T="pytest tests/api/routes/test_archive.py"
ursus new feature ARCH --title "Put items away" --text "Items that are no longer needed can be archived instead of deleted, and restored. Backend only (backend/); all paths are below /api/v1." --parent APP

ursus new policy POL-ARCHIVED-HIDDEN --severity hard --title "What is archived is out of the way" --link constrains:APP \
 --text "What is archived is out of the way, for everyone, superusers included: it is in no list and counts in no number, those added later too. Only those who ask for the archive get it (GET /items/?archived=true)." \
 --constraint "Opening an archived item by its address is not asking for a list: the item, its history and its shares are answered there as for any item, to whoever may see them." \
 --verification "$T -k 'listing or hidden'" --assert "an archived item is in no listing and in no count, in every scope, for owners, recipients and superusers"

ursus new policy POL-FROZEN --severity hard --title "An archived item is frozen" --link constrains:APP \
 --text "Whoever could open an archived item still can, by its address. But nothing about it can be changed any more, by anyone, superusers included, in any way, including ways added later: the answer is 409 with \`Item is archived\` and nothing changes. Only restoring and deleting it are possible." \
 --constraint "This covers its content and its shares, a recipient removing their own share included, also where the request would not alter anything. Archiving it again is no change and no error." \
 --constraint "The 404 and 403 answers come first; the 409 comes before anything else is looked up (the share, the user named by email)." \
 --constraint "Deleting an account is done to the account: it still ends that account's shares on archived items and still deletes the items the account owns." \
 --verification "$T -k 'frozen or writing or deleted or concurrent'" --assert "every writing operation on an archived item answers 409, also for superusers, and changes nothing" --assert "403 and 404 come before 409, and 409 before share and user lookups" --assert "restore and delete still work" --assert "deleting an account still ends its shares on archived items" --assert "a change that runs while the item is being archived is refused" --assert "archived items stay readable for whoever could open them"

ursus new policy POL-OWNER --severity hard --title "Only the content of an item is open to people with edit" --link constrains:APP \
 --text "People with \`edit\` work on the content of an item, that is its title and description. Everything else about it, whether it is put away, who gets to see it, who is in charge of it, is up to the owner and superusers, and stays that way whatever is added to items." \
 --constraint "The one exception: any user may remove their own share." \
 --verification "$T -k 'only_content or editor'" --assert "PUT alters nothing but title and description" --assert "e
... [3904 more characters]
````
<details><summary>result, 3748 chars</summary>

````
created nodes/features/ARCH.json
created nodes/policies/POL-ARCHIVED-HIDDEN.json
created nodes/policies/POL-FROZEN.json
created nodes/policies/POL-OWNER.json
created nodes/behaviors/ARCH-01.json
created nodes/behaviors/ARCH-02.json
created nodes/behaviors/ARCH-03.json
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, ITEM-05, POL-HISTORY, DM-EVENT, ARCH, POL-ARCHIVED-HIDDEN, POL-FROZEN, POL-OWNER, ARCH-01, ARCH-02, ARCH-03
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DOM-ACCESS, DEC-ACCESS, DM-EVENT
HIST-02	Creating and changing an item are recorded	via DM-EVENT
HIST-03	Sharing and unsharing are recorded	via DM-EVENT
HIST-04	Deleting an account records the shares it ends	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 23 nodes
DEC-ACCESS	One function decides item access	binds 16 nodes
POL-HISTORY	Everything done to an item or to who can reach it is in its history	binds 30 nodes
POL-ARCHIVED-HIDDEN	What is archived is out of the way	binds 30 nodes
POL-FROZEN	An archived item is frozen	binds 30 nodes
POL-OWNER	Only the content of an item is open to people with edit	binds 30 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

DOM-ACCESS [domain]: Item access levels (constrains SHARE)
DEC-ACCESS [decision]: One function decides item access (constrains HIST-01, constrains SHARE-ITEMS, constrains SHARE-MANAGE)
ITEM-05 [behavior]: Listing without scope is unchanged (in SHARE-ITEMS, depends_on DM-SHARE)
POL-HISTORY [policy]: Everything done to an item or to who can reach it is in its history (constrains APP)
DM-EVENT [data_model]: ItemEvent table (in HISTORY)
ARCH [feature]: Put items away (in APP)
POL-ARCHIVED-HIDDEN [policy]: What is archived is out of the way (constrains APP)
POL-FROZEN [policy]: An archived item is frozen (constrains APP)
POL-OWNER [policy]: Only the content of an item is open to people with edit (constrains APP)
ARCH-01 [behavior]: Owners archive and restore items (in ARCH, depends_on DEC-ACCESS, depends_on DM-EVENT, implements DOM-ACCESS)
ARCH-02 [behavior]: The archive is listed on request 
... [1248 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; ursus link POL-BACKEND constrains ARCH; ursus link DEC-ACCESS constrains ARCH; ursus check --strict
cd backend
python - <<'EOF'
import re
def sub(p, old, new, n=1):
    s=open(p).read(); assert s.count(old)>=1,(p,old); open(p,'w').write(s.replace(old,new,n))
m='app/models.py'
sub(m,"from sqlmodel import Field, Relationship, SQLModel, String\n","from sqlmodel import DateTime, Field, Relationship, SQLModel, String\n")
sub(m,"""    owner: User | None = Relationship(back_populates="items")
""","""    # Set while the item is archived. Such an item is out of every list and frozen
    archived_at: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),  # type: ignore[call-overload]
    )
    owner: User | None = Relationship(back_populates="items")
""")
sub(m,"""    created_at: datetime | None = None
    access: ItemAccess
""","""    created_at: datetime | None = None
    archived_at: datetime | None = None
    access: ItemAccess
""")
sub(m,'''    unshared = "unshared"
''','''    unshared = "unshared"
    archived = "archived"
    restored = "restored"
''')
c='app/crud.py'
sub(c,'''def _item_access(''','''def set_item_archived(
    *, session: Session, db_item: Item, archived: bool, actor_id: uuid.UUID
) -> Item:
    """
    Put the item into the archive or take it out. `db_item` should be locked, so
    that of concurrent calls only one records the change.
    """
    if (db_item.archived_at is not None) != archived:
        db_item.archived_at = get_datetime_utc() if archived else None
        session.add(db_item)
        record_item_event(
            session=session,
            item_id=db_item.id,
            action=ItemEventAction.archived if archived else ItemEventAction.restored,
            actor_id=actor_id,
        )
    session.commit()
    session.refresh(db_item)
    return db_item


def _item_access(''')
d='app/api/deps.py'
EOF
cat app/api/deps.py
````
<details><summary>result, 1753 chars</summary>

````
linked
linked
ok: 0 error(s), 0 warning(s)
from collections.abc import Generator
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import InvalidTokenError
from pydantic import ValidationError
from sqlmodel import Session

from app.core import security
from app.core.config import settings
from app.core.db import engine
from app.models import TokenPayload, User

reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_V1_STR}/login/access-token"
)


def get_db() -> Generator[Session]:
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_db)]
TokenDep = Annotated[str, Depends(reusable_oauth2)]


def get_current_user(session: SessionDep, token: TokenDep) -> User:
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        token_data = TokenPayload(**payload)
    except InvalidTokenError, ValidationError:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Could not validate credentials",
        )
    user = session.get(User, token_data.sub)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


def get_current_active_superuser(current_user: CurrentUser) -> User:
    if not current_user.is_superuser:
        raise HTTPException(
            status_code=403, detail="The user doesn't have enough privileges"
        )
    return current_user
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'EOF'
def sub(p, old, new, n=1):
    s=open(p).read(); assert s.count(old)==n,(p,old,s.count(old)); open(p,'w').write(s.replace(old,new))
p='app/api/routes/items.py'
sub(p,'''    return ItemPublic.model_validate(item, update={"access": access})
''','''    return ItemPublic.model_validate(item, update={"access": access})


def require_not_archived(item: Item) -> None:
    """
    Every operation that changes an item or who can reach it must call this,
    after the permission check, on a locked item. Restoring and deleting are the
    exceptions.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")
''')
sub(p,'''    scope: Literal["shared", "all"] | None = None,
) -> Any:''','''    scope: Literal["shared", "all"] | None = None,
    archived: bool = False,
) -> Any:''')
sub(p,'''    with you. `all`: own items and items shared with you.
''','''    with you. `all`: own items and items shared with you. `archived`: the
    archived items of that selection instead of the others.
''')
sub(p,'''    filters: list[ColumnElement[bool]] = []
    if scope == "shared":
        filters = [is_shared_with_me, ~is_own]
    elif scope == "all":
        filters = [or_(is_own, is_shared_with_me)]
    elif not current_user.is_superuser:
        filters = [is_own]
''','''    archived_at = col(Item.archived_at)
    filters: list[ColumnElement[bool]] = [
        archived_at.is_not(None) if archived else archived_at.is_(None)
    ]
    if scope == "shared":
        filters += [is_shared_with_me, ~is_own]
    elif scope == "all":
        filters.append(or_(is_own, is_shared_with_me))
    elif not current_user.is_superuser:
        filters.append(is_own)
''')
sub(p,'''        raise HTTPException(status_code=403, detail="Not enough permissions")
    item = crud.update_item(''','''        raise HTTPException(status_code=403, detail="Not enough permissions")
    require_not_archived(item)
    item = crud.update_item(''')
sub(p,'''@router.delete("/{id}")''','''def set_archived(
    session: SessionDep, current_user: User, id: uuid.UUID, *, archived: bool
) -> ItemPublic:
    item = session.get(Item, id, with_for_update={"key_share": True})
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    access = crud.get_item_access(session=session, user=current_user, item=item)
    if access != ItemAccess.owner:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    item = crud.set_item_archived(
        session=session, db_item=item, archived=archived, actor_id=current_user.id
    )
    return to_public(item, access)


@router.post("/{id}/archive", response_model=ItemPublic)
def archive_item(session: SessionDep, current_user: CurrentUser, id: uuid.UUID) -> Any:
    """
    Archive an item. Archiving an archived item changes nothing.
    """
    return set_archived(session, current_user, id, archived=True)


... [2622 more characters]
````
<details><summary>result, 2880 chars</summary>

````
app/alembic/versions/172e09e2e4b2_add_archived_at_to_item.py
"""Add archived_at to item

Revision ID: 172e09e2e4b2
Revises: aafea0927c06
Create Date: 2026-12-25 02:40:56.447409

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '172e09e2e4b2'
down_revision = 'aafea0927c06'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        'item', sa.Column('archived_at', sa.DateTime(timezone=True), nullable=True)
    )


def downgrade():
    op.drop_column('item', 'archived_at')
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade aafea0927c06 -> 172e09e2e4b2, Add archived_at to item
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
INFO  [alembic.runtime.plug
... [380 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > tests/api/routes/test_archive.py <<'EOF'
import subprocess
import sys
import uuid
from concurrent.futures import ThreadPoolExecutor, TimeoutError
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import inspect
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.core.db import engine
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

API = settings.API_V1_STR
ITEMS = f"{API}/items"
BACKEND = Path(__file__).parents[3]
FROZEN = {"detail": "Item is archived"}

# Every operation that writes to one item. `{user_id}` is the edit recipient.
WRITING: dict[tuple[str, str], dict[str, Any]] = {
    ("put", "/items/{id}"): {"json": {"title": "other"}},
    ("delete", "/items/{id}"): {},
    ("post", "/items/{id}/archive"): {},
    ("post", "/items/{id}/restore"): {},
    ("post", "/items/{id}/shares"): {"json": {"permission": "edit"}},
    ("delete", "/items/{id}/shares/{user_id}"): {},
}
# What stays possible on an archived item
NOT_FROZEN = {
    ("delete", "/items/{id}"),
    ("post", "/items/{id}/archive"),
    ("post", "/items/{id}/restore"),
}


class World:
    """An item with its owner, an edit and a view recipient and a stranger."""

    def __init__(self, client: TestClient, db: Session) -> None:
        self.client = client
        self.db = db
        self.owner = create_random_user(db)
        self.editor = create_random_user(db)
        self.viewer = create_random_user(db)
        self.stranger = create_random_user(db)
        item = Item(title="title", description="text", owner_id=self.owner.id)
        db.add(item)
        db.commit()
        self.item_id = item.id
        for user, permission in (
            (self.editor, SharePermission.edit),
            (self.viewer, SharePermission.view),
        ):
            db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
        db.commit()
        self.url = f"{ITEMS}/{item.id}"

    def headers(self, user: User) -> dict[str, str]:
        return authentication_token_from_email(
            client=self.client, email=user.email, db=self.db
        )

    def request(
        self, method: str, path: str, headers: dict[str, str], **kwargs: Any
    ) -> Any:
        path = path.replace("{id}", str(self.item_id))
        path = path.replace("{user_id}", str(self.editor.id))
        if path.endswith("/shares") and method == "post":
            kwargs = {"json": {"email": self.viewer.email, **kwargs["json"]}}
        return self.client.request(method, f"{API}{path}", headers=headers, **kwargs)

... [15357 more characters]
````
<details><summary>result, 1896 chars</summary>

````
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_archive.py: 77 warnings
tests/api/routes/test_item_history.py: 7 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 3 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_archive.py: 77 warnings
tests/api/routes/test_item_history.py: 7 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 3 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_history.py::test_writing_operations_are_known
FAILED tests/api/routes/test_new_api_rules.py::test_new_creations_answer_201
2 failed, 198 passed, 313 warnings in 97.71s (0:01:37)
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend
sed -n '/def test_writing_operations_are_known/,$p' tests/api/routes/test_item_history.py
python - <<'EOF'
p='tests/api/routes/test_new_api_rules.py'
s=open(p).read()
s=s.replace('''def new_operations()''','''# POSTs that change something which exists, so there is no 201 to answer
CREATE_NOTHING = {"/items/{id}/archive", "/items/{id}/restore"}


def new_operations()''')
s=s.replace('''        if method == "post":
            assert''','''        if method == "post" and path.removeprefix(API) not in CREATE_NOTHING:
            assert''')
open(p,'w').write(s)
EOF
ursus show POL-NEW-API --checks; ursus show POL-HISTORY --checks
````
<details><summary>result, 1675 chars</summary>

````
def test_writing_operations_are_known() -> None:
    """
    Everything done to an item or to who can reach it is recorded. A new
    operation belongs here only once it records, or cannot touch either.
    """
    writing = {
        (method.upper(), path.removeprefix(API))
        for path, operations in app.openapi()["paths"].items()
        for method in operations
        if method != "get" and path.startswith((ITEMS, f"{API}/users"))
    }
    assert writing == {
        ("POST", "/items/"),  # created
        ("PUT", "/items/{id}"),  # changed
        ("DELETE", "/items/{id}"),  # the history goes with the item
        ("POST", "/items/{id}/shares"),  # shared, permission_changed
        ("DELETE", "/items/{id}/shares/{user_id}"),  # unshared
        ("DELETE", "/users/me"),  # unshared
        ("DELETE", "/users/{user_id}"),  # unshared
        ("POST", "/users/"),  # a new account reaches nothing
        ("POST", "/users/signup"),
        ("PATCH", "/users/me"),  # the account, not an item
        ("PATCH", "/users/me/password"),
        ("PATCH", "/users/{user_id}"),
    }
# POL-NEW-API [policy]: New parts of the API cap lists at 100 and answer 201 on creation

cd backend && pytest tests/api/routes/test_new_api_rules.py
  - every list operation outside the exception has a limit with maximum 100
  - every POST outside the exception declares 201
# POL-HISTORY [policy]: Everything done to an item or to who can reach it is in its history

cd backend && pytest tests/api/routes/test_item_history.py
  - each way of acting on an item or its shares leaves its entry
  - the set of operations that write to items, shares or accounts is the known one
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'EOF'
p='tests/api/routes/test_item_history.py'
s=open(p).read()
s=s.replace('''        ("PUT", "/items/{id}"),  # changed
''','''        ("PUT", "/items/{id}"),  # changed
        ("POST", "/items/{id}/archive"),  # archived
        ("POST", "/items/{id}/restore"),  # restored
''')
open(p,'w').write(s)
EOF
cd ..
ursus edit POL-NEW-API --drop-assert "every POST outside the exception declares 201" --assert "every POST outside the exception declares 201, except those that create nothing and are named in the test"
for n in POL-ARCHIVED-HIDDEN POL-FROZEN POL-OWNER ARCH-01 ARCH-02 ARCH-03; do
  old=$(ursus show $n --checks | grep -o 'pytest tests/api/routes/test_archive.py.*' | head -1); ursus edit $n --replace "$old" "cd backend && $old"; done
ursus check --strict; ursus fmt --check; echo $?; ursus context --since HEAD --checks
cd backend; pytest -q -p no:warnings 2>&1 | tail -4; bash scripts/lint.sh 2>&1 | tail -20
````
<details><summary>result, 3823 chars</summary>

````
edited
edited
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
0
# Checks of the nodes

(cd backend && pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py)  # DOM-ACCESS
{"kind":"observation","description":"app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."}  # DEC-ACCESS
cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_default_excludes_shared tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all  # ITEM-05
  - first: a recipient's data and count hold only own items
  - second: count equals the number of rows in item. Both also assert access on every entry
cd backend && pytest tests/api/routes/test_item_history.py  # POL-HISTORY
  - each way of acting on an item or its shares leaves its entry
  - the set of operations that write to items, shares or accounts is the known one
cd backend && pytest tests/api/routes/test_item_history.py -k 'migration or goes_with_item or names_people'  # DM-EVENT
  - upgrade creates the table, existing items have no entries, downgrade and second upgrade work
  - rows go with the item
  - rows stay when the actor is deleted
cd backend && pytest tests/api/routes/test_archive.py -k 'listing or hidden'  # POL-ARCHIVED-HIDDEN
  - an archived item is in no listing and in no count, in every scope, for owners, recipients and superusers
cd backend && pytest tests/api/routes/test_archive.py -k 'frozen or writing or deleted or concurrent'  # POL-FROZEN
  - every writing operation on an archived item answers 409, also for superusers, and changes nothing
  - 403 and 404 come before 409, and 409 before share and user lookups
  - restore and delete still work
  - deleting an account still ends its shares on archived items
  - a change that runs while the item is being archived is refused
  - archived items stay readable for whoever could open them
cd backend && pytest tests/api/routes/test_archive.py -k 'only_content or editor'  # POL-OWNER
  - PUT alters nothing but title and description
  - every other writing operation on an item answers 403 to people with edit or view, except removing their own share
cd backend && pytest tests/api/routes/test_archive.py -k 'archive_and_restore or repeat or not_allowed or editor'  # ARCH-01
  - archived_at is set and cleared, and the item is answered with 200
  - owner and superusers may, edit, 
... [1323 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's|        sa_type=DateTime(timezone=True),  # type: ignore\[call-overload\]|        sa_type=DateTime(timezone=True),|' app/models.py; sed -n 115,128p app/models.py; bash scripts/lint.sh 2>&1 | tail -20
````
<details><summary>result, 718 chars</summary>

````
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    owner_id: uuid.UUID = Field(
        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    # Set while the item is archived. Such an item is out of every list and frozen
    archived_at: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),
    )
    owner: User | None = Relationship(back_populates="items")


class SharePermission(StrEnum):
+ mypy app
Success: no issues found in 20 source files
+ ty check app
All checks passed!
+ ruff check app
All checks passed!
+ ruff format app --check
20 files already formatted
````
</details>

Lint and all 200 tests pass. Now I'll break each stated property in the code and confirm a test notices.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > /tmp/mutate.py <<'EOF'
import subprocess, pathlib
I='app/api/routes/items.py'; S='app/api/routes/item_shares.py'; C='app/crud.py'; M='app/models.py'
muts = [
 ("no listing filter", I, "archived_at.is_not(None) if archived else archived_at.is_(None)", "col(Item.id).is_not(None)"),
 ("count unfiltered", I, "select(func.count()).select_from(Item).where(*filters)", "select(func.count()).select_from(Item).where(*filters[1:])"),
 ("superuser sees archived", I, "    if scope == \"shared\":", "    if current_user.is_superuser and not scope and not archived:\n        filters = []\n    if scope == \"shared\":"),
 ("PUT not frozen", I, "    require_not_archived(item)\n    item = crud.update_item", "    item = crud.update_item"),
 ("share not frozen", S, "    require_not_archived(item)\n    recipient", "    recipient"),
 ("unshare not frozen", S, "    require_not_archived(item)\n    if not", "    if not"),
 ("409 after lookup", S, "    require_not_archived(item)\n    recipient = crud.get_user_by_email(session=session, email=share_in.email)\n    if not recipient or not recipient.is_active:\n        raise HTTPException(status_code=404, detail=\"User not found\")\n", "    recipient = crud.get_user_by_email(session=session, email=share_in.email)\n    if not recipient or not recipient.is_active:\n        raise HTTPException(status_code=404, detail=\"User not found\")\n    require_not_archived(item)\n"),
 ("editor may archive", I, "    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    item = crud.set_item_archived", "    if access not in (ItemAccess.owner, ItemAccess.edit):\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    item = crud.set_item_archived"),
 ("repeat rewrites", C, "if (db_item.archived_at is not None) != archived:", "if True:"),
 ("no history", C, "        record_item_event(\n            session=session,\n            item_id=db_item.id,\n            action=ItemEventAction.archived", "        (lambda **_: None)(\n            session=session,\n            item_id=db_item.id,\n            action=ItemEventAction.archived"),
 ("history separate commit", C, "        session.add(db_item)\n        record_item_event(\n            session=session,\n            item_id=db_item.id,\n            action=ItemEventAction.archived", "        session.add(db_item)\n        session.commit()\n        record_item_event(\n            session=session,\n            item_id=db_item.id,\n            action=ItemEventAction.archived"),
 ("no lock archive", I, "session.get(Item, id, with_for_update={\"key_share\": True})", "session.get(Item, id)"),
 ("no lock shares", S, "with_for_update={\"key_share\": True} if for_change else None", "with_for_update=None"),
 ("no lock PUT", I, "session.get(Item, id, with_for_update=True)", "session.get(Item, id)"),
 ("frozen unreadable", I, "        raise HTTPException(status_code=403, detail
... [1032 more characters]
````
<details><summary>result, 1495 chars</summary>

````
no listing filter -> 7 failed, 70 passed in 43.68s
count unfiltered -> 7 failed, 70 passed in 73.46s (0:01:13)
superuser sees archived -> 1 failed, 76 passed in 59.63s
PUT not frozen -> 6 failed, 71 passed in 51.33s
share not frozen -> 7 failed, 70 passed in 62.95s (0:01:02)
unshare not frozen -> 7 failed, 70 passed in 75.56s (0:01:15)
409 after lookup -> 1 failed, 76 passed in 64.76s (0:01:04)
editor may archive -> 6 failed, 71 passed in 55.09s
repeat rewrites -> 2 failed, 75 passed in 50.16s
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M tests/api/routes/test_item_history.py
 M tests/api/routes/test_new_api_rules.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/ITEM-05.json
 M ../specgraph/nodes/data-models/DM-EVENT.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-BACKEND.json
 M ../specgraph/nodes/policies/POL-HISTORY.json
 M ../specgraph/nodes/policies/POL-NEW-API.json
?? app/alembic/versions/172e09e2e4b2_add_archived_at_to_item.py
?? tests/api/routes/test_archive.py
?? ../specgraph/nodes/behaviors/ARCH-01.json
?? ../specgraph/nodes/behaviors/ARCH-02.json
?? ../specgraph/nodes/behaviors/ARCH-03.json
?? ../specgraph/nodes/features/ARCH.json
?? ../specgraph/nodes/policies/POL-ARCHIVED-HIDDEN.json
?? ../specgraph/nodes/policies/POL-FROZEN.json
?? ../specgraph/nodes/policies/POL-OWNER.json
````
</details>

The run hit its time limit partway, and a kill signal skips the restore step. I'll check which mutation was left in the source before going on.


**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git diff app/crud.py app/api/routes
````
<details><summary>result, 7637 chars</summary>

````
diff --git a/backend/app/api/routes/item_shares.py b/backend/app/api/routes/item_shares.py
index 22b95ac..4e31678 100644
--- a/backend/app/api/routes/item_shares.py
+++ b/backend/app/api/routes/item_shares.py
@@ -7,6 +7,7 @@ from sqlmodel import col, func, select
 
 from app import crud
 from app.api.deps import CurrentUser, SessionDep
+from app.api.routes.items import require_not_archived
 from app.core.config import settings
 from app.models import (
     Item,
@@ -26,9 +27,16 @@ router = APIRouter(prefix="/items", tags=["items"])
 
 
 def get_item_and_access(
-    session: SessionDep, current_user: User, id: uuid.UUID
+    session: SessionDep, current_user: User, id: uuid.UUID, *, for_change: bool = False
 ) -> tuple[Item, ItemAccess | None]:
-    item = session.get(Item, id)
+    """
+    `for_change` locks the item until the commit, so it cannot be archived while
+    its shares are being changed.
+    """
+    # FOR NO KEY UPDATE: rows referring to the item can still be written
+    item = session.get(
+        Item, id, with_for_update={"key_share": True} if for_change else None
+    )
     if not item:
         raise HTTPException(status_code=404, detail="Item not found")
     access = crud.get_item_access(session=session, user=current_user, item=item)
@@ -64,9 +72,10 @@ def create_item_share(
     """
     Share an item with a user, or change the permission of an existing share.
     """
-    item, access = get_item_and_access(session, current_user, id)
+    item, access = get_item_and_access(session, current_user, id, for_change=True)
     if access != ItemAccess.owner:
         raise HTTPException(status_code=403, detail="Not enough permissions")
+    require_not_archived(item)
     recipient = crud.get_user_by_email(session=session, email=share_in.email)
     if not recipient or not recipient.is_active:
         raise HTTPException(status_code=404, detail="User not found")
@@ -146,11 +155,12 @@ def delete_item_share(
     """
     Remove a share. Recipients may remove their own.
     """
-    _, access = get_item_and_access(session, current_user, id)
+    item, access = get_item_and_access(session, current_user, id, for_change=True)
     # Without ownership, only one's own existing share (some access) may go
     is_own_share = access is not None and user_id == current_user.id
     if access != ItemAccess.owner and not is_own_share:
         raise HTTPException(status_code=403, detail="Not enough permissions")
+    require_not_archived(item)
  
... [5137 more characters]
````
</details>

The "no history" mutation was left in `crud.py`. I'll restore that one spot and run the remaining mutations in the background, only against the tests they concern.


**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend
sed -i 's|        (lambda \*\*_: None)($|        record_item_event(|' app/crud.py; grep -c "record_item_event(" app/crud.py; grep -c lambda app/crud.py
python - <<'EOF'
s=open('/tmp/mutate.py').read()
s=s.replace('for name,f,old,new in muts:','for name,f,old,new in muts[9:]:')
s=s.replace("p.write_text(src.replace(old,new))","p.write_text(src.replace(old,new))\n    ",1)
s="import signal,sys\nsignal.signal(signal.SIGTERM, lambda *_: sys.exit(1))\n"+s
open('/tmp/mutate2.py','w').write(s)
EOF
python /tmp/mutate2.py; git diff --stat app
````
<details><summary>result, 430 chars</summary>

````
Command running in background with ID: b3bqbc1zc. Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/8e2b7cb0-1840-4a7c-9173-add92de14578/tasks/b3bqbc1zc.output. You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /work/full-stack-fastapi-template/backend; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

While that runs, I'll go through the final rules against the code. No tests in parallel, since they share the database.


**20. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context ARCH-01 ARCH-02 ARCH-03 --rule-titles; ursus affected --since HEAD | head -30
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **minor** `tests/api/routes/test_new_api_rules.py`: it requires 201 of every new POST, while POL-NEW-API only says so "where something new is created". Archive and restore create nothing. Wanted a check matching the rule. Did: answered 200, named the two paths as exceptions in the test and said so in the assert of POL-NEW-API.
- **minor** POL-BACKEND is titled and linked as "for the sharing work", so `ursus context --since HEAD --titles` showed it binding none of the new archive nodes although it reads as the repository's backend convention. Did: linked it (and DEC-ACCESS) to the new ARCH feature; left its title.
- **minor** (my own mistake) I ran the mutation checks under a `timeout` shorter than the run; the kill skipped the script's restore and left one mutation in `app/crud.py`. Noticed in `git diff`, restored it, re-ran the rest in the background with a signal handler.
EOF
````
<details><summary>result, 7196 chars</summary>

````
# ARCH-01 [behavior]: Owners archive and restore items

When the owner or a superuser sends POST /items/{id}/archive, the item's `archived_at` is set to now; POST /items/{id}/restore sets it back to null. Both answer 200 with the item.
- Items have the field `archived_at` wherever they are returned; it is null as long as they are not archived.
- Archiving an archived item or restoring one that is not changes nothing, records nothing and answers 200 with the item; archived_at keeps its first value.
- The history gets 'archived' or 'restored', by the caller.
- Nothing is created, so the answer is 200 and not 201.
- Shares and their permissions are kept through archiving and restoring.

Rules: the shared ones
In: ARCH
Implements: DOM-ACCESS
Depends on: DEC-ACCESS, DM-EVENT

# ARCH-02 [behavior]: The archive is listed on request

GET /items/?archived=true returns the archived items instead of the others; together with every `scope`, and with skip, limit, order and count as without it. Without `archived`, or with false, only items that are not archived are listed.

Rules: the shared ones
In: ARCH
Implements: DOM-ACCESS
Depends on: ARCH-01, ITEM-05, ITEM-06, ITEM-07

# ARCH-03 [behavior]: Migration adds archived_at and is reversible

Upgrading a database at revision aafea0927c06 leaves every existing item not archived; downgrading to it removes the column so that a second upgrade succeeds.

Rules: the shared ones
In: ARCH
Depends on: ARCH-01

# Binding: contracts

## DOM-ACCESS [domain]: Item access levels

A user's access to an item is exactly one of: `owner` (the user is the item's owner OR is a superuser, whether or not a share also exists), `edit` or `view` (the permission of the user's share on that item), or none. owner may read, change, delete, archive, restore and manage shares. edit may read and change the content (title and description). view may only read. Neither edit nor view may delete the item or share it on (manage shares), with one exception: any user may remove their own share. Error order on every endpoint that takes an item id: unknown item -> 404 `Item not found`; then existing item but insufficient access -> 403 `Not enough permissions` (the codes and texts the item routes already use); only then anything else (share lookup, user lookup by email), so people without the right cannot probe emails or shares. Decision: superusers report `owner` on items they do not own, because `access` says what the caller may do and they may do everything.

#
... [4696 more characters]
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n -A28 "def test_list_items_default_superuser_sees_all" tests/api/routes/test_items_sharing.py; ursus show ITEM-05 --checks
````
<details><summary>result, 1601 chars</summary>

````
291:def test_list_items_default_superuser_sees_all(
292-    client: TestClient, superuser_token_headers: dict[str, str], db: Session
293-) -> None:
294-    item = create_random_item(db)
295-    db.expire_all()
296-    total = db.exec(select(func.count()).select_from(Item)).one()
297-
298-    content = list_items(client, superuser_token_headers, limit=total)
299-
300-    assert content["count"] == total
301-    assert len(content["data"]) == total
302-    assert entries(content)[str(item.id)] == "owner"
303-    assert set(entries(content).values()) == {"owner"}
304-
305-
306-def test_list_items_scope_shared(client: TestClient, db: Session) -> None:
307-    user = create_random_user(db)
308-    other = create_random_user(db)
309-    now = get_datetime_utc()
310-    shared = [
311-        make_item(db, other, created_at=now - timedelta(minutes=i)) for i in range(3)
312-    ]
313-    for item in shared:
314-        share_item(db, item, user, SharePermission.view)
315-    for _ in range(2):
316-        own = make_item(db, user)
317-        # Own items are not shared with their owner, even given a stray row
318-        share_item(db, own, user, SharePermission.view)
319-    make_item(db, other)
# ITEM-05 [behavior]: Listing without scope is unchanged

cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_default_excludes_shared tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all
  - first: a recipient's data and count hold only own items
  - second: count equals the number of rows in item. Both also assert access on every entry
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'EOF'
p='tests/api/routes/test_items_sharing.py'
s=open(p).read()
s=s.replace('''    item = create_random_item(db)
    db.expire_all()
    total = db.exec(select(func.count()).select_from(Item)).one()

    content''','''    item = create_random_item(db)
    archived = make_item(
        db, db.get_one(User, item.owner_id), archived_at=get_datetime_utc()
    )
    db.expire_all()
    total = db.exec(
        select(func.count()).select_from(Item).where(col(Item.archived_at).is_(None))
    ).one()

    content''')
s=s.replace('''    assert entries(content)[str(item.id)] == "owner"
    assert set(entries(content).values()) == {"owner"}''','''    assert entries(content)[str(item.id)] == "owner"
    assert str(archived.id) not in entries(content)
    assert set(entries(content).values()) == {"owner"}''')
s=s.replace("from sqlmodel import Session, func, select","from sqlmodel import Session, col, func, select")
open(p,'w').write(s)
EOF
cd ..
ursus edit ITEM-05 --drop-assert "second: count equals the number of rows in item. Both also assert access on every entry" --assert "second: count equals the number of items that are not archived, and an archived one is not listed. Both also assert access on every entry"
cat >> /work/handoff/worklog.md <<'EOF'
- **major** `test_list_items_default_superuser_sees_all` (ITEM-05) counted every row of `item` and still passed with archived rows around, only because the archive migration test, which runs earlier, drops the column and so un-archives everything in the shared session database. A green suite hid an outdated assertion. Did: the test now creates an archived item and counts only items that are not archived.
EOF
````
<details><summary>result, 6 chars</summary>

````
edited
````
</details>

**23. Bash** 
````
cd /work/full-stack-fastapi-template; f=/tmp/claude-0/-work-full-stack-fastapi-template/8e2b7cb0-1840-4a7c-9173-add92de14578/tasks/b3bqbc1zc.output; sleep 540; cat $f
````
<details><summary>result, 683 chars</summary>

````
7
0
no history -> 7 failed, 70 passed in 62.73s (0:01:02)
history separate commit -> 2 failed, 75 passed in 58.71s
no lock archive -> 1 failed, 76 passed in 58.59s
no lock shares -> 2 failed, 75 passed in 63.82s (0:01:03)
no lock PUT -> 1 failed, 76 passed in 54.64s
frozen unreadable -> 1 failed, 76 passed in 45.52s
delete frozen -> 1 failed, 76 passed in 43.05s
 backend/app/api/routes/item_shares.py | 18 ++++++++---
 backend/app/api/routes/items.py       | 57 ++++++++++++++++++++++++++++++++---
 backend/app/crud.py                   | 21 +++++++++++++
 backend/app/models.py                 | 10 +++++-
 4 files changed, 96 insertions(+), 10 deletions(-)

[exited with code 0]
````
</details>

All 16 deliberately broken variants made a test fail. Now the final full run and the commit.


**24. Bash** 
````
cd /work/full-stack-fastapi-template/backend; pytest -q -p no:warnings 2>&1 | tail -4; bash scripts/lint.sh 2>&1 | tail -9; ruff check tests; ruff format --check tests app; alembic check 2>&1 | tail -1; alembic current 2>&1 | tail -1; cd ..; ursus check --strict; ursus fmt --check && echo fmt-ok; git status --short | grep -v specgraph
````
<details><summary>result, 1466 chars</summary>

````
........................................................................ [ 36%]
........................................................................ [ 72%]
........................................................                 [100%]
200 passed in 84.39s (0:01:24)
+ mypy app
Success: no issues found in 20 source files
+ ty check app
All checks passed!
+ ruff check app
All checks passed!
+ ruff format app --check
20 files already formatted
All checks passed!
unformatted: File would be reformatted
   --> tests/api/routes/test_archive.py:108:28
    |
107 |         ).all()
    -         stored = item and (item.title, item.description, item.owner_id, item.archived_at)
108 +         stored = item and (
109 +             item.title,
110 +             item.description,
111 +             item.owner_id,
112 +             item.archived_at,
113 +         )
114 |         result = (stored, list(shares), list(events))
    |

1 file would be reformatted, 40 files already formatted
No new upgrade operations detected.
172e09e2e4b2 (head)
ok: 0 error(s), 0 warning(s)
fmt-ok
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/tests/api/routes/test_item_history.py
 M backend/tests/api/routes/test_items_sharing.py
 M backend/tests/api/routes/test_new_api_rules.py
?? backend/app/alembic/versions/172e09e2e4b2_add_archived_at_to_item.py
?? backend/tests/api/routes/test_archive.py
````
</details>

**25. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ruff format tests/api/routes/test_archive.py; pytest -q -p no:warnings tests/api/routes/test_archive.py 2>&1 | tail -1; cd ..; git add -A backend specgraph; git commit -q -F - <<'EOF'
Let people archive items

POST /items/{id}/archive and /restore (owner and superusers), a new field
archived_at, and GET /items/?archived=true. Archived items are in no other
list or count and are frozen: every change answers 409 "Item is archived",
except restoring and deleting. Three product-wide policies hold this for
whatever is added later (POL-ARCHIVED-HIDDEN, POL-FROZEN, POL-OWNER).
Share changes now lock the item, so none slips past a concurrent archiving.

Open decisions:
- A recipient cannot remove their own share from an archived item (409). Alternative: allow leaving. POL-FROZEN
- Every PUT and share request on an archived item is 409, also one that would alter nothing; 403/404 come first. Alternative: 200 for no-ops. POL-FROZEN
- Deleting an account still ends its shares on archived items and deletes its own archived items. Alternative: none that keeps account deletion working. POL-FROZEN
- History and share list of an archived item stay readable by address. Alternative: hide them. POL-ARCHIVED-HIDDEN
- Archiving and restoring are recorded as 'archived' and 'restored'. Required by POL-HISTORY. ARCH-01
- Archive and restore answer 200, since nothing is created; the 201 test names them as exceptions. Alternative: 201. ARCH-01, POL-NEW-API (assert was "every POST outside the exception declares 201", now adds "except those that create nothing and are named in the test")
- "People with edit work on title and description only" is a product-wide rule; removing one's own share stays the one exception. POL-OWNER
- DOM-ACCESS was "edit may read and change", now "edit may read and change the content (title and description)".
EOF
ursus sync --code backend; ursus check --strict; git status --short; git log --stat --oneline -1 | tail -3
````
<details><summary>result, 288 chars</summary>

````
1 file reformatted
77 passed in 46.19s
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
 specgraph/nodes/policies/POL-NEW-API.json          |   2 +-
 specgraph/nodes/policies/POL-OWNER.json            |  25 +
 25 files changed, 895 insertions(+), 24 deletions(-)
````
</details>

The archive is built and committed as one commit in `backend/`, with the spec graph updated to match.

**What you get**
- `POST /items/{id}/archive` and `/restore`, for the owner and superusers. Both answer with the item, and repeating either changes nothing.
- Items now have `archived_at`, added by a reversible migration.
- `GET /items/?archived=true` shows the archive, with every `scope`. Archived items appear in no other list or count.
- Archived items can still be opened, but every change answers 409 `Item is archived`. Only restore and delete work.
- Your three points are now product-wide rules in the graph: hidden from lists, frozen, and only title and description open to people with `edit`. A test fails if someone adds a new write operation on an item without listing it, and listed ones are checked against the last two rules.

**Decided for you (please overrule any you disagree with)**
- **Leaving a share:** recipients can't remove themselves from an archived item. I read "nothing can be changed" strictly.
- **Account deletion:** deleting an account still ends its shares on archived items, and still deletes the items it owns.
- **No-op edits:** an edit or share request on an archived item gets 409 even if it would change nothing. People without permission still get 403 first.
- **History and shares:** both stay readable on an archived item.
- **Recording:** archiving and restoring show up in the item's history, as the existing history rule requires.
- **Status code:** both new calls answer 200, not 201, because nothing is created.

**Existing tests I changed**
- The test requiring 201 from every new POST now names archive and restore as exceptions.
- The list of known write operations now includes the two new ones.
- The superuser listing test still expected archived items to be listed. It passed only because an earlier migration test happened to un-archive everything, so I fixed it.

**Checks**
- The full `pytest` run passed (200 tests). After it I only reformatted the new test file and re-ran its 77 tests, which passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check` on `app`, and `alembic check` are clean.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync` are clean.
- I broke the code in 16 ways (missing filter, lock or permission check, and so on), and a test failed each time.

The frontend is untouched, so its generated client doesn't know about the new endpoints or field yet. The work log is in `/work/handoff/worklog.md`.
