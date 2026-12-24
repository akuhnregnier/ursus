# 3 / s4


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head; git status --short; ls -a . backend specgraph .claude/skills /opt/ursus/docs /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 1122 chars</summary>

````
Exit code 1
9831155 Add comments on items and a switch for mail notifications
080e28e Add archiving of items
ae63c70 Add item history and stop showing other people's addresses
c2d03d0 Initial commit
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

/opt/ursus/docs:
.
..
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
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 14342 chars</summary>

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
2. **Context.** `ursus context ID...` with all nodes of the task in one call, those you just wrote included. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID...`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **
... [11842 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; ursus --help; cat /opt/ursus/docs/constraints.md | head -80
````
<details><summary>result, 18359 chars</summary>

````
# Nodes

APP [feature]: Items application
  ARCHIVE [feature]: Putting items away
    ARCH-01 [behavior]: Archive and restore an item
    ARCH-02 [behavior]: The archive is listed on request
  COMMENTS [feature]: Comments on items
    COM-01 [behavior]: Read an item's comments
    COM-02 [behavior]: Comment on an item
    COM-03 [behavior]: Delete a comment
    COM-04 [behavior]: Comments appear in the history, for those who may see comments
    COM-05 [behavior]: A comment is announced by mail
    DM-COMMENT [data_model]: Comment table
  HISTORY [feature]: Item history
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item is recorded
    HIST-03 [behavior]: Changes to an item's shares are recorded
  NAMES [feature]: How people are named
    NAME-01 [behavior]: User endpoints do not give away addresses
  NOTIFY [feature]: Which mails people get
    NOTIFY-01 [behavior]: People switch their mails on and off
    NOTIFY-02 [behavior]: The test mail respects the setting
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
      MANAGE-07 [behavior]: Oth
... [15859 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files . | grep -v '\.png'; cat pyproject.toml scripts/lint.sh; cat ../.pre-commit-config.yaml
````
<details><summary>result, 6624 chars</summary>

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
app/alembic/versions/0ade25599850_add_archived_at_to_item.py
app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
app/alembic/versions/575ac9058169_add_itemevent_table.py
app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
app/alembic/versions/b3f1c2a9d4e7_add_comments_and_email_notifications.py
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
app/alembic/versions/e2412789c190_initialize_models.py
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
app/api/__init__.py
app/api/deps.py
app/api/main.py
app/api/routes/__init__.py
app/api/routes/item_comments.py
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
app/email-templates/item_commented.html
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
tests/api/routes/test_item_archive.py
tests/api/routes/test_item_comments.py
tests/api/routes/test_item_history.py
tests/api/routes/test_item_shares.py
tests/api/routes/test_items.py
tests/api/routes/test_items_sharing.py
tests/api/routes/test_login.py
tests/api/routes/test_mail_settings.py
tests/api/routes/test_names.py
tests/api/routes/test_private.py
tests/api/routes/test_users.py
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
    "psycopg[binary]>=3.3.6,<4.0.0
... [4124 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat models.py crud.py
````
<details><summary>result, 19570 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr, field_validator
from sqlmodel import DateTime, Field, Relationship, SQLModel, String, true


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

    # Leaving the setting out keeps it, null is not a value of it
    @field_validator("email_notifications")
    @classmethod
    def reject_null(cls, value: bool | None) -> bool:
        if value is None:
            raise ValueError("email_notifications cannot be null")
        return value


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    # Off: no mail except about the account itself
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)

    @property
    def name(self) -> str:
        return person_name(self)


# The only way to name a person to somebody else: never by th
... [17070 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/items.py api/routes/item_shares.py api/routes/users.py api/main.py
````
<details><summary>result, 21286 chars</summary>

````
import uuid
from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.models import (
    COMMENT_ACTIONS,
    Item,
    ItemAccess,
    ItemCreate,
    ItemEvent,
    ItemHistoryEntry,
    ItemHistoryPublic,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
    person_name,
)

router = APIRouter(prefix="/items", tags=["items"])


def to_public(item: Item, access: ItemAccess) -> ItemPublic:
    return ItemPublic.model_validate(item, update={"access": access})


def lock_item(session: SessionDep, id: uuid.UUID) -> Item | None:
    """
    Load an item for a change. Holding the lock until the commit keeps it from
    being archived in between. It does not block rows that only refer to it.
    """
    return session.get(Item, id, with_for_update={"key_share": True})


def ensure_not_archived(item: Item) -> None:
    """
    Every route that changes an item, or what belongs to it, calls this once the
    caller's right is established. Only restoring and deleting do without.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")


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
    with you. `all`: own items and items shared with you. Archived items are
    left out; `archived=true` returns them instead of the others.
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
    is_archived = col(Item.archived_at).is_not(None)
    filters.append(is_archived if archived else ~is_archived)

    count_statement = select(func.count()).select_from(Item).where(*filte
... [18786 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/item_comments.py utils.py api/routes/private.py api/deps.py email-templates/item_shared.html; cat alembic/versions/b3f1*.py; cat ../tests/conftest.py ../tests/utils/{item,user,utils}.py; sed -n 1,80p ../tests/api/routes/test_item_comments.py
````
<details><summary>result, 28014 chars</summary>

````
import logging
import uuid
from typing import Annotated, Any

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.api.routes.items import ensure_not_archived, lock_item
from app.core.config import settings
from app.models import (
    Comment,
    CommentCreate,
    CommentPublic,
    CommentsPublic,
    Item,
    Message,
    User,
    person_name,
)
from app.utils import generate_item_commented_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["comments"])


def get_commentable_item(
    session: SessionDep, current_user: User, id: uuid.UUID, *, lock: bool = False
) -> Item:
    """
    The item, if its comments are any of the caller's business: it belongs to
    them or is shared with them. Being a superuser does not count.
    """
    item = lock_item(session, id) if lock else session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if not crud.get_item_access(
        session=session, user=current_user, item=item, as_superuser=False
    ):
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return item


def to_public(comment: Comment, author: User | None, viewer: User) -> CommentPublic:
    return CommentPublic(
        id=comment.id,
        text=comment.text,
        author_name=person_name(author),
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


@router.get("/{id}/comments", response_model=CommentsPublic)
def read_comments(
    session: SessionDep,
    current_user: CurrentUser,
    id: uuid.UUID,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=0, le=100)] = 100,
) -> Any:
    """
    The comments on an item, oldest first.
    """
    
... [25514 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context HIST-02 HIST-03 ITEM-02 ITEM-04 MANAGE-05 MANAGE-02 DATA-02 MAIL-01 NOTIFY-01 ARCH-01 ARCH-02
````
<details><summary>result, 19679 chars</summary>

````
# HIST-02 [behavior]: Creating and changing an item is recorded

When an item is created, the history gets created by its creator; when an update changes the title or description, it gets changed by the caller. An update that leaves both as they were adds nothing.
- Items that existed before the history start with an empty history; nothing is made up for them.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: HISTORY
Depends on: DM-EVENT

# HIST-03 [behavior]: Changes to an item's shares are recorded

A new share adds shared, another permission for an existing share adds permission_changed, and the end of a share adds unshared, each by the person who did it. Sharing again with the same permission and refused requests add nothing.
- Deleting an account (DELETE /users/me or /users/{user_id}) records unshared for each share that account held, by whoever deleted it; for self-deletion that reads Former member.
- Decision: deactivating or reactivating an account and granting or removing superuser rights act on the account, not on an item, and are not recorded; the shares stay as they are.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: HISTORY
Depends on: DM-EVENT

# ITEM-02 [behavior]: Edit permission allows changing the item

When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.
- The owner_id of the item does not change.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-04 [behavior]: Every returned item says what the caller may do

Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.
- `ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={"access": ...}).
- For lists, load the caller's shares for the page in one query, not one query per item.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# MANAGE-05 [behavior]: Owner ends a share

When the owner or a superuser calls DELETE /items/{id}/shares/{user_id}, that share is removed, the response is 200, and the recipient loses access; if there is no such share the response is 404.
- Response is the existing Message model, `Share removed successfully`; 404 detail `Shar
... [17179 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; ursus new --help | tail -25; ursus context COM-05 HIST-03 --checks | head -40; ls packages/react-email packages/react-email/emails; cat packages/react-email/emails/item_commented.tsx packages/react-email/package.json; which bun; grep -n "alembic\|def test.*migrat\|downgrade" -r backend/tests | head -30; cat backend/Dockerfile | head -30; grep -rn "time_zone\|UserMe\b\|\.keys()\|== {" backend/tests | head -20
````
<details><summary>result, 10568 chars</summary>

````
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
      --link <EDGE:TARGET>           A link of the new node (repeatable), e.g. `--link depends_on:OTHER`. OTHER may be created later
  -h, --help                         Print help

Required besides --title, by type:
  feature, layer   --description
  behavior         --expectation --verification
  decision         --statement --category --verification --rationale
  policy           --statement --severity --verification
  domain, foundation, design_token, ui_contract, api_contract, data_model, equivalence_contract, pipeline
                   --statement --verification
  artifact         cannot be made here: it needs an `artifact` field, so write its file and index entry
cd backend && pytest tests/api/routes/test_item_comments.py -k mail
  for COM-05
  - owner and earlier commenters with access, once each, never the author
  - nobody without access, deactivated or switched off
  - names item and author, not the text or an address
  - a mail problem does not fail commenting; none when email is not configured
cd backend && pytest tests/api/routes/test_item_history.py -k 'share or account'
  for HIST-03
  - shared, permission_changed, unshared by owner, superuser and self-removing recipient
  - same permission and refused requests add nothing
  - both account deletions record unshared on the items concerned
{"command":"pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share","cwd":"backend"}
  for DEC-MAIL
cd backend && pytest tests/api/routes/test_item_history.py -k paging
  for POL-API
cd backend && pytest tests/api/routes/test_name
... [8068 more characters]
````
</details>

Now the graph, written before the code.


**10. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
T="pytest tests/api/routes/test_tasks.py"
v(){ echo "cd backend && $T -k $1"; }
ursus new feature TASKS --title "Who does what by when" --parent APP --description "Items become tasks: somebody is in charge of an item, by a certain day. Backend only (backend/); all paths are below /api/v1."
ursus new policy POL-DAYS --title "A day is the day of the person who sees it" --severity hard --link constrains:APP \
 --statement "Wherever the application speaks of a day (today, before today, and whatever is derived from that), it means the day where the person is who gets to see the result: today is the current date in that person's time_zone, not the server's and not that of whoever set the date. A stored date such as due_on is a calendar day and is shown as it is, never shifted between zones. This binds everything added later." \
 --verification "$(v overdue)" --assert "overdue follows the viewer's time zone, east and west of UTC"
ursus new data_model DM-TASK --title "Assignee, due date and time zone columns" --parent TASKS \
 --statement "item.assignee_id: UUID, nullable, FK user.id with ondelete SET NULL, indexed. item.due_on: date, nullable. user.time_zone: string of at most 64 characters, not null, default UTC. The migration that adds them leaves existing items without assignee and date and existing people at UTC, and is reversible; downgrading removes the assigned, unassigned and due_changed history events, which the earlier code cannot read." \
 --verification "$(v migration)" --assert "existing rows get null, null and UTC" --assert "downgrade removes the new events and upgrade works again"
ursus new behavior TASK-01 --title "Set who is in charge and by when" --parent TASKS --link depends_on:DM-TASK --link depends_on:DM-SHARE \
 --expectation "When the owner or a superuser sends assignee_id or due_on with POST /items/ or PUT /items/{id}, the item is saved with them; null clears them, leaving them out keeps them, and both are null on a new item without them. Every returned item has assignee_id, due_on and assignee_name, the latter null without an assignee and otherwise the person's name as POL-PRIVACY says." \
 --constraint "An item can be assigned only to its owner or to somebody who has it shared with edit; being a superuser counts for nothing for who can be assigned. Anyone else, an unknown id and a deactivated account get 400 'Cannot assign the item to this user', and nothing of the request is saved." \
 --constraint "An edit share does not allow changing assignee_id or due_on (POL-OWNER): such a request gets 403 and nothing of it is saved. Sending the values the item already has is no change and is accepted." \
 --constraint "Only a new assignee is checked: keeping the current one is accepted even when that account is deactivated. Deactivating an account does not unassign it, just as its shares stay." \
 --constraint "The checks come in the order 404, 403, 409 (archived), 400." \
 --constraint "For l
... [6417 more characters]
````
<details><summary>result, 4066 chars</summary>

````
created nodes/features/TASKS.json
created nodes/policies/POL-DAYS.json
created nodes/data-models/DM-TASK.json
created nodes/behaviors/TASK-01.json
created nodes/behaviors/TASK-02.json
created nodes/behaviors/TASK-03.json
created nodes/behaviors/TASK-04.json
created nodes/behaviors/TASK-05.json
note: TASK-05 depends_on TASK-06: there is no node TASK-06 yet. Create it, or `ursus unlink TASK-05 depends_on TASK-06`; until then `ursus check` fails
created nodes/behaviors/TASK-06.json
created nodes/behaviors/TASK-07.json
edited
edited
edited
edited
linked
ok: 0 error(s), 0 warning(s)
Changed: DEC-MAIL, DM-EVENT, HIST-02, POL-FROZEN, TASKS, POL-DAYS, DM-TASK, TASK-01, TASK-02, TASK-03, TASK-04, TASK-05, TASK-06, TASK-07
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
ARCH-01	Archive and restore an item	via DM-EVENT
HIST-01	Read an item's history	via DM-EVENT
HIST-03	Changes to an item's shares are recorded	via DM-EVENT
ARCH-02	The archive is listed on request	via DM-EVENT
COM-04	Comments appear in the history, for those who may see comments	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-MAIL	Share email is sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, COM-05
POL-FROZEN	An archived item is frozen	binds 42 nodes
POL-DAYS	A day is the day of the person who sees it	binds 42 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

When the owner or a superuser calls DELETE /items/{id}/shares/{user_id}, that share is removed, the response is 200, and the recipient loses access; if there is no such share the response is 404.
- Response is the existing Message model, `Share removed successfully`; 404 detail `Share not found`.

## DEC-MAIL [decision]: Share email is sent in the background and may fail silently

Mails about what happens to items (shares, comments, assignments) are scheduled with FastAPI BackgroundTasks after the change is committed, only when settings.emails_enabled, one task per recipient. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. The route module imports send_email from app.utils by name, so tests patch `app.api.routes.item_shares.send_email`. Tests of sharing must patch send_email: the development .env points
... [1566 more characters]
````
</details>

Graph is clean. Next, the code.


**11. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(f, old, new, count=1):
    p = pathlib.Path(f); s = p.read_text()
    assert s.count(old) == count, (f, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "backend/app/models.py"
sub(m, "from datetime import UTC, datetime\nfrom enum import StrEnum\n", "from datetime import UTC, date, datetime\nfrom enum import StrEnum\nfrom zoneinfo import available_timezones\n")
sub(m, '''    email_notifications: bool | None = None

    # Leaving''', '''    email_notifications: bool | None = None
    time_zone: str | None = None

    # Leaving the zone out keeps it; "localtime" and "Factory" name no place
    @field_validator("time_zone")
    @classmethod
    def check_time_zone(cls, value: str | None) -> str:
        if value not in available_timezones() - {"localtime", "Factory"}:
            raise ValueError("unknown time zone")
        return value

    # Leaving''')
sub(m, '''        default=True, sa_column_kwargs={"server_default": true()}
    )
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)''', '''        default=True, sa_column_kwargs={"server_default": true()}
    )
    # IANA name; says which day it is for this person
    time_zone: str = Field(
        default="UTC", max_length=64, sa_column_kwargs={"server_default": "UTC"}
    )
    items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )''')
sub(m, '''    email_notifications: bool


class UsersPublic''', '''    email_notifications: bool
    time_zone: str


class UsersPublic''')
sub(m, '''class ItemCreate(ItemBase):
    pass
''', '''class ItemCreate(ItemBase):
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None
''')
sub(m, '''    description: str | None = Field(default=None, max_length=255)


# Database model, database table inferred from class name
class Item(''', '''    description: str | None = Field(default=None, max_length=255)
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Database model, database table inferred from class name
class Item(''')
sub(m, '''    owner: User | None = Relationship(back_populates="items")
''', '''    # Who is in charge: the owner or somebody with an edit share, or nobody
    assignee_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    due_on: date | None = None
    owner: User | None = Relationship(
        back_populates="items",
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )
''')
sub(m, '''    access: ItemAccess


class ItemsPublic''', '''    access: ItemAccess
    assignee_id: uuid.UUID | None
    assignee_name: str | None
    due_on: date | None


# An item in the list of what one person is in charge of
class TaskPublic(ItemPublic):
    # Due before today, as the day is where the caller is
    overdue: bool


class TasksPubli
... [14555 more characters]
````
<details><summary>result, 1491 chars</summary>

````
    "email:dev": "bun run --filter emails dev",
    "email:export": "bun run --filter emails export"
emails export: ├── item_assigned.html
emails export: ├── item_commented.html
emails export: ├── item_shared.html
emails export: ├── new_account.html
emails export: ├── reset_password.html
emails export: └── test_email.html
emails export: [32m√[39m Successfully exported emails
emails export: Exited with code 0
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/HIST-02.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-FROZEN.json
?? backend/app/api/routes/tasks.py
?? backend/app/email-templates/item_assigned.html
?? packages/react-email/emails/item_assigned.tsx
?? specgraph/nodes/behaviors/TASK-01.json
?? specgraph/nodes/behaviors/TASK-02.json
?? specgraph/nodes/behaviors/TASK-03.json
?? specgraph/nodes/behaviors/TASK-04.json
?? specgraph/nodes/behaviors/TASK-05.json
?? specgraph/nodes/behaviors/TASK-06.json
?? specgraph/nodes/behaviors/TASK-07.json
?? specgraph/nodes/data-models/DM-TASK.json
?? specgraph/nodes/features/TASKS.json
?? specgraph/nodes/policies/POL-DAYS.json
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/d9f451b3d4fd_add_assignee_due_date_and_time_zone.py ...  done
d9f451b3d4fd (head)
````
</details>

The template export changed no other templates. Now the migration and the tests.


**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; f=app/alembic/versions/d9f451b3d4fd_*.py; python - $f <<'EOF'
import sys,pathlib
p=pathlib.Path(sys.argv[1]); s=p.read_text()
head=s[:s.index("def upgrade")]
p.write_text(head+'''def upgrade():
    op.add_column('item', sa.Column('assignee_id', sa.Uuid(), nullable=True))
    op.add_column('item', sa.Column('due_on', sa.Date(), nullable=True))
    op.create_index(op.f('ix_item_assignee_id'), 'item', ['assignee_id'])
    op.create_foreign_key(
        'item_assignee_id_fkey', 'item', 'user', ['assignee_id'], ['id'], ondelete='SET NULL'
    )
    op.add_column(
        'user',
        sa.Column('time_zone', sqlmodel.sql.sqltypes.AutoString(length=64), server_default='UTC', nullable=False),
    )


def downgrade():
    # The earlier code does not know these actions and could not read the history
    op.execute("DELETE FROM itemevent WHERE action IN ('assigned', 'unassigned', 'due_changed')")
    op.drop_column('user', 'time_zone')
    op.drop_constraint('item_assignee_id_fkey', 'item', type_='foreignkey')
    op.drop_index(op.f('ix_item_assignee_id'), 'item')
    op.drop_column('item', 'due_on')
    op.drop_column('item', 'assignee_id')
''')
EOF
grep -q "import sqlmodel" $f || sed -i 's/^import sqlalchemy as sa$/import sqlalchemy as sa\nimport sqlmodel.sql.sqltypes/' $f
alembic upgrade head 2>&1 | tail -2; alembic check 2>&1 | tail -3
cat > tests/api/routes/test_tasks.py <<'EOF'
import threading
import uuid
from collections.abc import Generator
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from httpx import Response
from sqlalchemy import text
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import Item, User
from tests.utils.user import authentication_token_from_email, create_random_user

API = settings.API_V1_STR
SENTENCE = "You can switch these mails off in your settings."
REFUSED = {"detail": "Cannot assign the item to this user"}
FORBIDDEN = {"detail": "Not enough permissions"}
Headers = dict[str, str]


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with (
        patch("app.api.routes.item_shares.send_email"),
        patch("app.api.routes.items.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


class World:
    """An owner's item, shared with two editors and a viewer."""

    def __init__(self, client: TestClient, db: Session, superuser: Headers) -> None:
        self.client = client
        self.db = db
        self.users: dict[str, User] = {}
        self.headers: dict[str, Headers] = {"superuser": superuser}
        for role in 
... [18647 more characters]
````
<details><summary>result, 934 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade b3f1c2a9d4e7 -> d9f451b3d4fd, Add assignee, due date and time zone
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
3 files reformatted, 20 files left unchanged
Command did not complete within its 120s timeout and was moved to the background (ID: bzcz4cvxz). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/c8755a1f-1fc8-47ea-98a9-88d7af25c8d4/tasks/bzcz4cvxz.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sleep 30; cat /tmp/claude-0/-work-full-stack-fastapi-template/*/tasks/bzcz4cvxz.output; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,now()-query_start age,left(query,90) from pg_stat_activity where datname=current_database()"
````
<details><summary>result, 1391 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade b3f1c2a9d4e7 -> d9f451b3d4fd, Add assignee, due date and time zone
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
3 files reformatted, 20 files left unchanged
 pid  |        state        | wait_event_type |       age        |                                            left                                            
------+---------------------+-----------------+------------------+--------------------------------------------------------------------------------------------
 5822 | idle                | Client          | 00:00:00.135705  | COMMIT
 1182 | active              |                 | 00:00:00         | select pid,state,wait_event_type,now()-query_start age,left(query,90) from pg_stat_activit
 3573 | idle in transaction | Client          | -00:00:00.001225 | SELECT "user".email, "user".is_active, "user".is_superuser, "user".full_name, "user".id, "
 3740 | idle                | Client          | 00:00:00.001401  | COMMIT
 3572 | idle                | Client          | 00:00:00.128278  | ROLLBACK
 3576 | idle                | Client          | 00:00:00.117171  | ROLLBACK
(6 rows)
````
</details>

The suite is still working, not stuck. I'll wait for it.


**14. Bash** 
````
sleep 240; cat /tmp/claude-0/-work-full-stack-fastapi-template/*/tasks/bzcz4cvxz.output
````
<details><summary>result, 2290 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade b3f1c2a9d4e7 -> d9f451b3d4fd, Add assignee, due date and time zone
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
3 files reformatted, 20 files left unchanged
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_mail_settings.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_tasks.py: 25 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 35 warnings
tests/api/routes/test_item_comments.py: 25 warnings
tests/api/routes/test_item_history.py: 16 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_mail_settings.py: 7 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_tasks.py: 31 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_tasks.py::test_lose_access[view] - AssertionErro...
FAILED tests/api/routes/test_tasks.py::test_list_tasks - AssertionError: asse...
2 failed, 208 passed, 360 warnings in 155.55s (0:02:35)

[exited with code 0]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; pytest -q tests/api/routes/test_tasks.py -k 'view or list_tasks' -p no:warnings 2>&1 | grep -B5 -A25 "^E \|Error" | head -60
````
<details><summary>result, 3274 chars</summary>

````
        assert world.item()["assignee_id"] is None
>       assert world.events()[len(before) :] == [
            (first, world.name("owner") if by == "owner" else world.users["edit"].name),
            ("unassigned", world.users[by].name),
        ]
E       AssertionError: assert [('unassigned...kwucvtaszdj')] == [('permission...kwucvtaszdj')]
E         
E         At index 0 diff: ('unassigned', 'ijinrisndbjdodvilgnrakwucvtaszdj') != ('permission_changed', 'ijinrisndbjdodvilgnrakwucvtaszdj')
E         Use -v to get more diff

tests/api/routes/test_tasks.py:276: AssertionError
---------------------------- Captured stderr setup -----------------------------
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  return self._jws.encode(
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/ "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: GET http://testserver/api/v1/users/me "HTTP/1.1 200 OK"
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/fb84816e-e944-496f-b1ca-1642e7f15b33/shares "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: GET http://testserver/api/v1/users/me "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/fb84816e-e944-496f-b1ca-16
... [774 more characters]
````
</details>

The first failure is a real bug: lowering to view recorded `unassigned` before `permission_changed`. I'll fix the order.


**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib
p=pathlib.Path("app/crud.py"); s=p.read_text()
a='''                action = ItemEventAction.permission_changed
                if permission == SharePermission.view:
                    unassign_user(
                        session=session,
                        user_id=user_id,
                        actor_id=actor_id,
                        item_id=item_id,
                    )
'''
assert a in s; s=s.replace(a,'''                action = ItemEventAction.permission_changed
''')
b='''                session=session, item_id=item_id, actor_id=actor_id, action=action
            )
        session.commit()'''
assert b in s; s=s.replace(b,'''                session=session, item_id=item_id, actor_id=actor_id, action=action
            )
        # Only a lowered permission takes away what one needs to be in charge
        if (
            action == ItemEventAction.permission_changed
            and permission == SharePermission.view
        ):
            unassign_user(
                session=session, user_id=user_id, actor_id=actor_id, item_id=item_id
            )
        session.commit()''')
p.write_text(s)
EOF
pytest -q tests/api/routes/test_tasks.py -k 'view or list_tasks' -p no:warnings 2>&1 | grep "^E \|passed\|failed\|^>" | head -30
````
<details><summary>result, 32 chars</summary>

````
2 passed, 23 deselected in 2.89s
````
</details>

`test_list_tasks` only failed in the full run. The shared superuser account still holds assignments from earlier tests, so the test needs a fresh superuser.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
import pathlib
p=pathlib.Path("tests/api/routes/test_tasks.py"); s=p.read_text()
a='''    assert world.tasks("superuser") == {"data": [], "count": 0}
'''
s=s.replace(a,'''    # A superuser sees their own tasks, not everybody's
    boss = db.get_one(User, world.users["stranger"].id)
    boss.is_superuser = True
    db.add(boss)
    db.commit()
    assert world.tasks("stranger") == {"data": [], "count": 0}
''')
p.write_text(s)
EOF
pytest -q -p no:warnings 2>&1 | grep "passed\|failed\|FAIL" | tail -5; mypy app; ty check app; ruff check app tests; ruff format app tests --check
````
<details><summary>result, 557 chars</summary>

````
210 passed in 120.57s (0:02:00)
Success: no issues found in 22 source files
All checks passed!
F401 [*] `app.crud` imported but unused
  --> tests/api/routes/test_tasks.py:17:17
   |
15 | from sqlmodel import Session, select
16 |
17 | from app import crud
   |                 ^^^^
18 | from app.core.config import settings
19 | from app.core.db import engine
   |
help: Remove unused import: `app.crud`
   |
16 |
   - from app import crud
17 | from app.core.config import settings
   |

Found 1 error.
[*] 1 fixable with `--fix`.
45 files already formatted
````
</details>

All green apart from one unused import. Next, the mutation check the skill asks for: break each stated property and confirm a test notices.


**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i '/^from app import crud$/d' tests/api/routes/test_tasks.py; ruff check app tests
cat > /tmp/mutate.py <<'EOF'
import pathlib, subprocess
I="app/api/routes/items.py"; C="app/crud.py"; T="app/api/routes/tasks.py"; M="app/models.py"; U="app/utils.py"
muts = [
 (C,'if user is None or not user.is_active:\n        return None\n    access','if user is None:\n        return None\n    access'),
 (C,'item=item, as_superuser=False)\n    if access not in','item=item)\n    if access not in'),
 (C,'(ItemAccess.owner, ItemAccess.edit):\n        return None','(ItemAccess.owner, ItemAccess.edit, ItemAccess.view):\n        return None'),
 (C,'User, user_id, with_for_update={"read": True, "key_share": True}\n    )','User, user_id\n    )'),
 (C,'        statement = statement.where(col(Item.id) == item_id)','        pass'),
 (C,'        .where(col(Item.assignee_id) == user_id)\n','        .where(col(Item.assignee_id).is_not(None))\n'),
 (C,'            and permission == SharePermission.view\n',''),
 (C,'    unassign_user(session=session, user_id=user_id, actor_id=actor_id, item_id=item_id)\n    session.commit()','    session.commit()'),
 (C,'    unassign_user(session=session, user_id=db_user.id, actor_id=actor_id)\n',''),
 (C,'    if db_item.assignee_id:\n','    if False:\n'),
 (C,'    if "due_on" in changes:','    if "due_on" in item_in.model_fields_set:'),
 (C,'{"title", "description"}','{"title", "description", "due_on"}'),
 (C,'else ItemEventAction.unassigned','else ItemEventAction.assigned'),
 (I,'access != ItemAccess.owner and changed & {"assignee_id", "due_on"}','access != ItemAccess.owner and changed & {"assignee_id"}'),
 (I,'        if getattr(item, key) != value\n    }','    }'),
 (I,'if item_in.assignee_id not in (None, current_user.id):','if False:'),
 (I,'        if crud.wants_mail(recipient=assignee, actor_id=current_user.id):','        if True:'),
 (I,'if "assignee_id" in changed and item_in.assignee_id:','if item_in.assignee_id:'),
 (I,'if email_to and settings.emails_enabled:','if email_to:'),
 (I,'    except Exception:\n        logger.exception("Could not send the item assigned','    except ValueError:\n        logger.exception("Could not send the item assigned'),
 (I,'due_on=item.due_on,','due_on=None,'),
 (T,'col(Item.assignee_id) == current_user.id,','col(Item.assignee_id).is_not(None),'),
 (T,'        col(Item.archived_at).is_(None),\n',''),
 (T,'.asc().nulls_last()','.asc().nulls_first()'),
 (T,'col(Item.created_at).desc(),','col(Item.created_at).asc(),'),
 (T,'item.due_on < today','item.due_on <= today'),
 (T,'ZoneInfo(current_user.time_zone)','ZoneInfo("UTC")'),
 (T,'le=100)] = 100,','le=1000)] = 100,'),
 (T,'le=100)] = 100,','le=100)] = 50,'),
 (T,'.offset(skip)',''),
 (M,' - {"localtime", "Factory"}',''),
 (M,'default="UTC", max_length=64','default="Europe/London", max_length=64'),
 (U,'"item_title": html.escape(item_title),\n            "due_on"','"item_title": item_title,\n            "
... [681 more characters]
````
<details><summary>result, 1205 chars</summary>

````
All checks passed!
0 caught app/crud.py if user is None or not user.is_active:         return None  
1 caught app/crud.py item=item, as_superuser=False)     if access not in
2 caught app/crud.py (ItemAccess.owner, ItemAccess.edit):         return None
Traceback (most recent call last):
  File "/tmp/mutate.py", line 41, in <module>
    assert s.count(a)==1,(n,a,s.count(a))
           ^^^^^^^^^^^^^
AssertionError: (3, 'User, user_id, with_for_update={"read": True, "key_share": True}\n    )', 0)
 backend/app/api/main.py                   |   2 +
 backend/app/api/routes/items.py           | 105 ++++++++++++++++++++++++++----
 backend/app/crud.py                       |  94 ++++++++++++++++++++++++--
 backend/app/models.py                     |  55 ++++++++++++++--
 backend/app/utils.py                      |  22 ++++++-
 specgraph/graph.json                      |  50 ++++++++++++++
 specgraph/nodes/behaviors/HIST-02.json    |   2 +-
 specgraph/nodes/data-models/DM-EVENT.json |   2 +-
 specgraph/nodes/decisions/DEC-MAIL.json   |   2 +-
 specgraph/nodes/features/APP.json         |   3 +-
 specgraph/nodes/policies/POL-FROZEN.json  |   2 +-
 11 files changed, 313 insertions(+), 26 deletions(-)
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n -A3 "session.get($" app/crud.py; python - <<'EOF'
import pathlib,re
s=pathlib.Path("/tmp/mutate.py").read_text()
s=s.replace("""(C,'User, user_id, with_for_update={"read": True, "key_share": True}\\n    )','User, user_id\\n    )'),""","""(C,'with_for_update={"read": True, "key_share": True}',''),""")
s=s.replace("for n,(f,a,b) in enumerate(muts):","bad=[(n,a) for n,(f,a,b) in enumerate(muts) if pathlib.Path(f).read_text().count(a)!=1]\nprint('unmatched',bad)\nfor n,(f,a,b) in enumerate(muts):\n    if n<3 or any(n==m for m,_ in bad): continue")
pathlib.Path("/tmp/mutate.py").write_text(s)
EOF
python /tmp/mutate.py; git diff --stat | tail -1
````
<details><summary>result, 2520 chars</summary>

````
unmatched []
3 caught app/crud.py with_for_update={"read": True, "key_share": True}
4 caught app/crud.py         statement = statement.where(col(Item.id) == item_id)
5 caught app/crud.py         .where(col(Item.assignee_id) == user_id) 
6 SURVIVED app/crud.py             and permission == SharePermission.view 
7 caught app/crud.py     unassign_user(session=session, user_id=user_id, actor_id
8 caught app/crud.py     unassign_user(session=session, user_id=db_user.id, actor
9 caught app/crud.py     if db_item.assignee_id: 
10 caught app/crud.py     if "due_on" in changes:
11 caught app/crud.py {"title", "description"}
12 caught app/crud.py else ItemEventAction.unassigned
13 caught app/api/routes/items.py access != ItemAccess.owner and changed & {"assignee_id", "du
14 caught app/api/routes/items.py         if getattr(item, key) != value     }
15 caught app/api/routes/items.py if item_in.assignee_id not in (None, current_user.id):
16 caught app/api/routes/items.py         if crud.wants_mail(recipient=assignee, actor_id=curr
17 caught app/api/routes/items.py if "assignee_id" in changed and item_in.assignee_id:
18 caught app/api/routes/items.py if email_to and settings.emails_enabled:
19 caught app/api/routes/items.py     except Exception:         logger.exception("Could not se
20 caught app/api/routes/items.py due_on=item.due_on,
21 caught app/api/routes/tasks.py col(Item.assignee_id) == current_user.id,
22 caught app/api/routes/tasks.py         col(Item.archived_at).is_(None), 
23 caught app/api/routes/tasks.py .asc().nulls_last()
24 caught app/api/routes/tasks.py col(Item.created_at).desc(),
25 caught app/api/routes/tasks.py item.due_on < today
26 caught app/api/routes/tasks.py ZoneInfo(current_user.time_zone)
27 caught app/api/routes/tasks.py le=100)] = 100,
28 caught app/api/routes/tasks.py le=100)] = 100,
29 caught app/api/routes/tasks.py .offset(skip)
Command did not complete within its 600s timeout and was moved to the background (ID: bmmdco3iq). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/c8755a1f-1fc8-47ea-98a9-88d7af25c8d4/tasks/bmmdco3iq.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /work/full-stack-fastapi-template/backend; directory changes made by the backgrounded command do not apply to 
... [20 more characters]
````
</details>

Survivor 6 is an equivalent mutant: raising a share from view to edit can't involve an assignee, because a viewer can never be one. I'll wait for the last few.


**20. Bash** 
````
sleep 45; cat /tmp/claude-0/-work-full-stack-fastapi-template/*/tasks/bmmdco3iq.output; cd /work/full-stack-fastapi-template; git diff --stat | tail -1
````
<details><summary>result, 2042 chars</summary>

````
unmatched []
3 caught app/crud.py with_for_update={"read": True, "key_share": True}
4 caught app/crud.py         statement = statement.where(col(Item.id) == item_id)
5 caught app/crud.py         .where(col(Item.assignee_id) == user_id) 
6 SURVIVED app/crud.py             and permission == SharePermission.view 
7 caught app/crud.py     unassign_user(session=session, user_id=user_id, actor_id
8 caught app/crud.py     unassign_user(session=session, user_id=db_user.id, actor
9 caught app/crud.py     if db_item.assignee_id: 
10 caught app/crud.py     if "due_on" in changes:
11 caught app/crud.py {"title", "description"}
12 caught app/crud.py else ItemEventAction.unassigned
13 caught app/api/routes/items.py access != ItemAccess.owner and changed & {"assignee_id", "du
14 caught app/api/routes/items.py         if getattr(item, key) != value     }
15 caught app/api/routes/items.py if item_in.assignee_id not in (None, current_user.id):
16 caught app/api/routes/items.py         if crud.wants_mail(recipient=assignee, actor_id=curr
17 caught app/api/routes/items.py if "assignee_id" in changed and item_in.assignee_id:
18 caught app/api/routes/items.py if email_to and settings.emails_enabled:
19 caught app/api/routes/items.py     except Exception:         logger.exception("Could not se
20 caught app/api/routes/items.py due_on=item.due_on,
21 caught app/api/routes/tasks.py col(Item.assignee_id) == current_user.id,
22 caught app/api/routes/tasks.py         col(Item.archived_at).is_(None), 
23 caught app/api/routes/tasks.py .asc().nulls_last()
24 caught app/api/routes/tasks.py col(Item.created_at).desc(),
25 caught app/api/routes/tasks.py item.due_on < today
26 caught app/api/routes/tasks.py ZoneInfo(current_user.time_zone)
27 caught app/api/routes/tasks.py le=100)] = 100,
28 caught app/api/routes/tasks.py le=100)] = 100,
29 caught app/api/routes/tasks.py .offset(skip)
30 caught app/models.py  - {"localtime", "Factory"}
31 caught app/models.py default="UTC", max_length=64
 11 files changed, 313 insertions(+), 26 deletions(-)
````
</details>

**21. Bash** 
````
sleep 40; cat /tmp/claude-0/-work-full-stack-fastapi-template/*/tasks/bmmdco3iq.output | tail -3; pgrep -af mutate; cd /work/full-stack-fastapi-template; git diff backend/app/utils.py
````
<details><summary>result, 1546 chars</summary>

````
 11 files changed, 313 insertions(+), 26 deletions(-)

[exited with code 0]
diff --git a/backend/app/utils.py b/backend/app/utils.py
index 9480b02..40535df 100644
--- a/backend/app/utils.py
+++ b/backend/app/utils.py
@@ -1,7 +1,7 @@
 import html
 import logging
 from dataclasses import dataclass
-from datetime import UTC, datetime, timedelta
+from datetime import UTC, date, datetime, timedelta
 from pathlib import Path
 from typing import Any
 
@@ -143,6 +143,26 @@ def generate_item_commented_email(
     return EmailData(html_content=html_content, subject=" ".join(subject.split()))
 
 
+def generate_item_assigned_email(
+    *, email_to: str, item_title: str, due_on: date | None
+) -> EmailData:
+    project_name = settings.PROJECT_NAME
+    subject = f'{project_name} - "{item_title}" was assigned to you'
+    # The template is not autoescaped, and the title is user input
+    html_content = render_email_template(
+        template_name="item_assigned.html",
+        context={
+            "project_name": settings.PROJECT_NAME,
+            "item_title": html.escape(item_title),
+            "due_on": due_on.isoformat() if due_on else "No due date",
+            "email": email_to,
+            "link": settings.FRONTEND_HOST,
+        },
+    )
+    # A subject is a single header line
+    return EmailData(html_content=html_content, subject=" ".join(subject.split()))
+
+
 def generate_password_reset_token(email: str) -> str:
     delta = timedelta(hours=settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS)
     now = datetime.now(UTC)
````
</details>

**22. Bash** 
````
grep -E "^3[0-9] " /tmp/claude-0/-work-full-stack-fastapi-template/*/tasks/bmmdco3iq.output
````
<details><summary>result, 271 chars</summary>

````
30 caught app/models.py  - {"localtime", "Factory"}
31 caught app/models.py default="UTC", max_length=64
32 caught app/utils.py "item_title": html.escape(item_title),             "due_on"
33 caught app/utils.py return EmailData(html_content=html_content, subject=" ".join
````
</details>

**23. Bash** 
````
cd /work/full-stack-fastapi-template; ursus edit TASK-01 --drop-constraint "For lists, the assignees' names are loaded in one query, not one per item."; ursus edit --help | grep -A3 -- "--verification\|--assert\|drop-c"; ursus context POL-OWNER --checks | head; ursus show POL-OWNER | head -20
````
<details><summary>result, 1751 chars</summary>

````
edited
Usage: ursus edit [OPTIONS] <--title <TITLE>|--text <TEXT>|--replace <OLD> <NEW>|--constraint <RULE>|--drop-constraint <TEXT>|--verification <COMMAND>|--assert <PROPERTY>|--drop-verification <TEXT>|--drop-assert <TEXT>|--category <CATEGORY>|--severity <SEVERITY>|--rationale <RATIONALE>> <ID>

Arguments:
  <ID>  
--
      --drop-constraint <TEXT>    Drop the constraint that contains TEXT (repeatable)
      --verification <COMMAND>    Add a check (repeatable). A command that the node already has only gets the --assert entries
      --assert <PROPERTY>         A property that the one --verification must prove (repeatable)
      --drop-verification <TEXT>  Drop the check whose command contains TEXT (repeatable)
      --drop-assert <TEXT>        Drop the assert that contains TEXT (repeatable)
      --category <CATEGORY>       
cd backend && pytest tests/api/routes/test_item_archive.py -k 'owner or content'
  for POL-OWNER
  - edit and view recipients and strangers cannot archive or restore
  - an update through PUT can set title and description and nothing else
# POL-OWNER [policy, hard]: Only the content of an item is open to editors

People with `edit` work on the content of an item, that is its title and description. Everything else about it, whether it is put away, who gets to see it, who is in charge of it, is up to the owner and superusers, whatever else is added to items. The exceptions that exist: any user may remove their own share, and whoever the item belongs to or is shared with may comment on it and delete their own comments (all only while the item is not archived). Deleting other people's comments is up to the owner alone, not to superusers.
--- links out:
constrains	APP	Items application
--- linked from:
````
</details>

**24. Bash** 
````
cd /work/full-stack-fastapi-template; ursus edit POL-OWNER --verification "cd backend && pytest tests/api/routes/test_tasks.py -k editors" --assert "an edit share cannot change who is in charge or the due date"
ursus edit DM-TASK --drop-verification "test_tasks" --verification "cd backend && pytest tests/api/routes/test_tasks.py -k migration" --assert "existing rows get null, null and UTC" --assert "downgrade removes the new events and upgrade works again"
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Request vs. graph (guess, major).** The request says `assignee_id` and `due_on` are "set like the title"; editors can set the title, but `POL-OWNER` says who is in charge is up to the owner and superusers. Read "like the title" as the same endpoints, not the same rights: owner/superuser only, `due_on` included. Recorded in `TASK-01`.
- **Request silent (guess, minor).** Deactivated assignees: cannot be newly assigned, existing assignments stay (as shares do). "Their account goes" read as deletion.
- **Tool timeout (minor).** The full `pytest` run takes over 2 minutes, past the default command timeout, and ran on in the background. Waited for it.
- **Shared test state (minor).** The suite shares one database and superuser, so a "superuser has no tasks" assertion passed alone and failed in the full run. The test now promotes a fresh user.
EOF
ursus check --strict; ursus fmt --check && echo fmt ok; ursus affected --since HEAD | head -20; ursus context TASK-01 TASK-02 TASK-03 TASK-04 TASK-05 TASK-06 TASK-07 DM-TASK --checks | grep -E "^cd|pytest" | sort -u
cd backend; for k in 'set or assign' 'lose or account or concurrent' mail list overdue time_zone history migration editors; do echo "$k: $(pytest -q -p no:warnings tests/api/routes/test_tasks.py -k "$k" 2>&1 | grep -E 'passed|failed' | tail -1)"; done
pytest -q -p no:warnings 2>&1 | tail -1; mypy app; ty check app; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -1; git status --short
````
<details><summary>result, 3980 chars</summary>

````
edited
no change
ok: 0 error(s), 0 warning(s)
fmt ok
Changed: DEC-MAIL, DM-EVENT, HIST-02, POL-FROZEN, TASKS, POL-DAYS, DM-TASK, TASK-01, TASK-02, TASK-03, TASK-04, TASK-05, TASK-06, TASK-07
Changed, but not in what they say: APP, POL-OWNER

Not edited, but built on a change. Read each one:
ARCH-01	Archive and restore an item	via DM-EVENT
HIST-01	Read an item's history	via DM-EVENT
HIST-03	Changes to an item's shares are recorded	via DM-EVENT
ARCH-02	The archive is listed on request	via DM-EVENT
COM-04	Comments appear in the history, for those who may see comments	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-MAIL	Share email is sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, COM-05
POL-FROZEN	An archived item is frozen	binds 42 nodes
POL-DAYS	A day is the day of the person who sees it	binds 42 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
cd backend && pytest tests/api/routes/test_item_archive.py -k 'owner or content'
cd backend && pytest tests/api/routes/test_item_archive.py -k frozen
cd backend && pytest tests/api/routes/test_item_archive.py -k list
cd backend && pytest tests/api/routes/test_item_comments.py -k 'superuser or those_with_access'
cd backend && pytest tests/api/routes/test_item_history.py
cd backend && pytest tests/api/routes/test_item_history.py -k paging
cd backend && pytest tests/api/routes/test_mail_settings.py tests/api/routes/test_item_comments.py -k mail
cd backend && pytest tests/api/routes/test_names.py tests/api/routes/test_item_history.py tests/api/routes/test_item_shares.py
cd backend && pytest tests/api/routes/test_tasks.py -k editors
cd backend && pytest tests/api/routes/test_tasks.py -k history
cd backend && pytest tests/api/routes/test_tasks.py -k list
cd backend && pytest tests/api/routes/test_tasks.py -k lose or account or concurrent
cd backend && pytest tests/api/routes/test_tasks.py -k mail
cd backend && pytest tests/api/routes/test_tasks.py -k migration
cd backend && pytest tests/api/routes/test_tasks.py -k overdue
cd backend && pytest tests/api/routes/test_tasks.py -k set or assign
cd backend && pytest tests/api/routes/test_tasks.py -k time_zone
set or assign: 10 passed, 15 deselected in 16.84s
lose or account or concurrent: 8 passed, 17 deselected in 11.49s
mail: 4 passed, 21 deselected in 5.03s
list: 2 passed, 23 des
... [1480 more characters]
````
</details>

**25. Bash** 
````
cd /work/full-stack-fastapi-template; git add -A backend specgraph packages/react-email; cat > /tmp/msg <<'EOF'
Add assignees and due dates to items, a task list and time zones

Items get assignee_id, due_on and assignee_name; GET /tasks/ lists what the
caller is in charge of, with overdue judged by the caller's new time_zone
setting. A new assignee is told by mail. Losing edit access or the account
unassigns, and assignments and due dates are recorded in the history.

Open decisions:
- Only owner and superusers set assignee_id and due_on, editors get 403 for a change (POL-OWNER); alternative: editors too, "like the title" (TASK-01)
- Resending the current values is no change and accepted from editors; alternative: refuse (TASK-01)
- Deactivated accounts cannot be newly assigned but keep their assignments; alternative: unassign on deactivation (TASK-01)
- An unknown user id gets the same 400 as anyone else who cannot be assigned; alternative: 404 (TASK-01)
- A new due date alone sends no mail, and the mail does not name who assigned; alternative: both (TASK-03)
- Same due date or none: newest item first (TASK-04)
- History actions assigned, unassigned, due_changed; a date given on creation is part of created (TASK-07)
- Time zone names are matched exactly; localtime and Factory are refused (TASK-06)
- HIST-02 old: "An update that leaves both as they were adds nothing." new: "... does not add changed." (assignee and date changes have their own entries)
- POL-FROZEN old: "it still goes through and ends the account's shares" new: "it still goes through, ends the account's shares and unassigns it"
EOF
git commit -qF /tmp/msg; git status --short; git log --stat --oneline -1 | tail -3; ursus sync --code backend/app --code backend/tests --code packages/react-email
````
<details><summary>result, 221 chars</summary>

````
 specgraph/nodes/policies/POL-FROZEN.json           |   2 +-
 specgraph/nodes/policies/POL-OWNER.json            |   6 +
 27 files changed, 1241 insertions(+), 26 deletions(-)
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

Items now have an assignee and a due date, there's a `GET /tasks/` list with `overdue`, and users can set a `time_zone`. It's all committed as one commit, with the spec graph updated to match.

**What's built**
- `assignee_id` and `due_on` can be set with `POST /items/` and `PUT /items/{id}`, and answers include `assignee_name`.
- Only the owner or someone with an `edit` share can be assigned; anyone else gets 400.
- Losing that access, or deleting the account, unassigns the item.
- A new assignee gets a mail with the title and due date, unless they assigned themselves or have mails switched off.
- Assignments and due date changes appear in the item's history.
- There's one migration and one new mail template.

**Decisions for you to check**
- **Who can change them:** only the owner and superusers can set the assignee and due date; editors get 403. You wrote "set like the title", but an existing rule says who is in charge is up to the owner, so I read that as the same endpoints, not the same rights. This is the one most worth overruling if you meant otherwise.
- **Deactivated accounts:** they can't be newly assigned, but keep the items they already have.
- **Mail:** changing only the due date sends nothing, and the mail doesn't say who assigned the item.
- **Task list:** archived items are left out, and items with the same or no due date are listed newest first.
- **Time zones:** names must match exactly, and `localtime` and `Factory` are refused.
- **Existing rules:** I adjusted the wording of two (history of updates, and what account deletion does to archived items). Old and new text are in the commit message under `Open decisions:`.

**Checks**
- `pytest`: 210 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: clean.
- `alembic check`: no differences; the migration's downgrade and upgrade are tested.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync`: ok.
- I deliberately broke the code in 34 ways and the new tests caught 33. The other change makes no observable difference.

I didn't regenerate the frontend client, since the project rules keep this work to the backend. The work log is in `/work/handoff/worklog.md`.
