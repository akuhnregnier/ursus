# 1 / s4


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head; git status --short; ls -a . backend specgraph .claude/skills /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 13820 chars</summary>

````
1cf60a1 Add comments on items and a switch for notification mails
44dcdff Add archiving and restoring of items
6c35f48 Add item history and stop showing other people's email addresses
24a5362 Initial commit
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
node_modules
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

backend:
.
..
.dockerignore
.gitignore
.mypy_cache
.pytest_cache
.ruff_cache
Dockerfile
README.md
alembic.ini
app
pyproject.toml
scripts
tests

specgraph:
.
..
graph.json
nodes
---
name: ursus-implement
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context.** `ursus context ID...` with all nodes of the task in one call, those you just wrote included. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - Do not read the node files instead: they do not show which rules reach a node. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it fro
... [11320 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus --help; ls /opt/ursus/docs; cat specgraph/graph.json | head -c 9000; ls specgraph/nodes
````
<details><summary>result, 9165 chars</summary>

````
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      What a node says, and its neighbours (links out and in). `--json` has all its fields
  search    Nodes that contain every TERM (case-insensitive substring) in id, title, text, constraints, verification or metadata. Prints `ID<TAB>title`. Quote a phrase
  init      Start a graph in specgraph/ (under `-g`, default the current directory) with its first feature, which becomes the graph's root: the product, or the part of it that the graph describes
  context   What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once
  affected  What to revisit after a change to one or more nodes: nodes they constrain (direct, inherited, layer), decisions they propagate, what implements them, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  root      Make a feature the graph's root: the product, so that a rule on it binds everything it contains. Names the features and behaviors it does not contain
  remove    Delete a node and its place in groups. Refuses while other nodes link to it
  rename    Give a node another id, in its file, the index and every link and pin
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: redundant depends_on, near-duplicates, stale pins, nodes outside the root feature; then the root and unconnected islands
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
  -V, --version        Print version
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
{
  "specgraphVersion": "1.0.0",
... [6665 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline
````
<details><summary>result, 13171 chars</summary>

````
# Nodes

PRODUCT [feature]: The product
  ARCHIVE [feature]: Put items away
    ARCH-01 [behavior]: Owner archives and restores an item
    ARCH-02 [behavior]: Lists leave out archived items unless the archive is asked for
    ARCH-03 [behavior]: Items that exist already are not archived
    DM-ARCHIVE [data_model]: Item.archived_at
  COMMENTS [feature]: Comments on items
    COMM-01 [behavior]: List an item's comments
    COMM-02 [behavior]: Comment on an item
    COMM-03 [behavior]: Delete a comment
    COMM-04 [behavior]: A comment mails the people concerned
    DM-COMMENT [data_model]: ItemComment table
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Items that exist already start with an empty history
  MAIL-SETTINGS [feature]: Which mails people get
    PREF-01 [behavior]: email_notifications in /users/me
  NAMES [feature]: How people are shown to each other
    NAMES-01 [behavior]: User responses hide other people's addresses
    NAMES-02 [behavior]: Password mail and its preview use the name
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
      MANAGE-06 [behavior]: Recipien
... [10671 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; find app tests -name '*.py' -not -path '*/alembic/versions/*' | xargs wc -l; ls app/alembic/versions app/email-templates/*; cat pyproject.toml scripts/lint.sh
````
<details><summary>result, 4031 chars</summary>

````
   388 app/crud.py
    69 app/api/deps.py
   131 app/api/routes/login.py
   234 app/api/routes/users.py
   163 app/api/routes/item_shares.py
    41 app/api/routes/utils.py
     0 app/api/routes/__init__.py
   164 app/api/routes/item_comments.py
   220 app/api/routes/items.py
    39 app/api/routes/private.py
    24 app/api/main.py
     0 app/api/__init__.py
    23 app/initial_data.py
    86 app/alembic/env.py
    36 app/main.py
   168 app/utils.py
     0 app/__init__.py
    91 app/core/config.py
     0 app/core/__init__.py
    33 app/core/db.py
    36 app/core/security.py
   280 app/models.py
    26 tests/api/routes/test_private.py
   191 tests/api/routes/test_login.py
   525 tests/api/routes/test_item_archive.py
   200 tests/api/routes/test_mail_settings.py
   517 tests/api/routes/test_item_shares.py
   523 tests/api/routes/test_users.py
   492 tests/api/routes/test_item_comments.py
   286 tests/api/routes/test_item_history.py
   160 tests/api/routes/test_names.py
     0 tests/api/routes/__init__.py
   388 tests/api/routes/test_items_sharing.py
   164 tests/api/routes/test_items.py
    57 tests/api/test_api_rules.py
     0 tests/api/__init__.py
     0 tests/scripts/__init__.py
    26 tests/utils/utils.py
    49 tests/utils/user.py
     0 tests/utils/__init__.py
    16 tests/utils/item.py
   130 tests/crud/test_user.py
     0 tests/crud/__init__.py
     0 tests/__init__.py
    42 tests/conftest.py
  6018 total
app/email-templates/item_commented.html
app/email-templates/item_shared.html
app/email-templates/new_account.html
app/email-templates/reset_password.html
app/email-templates/test_email.html

app/alembic/versions:
1a31ce608336_add_cascade_delete_relationships.py
570985b5f858_add_item_archived_at.py
9c0a54914c78_add_max_length_for_string_varchar_.py
ad3edd7f36d6_add_item_comments_and_email_.py
c7da77eb8a43_add_itemshare_table.py
d2a23ac48503_add_itemevent_table.py
d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
e2412789c190_initialize_models.py
fe56fa70289e_add_created_at_to_user_and_item.py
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
    "pydantic-settings<3.0
... [1531 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat models.py crud.py
````
<details><summary>result, 19919 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr, field_validator
from sqlalchemy import true
from sqlmodel import DateTime, Field, Relationship, SQLModel, String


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
    # Leaving it out changes nothing (exclude_unset); null is refused
    email_notifications: bool = True


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    # Not in UserBase: only the person changes it, through PATCH /users/me
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)


def display_name(user: User | None) -> str:
    """
    What other people see instead of an email address.

    None stands for a deleted account.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.rsplit("@", 1)[0]


# Properties to re
... [17419 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/items.py api/routes/item_shares.py api/routes/users.py api/routes/private.py api/main.py utils.py
````
<details><summary>result, 27287 chars</summary>

````
import uuid
from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, check_not_archived
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
    ItemEventPublic,
    ItemHistoryPublic,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
    display_name,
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
    with you. `all`: own items and items shared with you.
    Archived items are left out; `archived=true` returns only those instead.
    """

    is_own = col(Item.owner_id) == current_user.id
    is_shared_with_me = exists().where(
        col(ItemShare.item_id) == col(Item.id),
        col(ItemShare.user_id) == current_user.id,
    )
    is_archived = col(Item.archived_at).is_not(None)
    filters: list[ColumnElement[bool]] = [is_archived if archived else ~is_archived]
    if scope == "shared":
        filters += [is_shared_with_me, ~is_own]
    elif scope == "all":
        filters.append(or_(is_own, is_shared_with_me))
    elif not current_user.is_superuser:
        filters.append(is_own)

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


@router.get("/{id}", response_model=It
... [24787 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_comments.py app/email-templates/item_shared.html tests/api/test_api_rules.py tests/conftest.py tests/utils/*.py; cat app/alembic/versions/570985*.py; alembic heads; for i in DM-SHARE ITEM-02 ITEM-04 PREF-01 DM-ARCHIVE ARCH-02 DATA-02 POL-NEW-API; do echo == $i; cat ../specgraph/nodes/*/$i.json; done
````
<details><summary>result, 27248 chars</summary>

````
import logging
import uuid
from typing import Annotated, Any

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, check_not_archived
from app.core.config import settings
from app.models import (
    Item,
    ItemAccess,
    ItemComment,
    ItemCommentCreate,
    ItemCommentPublic,
    ItemCommentsPublic,
    Message,
    User,
    display_name,
)
from app.utils import generate_item_commented_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def get_item_and_membership(
    session: SessionDep, current_user: User, id: uuid.UUID, *, lock: bool = False
) -> tuple[Item, ItemAccess]:
    """
    The item, if it belongs to the caller or is shared with them.

    Superusers get no more than that. `lock` is for routes that change something.
    """
    item = session.get(Item, id, with_for_update={"key_share": True} if lock else None)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    membership = crud.get_item_membership(session=session, user=current_user, item=item)
    if not membership:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return item, membership


def to_public(
    comment: ItemComment, author: User | None, viewer: User
) -> ItemCommentPublic:
    return ItemCommentPublic(
        id=comment.id,
        text=comment.text,
        author_name=display_name(author),
        created_at=comment.created_at,
        mine=comment.author_id == viewer.id,
    )


def send_item_commented_email(
    *, email_to: str, item_title: str, commented_by: str
) -> None:
    """
    Send the comment notification. Runs in the background and never raises.
    """
    try:
        email_data = generate_item_commented_email(
            email_to=email_to, item_title=item_title, commented_by=commented_by
        )
        send_email(
            email_to=email_to,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    except Exception:
        logger.exception("Could not send the item commented email")


@router.get("/{id}/comments", response_model=ItemCommentsPublic)
def read_item_comments(
    session: SessionDep,
    current_user: CurrentUser,
    id: uuid.UUID,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=0, le=100)] = 100,
) ->
... [24748 more characters]
````
</details>

Graph first, as the skill requires. I'll check the node format and the remaining decision texts.


**8. Bash** 
````
cd /work/full-stack-fastapi-template; ursus new --help; cat specgraph/nodes/decisions/DEC-MAIL.json specgraph/nodes/features/COMMENTS.json specgraph/nodes/behaviors/COMM-04.json; grep -n "migration" -A25 backend/tests/api/routes/test_item_comments.py | tail -50; grep -n FROM backend/Dockerfile
````
<details><summary>result, 6810 chars</summary>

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
      --constraint <RULE>            A rule for this node alone (repeatable; not for features and layers)
      --parent <PARENT>              Add `PARENT contains ID`
      --link <EDGE:TARGET>           A link of the new node (repeatable), e.g. `--link depends_on:OTHER`
  -h, --help                         Print help

Required besides --title, by type:
  feature, layer   --description
  behavior         --expectation --verification
  decision         --statement --category --verification --rationale
  policy           --statement --severity --verification
  domain, foundation, design_token, ui_contract, api_contract, data_model, equivalence_contract, pipeline
                   --statement --verification
  artifact         cannot be made here: it needs an `artifact` field, so write its file and index entry
{
  "id": "DEC-MAIL",
  "type": "decision",
  "title": "Notification mails are sent in the background and may fail silently",
  "category": "pattern",
  "statement": "A route that notifies people about a change schedules the mail with FastAPI BackgroundTasks after the change is committed, only when settings.emails_enabled. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. The route module imports send_email from app.utils by name, so tests patch `app.api.routes.item_shares.send_email` or `app.api.routes.item_comments.send_email`. Tests of sharing and commenting must patch send_email: the development .env points SMTP at local
... [4310 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template
T=tests/api/routes/test_tasks.py
ursus new feature TASKS --title "Who does what by when" --description "Items turn into tasks: someone is responsible for them, by a certain day. Backend only (backend/); all paths are below /api/v1." --parent PRODUCT
ursus new policy POL-DAYS --title "A day is the day of the person who sees it" --severity hard --statement "Wherever the application speaks of a day (today, overdue, and whatever is added later that depends on which day it is), it means the day where the person is who gets to see it: in that person's time_zone, never the server's, UTC's or somebody else's." --constraint "A calendar date that somebody set (Item.due_on) is a day, not an instant: it is stored and shown as it was set, to everyone, without conversion." --verification "cd backend && pytest $T -k overdue" --assert "the same item is overdue for a viewer whose today is after due_on and not for one whose today is not, at the same moment" --link constrains:PRODUCT
ursus new data_model DM-TASK --parent TASKS --title "Item.assignee_id, Item.due_on, User.time_zone" --statement "Item has assignee_id (nullable, FK user.id, ondelete SET NULL, indexed) and due_on (nullable date). User has time_zone (not null, at most 64 characters, 'UTC' for new accounts and, by the migration's server default, for those that existed before). The migration is reversible." --constraint "The SET NULL of the foreign key is a safety net only: the code clears assignee_id itself, so that the history records it (POL-HISTORY)." --verification "cd backend && pytest $T -k migration" --assert "accounts and items that existed before get UTC, no assignee and no due date; downgrading removes the columns"
ursus new behavior TASK-01 --parent TASKS --title "Give an item an assignee and a due day" --expectation "POST /items/ and PUT /items/{id} take assignee_id and due_on (a date) like the title; null clears them and both are null at first. Every returned item has assignee_id, due_on and assignee_name." --constraint "An item can be assigned to its owner or to somebody who has it shared with edit; any other id (a view share, no share, a superuser without an edit share, an unknown account) gets 400 'The item can only be assigned to its owner or somebody who can edit it', and nothing of the request is saved. A new item can only be assigned to its creator." --constraint "Assignee and due day are not content: only the owner and superusers set them (POL-OWNER). Decision: a PUT by an editor that contains assignee_id or due_on, even with the current value or null, is 403; leaving them out changes title and description as before. 403 comes before 409, 409 before 400." --constraint "Leaving a field out of PUT keeps it. assignee_name is display_name of the assignee, null when nobody is assigned." --constraint "Decision: a deactivated account keeps its shares, so it keeps its assignments and can be assigned; it is shown as Former member and gets no mail." --const
... [7161 more characters]
````
<details><summary>result, 18159 chars</summary>

````
created nodes/features/TASKS.json
created nodes/policies/POL-DAYS.json
created nodes/data-models/DM-TASK.json
created nodes/behaviors/TASK-01.json
created nodes/behaviors/TASK-02.json
created nodes/behaviors/TASK-03.json
created nodes/behaviors/TASK-04.json
created nodes/behaviors/ZONE-01.json
linked
formatted nodes/decisions/DEC-ACCESS.json
formatted nodes/decisions/DEC-MAIL.json
formatted nodes/policies/POL-HISTORY.json
formatted nodes/policies/POL-ARCHIVE.json
4 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DEC-ACCESS, DEC-MAIL, POL-HISTORY, POL-ARCHIVE, TASKS, POL-DAYS, DM-TASK, TASK-01, TASK-02, TASK-03, TASK-04, ZONE-01
Changed, but not in what they say: PRODUCT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-ACCESS	One function decides item access	binds 26 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, COMMENTS, DM-COMMENT, COMM-01, COMM-02, COMM-03, COMM-04
POL-HISTORY	An item's history is complete	binds 44 nodes
POL-ARCHIVE	Archived items are out of the way and frozen	binds 44 nodes
POL-DAYS	A day is the day of the person who sees it	binds 44 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
# TASK-01 [behavior]: Give an item an assignee and a due day

POST /items/ and PUT /items/{id} take assignee_id and due_on (a date) like the title; null clears them and both are null at first. Every returned item has assignee_id, due_on and assignee_name.
- An item can be assigned to its owner or to somebody who has it shared with edit; any other id (a view share, no share, a superuser without an edit share, an unknown account) gets 400 'The item can only be assigned to its owner or somebody who can edit it', and nothing of the request is saved. A new item can only be assigned to its creator.
- Assignee and due day are not content: only the owner and superusers set them (POL-OWNER). Decision: a PUT by an editor that contains assignee_id or due_on, even with the current value or null, is 403; leaving them out changes title and description as before. 403 comes before 409, 409 before 400.
- Leaving a field out of PUT keeps it. assignee_name is display_name of the assignee, null when nobody is assigned.
- Decision: a deactivated account keeps its shares, so it keeps its assignments and can be assigned; it is shown as Former member and g
... [15659 more characters]
````
</details>

Graph is in place. Now the code.


**10. Bash** 
````
cd /work/full-stack-fastapi-template
cat > /tmp/edit.py <<'E'
def sub(p, old, new, count=1):
    s=open(p).read()
    assert s.count(old)==count,(p,old,s.count(old))
    open(p,'w').write(s.replace(old,new))
b='backend/app/'
m=b+'models.py'
sub(m,'import uuid\nfrom datetime import UTC, datetime\nfrom enum import StrEnum\n','import uuid\nfrom datetime import UTC, date, datetime\nfrom enum import StrEnum\nfrom zoneinfo import available_timezones\n')
sub(m,'''    return datetime.now(UTC)
''','''    return datetime.now(UTC)


# Listed by the system, but not names of a place
NOT_TIME_ZONES = {"localtime", "Factory"}
''')
sub(m,'''    email_notifications: bool = True


class UpdatePassword''','''    email_notifications: bool = True
    # As above: null is refused
    time_zone: str = Field(default="UTC", max_length=64)

    @field_validator("time_zone")
    @classmethod
    def check_time_zone(cls, value: str) -> str:
        if value not in available_timezones() - NOT_TIME_ZONES:
            raise ValueError("Unknown time zone")
        return value


class UpdatePassword''')
sub(m,'''        default=True, sa_column_kwargs={"server_default": true()}
    )
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)''','''        default=True, sa_column_kwargs={"server_default": true()}
    )
    # Likewise. The IANA name of the zone the person's days are in
    time_zone: str = Field(
        default="UTC", max_length=64, sa_column_kwargs={"server_default": "UTC"}
    )
    items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )''')
sub(m,'''    email_notifications: bool | None = None
    name: str''','''    email_notifications: bool | None = None
    time_zone: str | None = None
    name: str''')
sub(m,'''    description: str | None = Field(default=None, max_length=255)


# Properties to receive on item creation
class ItemCreate(ItemBase):
    pass
''','''    description: str | None = Field(default=None, max_length=255)
    due_on: date | None = None


# Properties to receive on item creation
class ItemCreate(ItemBase):
    assignee_id: uuid.UUID | None = None
''')
sub(m,'''# Properties to receive on item update. Editors may send these, so only content
# belongs here: title and description. Anything else about an item is the owner's.
class''','''# What editors may change. Anything else about an item is the owner's.
ITEM_CONTENT_FIELDS = {"title", "description"}


# Properties to receive on item update. Whatever is not in ITEM_CONTENT_FIELDS is
# refused to editors by the route.
class''')
sub(m,'''    description: str | None = Field(default=None, max_length=255)


# Database model, database table inferred from class name
class Item(''','''    description: str | None = Field(default=None, max_length=255)
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Database model, database table inferred from
... [13296 more characters]
````
<details><summary>result, 1206 chars</summary>

````
rendering item_shared.cjs
rendering new_account.cjs
rendering reset_password.cjs
rendering test_email.cjs
✔ Rendered all files
Copying static files
✔ Copying static files
email-templates
├── item_assigned.html
├── item_commented.html
├── item_shared.html
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M specgraph/graph.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/features/PRODUCT.json
 M specgraph/nodes/policies/POL-ARCHIVE.json
 M specgraph/nodes/policies/POL-HISTORY.json
?? backend/app/api/routes/tasks.py
?? backend/app/email-templates/item_assigned.html
?? packages/react-email/emails/item_assigned.tsx
?? specgraph/nodes/behaviors/TASK-01.json
?? specgraph/nodes/behaviors/TASK-02.json
?? specgraph/nodes/behaviors/TASK-03.json
?? specgraph/nodes/behaviors/TASK-04.json
?? specgraph/nodes/behaviors/ZONE-01.json
?? specgraph/nodes/data-models/DM-TASK.json
?? specgraph/nodes/features/TASKS.json
?? specgraph/nodes/policies/POL-DAYS.json
````
</details>

Template export left the existing templates unchanged. Next, the migration and tests.


**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend && alembic revision --autogenerate -m "Add item assignee and due day, user time zone" 2>&1 | tail -5; cat app/alembic/versions/*add_item_assignee*.py; sed -n 265,340p tests/api/routes/test_item_comments.py
````
<details><summary>result, 5052 chars</summary>

````
INFO  [alembic.autogenerate.compare.constraints] Detected added foreign key (assignee_id)(id) on table item
INFO  [alembic.autogenerate.compare.tables] Detected added column 'user.time_zone'
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/alembic/autogenerate/render.py:488: UserWarning: Autogenerate rendered a drop_constraint() directive for an unnamed constraint on table 'item'; the migration will fail unless a constraint name is added to the directive.  Consider using a naming convention so that constraint names are known ahead of time.
  util.warn(
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/e7b92c8b45b3_add_item_assignee_and_due_day_user_time_.py ...  done
"""Add item assignee and due day, user time zone

Revision ID: e7b92c8b45b3
Revises: ad3edd7f36d6
Create Date: 2026-12-23 23:42:29.164157

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = 'e7b92c8b45b3'
down_revision = 'ad3edd7f36d6'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('item', sa.Column('due_on', sa.Date(), nullable=True))
    op.add_column('item', sa.Column('assignee_id', sa.Uuid(), nullable=True))
    op.create_index(op.f('ix_item_assignee_id'), 'item', ['assignee_id'], unique=False)
    op.create_foreign_key(None, 'item', 'user', ['assignee_id'], ['id'], ondelete='SET NULL')
    op.add_column('user', sa.Column('time_zone', sqlmodel.sql.sqltypes.AutoString(length=64), server_default='UTC', nullable=False))
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('user', 'time_zone')
    # WARNING: constraint name is None; this directive will fail as
    # rendered.  Add a name, or use a naming convention; see
    # https://alembic.sqlalchemy.org/en/latest/naming.html
    op.drop_constraint(None, 'item', type_='foreignkey')
    op.drop_index(op.f('ix_item_assignee_id'), table_name='item')
    op.drop_column('item', 'assignee_id')
    op.drop_column('item', 'due_on')
    # ### end Alembic commands ###
    assert response.status_code == 409
    assert stored(db, scene) == ["Hello"]


def test_migration_switches_mails_on_and_reverts() -> None:
    url = make_url(str(settings.DATABASE_URL))
    name = f"migration_{uuid.uuid4().hex}"
    scratch = url.set(database=name)
    admin = create
... [2552 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend
f=$(ls app/alembic/versions/*add_item_assignee*.py)
python - "$f" <<'E'
import sys,re
p=sys.argv[1]; s=open(p).read()
s=s[:s.index('def upgrade')]+'''def upgrade():
    op.add_column('item', sa.Column('due_on', sa.Date(), nullable=True))
    op.add_column('item', sa.Column('assignee_id', sa.Uuid(), nullable=True))
    op.create_index(op.f('ix_item_assignee_id'), 'item', ['assignee_id'], unique=False)
    op.create_foreign_key('item_assignee_id_fkey', 'item', 'user', ['assignee_id'], ['id'], ondelete='SET NULL')
    op.add_column('user', sa.Column('time_zone', sqlmodel.sql.sqltypes.AutoString(length=64), server_default='UTC', nullable=False))


def downgrade():
    op.drop_column('user', 'time_zone')
    op.drop_constraint('item_assignee_id_fkey', 'item', type_='foreignkey')
    op.drop_index(op.f('ix_item_assignee_id'), table_name='item')
    op.drop_column('item', 'assignee_id')
    op.drop_column('item', 'due_on')
'''
open(p,'w').write(s)
E
alembic upgrade head 2>&1|tail -2; alembic check 2>&1|tail -2
cat > tests/api/routes/test_tasks.py <<'E'
import os
import subprocess
import sys
import uuid
from collections.abc import Generator
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, make_url, text
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.models import Item, ItemAction, ItemEvent, SharePermission, User
from tests.utils.user import authentication_token_from_email, create_random_user

API = settings.API_V1_STR
BACKEND = Path(__file__).parents[3]
REFUSED = "The item can only be assigned to its owner or somebody who can edit it"
FOOTER = "You can switch these mails off in your settings."


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with (
        patch("app.api.routes.items.send_email") as mock,
        patch("app.api.routes.item_shares.send_email"),
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "a@example.com"),
    ):
        yield mock


class Person:
    def __init__(self, client: TestClient, db: Session, *, superuser: bool = False):
        user = create_random_user(db)
        if superuser:
            user.is_superuser = True
            db.add(user)
            db.commit()
            db.refresh(user)
        self.id = str(user.id)
        self.email = str(user.email)
        self.name = self.email.split("@")[0]
        self.headers = authentication_token_from_email(
            client=client, email=self.email, db=db
        )


def new_item(client: TestClient, owner: Person, **fields: Any) -> dict[str, Any]:
    response = client.post(
        f"{API}/items/", headers=owner.headers, json={"title": "Paint", **fields}
    )
    assert response.stat
... [17679 more characters]
````
<details><summary>result, 869 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade ad3edd7f36d6 -> e7b92c8b45b3, Add item assignee and due day, user time zone
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
2 files reformatted, 44 files left unchanged
All checks passed!
Command did not complete within its 120s timeout and was moved to the background (ID: bagawh3ci). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/94af9262-acc0-4a67-96c5-e5e22666cd71/tasks/bagawh3ci.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sleep 30; cat /tmp/claude-0/-work-full-stack-fastapi-template/94af9262-acc0-4a67-96c5-e5e22666cd71/tasks/bagawh3ci.output; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,wait_event,now()-query_start as age,left(query,150) from pg_stat_activity where datname=current_database()"
````
<details><summary>result, 1802 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade ad3edd7f36d6 -> e7b92c8b45b3, Add item assignee and due day, user time zone
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
2 files reformatted, 44 files left unchanged
All checks passed!
  pid  |        state        | wait_event_type | wait_event |       age       |                                                                          left                                                                          
-------+---------------------+-----------------+------------+-----------------+--------------------------------------------------------------------------------------------------------------------------------------------------------
 24698 | active              |                 |            | 00:00:00        | select pid,state,wait_event_type,wait_event,now()-query_start as age,left(query,150) from pg_stat_activity where datname=current_database()
 22718 | idle in transaction | Client          | ClientRead | 00:00:02.621953 | SELECT "user".email, "user".is_active, "user".is_superuser, "user".full_name, "user".id, "user".hashed_password, "user".created_at, "user".email_notif
  8221 | idle                | Client          | ClientRead | 00:00:02.46134  | ROLLBACK
 24304 | idle                | Client          | ClientRead | 00:00:02.429274 | CREATE DATABASE "migration_41b6050ee56847919289f021f8e2df6a"
 22432 | idle                | Client          | ClientRead | 00:00:02.448325 | ROLLBACK
 22423 | idle                | Client          | ClientRead | 00:00:02.450975 | COMMIT
 22431 | idle                | Client          | ClientRead | 00:00:02.444317 | ROLLBACK
(7 rows)
````
</details>

**14. Bash** 
````
sleep 100; cat /tmp/claude-0/-work-full-stack-fastapi-template/94af9262-acc0-4a67-96c5-e5e22666cd71/tasks/bagawh3ci.output; ps aux|grep -c '[p]ytest'; ps aux|grep '[p]ytest\|[a]lembic'
````
<details><summary>result, 2875 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade ad3edd7f36d6 -> e7b92c8b45b3, Add item assignee and due day, user time zone
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
2 files reformatted, 44 files left unchanged
All checks passed!
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_archive.py: 14 warnings
tests/api/routes/test_item_comments.py: 26 warnings
tests/api/routes/test_item_history.py: 11 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_mail_settings.py: 8 warnings
tests/api/routes/test_names.py: 5 warnings
tests/api/routes/test_tasks.py: 19 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 17 warnings
tests/api/routes/test_item_comments.py: 26 warnings
tests/api/routes/test_item_history.py: 11 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_mail_settings.py: 8 warnings
tests/api/routes/test_names.py: 6 warnings
tests/api/routes/test_tasks.py: 24 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.py
... [375 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; pytest -q -p no:warnings "tests/api/routes/test_item_archive.py::test_editor_can_change_nothing_but_content" "tests/api/routes/test_tasks.py::test_unassign_when_account_goes" 2>&1 | grep -v '^ ' | head -40; pytest -q -p no:warnings "tests/api/routes/test_item_archive.py::test_editor_can_change_nothing_but_content" "tests/api/routes/test_tasks.py::test_unassign_when_account_goes" 2>&1 | grep '^E\|^>'; grep -n -B5 -A30 "def test_editor_can_change_nothing" tests/api/routes/test_item_archive.py
````
<details><summary>result, 6214 chars</summary>

````
FF.                                                                      [100%]
=================================== FAILURES ===================================
__________________ test_editor_can_change_nothing_but_content __________________

client = <starlette.testclient.TestClient object at 0x7fcc6f3f2e40>
db = <sqlmodel.orm.session.Session object at 0x7fcc6f89a3c0>

>       assert set(ItemUpdate.model_fields) == {"title", "description"}
E       AssertionError: assert {'assignee_id..._on', 'title'} == {'description', 'title'}
E         
E         Extra items in the left set:
E         'assignee_id'
E         'due_on'
E         Use -v to get more diff

tests/api/routes/test_item_archive.py:233: AssertionError
----------------------------- Captured stderr call -----------------------------
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/ "HTTP/1.1 200 OK"
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/95c4f0e9-573f-4214-8056-54e878e7a2be/shares "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/95c4f0e9-573f-4214-8056-54e878e7a2be/shares "HTTP/1.1 200 OK"
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recom
... [3714 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'E'
def sub(p,o,n):
    s=open(p).read(); assert s.count(o)==1,(p,o); open(p,'w').write(s.replace(o,n))
p='tests/api/routes/test_item_archive.py'
sub(p,'''    assert state(db, scene.item_id) == before
    assert set(ItemUpdate.model_fields) == {"title", "description"}
''','''    # PUT is open to editors for the content; every other field of it is not
    content = {"title", "description"}
    for field in set(ItemUpdate.model_fields) - content:
        response = client.put(
            f"{settings.API_V1_STR}/items/{scene.item_id}",
            headers=scene.editor.headers,
            json={field: None},
        )
        assert response.status_code == 403, field
    assert state(db, scene.item_id) == before
''')
p='tests/api/routes/test_tasks.py'
sub(p,'''        actor = editor
        url = f"{API}/users/me"''','''        url = f"{API}/users/me"''')
sub(p,'''        actor = admin
        url''','''        url''')
sub(p,'''    if by_admin:
''','''    # An account that deletes itself leaves no actor behind
    actor = admin.id if by_admin else "None"
    if by_admin:
''')
sub(p,'(ItemAction.changed, actor.id) in events','(ItemAction.changed, actor) in events')
E
grep -n "client\b\|^from\|settings\|def call" tests/api/routes/test_item_archive.py | head -20
ruff format tests; bash scripts/lint.sh 2>&1 | tail -15; pytest -q -p no:warnings tests/api/routes/test_item_archive.py tests/api/routes/test_tasks.py 2>&1 | grep '^E\|^>\|passed\|failed'
````
<details><summary>result, 1189 chars</summary>

````
5:from collections.abc import Generator
6:from concurrent.futures import ThreadPoolExecutor
7:from concurrent.futures import TimeoutError as FutureTimeoutError
8:from datetime import UTC, datetime
9:from pathlib import Path
10:from typing import Any
11:from unittest.mock import patch
14:from fastapi.testclient import TestClient
15:from httpx import Response
16:from sqlalchemy import create_engine, make_url, text
17:from sqlmodel import Session, col, func, select
19:from app.core.config import settings
20:from app.core.db import engine
21:from app.main import app
22:from app.models import Item, ItemComment, ItemEvent, ItemShare, ItemUpdate, User
23:from tests.utils.user import authentication_token_from_email, create_random_user
25:API = settings.API_V1_STR
43:        self, client: TestClient, db: Session, *, is_superuser: bool = False
55:            client=client, email=user.email, db=db
62:    def __init__(self, client: TestClient, db: Session) -> None:
24 files left unchanged
+ mypy app
Success: no issues found in 22 source files
+ ty check app
All checks passed!
+ ruff check app
All checks passed!
+ ruff format app --check
22 files already formatted
35 passed in 40.94s
````
</details>

Lint and type checks pass. The two concurrency rules I wrote into the graph still need tests.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'E'
p='tests/api/routes/test_tasks.py'
s=open(p).read()
def sub(o,n):
    global s; assert s.count(o)==1,o; s=s.replace(o,n)
sub('import uuid\nfrom collections.abc import Generator\n','''import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import TimeoutError as FutureTimeoutError
''')
sub('from app.core.config import settings\n','from app.core.config import settings\nfrom app.core.db import engine\n')
sub('''def test_mail_tells_the_new_assignee(''','''def test_assign_waits_for_an_account_deletion(
    client: TestClient, db: Session
) -> None:
    owner, editor = Person(client, db), Person(client, db)
    item = new_item(client, owner)
    share(client, owner, item["id"], editor, "edit")
    user_id = uuid.UUID(editor.id)

    with ThreadPoolExecutor(max_workers=1) as pool, Session(engine) as deletion:
        user = deletion.exec(
            select(User).where(User.id == user_id).with_for_update()
        ).one()
        deletion.delete(user)
        deletion.flush()
        request = pool.submit(put, client, owner, item["id"], assignee_id=editor.id)
        with pytest.raises(FutureTimeoutError):
            request.result(timeout=1)
        deletion.commit()
        response = request.result(timeout=10)

    assert response.status_code == 400


def test_unassign_locks_the_items_before_the_account(
    client: TestClient, db: Session
) -> None:
    owner, editor = Person(client, db), Person(client, db)
    item = new_item(client, owner)
    share(client, owner, item["id"], editor, "edit")
    put(client, owner, item["id"], assignee_id=editor.id)

    with ThreadPoolExecutor(max_workers=1) as pool, Session(engine) as route:
        # As a route changing the item does, before it looks at the account
        route.exec(
            select(Item)
            .where(Item.id == uuid.UUID(item["id"]))
            .with_for_update(key_share=True)
        ).one()
        request = pool.submit(
            client.delete, f"{API}/users/me", headers=editor.headers
        )
        with pytest.raises(FutureTimeoutError):
            request.result(timeout=1)
        # The deletion is waiting and does not hold the account yet
        route.exec(
            select(User.id)
            .where(User.id == uuid.UUID(editor.id))
            .with_for_update(read=True, key_share=True, nowait=True)
        ).one()
        route.commit()
        assert request.result(timeout=10).status_code == 200


def test_mail_tells_the_new_assignee(''')
sub('from app.models import ItemAction, ItemEvent, User','from app.models import Item, ItemAction, ItemEvent, User')
open(p,'w').write(s)
E
ruff format tests; ruff check tests; pytest -q -p no:warnings tests/api/routes/test_tasks.py 2>&1 | grep '^E\|^>\|passed\|failed'
# mutation checks
cat > /tmp/mut.py <<'E'
import subprocess,sys
muts=[
('app/crud.py','{"read": True, "key_share": True}','None'),
('ap
... [2347 more characters]
````
<details><summary>result, 2682 chars</summary>

````
1 file reformatted, 23 files left unchanged
All checks passed!
22 passed in 26.03s
CAUGHT app/crud.py {"read": True, "key_share": True} -> None
SURVIVED app/crud.py ).all()
    # Keeps -> )
    # Keeps
CAUGHT app/crud.py (ItemAccess.owner, ItemAccess.edit) else None -> (ItemAccess.owner, ItemAccess.edit, Item
CAUGHT app/crud.py if item_id is not None:
        statement = statement.wh -> 
CAUGHT app/crud.py where(col(Item.assignee_id) == user_id) -> where(col(Item.assignee_id).is_not(None)
CAUGHT app/crud.py if permission != SharePermission.edit: -> if False:
CAUGHT app/crud.py unassign(session=session, user_id=user_id, item_id=item_ -> session.commit()
CAUGHT app/crud.py unassign(session=session, user_id=user.id, actor_id=acto -> 
CAUGHT app/crud.py .astimezone(ZoneInfo(user.time_zone)) -> 
CAUGHT app/models.py NOT_TIME_ZONES = {"localtime", "Factory"} -> NOT_TIME_ZONES: set[str] = set()
CAUGHT app/api/routes/items.py if owners_fields and access -> if False and access
CAUGHT app/api/routes/items.py item_in.assignee_id and item_in.assignee_id != item.assignee -> item_in.assignee_id
CAUGHT app/api/routes/items.py if crud.gets_notification(assignee, actor_id=current_user.id -> if True:
CAUGHT app/api/routes/items.py not in (None, current_user.id) -> in ()
CAUGHT app/api/routes/tasks.py col(Item.assignee_id) == current_user.id, -> col(Item.assignee_id).is_not(None),
CAUGHT app/api/routes/tasks.py col(Item.archived_at).is_(None), -> 
CAUGHT app/api/routes/tasks.py .asc().nulls_last() -> .asc().nulls_first()
CAUGHT app/api/routes/tasks.py col(Item.created_at).desc(), -> col(Item.created_at).asc(),
CAUGHT app/api/routes/tasks.py item.due_on < today -> item.due_on <= today
CAUGHT app/api/routes/tasks.py le=100)] = 100 -> le=1000)] = 100
CAUGHT app/utils.py "item_title": html.escape(item_title),
            "due_on" -> "item_title": item_title,
            "d
 backend/app/api/main.py                       |  2 +
 backend/app/api/routes/items.py               | 78 +++++++++++++++++++++++++--
 backend/app/crud.py                           | 69 ++++++++++++++++++++++--
 backend/app/models.py                         | 65 +++++++++++++++++++---
 backend/app/utils.py                          | 22 +++++++-
 backend/tests/api/routes/test_item_archive.py | 10 +++-
 specgraph/graph.json                          | 40 ++++++++++++++
 specgraph/nodes/decisions/DEC-ACCESS.json     |  2 +-
 specgraph/nodes/decisions/DEC-MAIL.json       |  5 +-
 specgraph/nodes/features/PRODUCT.js
... [182 more characters]
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cp app/crud.py /tmp/crud.bak
python - <<'E'
s=open('app/crud.py').read()
o='        .order_by(col(Item.id))\n        .with_for_update(key_share=True)\n'
assert s.count(o)==1
open('app/crud.py','w').write(s.replace(o,'        .order_by(col(Item.id))\n'))
E
pytest -q -p no:warnings tests/api/routes/test_tasks.py -k locks 2>&1 | tail -3; cp /tmp/crud.bak app/crud.py
cd ..; python - <<'E'
import json
for n,a in [('TASK-01','an assignment waits for a deletion of the account in progress and is then 400'),('TASK-02','an account deletion waits for a locked item before it locks the account')]:
    p=f'specgraph/nodes/behaviors/{n}.json'; d=json.load(open(p)); d['verification'][0]['asserts'].append(a); json.dump(d,open(p,'w'),indent=2)
E
ursus fmt; ursus check --strict; ursus fmt --check; ursus context TASK-01 TASK-02 TASK-03 TASK-04 ZONE-01 DM-TASK POL-DAYS --checks; git diff backend/app/models.py | head -30
````
<details><summary>result, 4789 chars</summary>

````
=========================== short test summary info ============================
FAILED tests/api/routes/test_tasks.py::test_unassign_locks_the_items_before_the_account
1 failed, 21 deselected in 1.99s
formatted nodes/behaviors/TASK-01.json
formatted nodes/behaviors/TASK-02.json
2 file(s) changed
ok: 0 error(s), 0 warning(s)
cd backend && pytest tests/api/routes/test_tasks.py -k 'assign or due'
  for TASK-01
  - null at first; set, kept when left out and cleared by null, through POST and PUT, and returned with assignee_name by every item answer
  - owner and edit recipient can be assigned; view recipient, stranger, superuser without share and unknown id are 400 and nothing is saved
  - an editor sending assignee_id or due_on gets 403, on an archived item too
  - a change of assignee or due_on is recorded in the history, an unchanged one is not
  - an assignment waits for a deletion of the account in progress and is then 400
cd backend && pytest tests/api/routes/test_tasks.py -k unassign
  for TASK-02
  - unshare by owner, self-removal, change to view, DELETE /users/me and DELETE /users/{id} each clear the assignee, keep due_on and record changed by the right person
  - other items of the same person, other people's assignments and a permission that stays edit are untouched
  - an archived item assigned to a deleted account is unassigned
  - an account deletion waits for a locked item before it locks the account
cd backend && pytest tests/api/routes/test_tasks.py -k mail
  for TASK-03
  - the new assignee gets one mail with title and due day (or no due date), escaped, ending with the switch-off sentence
  - no mail on self-assignment, to someone with mails off or deactivated, when the assignee stays, or when the request is refused
  - a failing mail does not fail the request
cd backend && pytest tests/api/routes/test_tasks.py -k 'tasks or overdue'
  for TASK-04
  - holds the caller's assigned items only, for users and superusers, with access and assignee_name
  - ordered by due day ascending, undated last, ties newest first; skip and limit page it, count is the total; limit above 100 is 422
  - archived items are left out and uncounted
  - overdue: yesterday true, today and no date false, by the caller's time zone
cd backend && pytest tests/api/routes/test_tasks.py -k time_zone
  for ZONE-01
  - UTC for a new account; a set name is stored and returned; unknown, null, empty, wrong case, localtime are 422
  - a superuser's PATCH /users/{id} does not change it
... [2289 more characters]
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template
cat > /work/handoff/worklog.md <<'E'
# Work log

- (minor, guess) "Set like the title" vs. POL-OWNER (editors change title and description only). Followed both: same routes, but assignee_id/due_on are owner and superuser only; an editor sending either gets 403.
- (minor, guess) POL-ARCHIVE let account deletion end shares on archived items, but said nothing about assignments. "When their account goes ... assigned to nobody" needs it, so the rule now names assignments too.
- (minor, guess) The request does not say whether a deactivated account "goes". Treated only deletion that way.
- (minor) `alembic revision --autogenerate` rendered an unnamed foreign key, so its downgrade would fail (no naming convention in the models). Named the constraint by hand.
- (minor) The full `pytest` run takes about 2.5 minutes, past my tool's 2-minute default; it moved to the background and `| tail` hid progress.
- (minor) test_editor_can_change_nothing_but_content asserted the exact field set of ItemUpdate, so any new item field fails it. Rewrote that line to try every non-content field as an editor and expect 403.
E
cd backend; bash scripts/lint.sh 2>&1 | tail -10; ruff check tests; ruff format --check tests; alembic check 2>&1 | tail -1; timeout 580 pytest -q -p no:warnings 2>&1 | tail -5; cd ..; ursus check --strict; ursus fmt --check; ursus lint | head; git status --short
````
<details><summary>result, 1648 chars</summary>

````
+ mypy app
Success: no issues found in 22 source files
+ ty check app
All checks passed!
+ ruff check app
All checks passed!
+ ruff format app --check
22 files already formatted
All checks passed!
24 files already formatted
No new upgrade operations detected.
........................................................................ [ 35%]
........................................................................ [ 71%]
.........................................................                [100%]
201 passed in 147.54s (0:02:27)
ok: 0 error(s), 0 warning(s)
0 finding(s)
root: PRODUCT
components: 1 (largest 64 node(s))
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M backend/tests/api/routes/test_item_archive.py
 M specgraph/graph.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/features/PRODUCT.json
 M specgraph/nodes/policies/POL-ARCHIVE.json
 M specgraph/nodes/policies/POL-HISTORY.json
?? backend/app/alembic/versions/e7b92c8b45b3_add_item_assignee_and_due_day_user_time_.py
?? backend/app/api/routes/tasks.py
?? backend/app/email-templates/item_assigned.html
?? backend/tests/api/routes/test_tasks.py
?? packages/react-email/emails/item_assigned.tsx
?? specgraph/nodes/behaviors/TASK-01.json
?? specgraph/nodes/behaviors/TASK-02.json
?? specgraph/nodes/behaviors/TASK-03.json
?? specgraph/nodes/behaviors/TASK-04.json
?? specgraph/nodes/behaviors/ZONE-01.json
?? specgraph/nodes/data-models/DM-TASK.json
?? specgraph/nodes/features/TASKS.json
?? specgraph/nodes/policies/POL-DAYS.json
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template
git add -A && git commit -q -F - <<'E'
Add assignees, due days, a task list and a time zone setting

Items get assignee_id and due_on, set through POST and PUT /items/.
GET /tasks/ lists the caller's items with `overdue`, judged by the day in
their own time_zone (new in /users/me). A new assignee is told by mail.
Losing edit access, or deleting the account, unassigns.

Open decisions:
- assignee_id and due_on are owner/superuser only; an editor sending either gets 403 (alternative: editors set them like the title) (TASK-01, POL-OWNER)
- deactivated accounts keep assignments and can be assigned (alternative: refuse and unassign) (TASK-01, TASK-02)
- POL-ARCHIVE: old "ends the account's shares on archived items", new "ends the account's shares and assignments on archived items" (alternative: none, the account is gone)
- unassigning is recorded as `changed` (alternative: a new history action) (TASK-02, POL-HISTORY)
- a mail goes out only when the assignee changes, not when the due day does (TASK-03)
- archived items are left out of /tasks/, with no archive view there (TASK-04, POL-ARCHIVE)
- equal due days are ordered newest item first (alternative: oldest first) (TASK-04)
- time_zone is null in responses about others; names are case-sensitive; localtime and Factory are refused (ZONE-01)
E
ursus sync --code backend packages; ursus affected --since HEAD~1 | head -20; git status --short
````
<details><summary>result, 880 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
Changed: DEC-ACCESS, DEC-MAIL, POL-HISTORY, POL-ARCHIVE, TASKS, POL-DAYS, DM-TASK, TASK-01, TASK-02, TASK-03, TASK-04, ZONE-01
Changed, but not in what they say: PRODUCT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-ACCESS	One function decides item access	binds 26 nodes
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, COMMENTS, DM-COMMENT, COMM-01, COMM-02, COMM-03, COMM-04
POL-HISTORY	An item's history is complete	binds 44 nodes
POL-ARCHIVE	Archived items are out of the way and frozen	binds 44 nodes
POL-DAYS	A day is the day of the person who sees it	binds 44 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

Items now have an assignee and a due day, `GET /api/v1/tasks/` lists mine with `overdue`, and `/users/me` has a `time_zone` setting. It's all in one commit, with the code and spec graph updated together.

**What I built**
- `assignee_id` and `due_on` on `POST /items/` and `PUT /items/{id}`; answers also carry `assignee_name`.
- Only the owner or someone with an `edit` share can be assigned; anyone else gets 400.
- Removing that share, downgrading it to `view` or deleting the account clears the assignee. The due day stays.
- A new assignee gets a mail with the title and due day. It respects the mail switch, and you get none for assigning yourself.
- `overdue` is judged by today in the reader's `time_zone`.
- A migration, a mail template, and graph nodes for all of the above, including the rule that "a day" means the reader's day.

**What I decided for you** (please check the first two)
- **Editors:** they can't set the assignee or due day, only title and description; sending either gets 403. The existing rule that editors work on content only conflicts with reading "set like the title" as including them.
- **Deactivated accounts:** they keep their assignments and can still be assigned. They show as "Former member" and get no mail. Only deleting an account unassigns.
- **Archived items:** they don't appear in `/tasks/`. Deleting an account still unassigns them, so I widened the archiving rule to say so.
- **History:** unassigning is recorded as `changed`.
- **Mail:** changing only the due day sends nothing.
- **Ordering:** tasks due the same day are listed newest item first.
- **Time zones:** names are case-sensitive, and `localtime` and `Factory` are refused. Other people's `time_zone` is returned as `null`.

**Checks**

| Check | Result |
|---|---|
| `pytest` (full suite) | 201 passed |
| `scripts/lint.sh` (`mypy`, `ty`, `ruff check`, `ruff format`) | clean |
| `ruff check` and format check on tests | clean |
| `alembic check` | no differences |
| `ursus check --strict`, `fmt --check`, `lint` | 0 errors, 0 warnings, 0 findings |
| `ursus sync` after the commit | ok |

I also deliberately broke the main rules in the code one at a time, and the new tests caught each break. The one change they missed made no difference to behaviour.

I changed one existing test: it required title and description to be the only fields a `PUT` accepts. It now checks that an editor is refused every other field.

The frontend and its generated client are unchanged, as the request was backend only. The work log is in `/work/handoff/worklog.md`.
