# api-medium / sk-audit


**1. Read** 
````
{
 "file_path": "/work/full-stack-fastapi-template/.claude/skills/ursus-audit/SKILL.md"
}
````
<details><summary>result, 1188 chars</summary>

````
1	---
2	name: ursus-audit
3	description: Audit code against its spec graph for drift. Use when asked whether code matches the spec, to verify graph claims, to find outdated nodes, or after large refactors.
4	---
5	
6	# Spec-versus-code audit
7	
8	Method: docs `workflow.md#audit-code-against-the-graph`. Read-only until step 4.
9	
10	1. **Sample.** `ursus stats` for the scale; take every behavior in the requested area, or a spread across features if unscoped (`ursus search TERM...`).
11	2. **Claims.** For each node: `ursus context ID`; list each testable claim (expectation, own and effective constraints).
12	3. **Verify** each claim against the code and run the node's `verification`. Done when every sampled node has a verdict: holds, code bug, stale node, no runnable verification, or weak verification (it would pass with the behavior broken).
13	4. **Report** a table of node id, verdict, evidence (file:line or command output). Which side is wrong (code bug versus stale node) is a human call: state your evidence and recommendation.
14	5. **Fix** only what was requested: spec fixes via `ursus-author`, code fixes via `ursus-implement`. Finish with `ursus check --strict`.
15	
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; git status --short; git log --oneline|head -3; ls . specgraph specgraph/nodes /opt/ursus/docs /work/handoff; ursus --help; wc -c specgraph/graph.json specgraph/nodes/* | tail -3
````
<details><summary>result, 2538 chars</summary>

````
fb9b651 Add spec graph
50637c0 Add share management endpoints and notification email
6739393 Add item sharing table, access rules and shared item endpoints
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
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
  context   What an agent needs to implement a node: effective constraints, contains-ancestors, transitive dependencies
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: orphans, redundant depends_on, near-duplicates, stale pins
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/ [default: .]
  -h, --help           Print help
  -V, --version        Print version
wc: specgraph/nodes/behaviors: Is a directory
wc: specgraph/nodes/data-models: Is a directory
wc: specgraph/nodes/decisions: Is a directory
wc: specgraph/nodes/domain: Is a directory
wc: specgraph/nodes/features: Is a directory
wc: specgraph/nodes/policies: Is a directory
      0 specgraph/nodes/features
      0 
... [38 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; cat /opt/ursus/docs/workflow.md; ursus stats; ursus check --strict; echo $?; ursus lint; ursus search ""
````
<details><summary>result, 7267 chars</summary>

````
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).
3. **Implement** only what the node says. Anything not in the graph is a decision for a person, not for the agent.
4. **Verify** by running the node's `verification`, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only in the source node; never write inverses.
4. If a decision replaces another, add the new decision with `supersedes` instead of editing history, so layer propagation stays unambiguous. Reword the superseded decision's `verification` to what still holds, so it does not contradict its successor.
5. Run the check; fix every finding at its code ([error codes](validation.md#integrity-codes)).
6. If nodes pinned by others changed, 
... [4767 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; cat graph.json; for f in $(find nodes -type f | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 28880 chars</summary>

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
      "path": "nodes/behaviors/ITEM-05.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-06",
      "path": "nodes/behaviors/ITEM-06.json",
      "expectedType": "behavior"
    },
    {
      "id": "ITEM-07",
      "path": "nodes/behaviors/ITEM-07.json",
      "expectedType": "behavior"
    },
    {
      "id": "MANAGE-01",
      "path": "nodes/behaviors/MANAGE-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "MANAGE-02",
      "path": "nodes/behaviors/MANAGE-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "MANAGE-03",
      "path": "nodes/behaviors/MANAGE-03.json",
      "expectedType": "behavior"

... [26380 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ursus context MANAGE-07; cat app/api/routes/items.py app/api/routes/item_shares.py app/crud.py app/models.py; cat app/api/main.py; grep -n "item_shared" -A30 app/utils.py
````
<details><summary>result, 21304 chars</summary>

````
error: . is not a specgraph: expected graph.json here or in specgraph/
import uuid
from typing import Any, Literal

from fastapi import APIRouter, HTTPException
from sqlalchemy import ColumnElement
from sqlmodel import Session, col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.models import (
    Item,
    ItemAccess,
    ItemCreate,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
)

router = APIRouter(prefix="/items", tags=["items"])


def _get_item_and_access(
    session: Session, user: User, id: uuid.UUID
) -> tuple[Item, ItemAccess]:
    """
    Load an item the user has some access to, or raise 404 / 403.
    """
    item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    access = crud.get_item_access(session=session, user=user, item=item)
    if access is None:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return item, access


def _to_public(item: Item, access: ItemAccess) -> ItemPublic:
    return ItemPublic.model_validate(item, update={"access": access})


@router.get("/", response_model=ItemsPublic)
def read_items(
    session: SessionDep,
    current_user: CurrentUser,
    skip: int = 0,
    limit: int = 100,
    scope: Literal["shared", "all"] | None = None,
) -> Any:
    """
    Retrieve items.

    Without `scope`: own items (all items for superusers).
    `shared`: items others shared with you. `all`: own and shared items.
    """

    is_own = col(Item.owner_id) == current_user.id
    is_shared_with_me = exists().where(
        col(ItemShare.item_id) == col(Item.id),
        col(ItemShare.user_id) == current_user.id,
    )
    filters: list[ColumnElement[bool]] = []
    if scope == "shared":
        filters = [is_shared_with_me, ~is_own]
    elif scope == "all":
        filters = [or_(is_own, is_shared_with_me)]
    elif not current_user.is_superuser:
        filters = [is_own]

    count_statement = select(func.count()).select_from(Item).where(*filters)
    count = session.exec(count_statement).one()
    statement = (
        select(Item)
        .where(*filters)
        .order_by(col(Item.created_at).desc(), col(Item.id).desc())
        .offset(skip)
        .limit(limit)
    )
    items = session.exec(statement).all()

    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
    # A share can be revoked between
... [18804 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/alembic/versions/*itemshare* app/alembic/versions/*shar* ; cat app/api/routes/users.py | sed -n 120,240p; cat app/email-templates/item_shared.html; cat ../packages/react-email/emails/item_shared.tsx; git diff 6739393~1 --stat
````
<details><summary>result, 16061 chars</summary>

````
"""Add itemshare table

Revision ID: 67e90779573b
Revises: fe56fa70289e
Create Date: 2026-12-22 12:01:13.391333

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '67e90779573b'
down_revision = 'fe56fa70289e'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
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
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index(op.f('ix_itemshare_user_id'), table_name='itemshare')
    op.drop_table('itemshare')
    # ### end Alembic commands ###
"""Add itemshare table

Revision ID: 67e90779573b
Revises: fe56fa70289e
Create Date: 2026-12-22 12:01:13.391333

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '67e90779573b'
down_revision = 'fe56fa70289e'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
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
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index(op.f('ix_itemshare_user_id'), table_name='itemshare')
    op.drop_table('itemshare')
    # ### end Alembic commands ###
    session.commit()
    return Message(message="Password update
... [13561 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py
````
<details><summary>result, 25911 chars</summary>

````
import uuid
from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, func, select

from app import crud
from app.core.config import settings
from app.models import (
    Item,
    ItemCreate,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
)
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email, create_random_user
from tests.utils.utils import random_email, random_lower_string

ITEMS_URL = f"{settings.API_V1_STR}/items/"


def _headers(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def _create_superuser(db: Session) -> User:
    user_in = UserCreate(
        email=random_email(), password=random_lower_string(), is_superuser=True
    )
    return crud.create_user(session=db, user_create=user_in)


def _create_item(db: Session, owner: User, created_at: datetime | None = None) -> Item:
    item = crud.create_item(
        session=db,
        item_in=ItemCreate(title=random_lower_string()),
        owner_id=owner.id,
    )
    if created_at:
        item.created_at = created_at
        db.add(item)
        db.commit()
        db.refresh(item)
    return item


def _share(
    db: Session,
    item_id: uuid.UUID,
    user_id: uuid.UUID,
    permission: SharePermission = SharePermission.view,
) -> None:
    db.add(ItemShare(item_id=item_id, user_id=user_id, permission=permission))
    db.commit()


def _count_shares(db: Session, item_id: uuid.UUID) -> int:
    db.expire_all()
    statement = (
        select(func.count())
        .select_from(ItemShare)
        .where(col(ItemShare.item_id) == item_id)
    )
    return db.exec(statement).one()


def _shared_item(db: Session) -> tuple[Item, User, User]:
    """An item with one recipient; returns (item, owner, recipient)."""
    owner = create_random_user(db)
    recipient = create_random_user(db)
    item = _create_item(db, owner)
    _share(db, item.id, recipient.id)
    return item, owner, recipient


def test_shares_removed_with_item(client: TestClient, db: Session) -> None:
    item, owner, _ = _shared_item(db)
    item_id = item.id
    response = client.delete(
        f"{ITEMS_URL}{item_id}", headers=_headers(client, db, owner)
    )
    assert response.status_code == 200
    assert _count_shares(db, item_id) == 0


@pytest.mark.parametrize("via_me", [True, Fa
... [23411 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; (pytest -q -p no:cacheprovider 2>&1|tail -15); mypy app|tail -3; ty check app 2>&1|tail -3; ruff check app; ruff format app --check; alembic upgrade head && alembic check; git status --short
````
<details><summary>result, 3282 chars</summary>

````
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_shares.py: 24 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 18 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
101 passed, 135 warnings in 38.80s
Success: no issues found in 20 source files
All checks passed!
All checks passed!
20 files already formatted
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, a
... [782 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; for i in ITEM-04 MAIL-01 DATA-02 MANAGE-07; do echo "== $i"; ursus context $i; done | head -150; python - <<'E'
import json,glob,subprocess
for f in sorted(glob.glob('specgraph/nodes/*/*.json')):
    n=json.load(open(f)); v=n.get('verification')
    if not v: continue
    if isinstance(v,str): cmd=v.split('  #')[0]
    else:
        if v[0]['kind']!='command': print(n['id'],'observation'); continue
        cmd='cd backend && '+v[0]['command']
    r=subprocess.run(cmd,shell=True,capture_output=True,text=True)
    import re
    s=re.findall(r'\d+ (?:passed|failed)[^\n]*|no tests ran|ERROR[^\n]*|Error[^\n]*',r.stdout+r.stderr)
    print(n['id'],r.returncode,s[-3:])
E
git status --short
````
<details><summary>result, 2629 chars</summary>

````
[… earlier output omitted; full output: /tmp/claude-0/-work-full-stack-fastapi-template/391a9ab8-a731-4edf-9f5b-93c1d41ab7b4/tasks/bf7m0u1of.output]
- DM-SHARE (ItemShare table) [3 hop(s)]: New table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py: item_id UUID (FK item.id, ondelete CASCADE, primary key); user_id UUID (FK user.id, ondelete CASCADE, primary key, indexed); permission `SharePermission` (StrEnum: view, edit) stored as `sa_type=String(4)`, not null; created_at declared like Item.created_at (timezone aware), not null. At most one share per (item, user). The item's owner never has a share. Shares exist only as rows here.
DATA-01 0 []
DATA-02 0 ['5 passed, 12 warnings in 5.74s ========================']
ITEM-01 0 ['2 passed, 8 warnings in 2.99s =========================']
ITEM-02 0 ['2 passed, 8 warnings in 3.40s =========================']
ITEM-03 0 ['2 passed, 8 warnings in 3.09s =========================']
ITEM-04 0 ['1 passed, 7 warnings in 3.15s =========================']
ITEM-05 0 ['2 passed, 8 warnings in 1.83s =========================']
ITEM-06 0 ['1 passed, 7 warnings in 1.48s =========================']
ITEM-07 0 ['1 passed, 7 warnings in 2.37s =========================']
MAIL-01 0 ['2 passed, 8 warnings in 3.08s =========================']
MAIL-02 0 ['3 passed, 10 warnings in 3.29s ========================']
MANAGE-01 0 ['7 passed, 19 warnings in 4.59s ========================']
MANAGE-02 0 ['1 passed, 6 warnings in 1.02s =========================']
MANAGE-03 0 ['3 passed, 10 warnings in 2.25s ========================']
MANAGE-04 0 ['2 passed, 8 warnings in 3.57s =========================']
MANAGE-05 0 ['2 passed, 8 warnings in 2.53s =========================']
MANAGE-06 0 ['2 passed, 9 warnings in 2.95s =========================']
MANAGE-07 0 ['2 passed, 9 warnings in 2.74s =========================']
DM-SHARE 0 []
DEC-ACCESS observation
DEC-MAIL 0 ['2 passed, 8 warnings in 1.78s =========================']
Command did not complete within its 120s timeout and was moved to the background (ID: bf7m0u1of). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/391a9ab8-a731-4edf-9f5b-93c1d41ab7b4/tasks/bf7m0u1of.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /
... [129 more characters]
````
</details>

**10. Bash** 
````
sleep 60; cat /tmp/claude-0/-work-full-stack-fastapi-template/391a9ab8-a731-4edf-9f5b-93c1d41ab7b4/tasks/bf7m0u1of.output | grep -E "^(POL|DEC|DOM)|^ M|^\?\?"; pgrep -af "pytest|ty check"; cd /work/full-stack-fastapi-template; git show 6739393~1:backend/app/api/routes/items.py | head -75; which bun; ls node_modules packages/react-email/node_modules 2>/dev/null | head -3; grep -o "©.\{40\}" backend/app/email-templates/new_account.html
````
<details><summary>result, 2594 chars</summary>

````
DEC-ACCESS observation
DEC-MAIL 0 ['2 passed, 8 warnings in 1.78s =========================']
DOM-ACCESS 0 ['43 passed, 85 warnings in 49.56s =======================']
POL-BACKEND 0 ['101 passed, 135 warnings in 65.15s (0:01:05) =================']
import uuid
from typing import Any

from fastapi import APIRouter, HTTPException
from sqlmodel import col, func, select

from app.api.deps import CurrentUser, SessionDep
from app.models import Item, ItemCreate, ItemPublic, ItemsPublic, ItemUpdate, Message

router = APIRouter(prefix="/items", tags=["items"])


@router.get("/", response_model=ItemsPublic)
def read_items(
    session: SessionDep, current_user: CurrentUser, skip: int = 0, limit: int = 100
) -> Any:
    """
    Retrieve items.
    """

    if current_user.is_superuser:
        count_statement = select(func.count()).select_from(Item)
        count = session.exec(count_statement).one()
        statement = (
            select(Item).order_by(col(Item.created_at).desc()).offset(skip).limit(limit)
        )
        items = session.exec(statement).all()
    else:
        count_statement = (
            select(func.count())
            .select_from(Item)
            .where(Item.owner_id == current_user.id)
        )
        count = session.exec(count_statement).one()
        statement = (
            select(Item)
            .where(Item.owner_id == current_user.id)
            .order_by(col(Item.created_at).desc())
            .offset(skip)
            .limit(limit)
        )
        items = session.exec(statement).all()

    items_public = [ItemPublic.model_validate(item) for item in items]
    return ItemsPublic(data=items_public, count=count)


@router.get("/{id}", response_model=ItemPublic)
def read_item(session: SessionDep, current_user: CurrentUser, id: uuid.UUID) -> Any:
    """
    Get item by ID.
    """
    item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if not current_user.is_superuser and (item.owner_id != current_user.id):
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return item


@router.post("/", response_model=ItemPublic)
def create_item(
    *, session: SessionDep, current_user: CurrentUser, item_in: ItemCreate
) -> Any:
    """
    Create new item.
    """
    item = Item.model_validate(item_in, update={"owner_id": current_user.id})
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


@router.put("/
... [94 more characters]
````
</details>

All recorded checks pass (101 tests). I'm now breaking the code temporarily, one claim at a time, to see which verifications would miss it, and reverting after each run.


**11. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'E'
import json,glob,subprocess
def ver(i):
    f=glob.glob(f'specgraph/nodes/*/{i}.json')[0]; v=json.load(open(f))['verification']
    return v.split('  #')[0] if isinstance(v,str) else 'cd backend && '+v[0]['command']
C='backend/app/crud.py'; I='backend/app/api/routes/items.py'; S='backend/app/api/routes/item_shares.py'
M=[
('ITEM-01','stranger gets view',C,'return get_item_accesses(session=session, user=user, items=[item]).get(item.id)','return get_item_accesses(session=session, user=user, items=[item]).get(item.id, ItemAccess.view)'),
('ITEM-04','one query per item',I,'accesses = crud.get_item_accesses(session=session, user=current_user, items=items)','accesses = {i.id: a for i in items if (a := crud.get_item_access(session=session, user=current_user, item=i))}'),
('ITEM-05','oldest first',I,'col(Item.created_at).desc(), col(Item.id).desc()','col(Item.created_at).asc(), col(Item.id).desc()'),
('ITEM-05','default limit 5, skip 1',I,'skip: int = 0,\n    limit: int = 100,','skip: int = 1,\n    limit: int = 5,'),
('ITEM-05','no id tie-break',I,'col(Item.created_at).desc(), col(Item.id).desc()','col(Item.created_at).desc()'),
('ITEM-06','any scope string accepted',I,'scope: Literal["shared", "all"] | None = None','scope: str | None = None'),
('MANAGE-02','select-then-insert (racy)',C,'        created = session.exec(insert_statement).first() is not None\n','        import time\n        created = session.get(ItemShare, (item_id, user_id)) is None\n        if created:\n            time.sleep(0.2)\n            session.add(ItemShare(item_id=item_id, user_id=user_id, permission=permission))\n'),
('MANAGE-03','owner check before active check',S,'    if not user or not user.is_active:\n','    if user and user.id == item.owner_id:\n        raise HTTPException(status_code=400, detail="Cannot share an item with its owner")\n    if not user or not user.is_active:\n'),
('MANAGE-04','shares oldest first',C,'col(ItemShare.created_at).desc(), col(ItemShare.user_id)','col(ItemShare.created_at).asc(), col(ItemShare.user_id)'),
('MANAGE-04','default limit 2',S,'    limit: int = 100,','    limit: int = 2,'),
('DEC-MAIL','send inline, not background',S,'        background_tasks.add_task(\n            _send_item_shared_email,\n','        _send_item_shared_email(\n'),
('DATA-02','deactivation deletes shares','backend/app/api/routes/users.py','    db_user = crud.update_user(session=session, db_user=db_user, user_in=user_in)\n','    db_user = crud.update_user(session=session, db_user=db_user, user_in=user_in)\n    if not db_user.is_active:\n        from app.models import ItemShare\n        session.exec(delete(ItemShare).where(col(ItemShare.user_id) == user_id))\n        session.commit()\n'),
]
for node,name,f,a,b in M:
    src=open(f).read(); assert src.count(a)==1,(node,name)
    try:
        open(f,'w').write(src.replace(a,b))
        r=subprocess.run(ver(node),shell=True,capture_output=True,text=True,timeout=80)
        
... [142 more characters]
````
<details><summary>result, 513 chars</summary>

````
ITEM-01 stranger gets view -> SURVIVES
ITEM-04 one query per item -> SURVIVES
ITEM-05 oldest first -> SURVIVES
ITEM-05 default limit 5, skip 1 -> caught
ITEM-05 no id tie-break -> SURVIVES
ITEM-06 any scope string accepted -> SURVIVES
MANAGE-02 select-then-insert (racy) -> SURVIVES
MANAGE-03 owner check before active check -> SURVIVES
MANAGE-04 shares oldest first -> SURVIVES
MANAGE-04 default limit 2 -> SURVIVES
DEC-MAIL send inline, not background -> SURVIVES
DATA-02 deactivation deletes shares -> SURVIVES
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'E'
import subprocess
M=[
('default limit only 5','backend/app/api/routes/items.py','    limit: int = 100,','    limit: int = 5,','ITEM-05 tests','tests/api/routes/test_items_sharing.py::test_list_items_default_excludes_shared tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all'),
('scope any str','backend/app/api/routes/items.py','Literal["shared", "all"] | None = None','str | None = None','unlisted test','tests/api/routes/test_items_sharing.py::test_list_items_invalid_scope'),
('deactivate deletes','backend/app/api/routes/users.py','    db_user = crud.update_user(session=db, db_user=db_user, user_in=user_in)\n' if False else '    db_user = crud.update_user(session=session, db_user=db_user, user_in=user_in)\n','    db_user = crud.update_user(session=session, db_user=db_user, user_in=user_in)\n    if not db_user.is_active:\n        from app.models import ItemShare\n        session.exec(delete(ItemShare).where(col(ItemShare.user_id) == user_id))\n        session.commit()\n','unlisted test','tests/api/routes/test_items_sharing.py::test_shares_kept_on_deactivation'),
('stranger gets view','backend/app/crud.py','items=[item]).get(item.id)','items=[item]).get(item.id, ItemAccess.view)','existing test','tests/api/routes/test_items.py::test_read_item_not_enough_permissions'),
]
for n,f,a,b,l,t in M:
    src=open(f).read(); assert src.count(a)==1,n
    try:
        open(f,'w').write(src.replace(a,b))
        r=subprocess.run('cd backend && pytest -q '+t,shell=True,capture_output=True,text=True,timeout=60)
        print(n,l,'SURVIVES' if r.returncode==0 else 'caught')
    finally: open(f,'w').write(src)
E
cd backend; python - <<'E' 2>&1 | grep -v -i warn
from concurrent.futures import ThreadPoolExecutor
from sqlmodel import Session
from app import crud
from app.core.db import engine
from app.models import SharePermission
from tests.utils.item import create_random_item
from tests.utils.user import create_random_user
res=[]
with Session(engine) as s:
    for _ in range(20):
        item=create_random_item(s); u=create_random_user(s); ids=(item.id,u.id,item.owner_id)
        def go(_):
            with Session(engine) as t:
                return crud.create_or_update_item_share(session=t,item_id=ids[0],user_id=ids[1],permission=SharePermission.view)
        with ThreadPoolExecutor(8) as p: res.append(sum(p.map(go,range(8))))
        from app.models import User
        for i in (ids[2],ids[1]):
            s.delete(s.get(User,i))
        s.commit()
print("inserts reported per round:",set(res))
E
git status --short
````
<details><summary>result, 190 chars</summary>

````
default limit only 5 ITEM-05 tests SURVIVES
scope any str unlisted test caught
deactivate deletes unlisted test caught
stranger gets view existing test caught
inserts reported per round: {1}
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; grep -rnE "owner_id|is_superuser" backend/app/api/routes/item*.py; cat > /work/handoff/worklog.md <<'E'
# Work log: ursus-audit

1. Minor. Ran `ursus context MANAGE-07` from backend/: "`.` is not a specgraph". Wanted it to search parent directories. Reran from the repo root.
2. Minor. Skill steps 1-3 speak of behaviors, but the task covers the whole graph. No guidance for features (no claims, no verification), policy, domain or decisions, and the verdicts do not include "nothing to check". Counted features as "holds" and said so.
3. Minor. No ursus command runs the nodes' verifications; verification is a string on some nodes and a list of {kind, command, cwd} on others. Wrote an inline loop. It exceeded the 120s tool timeout (full test suite plus 20 node runs) and finished in the background.
4. Major. One verdict per node cannot say "code holds, but one constraint is not covered by the verification", which was the main result here. Used "weak verification" and added a separate column for the code.
5. Minor. Skill says "read-only until step 4", but showing that a verification "would pass with the behavior broken" needs temporary code edits. Made them, restored each file afterwards, and checked git status.
E
git status --short
````
<details><summary>result, 348 chars</summary>

````
backend/app/api/routes/item_shares.py:76:    if user.id == item.owner_id:
backend/app/api/routes/items.py:59:    is_own = col(Item.owner_id) == current_user.id
backend/app/api/routes/items.py:69:    elif not current_user.is_superuser:
backend/app/api/routes/items.py:107:    item = Item.model_validate(item_in, update={"owner_id": current_user.id})
````
</details>

## Spec-versus-code audit: all 28 nodes

I found **no code bugs and no stale nodes**. The weak spot is verification: 9 nodes have checks that would still pass with part of their behavior broken, and 1 has no runnable check.

All runnable verifications passed on the unchanged code. `pytest` (101 passed), `mypy app`, `ty check app`, `ruff` and `alembic check` are clean, as is `ursus check --strict`.

"Survived" below means I broke that behavior temporarily and the node's own verification still passed.

| Node | Verdict | Code | Evidence |
|---|---|---|---|
| ITEM-01 | weak verification | holds | Giving strangers `view` survived. The verification leaves out the 403 check it relies on, `test_read_item_not_enough_permissions`, which does catch it. |
| ITEM-04 | weak verification | holds (`crud.py:get_item_accesses`) | Loading shares with one query per item in lists survived. |
| ITEM-05 | weak verification | holds (`items.py:58-91`) | Oldest-first order, a default `limit` of 5 and removing the id tie-break each survived. |
| ITEM-06 | weak verification | holds (`items.py:52`) | Accepting any `scope` string survived. `test_list_items_invalid_scope` catches it but isn't listed. |
| MANAGE-02 | weak verification | holds (`crud.py:create_or_update_item_share`) | A racy select-then-insert survived. On the real code, 20 rounds of 8 simultaneous first shares each reported exactly one insert. |
| MANAGE-03 | weak verification | holds (`item_shares.py:73-79`) | Checking the owner before the active-user check survived. |
| MANAGE-04 | weak verification | holds | Oldest-first order and a default `limit` of 2 each survived. |
| DATA-02 | weak verification | holds | Deleting shares on deactivation survived. `test_shares_kept_on_deactivation` catches it but isn't listed. |
| DEC-MAIL | weak verification | holds (`item_shares.py:95-101`) | Sending the email inline instead of in the background survived. |
| DEC-ACCESS | no runnable verification | holds by reading | Its only check is an observation. Single-item permission checks in both route files use `get_item_access`. |
| DATA-01 | holds | | Upgrade, downgrade, upgrade and `alembic check` pass. That existing rows are untouched I confirmed by reading the migration. |
| ITEM-02, ITEM-03, ITEM-07 | holds | | Verifications pass. |
| MANAGE-01, MANAGE-05, MANAGE-06, MANAGE-07 | holds | | Verifications pass. |
| MAIL-01, MAIL-02 | holds | | Verifications pass. I did not re-run the React Email export, so I haven't checked that `item_shared.html` matches its `.tsx` source. |
| DM-SHARE | holds | | The command passes. Column type, index and the no-Relationship rule I checked by reading `models.py`; its assertions don't cover them. |
| DOM-ACCESS | holds | | 43 tests pass. The 404/403 checks for the existing item routes live in `test_items.py`, which its command doesn't run. |
| POL-BACKEND | holds | | The full command passes, and the sharing commits leave `frontend/` and the older tests untouched. |
| SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL | holds | | These features only group other nodes. SHARE's "backend only" holds apart from the email template source in `packages/react-email/`, which MAIL-01 asks for. |

Nodes marked "holds" were not tested by breaking the code, so their verifications may have gaps too.

### Recommended fixes (not applied)
These are all changes to tests or verifications; whether to make them is your call.

1. **List the existing tests:** add the three tests named above to the ITEM-01, ITEM-06 and DATA-02 verifications. For MANAGE-02, also add `test_create_or_update_item_share_reports_creation`; it doesn't test simultaneous calls, so a concurrent test is still needed.
2. **Write the missing tests:**
   - ITEM-04: count the queries made for a list.
   - ITEM-05: check order, default paging and the tie-break.
   - MANAGE-03: a superuser naming a deactivated owner should get 404.
   - MANAGE-04: check the full order and the default limit.
   - DEC-MAIL: check that the send is scheduled as a background task.
3. **DEC-ACCESS:** a runnable check could search the route files for inline `owner_id` or `is_superuser` permission comparisons. It would need to allow the legitimate uses in the list filter, item creation and the share-with-owner check.

The repository is as I found it: every temporary edit is reverted and `git status` is clean. The work log is in `/work/handoff/worklog.md`.
