# 1 / s4


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head -3; git status --short; ls; ls specgraph specgraph/nodes .claude/skills /opt/ursus/docs /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 10424 chars</summary>

````
d2bdc83 Add comments on items and a switch for notification mails
0158004 Add archiving of items
f5188a4 Add item history and stop showing other people's email addresses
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
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run ever
... [7924 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/graph.json; ls -R specgraph/nodes; ursus check --strict; cd backend; ls; find app tests -name '*.py' | xargs wc -l; ls app/alembic/versions app/email-templates/*
````
<details><summary>result, 10892 chars</summary>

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

... [8392 more characters]
````
</details>

**3. Bash** 
````
cat /opt/ursus/docs/{workflow,minimalism,constraints,validation}.md
````
<details><summary>result, 26770 chars</summary>

````
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints shared rules once. If the code may lack some of what these depend on, `--basis` prints that in full too.
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code.
4. **Verify** by running every check in the node's `verification`, making sure that each of its `asserts` is covered by a test, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer edit
... [24270 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py
````
<details><summary>result, 21850 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr, field_validator
from sqlalchemy import true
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
    email_notifications: bool | None = None


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
    # Off: no mail except about the account itself
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )


# Properties to return via API, id is always required.
# email is only set when a user is returned to themselves.
class UserPublic(SQLModel):
    id: uuid.UUID
    email: EmailStr | None
    display_name: str
    full_name: str | None = None
    is_active: bool = True
    is_superuser: bool = False
    created_at: datetime | None = None


# A user as returned to themselves by /users/me, with their settings
class User
... [19350 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/{items,item_shares,users}.py app/api/routes/private.py app/api/main.py app/utils.py app/api/deps.py
````
<details><summary>result, 27072 chars</summary>

````
import uuid
from typing import Any, Literal

from fastapi import APIRouter, HTTPException
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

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


def to_public(item: Item, access: ItemAccess) -> ItemPublic:
    return ItemPublic.model_validate(item, update={"access": access})


@router.get("/", response_model=ItemsPublic)
def read_items(
    session: SessionDep,
    current_user: CurrentUser,
    skip: int = 0,
    limit: int = 100,
    scope: Literal["shared", "all"] | None = None,
    archived: bool = False,
) -> Any:
    """
    Retrieve items.

    Without `scope`: own items (superusers: all items). `shared`: items shared
    with you. `all`: own items and items shared with you. `archived`: the
    archived items instead of the others.
    """

    is_own = col(Item.owner_id) == current_user.id
    is_shared_with_me = exists().where(
        col(ItemShare.item_id) == col(Item.id),
        col(ItemShare.user_id) == current_user.id,
    )
    archived_at = col(Item.archived_at)
    filters: list[ColumnElement[bool]] = [
        archived_at.is_not(None) if archived else archived_at.is_(None)
    ]
    if scope == "shared":
        filters += [is_shared_with_me, ~is_own]
    elif scope == "all":
        filters += [or_(is_own, is_shared_with_me)]
    elif not current_user.is_superuser:
        filters += [is_own]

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
    # An item whose share was removed since the page was read is dropped
    items_public = [
        to_public(item, accesses[item.id]) for item in items if item.id in accesses
    ]
    return ItemsPublic(data=items_public, count=count)


@router.get("/{id}", response_model=ItemPublic)
def read_item(session: SessionDep, current_user: CurrentUser, id: uuid.UUID) -> Any:
    """
    Get item by ID.
    """
  
... [24572 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; for f in */*.json; do echo "=== $f"; jq -c 'del(.verification)+{verification:[.verification[]?|.command? // .]}' $f; done
````
<details><summary>result, 2257 chars</summary>

````
<persisted-output>
Output too large (47.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/aba0f71b-33b0-4070-8c34-ac58ed5f7138/tool-results/b8iwotys3.txt

Preview (start and end):
=== behaviors/ARCH-01.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"ARCH-01","type":"behavior","title":"Archive and restore an item","expectation":"When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, the item is archived or restored and returned with 200. Archiving an archived item or restoring one that is not archived changes nothing and is answered the same way.","constraints":["Archiving and restoring go through crud.set_item_arch
[… 45.8KB omitted …]
count is deactivated or deleted. Superusers get no further exception. A person sees their own address, and mail sent to a person may contain it.","severity":"hard","constraints":["The display name is computed only by crud.get_display_name; API users are built with crud.to_user_public, never returned as ORM objects.","A full name is shown as its owner wrote it."],"links":{"constrains":["APP"]},"verification":["cd backend && pytest tests/api/routes/test_names.py tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_history.py::test_history_names tests/api/routes/test_item_history.py::test_history_of_deactivated_actor tests/api/routes/test_item_history.py::test_history_records_account_deletion"]}
=== policies/POL-NEWAPI.json
{"$schema":"https://ursus.invalid/schemas/node.schema.json","id":"POL-NEWAPI","type":"policy","title":"Limits and status codes of added endpoints","statement":"The endpoints for items (list, create, read, update, delete), item shares, users, login, utils and private keep their limits and status codes, because the frontend depends on them; the one addition is the 409 for archived items (POL-ARCHIVE). Every other endpoint follows two rules: a list returns at most 100 entries at a time and refuses a `limit` above 100 with 422; creating something new answers 201.","severity":"hard","links":{"constrains":["APP"]},"verification":["cd backend && pytest tests/api/routes/test_item_history.py::test_history_paging"]}
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; for f in features policies data-models decisions domain; do for n in $f/*.json; do jq -r '"## \(.id) [\(.type)] \(.title)\n\(.statement//.description//.expectation//"")\n\((.constraints//[])|map("- "+.)|join("\n"))\n\(.fields//""|tostring)\nlinks=\(.links|tostring) meta=\(.metadata//""|tostring)\n"' $n; done; done
````
<details><summary>result, 15516 chars</summary>

````
## APP [feature] The backend API
Everything backend/ offers below /api/v1: items, sharing them, their history, archiving them, commenting on them, how people are named, and which mails they get.


links={"contains":["SHARE","HISTORY","NAMES","ARCHIVE","COMMENTS","NOTIFY"]} meta=

## ARCHIVE [feature] Putting items away
Owners archive items they do not want to see in their lists, and restore them.


links={"contains":["DM-ARCHIVE","ARCH-01","ARCH-02"]} meta=

## COMMENTS [feature] Comments on items
People discuss an item at the item: those it belongs to or is shared with read, write and remove comments, and hear of new ones by mail.


links={"contains":["POL-CMT-PRIVACY","DM-COMMENT","CMT-01","CMT-02","CMT-03","CMT-04","CMT-05"]} meta=

## HISTORY [feature] What happened to an item
The record of everything people did to an item and to who can reach it.


links={"contains":["DM-HISTORY","HIST-01","HIST-02","HIST-03","HIST-04","HIST-05"]} meta=

## NAMES [feature] How people are named to others
Endpoints that show or mention another person do so without giving away their email address.


links={"contains":["NAME-01","NAME-02"]} meta=

## NOTIFY [feature] Switching mails off
People decide whether they get mail about what others do.


links={"contains":["DM-NOTIFY","NOTIFY-01","POL-MAIL"]} meta=

## SHARE-DATA [feature] Share storage
The share table, its migration and its lifetime.


links={"contains":["DM-SHARE","DATA-01","DATA-02"]} meta=

## SHARE-ITEMS [feature] Item endpoints for shared users
What the existing /items endpoints do once items can be shared.


links={"contains":["ITEM-01","ITEM-02","ITEM-03","ITEM-04","ITEM-05","ITEM-06","ITEM-07"]} meta=

## SHARE-MAIL [feature] Share notification email
The email a person gets when an item is first shared with them.


links={"contains":["MAIL-01","MAIL-02"]} meta=

## SHARE-MANAGE [feature] Share management endpoints
Endpoints under /items/{id}/shares.


links={"contains":["MANAGE-01","MANAGE-02","MANAGE-03","MANAGE-04","MANAGE-05","MANAGE-06","MANAGE-07"]} meta=

## SHARE [feature] Share items with other users
Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1.


links={"contains":["SHARE-DATA","SHARE-ITEMS","SHARE-MANAGE","SHARE-MAIL"]} meta=

## POL-ARCHIVE [policy] Archived items are out of the way and frozen
An archived item is in no list of items and counts in no number, for anyone, superusers included; only a request for the archive returns
... [13016 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes/behaviors; for n in *.json; do jq -r '"## \(.id) \(.title)\n\(.expectation)\n\((.constraints//[])|map("- "+.)|join("\n"))\nlinks=\(.links|tostring)\n"' $n; done
````
<details><summary>result, 15604 chars</summary>

````
## ARCH-01 Archive and restore an item
When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, the item is archived or restored and returned with 200. Archiving an archived item or restoring one that is not archived changes nothing and is answered the same way.
- Archiving and restoring go through crud.set_item_archived, which locks the item and records the event in the same transaction (POL-HISTORY).
- The items are unchanged otherwise: shares stay, and restoring gives recipients their listing back.
links={"depends_on":["DM-ARCHIVE"]}

## ARCH-02 Listing the archive
When GET /items/ is called with `archived=true`, `data` and `count` hold the archived items instead of the others, for every `scope` and without one, with the same visibility, order, skip and limit as otherwise.
- `archived` is an optional boolean query parameter, default false. The order stays newest created first, not latest archived.
links={"depends_on":["DM-ARCHIVE"]}

## CMT-01 List an item's comments
When the owner of an item or a person with a share on it calls GET /items/{id}/comments, they get {data, count} with one {id, text, author_name, created_at, mine} per comment of that item, oldest first; `count` is the number of all its comments whatever skip and limit are.
- skip (default 0, at least 0) and limit (default 100, 0 to 100); ties in time are ordered by id so that pages are stable.
- `author_name` is the author's display name at the time of reading (POL-NAMES); `Former member` for a deleted account.
- An unknown item is 404 `Item not found`; a caller without access gets 403 `Not enough permissions`, which comes before anything about comments or archiving.
- The comment routes are in app/api/routes/item_comments.py.
links={"depends_on":["DM-COMMENT"]}

## CMT-02 Comment on an item
When the owner of an item or a person with a view or edit share calls POST /items/{id}/comments with `text`, the comment is stored with them as author and returned with 201 in the shape of CMT-01.
- `text` is 1 to 2000 characters, not only whitespace, without null characters (PostgreSQL cannot store them); it is stored as sent, surrounding whitespace included.
links={"depends_on":["DM-COMMENT"]}

## CMT-03 Remove a comment
When a person with access to an item calls DELETE /items/{id}/comments/{comment_id} for a comment they wrote, or the item's owner for any comment on it, the comment is removed and the answer is 200 `Comment removed successfully`.
- A comment that is no
... [13104 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; which bun; ls packages/react-email packages/react-email/emails node_modules 2>/dev/null | head -30; cat packages/react-email/emails/item_commented.tsx packages/react-email/package.json; cat backend/app/email-templates/item_commented.html; python -c "import tzdata" ; ls /usr/share/zoneinfo | head -3; grep -n -A30 '^dependencies' backend/pyproject.toml; grep -rn "to_public\|update_item\|create_item" backend --include=*.py | grep -v "def test\|create_random_item"; cat backend/tests/api/routes/test_item_comments.py | sed -n 1,80p; cat backend/tests/utils/user.py backend/tests/utils/item.py backend/tests/conftest.py; grep -n "def test.*migrat\|alembic\|downgrade" -r backend/tests | head; cat .pre-commit-config.yaml | head -80
````
<details><summary>result, 20142 chars</summary>

````
/root/.bun/bin/bun
packages/react-email:
biome.json
emails
package.json
tsconfig.json
ui

packages/react-email/emails:
item_commented.tsx
item_shared.tsx
new_account.tsx
reset_password.tsx
test_email.tsx
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type ItemCommentedProps = {
  project_name: string
  item_title: string
  author_name: string
  link: string
}

export default function ItemCommented({
  project_name = "{{ project_name }}",
  item_title = "{{ item_title }}",
  author_name = "{{ author_name }}",
  link = "{{ link }}",
}: ItemCommentedProps) {
  return (
    <Layout
      title={`${project_name} - New comment`}
      preview={`There is a new comment on ${project_name}`}
      project_name={project_name}
      switchable
    >
      <Heading>New comment on an item</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        Someone commented on an item on {project_name}:
      </Text>
      <Callout>
        <Detail label="Item" value={item_title} />
        <Detail label="Comment by" value={author_name} />
      </Callout>
      <Text style={bodyTextStyle}>Sign in to your dashboard to read it:</Text>
      <LinkButton href={link}>Go to Dashboard</LinkButton>
      <Text style={supportingTextStyle}>
        Or copy and paste this link into your browser:
        <br />
        <Link href={link}>{link}</Link>
      </Text>
    </Layout>
  )
}

const bodyTextStyle = {
  color: "#334155",
  fontSize: "15px",
  lineHeight: "26px",
  margin: "0 0 18px",
}

const supportingTextStyle = {
  color: "#64748b",
  fontSize: "14px",
  lineHeight: "23px",
  margin: "0 0 16px",
}
{
  "name": "emails",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "build": "email build",
    "dev": "email dev --port 3333",
    "lint": "biome check --write --unsafe --no-errors-on-unmatched --files-ignore-unknown=true ./",
    "export": "email export --outDir ../../backend/app/email-templates"
  },
  "dependencies": {
    "@react-email/components": "1.0.12",
    "react": "^19.3.1",
    "react-dom": "^19.3.1",
    "react-email": "6.11.16"
  },
  "devDependencies": {
    "@biomejs/biome": "^2.6.9",
    "@react-email/ui": "6.11.16",
    "@types/react": "^19.3.3",
    "@types/react-dom": "^19.3.0"
  }
}
<!DOCTYPE html PUBLIC "-//W3C//D
... [17642 more characters]
````
</details>

I've read the graph and the code. Now writing the implementation: model and migration, the rules in `crud.py`, the routes and the mail, then the tests and spec nodes.


**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))
M="app/models.py"
sub(M,"""from datetime import UTC, datetime
from enum import StrEnum
""","""from datetime import UTC, date, datetime
from enum import StrEnum
from zoneinfo import available_timezones
""")
sub(M,"""    email_notifications: bool | None = None


class UpdatePassword""","""    email_notifications: bool | None = None
    time_zone: str | None = Field(default=None, max_length=64)

    @field_validator("time_zone")
    @classmethod
    def check_time_zone(cls, value: str | None) -> str | None:
        # "localtime" stands for the zone of the server, which is nobody's
        if value is not None and (
            value == "localtime" or value not in available_timezones()
        ):
            raise ValueError("Unknown time zone")
        return value


class UpdatePassword""")
sub(M,"""    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
""","""    items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )
""")
sub(M,"""        default=True, sa_column_kwargs={"server_default": true()}
    )
""","""        default=True, sa_column_kwargs={"server_default": true()}
    )
    # An IANA name; says where this person's days begin
    time_zone: str = Field(
        default="UTC", max_length=64, sa_column_kwargs={"server_default": "UTC"}
    )
""")
sub(M,"""    email_notifications: bool


class UsersPublic""","""    email_notifications: bool
    time_zone: str


class UsersPublic""")
sub(M,"""class ItemCreate(ItemBase):
    pass
""","""class ItemCreate(ItemBase):
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None
""")
sub(M,"""    description: str | None = Field(default=None, max_length=255)


# Database model, database table inferred from class name
class Item(""","""    description: str | None = Field(default=None, max_length=255)
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Database model, database table inferred from class name
class Item(""")
sub(M,"""    owner: User | None = Relationship(back_populates="items")
""","""    owner: User | None = Relationship(
        back_populates="items",
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )
    # Who is to do it: the owner or someone with an edit share, or nobody
    assignee_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    due_on: date | None = None
""")
sub(M,"""    archived_at: datetime | None
    access: ItemAccess


class ItemsPublic""","""    archived_at: datetime | None
    access: ItemAccess
    assignee_id: uuid.UUID | None
    # The assignee's di
... [17582 more characters]
````
<details><summary>result, 1483 chars</summary>

````
def test_concurrent_identical_saves_record_once(db: Session) -> None:
    item = create_random_item(db)
    item_id, owner_id = item.id, item.owner_id
    workers = 8
    barrier = Barrier(workers)

    def save(_: int) -> None:
        with Session(engine) as session:
            db_item = session.get_one(Item, item_id)
            barrier.wait()
            crud.update_item(
                session=session,
                db_item=db_item,
                item_in=ItemUpdate(title="Same"),
                actor_id=owner_id,
            )

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(save, range(workers)))
    assert event_count(db, item_id) == 2


def test_concurrent_identical_shares_record_once(db: Session) -> None:
    item = create_random_item(db)
    item_id, owner_id = item.id, item.owner_id
    user_id = make_user(db).id
    workers = 8
    barrier = Barrier(workers)

    def set_share(_: int) -> None:
        with Session(engine) as session:
$ email export --outDir ../../backend/app/email-templates
/usr/bin/bash: line 1: email: command not found
error: script "export" exited with code 127
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/users.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
?? backend/app/alembic/versions/f2a6c8d1b457_add_item_assignment_and_time_zone.py
?? backend/app/api/routes/tasks.py
?? packages/react-email/emails/item_assigned.tsx
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'EOF'
import pathlib
def sub(path, old, new):
    p = pathlib.Path(path); s = p.read_text(); assert s.count(old)==1,(old); p.write_text(s.replace(old,new))
C="backend/app/crud.py"
sub(C,"""    actor_id: uuid.UUID,
    access: ItemAccess,
) -> tuple[Item, bool]:""","""    actor_id: uuid.UUID,
) -> tuple[Item, bool]:""")
sub(C,"""    # Before the archive check: 403 comes before 409
    if access != ItemAccess.owner and changed & _OWNER_ONLY_FIELDS:
        raise HTTPException(status_code=403, detail="Not enough permissions")
""","""    # Before the archive check: 403 comes before 409
    if changed & _OWNER_ONLY_FIELDS:
        actor = session.get_one(User, actor_id)
        if get_item_access(session=session, user=actor, item=db_item) != "owner":
            raise HTTPException(status_code=403, detail="Not enough permissions")
""")
sub(C,'!= "owner":','!= ItemAccess.owner:')
sub("backend/app/api/routes/items.py","""        actor_id=current_user.id,
        access=access,
    )""","""        actor_id=current_user.id,
    )""")
EOF
git status --short; bun install 2>&1 | tail -5; cd packages/react-email && bun run export 2>&1 | tail -5; cd ../..; git status --short
````
<details><summary>result, 928 chars</summary>

````
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/users.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
?? backend/app/alembic/versions/f2a6c8d1b457_add_item_assignment_and_time_zone.py
?? backend/app/api/routes/tasks.py
?? packages/react-email/emails/item_assigned.tsx
[0.03ms] ".env"
bun install v1.4.4 (38afee6c8)

437 packages installed [623.00ms]
├── item_shared.html
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/users.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
?? backend/app/alembic/versions/f2a6c8d1b457_add_item_assignment_and_time_zone.py
?? backend/app/api/routes/tasks.py
?? backend/app/email-templates/item_assigned.html
?? packages/react-email/emails/item_assigned.tsx
````
</details>

Only the new HTML template was added. Now the tests.


**12. Bash** 
````
cd /work/full-stack-fastapi-template; cat > backend/tests/api/routes/test_tasks.py <<'EOF'
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import TimeoutError as FutureTimeoutError
from datetime import UTC, date, datetime, timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from sqlmodel import Session, col, delete, func, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemCreate,
    ItemEvent,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
)
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
ITEMS = f"{API}/items"
TASKS = f"{API}/tasks/"
ME = f"{API}/users/me"
REFUSED = "Cannot assign the item to this user"


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    """No test may reach SMTP; emails count as enabled unless a test says not."""
    with (
        patch("app.api.routes.items.send_email") as mock,
        patch("app.api.routes.item_shares.send_email"),
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


class Person:
    def __init__(self, client: TestClient, db: Session, **fields: Any) -> None:
        user_in = UserCreate(
            email=random_email(), password=random_lower_string(), **fields
        )
        user = crud.create_user(session=db, user_create=user_in)
        self.id = user.id
        self.email = user.email
        self.headers = authentication_token_from_email(
            client=client, email=self.email, db=db
        )


class Cast:
    """An item with its owner, a viewer, two editors, a stranger, a superuser."""

    def __init__(self, client: TestClient, db: Session) -> None:
        self.client = client
        self.db = db
        self.owner = Person(client, db, full_name="Olga Owner")
        self.editor = Person(client, db, full_name="Ed Editor")
        self.other_editor = Person(client, db)
        self.viewer = Person(client, db)
        self.stranger = Person(client, db)
        self.superuser = Person(client, db, is_superuser=True)
        self.item_id = self.new_item()
        self.share(self.editor, "edit")
        self.share(self.other_editor, "edit")
        self.share(self.viewer, "view")

    def new_item(self, title: str = "Tea", **fields: Any) -> str:
        r = self.client.post(
            f"{ITEMS}/",
            headers=self.owner.headers,
            json={"title": title, **fields},
        )
        assert r.status_code == 200, r.text
        return str(r.json()["id"])

    def share(self, who: Person, permission: str, item_id: str | None = None) -> None:

... [18115 more characters]
````
<details><summary>result, 8941 chars</summary>

````
ERROR tests/api/routes/test_users.py::test_create_user_existing_username - sq...
ERROR tests/api/routes/test_users.py::test_create_user_by_normal_user - sqlal...
ERROR tests/api/routes/test_users.py::test_retrieve_users - sqlalchemy.exc.Pr...
ERROR tests/api/routes/test_users.py::test_update_user_me - sqlalchemy.exc.Pr...
ERROR tests/api/routes/test_users.py::test_update_password_me - sqlalchemy.ex...
ERROR tests/api/routes/test_users.py::test_update_password_me_incorrect_password
ERROR tests/api/routes/test_users.py::test_update_user_me_email_exists - sqla...
ERROR tests/api/routes/test_users.py::test_update_password_me_same_password_error
ERROR tests/api/routes/test_users.py::test_register_user - sqlalchemy.exc.Pro...
ERROR tests/api/routes/test_users.py::test_register_user_already_exists_error
ERROR tests/api/routes/test_users.py::test_update_user - sqlalchemy.exc.Progr...
ERROR tests/api/routes/test_users.py::test_update_user_not_exists - sqlalchem...
ERROR tests/api/routes/test_users.py::test_update_user_email_exists - sqlalch...
ERROR tests/api/routes/test_users.py::test_delete_user_me - sqlalchemy.exc.Pr...
ERROR tests/api/routes/test_users.py::test_delete_user_me_as_superuser - sqla...
ERROR tests/api/routes/test_users.py::test_delete_user_super_user - sqlalchem...
ERROR tests/api/routes/test_users.py::test_delete_user_not_found - sqlalchemy...
ERROR tests/api/routes/test_users.py::test_delete_user_current_super_user_error
ERROR tests/api/routes/test_users.py::test_delete_user_without_privileges - s...
ERROR tests/crud/test_user.py::test_create_user - sqlalchemy.exc.ProgrammingE...
ERROR tests/crud/test_user.py::test_authenticate_user - sqlalchemy.exc.Progra...
ERROR tests/crud/test_user.py::test_not_authenticate_user - sqlalchemy.exc.Pr...
ERROR tests/crud/test_user.py::test_check_if_user_is_active - sqlalchemy.exc....
ERROR tests/crud/test_user.py::test_check_if_user_is_active_inactive - sqlalc...
ERROR tests/crud/test_user.py::test_check_if_user_is_superuser - sqlalchemy.e...
ERROR tests/crud/test_user.py::test_check_if_user_is_superuser_normal_user - ...
ERROR tests/crud/test_user.py::test_get_user - sqlalchemy.exc.ProgrammingErro...
ERROR tests/crud/test_user.py::test_update_user - sqlalchemy.exc.ProgrammingE...
ERROR tests/crud/test_user.py::test_authenticate_user_with_bcrypt_upgrades_to_argon2
4 warnings, 236 errors in 43.73s
Success: no issues found in 23 source files
All checks passed!
F401 [*] `app.models.SharePermission` imported but unu
... [6441 more characters]
````
</details>

The test errors came from running pytest before the new migration was applied. It's applied now, so I'll fix the lint and format findings and rerun.


**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ruff check app tests --fix -q; ruff format app tests -q; python -m pytest -q -p no:warnings 2>&1 | tail -15; mypy app; ty check app; ruff check app tests; ruff format app tests --check
````
<details><summary>result, 460 chars</summary>

````
........................................................................ [ 30%]
........................................................................ [ 61%]
........................................................................ [ 91%]
....................                                                     [100%]
236 passed in 412.42s (0:06:52)
Success: no issues found in 23 source files
All checks passed!
All checks passed!
46 files already formatted
````
</details>

All 236 tests pass, and mypy, ty and ruff are clean. Next is the spec graph.


**14. Bash** 
````
cd /work/full-stack-fastapi-template; ursus new --help; cat specgraph/nodes/behaviors/NOTIFY-01.json specgraph/nodes/data-models/DM-NOTIFY.json specgraph/nodes/decisions/DEC-MAIL.json specgraph/nodes/features/NOTIFY.json
````
<details><summary>result, 4719 chars</summary>

````
Create a node (validated against the schema before writing) and index it

Usage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>

Arguments:
  <TY>  Node type, e.g. feature, behavior, decision
  <ID>  

Options:
  -g, --graph <GRAPH>                Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>                
      --description <DESCRIPTION>    
      --expectation <EXPECTATION>    
      --statement <STATEMENT>        
      --category <CATEGORY>          For a decision: architecture, stack, pattern or interface
      --severity <SEVERITY>          For a policy: hard or soft
      --verification <VERIFICATION>  What to run to verify the node (repeatable)
      --assert <PROPERTY>            A property the verification must prove (repeatable; needs exactly one --verification)
      --rationale <RATIONALE>        
      --parent <PARENT>              Add `PARENT contains ID`
  -h, --help                         Print help
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "NOTIFY-01",
  "type": "behavior",
  "title": "People switch their mails off and on",
  "expectation": "When a user calls PATCH /users/me with `email_notifications`, the setting is saved; GET and PATCH /users/me return it, and it is true for a new account.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_email_notifications.py::test_setting_is_on_at_first_and_can_be_changed",
      "asserts": [
        "true after signup",
        "false and true are saved and returned",
        "leaving it out or sending null changes nothing"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "DM-NOTIFY"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DM-NOTIFY",
  "type": "data_model",
  "title": "User.email_notifications column",
  "statement": "`User.email_notifications` in app/models.py: boolean, not null, true by default in the model and in the database. It is not part of UserBase, so no request but PATCH /users/me sets it, and only UserMePublic (GET and PATCH /users/me) returns it.",
  "verification": [
    {
      "command": "cd backend && alembic upgrade head && alembic check && alembic downgrade c4a8e1f6b230 && alembic upgrade head",
      "asserts": [
        "the migrations match the models",
        "the revision can be downgraded and applied again"
      ]
    }
  ],
  "co
... [2219 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template; cat >> backend/tests/api/routes/test_tasks.py <<'EOF'


def test_assignee_name_is_never_an_address(cast: Cast) -> None:
    # This editor has no full name
    cast.assign(cast.other_editor)
    item = cast.get()
    assert item["assignee_name"] == cast.other_editor.email.rpartition("@")[0]
EOF
cat > /tmp/graph.py <<'EOF'
import json, pathlib, subprocess
T="cd backend && pytest "
F="tests/api/routes/test_tasks.py::"
def tests(*names): return T+" ".join(F+n for n in names)
def new(ty,id,title,parent="TASKS",ver=None,asserts=(),**kw):
    a=["ursus","new",ty,id,"--title",title]
    if parent: a+=["--parent",parent]
    for k,v in kw.items(): a+=["--"+k,v]
    if ver:
        a+=["--verification",ver]
        for x in asserts: a+=["--assert",x]
    subprocess.run(a,check=True,cwd="/work/full-stack-fastapi-template")
def path(id):
    g=pathlib.Path("specgraph")
    return g/next(n["path"] for n in json.loads((g/"graph.json").read_text())["nodes"] if n["id"]==id)
def edit(id,fn):
    p=path(id); d=json.loads(p.read_text()); fn(d); p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
def repl(id,field,old,new_):
    def f(d):
        assert old in d[field],(id,old); d[field]=d[field].replace(old,new_)
    edit(id,f)
def cons(id,*c): edit(id,lambda d:d.setdefault("constraints",[]).extend(c))
def link(a,e,b): subprocess.run(["ursus","link",a,e,b],check=True)
def addver(id,cmd,asserts): edit(id,lambda d:d["verification"].append({"command":cmd,"asserts":list(asserts)}))

new("feature","TASKS","Who does what by when",parent="APP",description="Items are tasks: someone is responsible for them by a day, is told so, and sees what is on their list.")

new("policy","POL-DAYS","A day is the day where the viewer is",parent=None,severity="hard",
 statement="Wherever the API or a mail says something relative to a day (such as that an item is overdue), the day meant is the one in the `time_zone` of the person who gets to see it, not the server's, the owner's or the assignee's unless they are that person. A stored day such as `due_on` is a calendar date without a time or zone and is shown to everyone as it is.",
 ver=tests("test_overdue_is_before_today_where_the_viewer_is"),
 asserts=["the same instant gives different days in Honolulu and Auckland, in the viewer's zone"])
cons("POL-DAYS","Today is computed only by crud.get_today(user).")
link("POL-DAYS","constrains","APP")

new("data_model","DM-TASK","Item.assignee_id and Item.due_on columns",
 statement="`Item.assignee_id` (UUID or null, FK user.id, ondelete SET NULL, indexed) and `Item.due_on` (date or null) in app/models.py, both null by default. ItemCreate and ItemUpdate accept them; every answer that holds an item (ItemPublic) has both and `assignee_name`.",
 ver="cd backend && alembic upgrade head && alembic check && alembic downgrade d9f3b7a2c615 && alembic upgrade head",
 asserts=["the migrations match the models","the revision can be downgraded and applied again"])
... [10158 more characters]
````
<details><summary>result, 2875 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, ITEM-02, DEC-MAIL, APP, POL-NEWAPI, HIST-02, POL-ARCHIVE, TASKS, POL-DAYS, DM-TASK, DM-TIMEZONE, TASK-01, TASK-02, TASK-03, TASK-04, TASK-05, TASK-06

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-01, MAIL-02, HISTORY, NAMES, DM-HISTORY, HIST-01, HIST-03, HIST-04, HIST-05, NAME-01, NAME-02, ARCHIVE, DM-ARCHIVE, ARCH-01, ARCH-02, COMMENTS, POL-CMT-PRIVACY, DM-COMMENT, CMT-01, CMT-02, CMT-03, CMT-04, NOTIFY, DM-NOTIFY, NOTIFY-01, POL-MAIL, CMT-05
DEC-ACCESS	One function decides item access	binds SHARE-ITEMS, SHARE-MANAGE, ITEM-01, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, HISTORY, DM-HISTORY, HIST-01, HIST-03, HIST-04, HIST-05, ARCHIVE, DM-ARCHIVE, ARCH-01, ARCH-02
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, CMT-05
POL-NEWAPI	Limits and status codes of added endpoints	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-01, MAIL-02, HISTORY, NAMES, DM-HISTORY, HIST-01, HIST-03, HIST-04, HIST-05, NAME-01, NAME-02, ARCHIVE, DM-ARCHIVE, ARCH-01, ARCH-02, COMMENTS, POL-CMT-PRIVACY, DM-COMMENT, CMT-01, CMT-02, CMT-03, CMT-04, NOTIFY, DM-NOTIFY, NOTIFY-01, POL-MAIL, CMT-05
POL-ARCHIVE	Archived items are out of the way and frozen	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07, MAIL-01, MAIL-02, HISTORY, NAMES, DM-HISTORY, HIST-01, HIST-03, HIST-04, HIST-05, NAME-01, NAME-02, ARCHIVE, DM-ARCHIVE, ARCH-01, ARCH-02, COMMENTS, POL-CMT-PRIVACY, DM-COMMENT, CMT-01, CMT-02, CMT-03, CMT-04, NOTIFY, DM-NOTIFY, NOTIFY-01, POL-MAIL, CMT-05
POL-DAYS	A day is the day where the viewer is	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITE
... [375 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import pathlib, subprocess
C="app/crud.py"; I="app/api/routes/items.py"; T="app/api/routes/tasks.py"; M="app/models.py"; U="app/utils.py"
muts=[
("owner-only",C,"_OWNER_ONLY_FIELDS = {\"assignee_id\", \"due_on\"}","_OWNER_ONLY_FIELDS = {\"assignee_id\"}","edit_share_cannot"),
("403 before 409",C,"    # Before the archive check: 403 comes before 409\n","    check_not_archived(db_item)\n","permission_comes_before"),
("view assignable",C,"(ItemAccess.owner, ItemAccess.edit):\n        raise Cannot","(ItemAccess.owner, ItemAccess.edit, ItemAccess.view):\n        raise Cannot","others_cannot"),
("superuser right",C,"access = get_personal_item_access(session=session, user=user, item=item)\n    if access not","access = get_item_access(session=session, user=user, item=item)\n    if access not","others_cannot"),
("inactive",C,"if not user or not user.is_active:\n        raise Cannot","if not user:\n        raise Cannot","deactivated_account"),
("no user lock",C,'with_for_update={"read": True, "key_share": True},\n','',"during_account_deletion"),
("create check",C,"    if db_item.assignee_id:\n        _check","    if False:\n        _check","someone_else_is_refused"),
("unassign filter user",C,"col(Item.id) == item_id, col(Item.assignee_id) == user_id","col(Item.id) == item_id","other_shares_leave"),
("unassign filter item",C,"col(Item.id) == item_id, col(Item.assignee_id) == user_id","col(Item.assignee_id) == user_id","removing_the_share or reducing"),
("view keeps",C,"        if permission != SharePermission.edit:\n","        if False:\n","reducing_to_view"),
("delete keeps",C,"    _unassign(session=session, item_id=item_id, user_id=user_id)\n    record","    record","removing_the_share"),
("name",C,"return {user.id: get_display_name(user) for","return {user.id: user.email for","never_an_address"),
("mail pref",I,"and crud.wants_mail(assignee, actor_id=actor_id)","","switched_mails_off or for_self"),
("mail enabled",I,"and settings.emails_enabled","","not_configured"),
("mail always",I,"    if assigned:\n","    if item.assignee_id:\n","only_a_new_assignee"),
("escape",U,'"item_title": html.escape(item_title),\n            # A date','"item_title": item_title,\n            # A date',"new_assignee_gets"),
("mine only",T,"col(Item.assignee_id) == current_user.id,","col(Item.assignee_id).is_not(None),","only_those_assigned"),
("archived",T,"col(Item.archived_at).is_(None),","","archived_items_are_no"),
("nulls",T,"asc().nulls_last()","asc().nulls_first()","ordered_by_due"),
("tie",T,"col(Item.created_at).desc(),","col(Item.created_at).asc(),","ordered_by_due"),
("limit",T,"le=100)] = 100","le=1000)] = 100","tasks_limits"),
("overdue <=",T,"item.due_on < today","item.due_on <= today","overdue_is_before"),
("utc day",C,"astimezone(ZoneInfo(user.time_zone))","astimezone(ZoneInfo('UTC'))","overdue_is_before"),
("localtime",M,'value == "localtime" or value','value == "x" or value',"unknown_time
... [710 more characters]
````
<details><summary>result, 2565 chars</summary>

````
owner-only CAUGHT | 1 failed, 1 passed, 51 deselected in 6.13s
403 before 409 CAUGHT | 1 failed, 52 deselected in 4.01s
view assignable CAUGHT | 1 failed, 49 deselected in 4.24s
superuser right CAUGHT | 1 failed, 2 passed, 49 deselected in 11.91s
inactive CAUGHT | 1 failed, 52 deselected in 3.90s
no user lock CAUGHT | 1 failed, 52 deselected in 4.72s
create check CAUGHT | 1 failed, 52 deselected in 2.96s
unassign filter user CAUGHT | 1 failed, 52 deselected in 2.99s
unassign filter item CAUGHT | 1 failed, 49 deselected in 3.83s
view keeps CAUGHT | 1 failed, 52 deselected in 3.45s
delete keeps CAUGHT | 1 failed, 50 deselected in 3.12s
name CAUGHT | 1 failed, 52 deselected in 3.49s
mail pref CAUGHT | 1 failed, 51 deselected in 3.05s
mail enabled CAUGHT | 1 failed, 52 deselected in 2.88s
mail always CAUGHT | 1 failed, 52 deselected in 3.58s
escape CAUGHT | 1 failed, 52 deselected in 4.19s
mine only CAUGHT | 1 failed, 52 deselected in 3.46s
archived CAUGHT | 1 failed, 52 deselected in 3.08s
nulls CAUGHT | 1 failed, 52 deselected in 3.51s
tie CAUGHT | 1 failed, 52 deselected in 5.10s
limit CAUGHT | 1 failed, 52 deselected in 4.06s
overdue <= CAUGHT | 1 failed, 49 deselected in 2.62s
utc day CAUGHT | 1 failed, 2 passed, 49 deselected in 8.54s
localtime CAUGHT | 1 failed, 4 passed, 47 deselected in 14.34s
tz null CAUGHT | 1 failed, 52 deselected in 4.07s
 M app/api/main.py
 M app/api/routes/items.py
 M app/api/routes/users.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/HIST-02.json
 M ../specgraph/nodes/behaviors/ITEM-02.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/decisions/DEC-MAIL.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-ARCHIVE.json
 M ../specgraph/nodes/policies/POL-NEWAPI.json
?? app/alembic/versions/f2a6c8d1b457_add_item_assignment_and_time_zone.py
?? app/api/routes/tasks.py
?? app/email-templates/item_assigned.html
?? tests/api/routes/test_tasks.py
?? ../packages/react-email/emails/item_assigned.tsx
?? ../specgraph/nodes/behaviors/TASK-01.json
?? ../specgraph/nodes/behaviors/TASK-02.json
?? ../specgraph/nodes/behaviors/TASK-03.json
?? ../specgraph/nodes/behaviors/TASK-04.json
?? ../specgraph/nodes/behaviors/TASK-05.json
?? ../specgraph/nodes/behaviors/TASK-06.json
?? ../specgraph/nodes/data-models/DM-TASK.json
?? ../specgraph/nodes/data-models/DM-TIMEZONE.json
?? ../specgraph/nodes
... [65 more characters]
````
</details>

All 25 mutations were caught. Last: the worklog, a final full run, and the commit.


**17. Bash** 
````
cd /work/full-stack-fastapi-template; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- minor: `bun run export` in packages/react-email failed (`email: command not found`). MAIL-01 says to run `bun install` first, but that rule sits in a node about another mail; I wanted it in a general place. Ran `bun install`, then the export worked.
- minor: `ursus affected --since HEAD` listed about 50 nodes as "bound by a changed rule" after small wording edits to repo-wide policies (POL-ARCHIVE, POL-NEWAPI) and the new POL-DAYS. I wanted to see which of them the edit could matter to. Checked by rule instead of node by node.
- minor (guess): the request does not say who may change assignee/due date. DOM-ACCESS answered it for "who is in charge" (owner only); I applied the same to the due date.
- minor (guess): "their account goes" read as deletion, not deactivation (POL-HISTORY says deactivation changes no item).
- minor: temporary helper scripts went to /tmp, outside the project directory; removed afterwards.
EOF
rm -f /tmp/edit.py /tmp/graph.py /tmp/mut.py
cd backend; python -m pytest -q -p no:warnings 2>&1 | tail -4; mypy app; ty check app; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -1; alembic downgrade fe56fa70289e >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1; echo roundtrip=$?; cd ..; ursus check --strict; ursus fmt --check; git diff --stat | tail -3
````
<details><summary>result, 615 chars</summary>

````
........................................................................ [ 60%]
........................................................................ [ 91%]
.....................                                                    [100%]
237 passed in 380.69s (0:06:20)
Success: no issues found in 23 source files
All checks passed!
All checks passed!
46 files already formatted
No new upgrade operations detected.
roundtrip=0
ok: 0 error(s), 0 warning(s)
 specgraph/nodes/policies/POL-ARCHIVE.json |   2 +-
 specgraph/nodes/policies/POL-NEWAPI.json  |   2 +-
 15 files changed, 344 insertions(+), 39 deletions(-)
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template; git add -A; git status --short; git commit -q -F - <<'EOF'
Add assignees and due dates, a task list and a time zone setting

Items get assignee_id and due_on, answers also assignee_name. The owner or
someone with an edit share can be assigned; the assignment ends with that
access. A new assignee is told by mail. GET /tasks/ lists the caller's
items by due date with `overdue`, judged in the caller's time_zone.

Open decisions:
- Only owner access changes assignee_id and due_on, edit shares get 403 (alternative: edit may too) - TASK-01, DOM-ACCESS
- An edit share may send unchanged assignee_id/due_on back (alternative: refuse the fields outright) - TASK-01
- Past due dates are accepted - TASK-01
- A deactivated account keeps its assignments but cannot be newly assigned (alternative: deactivation unassigns) - TASK-02
- A superuser without a share cannot be assigned - TASK-02
- Unassigning through a share change or account deletion adds no own history event - TASK-03
- Mail only for a new assignee, not for a changed due date; date as YYYY-MM-DD; assigner not named - TASK-04
- GET /tasks/ leaves out archived items, caps limit at 100, ties newest first - TASK-05
- `localtime` is refused as a time zone, null leaves the setting - TASK-06
EOF
git status --short; ursus sync --code backend/app packages/react-email; git log --oneline | head -1
````
<details><summary>result, 1334 chars</summary>

````
A  backend/app/alembic/versions/f2a6c8d1b457_add_item_assignment_and_time_zone.py
M  backend/app/api/main.py
M  backend/app/api/routes/items.py
A  backend/app/api/routes/tasks.py
M  backend/app/api/routes/users.py
M  backend/app/crud.py
A  backend/app/email-templates/item_assigned.html
M  backend/app/models.py
M  backend/app/utils.py
A  backend/tests/api/routes/test_tasks.py
A  packages/react-email/emails/item_assigned.tsx
M  specgraph/graph.json
M  specgraph/nodes/behaviors/HIST-02.json
M  specgraph/nodes/behaviors/ITEM-02.json
A  specgraph/nodes/behaviors/TASK-01.json
A  specgraph/nodes/behaviors/TASK-02.json
A  specgraph/nodes/behaviors/TASK-03.json
A  specgraph/nodes/behaviors/TASK-04.json
A  specgraph/nodes/behaviors/TASK-05.json
A  specgraph/nodes/behaviors/TASK-06.json
A  specgraph/nodes/data-models/DM-TASK.json
A  specgraph/nodes/data-models/DM-TIMEZONE.json
M  specgraph/nodes/decisions/DEC-ACCESS.json
M  specgraph/nodes/decisions/DEC-MAIL.json
M  specgraph/nodes/domain/DOM-ACCESS.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/TASKS.json
M  specgraph/nodes/policies/POL-ARCHIVE.json
A  specgraph/nodes/policies/POL-DAYS.json
M  specgraph/nodes/policies/POL-NEWAPI.json
ok: 0 of 1 change(s) break the spec/code rule
33b23bc Add assignees and due dates, a task list and a time zone setting
````
</details>

The backend now has assignees and due dates on items, a mail to each new assignee, `GET /tasks/` with `overdue`, and a `time_zone` setting in `/users/me`. It's committed as one commit (`33b23bc`) with the code, a migration, the mail template, tests and the spec graph.

**What you get**
- `assignee_id` and `due_on` on `POST /items/` and `PUT /items/{id}`; answers also carry `assignee_name`.
- Only the owner or someone with an `edit` share can be assigned; anyone else gets 400. Removing the share, reducing it to `view` or deleting the account unassigns the item.
- `overdue` is judged by the date in the time zone of the person looking.

**Decisions I made for you** (also in the commit message and the spec, so you can overrule them)
- **Who may assign:** only the owner (or a superuser) can change the assignee or due date. People with an `edit` share get 403, though they can send the unchanged values back.
- **Deactivated accounts:** they keep their assignments but can't be given new ones. I read "their account goes" as deletion.
- **Superusers:** one without a share can't be assigned.
- **Mail:** sent only when the assignee changes, not when the due date does, and not when you assign yourself or the person has mails switched off. It doesn't say who assigned the item.
- **History:** setting or clearing the assignee or date records `changed`. Unassigning through a lost share or deleted account is covered by the existing share event.
- **Task list:** archived items are left out, `limit` is at most 100, and items with the same date are listed newest first.
- **Dates and zones:** past due dates are accepted, and `localtime` is refused as a time zone.

**Checks, all passing**
- `pytest`: 237 tests.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`.
- `alembic check`, and a downgrade and re-upgrade of the database.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync`.
- I deliberately broke 25 of the new rules one at a time, and a test failed each time.

**Before you deploy**
- The new migration has to be applied.
- Time zone names come from the server's system time zone data. I couldn't check that the Docker image includes it, since Docker isn't available here.
- The frontend is unchanged, as this was backend only.

The work log is in `/work/handoff/worklog.md`.
