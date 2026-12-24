# 2 / s5


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head -5; git status --short; ls; ls specgraph specgraph/* .claude/skills /opt/ursus/docs /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 968 chars</summary>

````
Exit code 1
9fedbc5 Add assignee and due day to items, GET /tasks/ and a time zone setting
9663798 Add comments on items and a setting to switch mails off
bc15412 Add archiving of items
1c546fe Add item history and show people by name, not email
bcd42bf Initial commit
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
specgraph/graph.json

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
cd /work/full-stack-fastapi-template; ursus context --outline
````
<details><summary>result, 13161 chars</summary>

````
# Nodes

APP [feature]: Items and the people who use them
  ARCH [feature]: Archive items
    ARCH-01 [behavior]: Owner archives and restores an item
    ARCH-02 [behavior]: The archive is listed only on request
    DM-ARCH [data_model]: Item.archived_at
  COMMENTS [feature]: Comments on an item
    CMT-01 [behavior]: List an item's comments
    CMT-02 [behavior]: Add a comment
    CMT-03 [behavior]: Delete a comment
    CMT-04 [behavior]: A comment mails the others of the conversation
    DM-COMMENT [data_model]: ItemComment table and history actions
  HIST [feature]: History of an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item is recorded
    HIST-03 [behavior]: Sharing and unsharing is recorded
    HIST-04 [behavior]: Shares ended by deleting an account are recorded
  NOTIFY [feature]: Which mails people get
    PREF-01 [behavior]: People switch mails off in their settings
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
  TASKS [feature]: Who does what by when
    DM-TASK [d
... [10661 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files app tests scripts pyproject.toml ../hooks ../.pre-commit-config.yaml ../scripts; cat pyproject.toml
````
<details><summary>result, 4302 chars</summary>

````
../.pre-commit-config.yaml
app/__init__.py
app/alembic/README
app/alembic/env.py
app/alembic/script.py.mako
app/alembic/versions/.keep
app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
app/alembic/versions/1ef8f1b562ab_add_assignee_and_due_day_to_item_and_.py
app/alembic/versions/2ef9996bc621_add_itemevent_table.py
app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
app/alembic/versions/d299a9818021_add_archived_at_to_item.py
app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
app/alembic/versions/df65e9ddc2c4_add_itemcomment_table_and_email_.py
app/alembic/versions/e2412789c190_initialize_models.py
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
app/api/__init__.py
app/api/deps.py
app/api/main.py
app/api/routes/__init__.py
app/api/routes/item_comments.py
app/api/routes/item_history.py
app/api/routes/item_shares.py
app/api/routes/items.py
app/api/routes/login.py
app/api/routes/private.py
app/api/routes/tasks.py
app/api/routes/users.py
app/api/routes/utils.py
app/core/__init__.py
app/core/config.py
app/core/db.py
app/core/security.py
app/crud.py
app/email-templates/item_assigned.html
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
tests/api/routes/test_mail_preferences.py
tests/api/routes/test_private.py
tests/api/routes/test_tasks.py
tests/api/routes/test_users.py
tests/conftest.py
tests/crud/__init__.py
tests/crud/test_user.py
tests/scripts/__init__.py
tests/utils/__init__.py
tests/utils/item.py
tests/utils/user.py
tests/utils/utils.py
../hooks/post_gen_project.py
../scripts/add_latest_release_date.py
../scripts/generate-client.sh
../scripts/prepare_release.py
../scripts/test-local.sh
../scripts/test.sh
[project]
name = "app"
version = "0.1.0"
description = ""
requires-python = ">=3.14,<4.0"
depe
... [1802 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context MANAGE-01 MAIL-01 TASK-03 TASK-04 TASK-05 CMT-02 CMT-04 ITEM-06 ITEM-07 ARCH-01 PREF-01 HIST-02 HIST-03 DM-EVENT
````
<details><summary>result, 25843 chars</summary>

````
# MANAGE-01 [behavior]: Owner shares an item by email

When the owner or a superuser sends POST /items/{id}/shares with `email` and `permission` for an active user who has no share yet, the share is stored and returned with 200 as {item_id, user_id, email, permission}.
- Request model ItemShareCreate: email EmailStr (max 255), permission SharePermission, both required. Response model ItemSharePublic; `email` is the recipient's current email from the user table.
- Decision: the recipient is found with crud.get_user_by_email (exact match, as login does).
- Routes go in a new module app/api/routes/item_shares.py (router prefix /items, tags ['items']), registered in app/api/main.py.
- A superuser may create a share for any non-owner, including themselves.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE-MANAGE
Depends on: DM-SHARE

# MAIL-01 [behavior]: First share emails the recipient

When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it, unless they shared it with themselves or have switched mails off; changing or repeating an existing share sends nothing.
- `Who shared it` is the caller (also when a superuser shares another's item): named as POL-NAMES says, never by email address.
- Decision: sharing again after the share was removed is a first share and emails again.
- render_email_template does not autoescape and title and name are user input: pass html.escape()d item_title and shared_by to the template (not to the subject).
- The subject is `{PROJECT_NAME} - {shared_by} shared "{item_title}" with you`, with runs of whitespace/newlines collapsed to one space. The body links to settings.FRONTEND_HOST.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-MAIL
In: SHARE-MAIL
Depends on: MANAGE-02

# TASK-03 [behavior]: Losing edit access or the account ends the assignment

When the assignee's share is removed (by the owner, a superuser or themselves), is changed to view, or their account is deleted, the item is assigned to nobody.
- The item gets the history entry changed by whoever caused it, in the same transaction, in addition to the entry for the share. When an account is deleted this includes archived items.
- Deactivating an account keeps the assignment.
- The due day stays.

Rules: the shared ones
In: TASKS
Depends on: DATA-02, MANAGE-02, MANAGE-05, TASK-01

# TASK-04 [behavior]: A new assignee is told by mail

When an item gets an assignee it did n
... [23343 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/crud.py app/models.py
````
<details><summary>result, 24269 chars</summary>

````
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Any
from zoneinfo import ZoneInfo

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemComment,
    ItemCreate,
    ItemEvent,
    ItemShare,
    ItemUpdate,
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
        # Prevent timing attacks by running password verification even when user doesn't exist
        # This ensures the response time is similar whether or not the email exists
        verify_password(password, DUMMY_HASH)
        return None
    verified, updated_password_hash = verify_password(password, db_user.hashed_password)
    if not verified:
        return None
    if updated_password_hash:
        db_user.hashed_password = updated_password_hash
        session.add(db_user)
        session.commit()
        session.refr
... [21769 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/{items,item_shares,item_comments,tasks,utils,users}.py app/api/main.py app/api/deps.py app/utils.py app/email-templates/item_assigned.html app/core/config.py
````
<details><summary>result, 2228 chars</summary>

````
<persisted-output>
Output too large (46.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/b1b3cb41-9f00-445c-aef4-ffbfd2109330/tool-results/bhda6ujsh.txt

Preview (start and end):
import logging
import uuid
from collections.abc import Sequence
from typing import Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.core.config import settings
from app.models import (
    Item,
    ItemAccess,
    ItemCreate,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
[… 44.9KB omitted …]
    @model_validator(mode="after")
    def _set_default_emails_from(self) -> Self:
        if not self.EMAILS_FROM_NAME:
            self.EMAILS_FROM_NAME = self.PROJECT_NAME
        return self

    EMAIL_RESET_TOKEN_EXPIRE_HOURS: int = 48

    @computed_field  # type: ignore[prop-decorator]
    @property
    def emails_enabled(self) -> bool:
        return bool(self.SMTP_HOST and self.EMAILS_FROM_EMAIL)

    EMAIL_TEST_USER: EmailStr = "test@example.com"
    FIRST_SUPERUSER: EmailStr
    FIRST_SUPERUSER_PASSWORD: str

    def _check_default_secret(self, var_name: str, value: str | None) -> None:
        if value == "changethis":
            message = (
                f'The value of {var_name} is "changethis", '
                "for security, please change it, at least for deployments."
            )
            if self.FASTAPI_ENV == "development":
                warnings.warn(message, stacklevel=1)
            else:
                raise ValueError(message)

    @model_validator(mode="after")
    def _enforce_non_default_secrets(self) -> Self:
        self._check_default_secret("SECRET_KEY", self.SECRET_KEY)
        for host in self.DATABASE_URL.hosts():
            self._check_default_secret("DATABASE_URL password", host["password"])
        self._check_default_secret(
            "FIRST_SUPERUSER_PASSWORD", self.FIRST_SUPERUSER_PASSWORD
        )

        return self


settings = Settings()  # type: ignore # ty: ignore[unused-ignore-comment]
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/{items,item_shares}.py app/api/main.py app/api/deps.py
````
<details><summary>result, 16348 chars</summary>

````
import logging
import uuid
from collections.abc import Sequence
from typing import Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.core.config import settings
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
from app.utils import generate_item_assigned_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def public_item(
    item: Item, access: ItemAccess, names: dict[uuid.UUID, str]
) -> ItemPublic:
    name = names.get(item.assignee_id) if item.assignee_id else None
    return ItemPublic.model_validate(
        item, update={"access": access, "assignee_name": name}
    )


def to_public(session: SessionDep, item: Item, access: ItemAccess) -> ItemPublic:
    names = crud.get_assignee_names(session=session, items=[item])
    return public_item(item, access, names)


def to_public_list(
    session: SessionDep, current_user: User, items: Sequence[Item]
) -> list[ItemPublic]:
    """
    Items as the API returns them to the user, in the given order.

    An item the user has lost access to since it was read is dropped.
    """
    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
    names = crud.get_assignee_names(session=session, items=items)
    return [
        public_item(item, accesses[item.id], names)
        for item in items
        if item.id in accesses
    ]


def not_assignable() -> HTTPException:
    return HTTPException(
        status_code=400,
        detail="Item can only be assigned to its owner or somebody who can edit it",
    )


def send_item_assigned_email(
    *, email_to: str, item_title: str, due_on: str | None
) -> None:
    """
    Send the assignment notification. Runs in the background and never raises.
    """
    try:
        email_data = generate_item_assigned_email(
            email_to=email_to, item_title=item_title, due_on=due_on
        )
        send_email(
            email_to=email_to,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    except Exception:
        logger.exception("Could not send the item assigned email")


def get_item_and_access(
    session: SessionDep, current
... [13848 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/{item_comments,tasks}.py app/utils.py app/email-templates/item_assigned.html; cat tests/conftest.py tests/utils/*.py; sed -n 1,80p tests/api/routes/test_tasks.py; ls app/email-templates; ls ../packages
````
<details><summary>result, 26317 chars</summary>

````
import logging
import uuid
from typing import Annotated, Any

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.api.routes.items import ensure_not_archived, get_item_and_access
from app.core.config import settings
from app.models import (
    Item,
    ItemComment,
    ItemCommentCreate,
    ItemCommentPublic,
    ItemCommentsPublic,
    Message,
    User,
)
from app.utils import generate_item_commented_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def get_item_for_comments(
    session: SessionDep, current_user: User, id: uuid.UUID, *, lock: bool = False
) -> Item:
    """
    Load an item whose comments the user may see, or raise 404 or 403.

    Superusers get no further than anyone else here.
    """
    item, _ = get_item_and_access(session, current_user, id, lock=lock)
    if not crud.get_item_access(
        session=session, user=current_user, item=item, superuser_rights=False
    ):
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return item


def send_item_commented_email(
    *, email_to: str, item_title: str, author_name: str
) -> None:
    """
    Send the comment notification. Runs in the background and never raises.
    """
    try:
        email_data = generate_item_commented_email(
            email_to=email_to, item_title=item_title, author_name=author_name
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
) -> Any:
    """
    Retrieve the comments on an item, oldest first.
    """
    get_item_for_comments(session, current_user, id)
    count_statement = (
        select(func.count()).select_from(ItemComment).where(ItemComment.item_id == id)
    )
    count = session.exec(count_statement).one()
    statement = (
        select(ItemComment, User)
        .join(User, col(User.id) == col(ItemComment.author_id), isouter=True)
        .where(ItemComment.i
... [23817 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context MANAGE-03 CMT-01 TASK-02 DATA-02 --rule-titles | head -80; ursus show ITEM-04 CMT-03 HIST-01; cat .pre-commit-config.yaml; ls .git/hooks | grep -v sample
````
<details><summary>result, 11382 chars</summary>

````
# MANAGE-03 [behavior]: Sharing with the owner or an unknown person is refused

When POST /items/{id}/shares names the item's owner it gets 400; when the email belongs to nobody or to a deactivated account it gets 404; in both cases nothing is stored and no email is sent.
- Details: `Cannot share an item with its owner` (400); `User not found` (404), identical for unknown and deactivated.
- Check the user (exists and active) before the owner check. A superuser naming the owner also gets 400.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# CMT-01 [behavior]: List an item's comments

When the owner or somebody the item is shared with calls GET /items/{id}/comments, they get {data, count} with one {id, text, author_name, created_at, mine} per comment of that item, oldest first. author_name is the author's name as shown to people; mine says whether the caller wrote it. skip (default 0) and limit (default 100) page data while count is the total; a negative skip or limit, or a limit above 100, is 422. Archived items can be read too.

Rules: the shared ones, POL-BACKEND, DEC-ACCESS
In: COMMENTS
Implements: DOM-ACCESS
Depends on: DM-COMMENT

# TASK-02 [behavior]: Only the owner or an editor can be assigned

When assignee_id is set to anyone other than the item's owner or somebody who has it shared with edit, the answer is 400 'Item can only be assigned to its owner or somebody who can edit it' and nothing is created or changed.
- The superuser role counts for nothing here: a superuser can be assigned only as owner or with an edit share.
- A deactivated account that is the owner or has an edit share can be assigned; it gets no mail and shows as Former member.
- The 400 comes after 404, 403 and 409. An assignee_id equal to the stored one is not checked again.

Rules: the shared ones
In: TASKS
Depends on: TASK-01

# DATA-02 [behavior]: Shares disappear with the item or either account

When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.
- Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.
- Deactivating an account (is_active=false) removes nothing.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS
In: SHARE-DATA
Depends on: DM-SHARE

# Binding: contracts

## DOM-ACCESS [domain]: Item access levels

A user's access to an item is exa
... [8882 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; grep -n "created_at\|String(32)\|Enum\|Check" backend/app/alembic/versions/df65*.py backend/app/alembic/versions/2ef9*.py; python -c "
import inspect, emails.backend.smtp as s; print(inspect.getsource(s.SMTPBackend.sendmail))"
ursus show POL-BACKEND DEC-ACCESS DEC-MAIL TASKS NOTIFY POL-MAIL DM-EVENT | grep -A12 "links"; ursus show HIST-03 --help | head; ursus new --help | tail -30; ursus edit --help; cat specgraph/graph.json | head -60
````
<details><summary>result, 10427 chars</summary>

````
backend/app/alembic/versions/df65e9ddc2c4_add_itemcomment_table_and_email_.py:27:    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
    def sendmail(self, from_addr: str, to_addrs: str | list[str],
                 msg: Any, mail_options: list[str] | None = None,
                 rcpt_options: list[str] | None = None) -> SMTPResponse | None:

        if not to_addrs:
            return None

        if not isinstance(to_addrs, (list, tuple)):
            to_addrs = [to_addrs, ]

        send = self.retry_on_disconnect(self._send)

        response = send(from_addr=from_addr,
                        to_addrs=to_addrs,
                        msg=msg.as_bytes(),
                        mail_options=mail_options or self.mail_options,
                        rcpt_options=rcpt_options)

        if response and not self.fail_silently:
            response.raise_if_needed()

        return response

--- links out:
constrains	COMMENTS	Comments on an item
constrains	HIST	History of an item
constrains	NOTIFY	Which mails people get
constrains	SHARE	Share items with other users
--- linked from:

# DEC-ACCESS [decision]: One function decides item access

Access is computed in one place, `get_item_access` in backend/app/crud.py. Read, update, delete, share-management and comment routes all decide from its result instead of comparing owner_id inline; comment routes, and whatever concerns comments, ask it to leave the superuser role out. `ItemAccess` (StrEnum: owner, edit, view) is in app/models.py. The one comparison of owner_id beside it is whether the caller may delete another person's comment.
--- links out:
constrains	COMMENTS	Comments on an item
constrains	SHARE-ITEMS	Item endpoints for shared users
constrains	SHARE-MANAGE	Share management endpoints
--- linked from:

# DEC-MAIL [decision]: Notification mail is sent in the background and may fail silently

After the change is committed, the route schedules notification mail (sharing, commenting, assigning) with FastAPI BackgroundTasks, only when settings.emails_enabled. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows, per recipient. The route module imports send_email from app.utils by name, so tests patch it there. Tests of sharing, commenting and assigning must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.
--- links out:
constrains	CMT-04	A c
... [7927 more characters]
````
</details>

I've read the graph and the code and settled the design. Now I'm writing the new nodes into the graph before touching code.


**12. Bash** 
````
cat > /tmp/g.sh <<'EOF'
set -e
ursus new feature OVERVIEW --parent APP --title "The morning overview" --description "Where somebody stands in numbers, and the daily reminder of what is due. Backend only (backend/); all paths are below /api/v1."
ursus new feature HANDOVER --parent APP --title "Handing an item over" --description "An item gets another owner. Backend only (backend/); all paths are below /api/v1."

ursus new behavior OVER-01 --parent OVERVIEW --title "GET /overview/ tells people in numbers where they stand" \
 --expectation "When somebody calls GET /overview/, the answer is 200 with {items, overdue, due_this_week, new_comments}, all about the caller and none counting an archived item. items: items the caller owns or has a share on, each once. overdue: items assigned to the caller with due_on before today. due_this_week: items assigned to the caller with due_on today or on one of the six days after. new_comments: comments not written by the caller, on items the caller owns or has a share on, written today or on one of the six days before." \
 --constraint "Today and the seven days of new comments are calendar days in the caller's time zone." \
 --constraint "The superuser role counts for nothing in these numbers: a superuser's items and new_comments cover only their own and shared items." \
 --constraint "Comments of a deleted account are comments of others." \
 --link depends_on:DM-TASK --link depends_on:DM-COMMENT --link depends_on:DM-SHARE --link depends_on:TIME-01 --link implements:DOM-ACCESS \
 --verification "cd backend && pytest tests/api/routes/test_overview.py -k overview" \
 --assert "items counts own and shared items once, for superusers too" \
 --assert "overdue and due_this_week count only items assigned to the caller, today through the sixth day after, by the caller's time zone" \
 --assert "new_comments counts others' comments of the last seven local days on own and shared items only" \
 --assert "archived items count in no number"

ursus new behavior REM-01 --parent OVERVIEW --title "The daily reminder mails people what is overdue or due today" \
 --expectation "When a superuser calls POST /overview/reminders, every active person with items assigned to them that are not archived and are overdue or due today gets one mail listing the title and due day (YYYY-MM-DD) of each of them, unless they have switched mails off; the answer is 200 with {sent}, the number of mails the mail server accepted. Anyone else gets 403 and nothing is sent." \
 --constraint "Today is the day in the recipient's time zone." \
 --constraint "A reminder is about a due day, not about something somebody did: the superuser who calls gets their own like everyone else." \
 --constraint "The mails are sent while the request runs, so that they can be counted. One that fails (an error, or refused by the server) is logged, not counted, and does not stop the others. With mail not configured, nothing is sent and sent is 0." \
 --constraint "Every call sends 
... [5042 more characters]
````
<details><summary>result, 1522 chars</summary>

````
0
created nodes/features/OVERVIEW.json
created nodes/features/HANDOVER.json
created nodes/behaviors/OVER-01.json
created nodes/behaviors/REM-01.json
created nodes/behaviors/XFER-01.json
created nodes/behaviors/XFER-02.json
linked
linked
linked
linked
linked
edited
edited
edited
edited
edited
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, POL-NAMES, POL-HISTORY, OVERVIEW, HANDOVER, OVER-01, REM-01, XFER-01, XFER-02
Changed, but not in what they say: POL-BACKEND, APP

Not edited, but built on a change. Read each one:
ARCH-01	Owner archives and restores an item	via DOM-ACCESS
CMT-01	List an item's comments	via DOM-ACCESS
CMT-02	Add a comment	via DOM-ACCESS
CMT-03	Delete a comment	via DOM-ACCESS
HIST-01	Read an item's history	via DOM-ACCESS
TASK-01	Assignee and due day are set like the title	via DOM-ACCESS
TASK-05	GET /tasks/ lists what is assigned to me	via DOM-ACCESS

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 30 nodes
DEC-ACCESS	One function decides item access	binds 22 nodes
DEC-MAIL	Notification mail is sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, CMT-04, TASK-04
POL-NAMES	People see names, never each other's email address	binds 50 nodes
POL-HISTORY	Whatever is done to an item is in its history	binds 50 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
ok: 0 error(s), 0 warning(s)
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/packages/react-email; git ls-files; cat package.json; cat $(git ls-files | grep -i 'assigned'); ls node_modules ../../node_modules/.bin | grep -i email
````
<details><summary>result, 2582 chars</summary>

````
biome.json
emails/item_assigned.tsx
emails/item_commented.tsx
emails/item_shared.tsx
emails/new_account.tsx
emails/reset_password.tsx
emails/test_email.tsx
package.json
tsconfig.json
ui/Button.tsx
ui/Callout.tsx
ui/Heading.tsx
ui/Layout.tsx
ui/Link.tsx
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
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type ItemAssignedProps = {
  project_name: string
  item_title: string
  due_on: string
  link: string
}

export default function ItemAssigned({
  project_name = "{{ project_name }}",
  item_title = "{{ item_title }}",
  due_on = "{{ due_on }}",
  link = "{{ link }}",
}: ItemAssignedProps) {
  return (
    <Layout
      title={`${project_name} - Item assigned to you`}
      preview={`An item was assigned to you on ${project_name}`}
      project_name={project_name}
      canSwitchOff
    >
      <Heading>An item was assigned to you</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        You are now responsible for an item on {project_name}:
      </Text>
      <Callout>
        <Detail label="Item" value={item_title} />
        <Detail label="Due on" value={due_on} />
      </Callout>
      <Text style={bodyTextStyle}>Sign in to your dashboard to see it:</Text>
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
  margi
... [82 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template && cat > packages/react-email/emails/item_transferred.tsx <<'EOF'
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type ItemTransferredProps = {
  project_name: string
  item_title: string
  transferred_by: string
  link: string
}

export default function ItemTransferred({
  project_name = "{{ project_name }}",
  item_title = "{{ item_title }}",
  transferred_by = "{{ transferred_by }}",
  link = "{{ link }}",
}: ItemTransferredProps) {
  return (
    <Layout
      title={`${project_name} - Item handed over to you`}
      preview={`An item was handed over to you on ${project_name}`}
      project_name={project_name}
      canSwitchOff
    >
      <Heading>An item is now yours</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        You are now the owner of an item on {project_name}:
      </Text>
      <Callout>
        <Detail label="Item" value={item_title} />
        <Detail label="Handed over by" value={transferred_by} />
      </Callout>
      <Text style={bodyTextStyle}>Sign in to your dashboard to see it:</Text>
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
EOF
cat > packages/react-email/emails/item_reminder.tsx <<'EOF'
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type ItemReminderProps = {
  project_name: string
  link: string
}

export default function ItemReminder({
  project_name = "{{ project_name }}",
  link = "{{ link }}",
}: ItemReminderProps) {
  return (
    <Layout
      title={`${project_name} - Your items that are due`}
      preview={`Items of yours are due on ${project_name}`}
      project_name={project_name}
      canSwitchOff
    >
      <Heading>Your items that are due</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        These items on {project_name} are overdue or due today:
      </Text>
      <Callout>
        {"{% for item in items %}"}
        <Detail label="{{ item.due_on }}" value="{{ item.title }}" />
        {"{% endfor %}"}
      </Callout>
      <Text style={bodyTextStyle}>Sign in to your dashboard to see them:</Text>
      <LinkButton href={link}>Go to Dashboard</LinkButto
... [742 more characters]
````
<details><summary>result, 1987 chars</summary>

````
rendering reset_password.cjs
rendering test_email.cjs
✔ Rendered all files
Copying static files
✔ Copying static files
email-templates
├── item_assigned.html
├── item_commented.html
├── item_reminder.html
├── item_shared.html
├── item_transferred.html
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
 M specgraph/graph.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-BACKEND.json
 M specgraph/nodes/policies/POL-HISTORY.json
 M specgraph/nodes/policies/POL-NAMES.json
?? backend/app/email-templates/item_reminder.html
?? backend/app/email-templates/item_transferred.html
?? packages/react-email/emails/item_reminder.tsx
?? packages/react-email/emails/item_transferred.tsx
?? specgraph/nodes/behaviors/OVER-01.json
?? specgraph/nodes/behaviors/REM-01.json
?? specgraph/nodes/behaviors/XFER-01.json
?? specgraph/nodes/behaviors/XFER-02.json
?? specgraph/nodes/features/HANDOVER.json
?? specgraph/nodes/features/OVERVIEW.json
{% for item in items %}<p style="font-size:14px;line-height:24px;margin:12px 0;margin-top:12px;margin-right:0;margin-bottom:12px;margin-left:0"><span style="color:#64748b;font-size:11px;font-weight:700;letter-spacing:1px;line-height:16px;text-transform:uppercase">{{ item.due_on }}</span><br/><span style="color:#1e293b;font-family:Consolas, &quot;Courier New&quot;, monospace;font-size:14px;font-weigh
{% endfor %}</td></tr></tbody></table><p style="font-size:15px;line-height:26px;color:#334155;margin:0 0 18px;margin-top:0;margin-right:0;margin-bottom:18px;margin-left:0">Sign in to your dashboard to see them:</p><a href="{{ link }}" style="line-height:20px;text-decoration:none;display:inline-block;max-width:100%;mso-padding-alt:0px;background-color:#00796b;border-radius:6px;color:#ffffff;font-size
1
Checked 8 files in 11ms. No fixes applied.
````
</details>

**15. Bash** 
````
cat > /tmp/code.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "backend/app/models.py"
sub(m, '    comment_deleted = "comment_deleted"\n', '    comment_deleted = "comment_deleted"\n    transferred = "transferred"\n')
sub(m, '''# Generic message
''', '''# Properties to receive when handing an item to somebody else
class ItemTransfer(SQLModel):
    email: EmailStr = Field(max_length=255)


# Where the caller stands, in numbers
class OverviewPublic(SQLModel):
    items: int
    overdue: int
    due_this_week: int
    new_comments: int


class RemindersPublic(SQLModel):
    sent: int


# Generic message
''')

c = "backend/app/crud.py"
sub(c, "from sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, delete, select, update\n",
"from sqlalchemy import ColumnElement\nfrom sqlalchemy.dialects.postgresql import insert\nfrom sqlmodel import Session, col, delete, exists, or_, select, update\n")
sub(c, '''def wants_mail(user: User, *, actor_id: uuid.UUID) -> bool:''', '''def wants_mail(user: User, *, actor_id: uuid.UUID | None) -> bool:''')
sub(c, '''    `actor_id` is who did what the mail is about. Every such mail asks here.''', '''    `actor_id` is who did what the mail is about, None if nobody did anything,
    as with a reminder of a due day. Every such mail asks here.''')
sub(c, '''def get_item_accesses(''', '''def is_shared_with(user_id: uuid.UUID) -> ColumnElement[bool]:
    """
    Query filter: items the user has a share on.
    """
    return exists().where(
        col(ItemShare.item_id) == col(Item.id), col(ItemShare.user_id) == user_id
    )


def is_own_or_shared(user_id: uuid.UUID) -> ColumnElement[bool]:
    """
    Query filter: items that are the user's or shared with them.

    The superuser role counts for nothing here.
    """
    return or_(col(Item.owner_id) == user_id, is_shared_with(user_id))


def get_item_accesses(''')
sub(c, '''def delete_user(''', '''def transfer_item(
    *, session: Session, db_item: Item, new_owner_id: uuid.UUID, actor_id: uuid.UUID
) -> Item:
    """
    Make somebody else the owner. The previous owner keeps the item with `edit`.

    The caller loads `db_item` with a row lock and has checked that the new owner
    is not the owner already.
    """
    item_id = db_item.id
    previous_owner_id = db_item.owner_id
    # An owner has no share
    statement = (
        delete(ItemShare)
        .where(
            col(ItemShare.item_id) == item_id, col(ItemShare.user_id) == new_owner_id
        )
        .returning(col(ItemShare.user_id))
    )
    if session.exec(statement).first() is not None:
        _record_item_event(
            session, item_id=item_id, actor_id=actor_id, action=ItemAction.unshared
        )
    db_item.owner_id = new_owner_id
    session.add(db_item)
    session.add(
        ItemShare(
         
... [11966 more characters]
````
<details><summary>result, 105 chars</summary>

````
24 files left unchanged
All checks passed!
Success: no issues found in 24 source files
All checks passed!
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 1,110p tests/api/routes/test_item_shares.py; grep -n "def entries" -A20 tests/api/routes/test_item_history.py; grep -n "^ITEMS\|^USERS" tests/api/routes/test_item_history.py
````
<details><summary>result, 4042 chars</summary>

````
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
    ItemEvent,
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
    item: Item,
    user: User,
    permission: SharePermission = SharePermission.view,
) -> None:
    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
    db.commit()


def shares_of(db: Session, item: Item) -> dict[uuid.UUID, str]:
    db.expire_all()
    statement = select(ItemShare).where(ItemShare.item_id == item.id)
    return {share.user_id: share.permission for share in db.exec(statement).all()}


def shares_url(item: Item) -> str:
    return f"{ITEMS}/{item.id}/shares"


def share_body(user: User, permission: str = "view") -> dict[str, str]:
    return {"e
... [1542 more characters]
````
</details>

**17. Bash** 
````
cat > tests/api/routes/test_overview.py <<'EOF'
"""
GET /overview/ and POST /overview/reminders.
"""

import uuid
from collections.abc import Generator
from datetime import UTC, date, datetime, timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, update

from app.core.config import settings
from app.models import Item, ItemComment, SharePermission, User, get_datetime_utc
from tests.api.routes.test_item_shares import (
    add_share,
    headers_for,
    make_item,
    make_user,
)

OVERVIEW = f"{settings.API_V1_STR}/overview/"
REMINDERS = f"{settings.API_V1_STR}/overview/reminders"
# 10 March in UTC, already 11 March in Kiritimati (UTC+14), and in Pago Pago
# (UTC-11) still 9 March
NOW = datetime(2030, 3, 10, 10, 30, tzinfo=UTC)
TODAY = date(2030, 3, 10)


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with (
        patch("app.api.routes.overview.send_email", return_value=True) as mock,
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


@pytest.fixture
def now() -> Generator[None]:
    with patch("app.crud.get_datetime_utc", return_value=NOW):
        yield


def add_item(
    db: Session,
    owner: User,
    *,
    title: str = "Tea",
    assignee: User | None = None,
    due_on: date | None = None,
    archived: bool = False,
) -> Item:
    item = Item(
        title=title,
        owner_id=owner.id,
        assignee_id=assignee.id if assignee else None,
        due_on=due_on,
        archived_at=get_datetime_utc() if archived else None,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def add_comment(db: Session, item: Item, author: User | None, at: datetime) -> None:
    author_id = author.id if author else None
    db.add(
        ItemComment(item_id=item.id, author_id=author_id, text="Hi", created_at=at)
    )
    db.commit()


def overview(client: TestClient, db: Session, user: User) -> Any:
    response = client.get(OVERVIEW, headers=headers_for(client, db, user))
    assert response.status_code == 200, response.text
    return response.json()


@pytest.mark.parametrize("is_superuser", [False, True])
def test_overview_counts_own_and_shared_items(
    client: TestClient, db: Session, is_superuser: bool
) -> None:
    me = make_user(db, is_superuser=is_superuser)
    other = make_user(db)
    add_item(db, me)
    add_item(db, me, archived=True)
    add_share(db, add_item(db, other), me)
    add_share(db, add_item(db, other), me, SharePermission.edit)
    add_share(db, add_item(db, other, archived=True), me)
    # Shared by me with somebody: still one item
    add_share(db, add_item(db, me), other)
    add_item(db, other)

    assert overview(client, db, me) == {
        "items": 4,
        "overdue": 0,
        "due_this_week": 0,
        "new_c
... [18682 more characters]
````
<details><summary>result, 957 chars</summary>

````
1 file reformatted, 47 files left unchanged
F401 [*] `tests.api.routes.test_item_shares.make_item` imported but unused
  --> tests/api/routes/test_overview.py:20:5
   |
18 |     add_share,
19 |     headers_for,
20 |     make_item,
   |     ^^^^^^^^^
21 |     make_user,
22 | )
   |
help: Remove unused import: `tests.api.routes.test_item_shares.make_item`
   |
19 |     headers_for,
   -     make_item,
20 |     make_user,
   |

Found 1 error.
[*] 1 fixable with `--fix`.
Command did not complete within its 120s timeout and was moved to the background (ID: bxbnxvje7). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/b1b3cb41-9f00-445c-aef4-ffbfd2109330/tasks/bxbnxvje7.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

The feature and its tests are written and lint is nearly clean. The full test run is slow, so I'm checking whether something is blocking on a database lock.


**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat /tmp/claude-0/-work-full-stack-fastapi-template/b1b3cb41-9f00-445c-aef4-ffbfd2109330/tasks/bxbnxvje7.output; sed -i '/^    make_item,$/d' tests/api/routes/test_overview.py; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,wait_event,left(query,150) from pg_stat_activity where datname=current_database()"
````
<details><summary>result, 1722 chars</summary>

````
1 file reformatted, 47 files left unchanged
F401 [*] `tests.api.routes.test_item_shares.make_item` imported but unused
  --> tests/api/routes/test_overview.py:20:5
   |
18 |     add_share,
19 |     headers_for,
20 |     make_item,
   |     ^^^^^^^^^
21 |     make_user,
22 | )
   |
help: Remove unused import: `tests.api.routes.test_item_shares.make_item`
   |
19 |     headers_for,
   -     make_item,
20 |     make_user,
   |

Found 1 error.
[*] 1 fixable with `--fix`.
  pid  |        state        | wait_event_type | wait_event |                                                                          left                                                                          
-------+---------------------+-----------------+------------+--------------------------------------------------------------------------------------------------------------------------------------------------------
  5297 | active              |                 |            | select pid,state,wait_event_type,wait_event,left(query,150) from pg_stat_activity where datname=current_database()
 13723 | idle in transaction | Client          | ClientRead | SELECT "user".email, "user".is_active, "user".is_superuser, "user".full_name, "user".id, "user".hashed_password, "user".created_at, "user".email_notif
 13120 | idle                | Client          | ClientRead | COMMIT
 13233 | idle                | Client          | ClientRead | ROLLBACK
 13235 | idle in transaction | Client          | ClientRead | SELECT "user".email, "user".is_active, "user".is_superuser, "user".full_name, "user".id, "user".hashed_password, "user".created_at, "user".email_notif
 13234 | idle                | Client          | ClientRead | ROLLBACK
(6 rows)
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sleep 100; cat /tmp/claude-0/-work-full-stack-fastapi-template/b1b3cb41-9f00-445c-aef4-ffbfd2109330/tasks/bxbnxvje7.output | tail -30; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event,now()-xact_start,left(query,150) from pg_stat_activity where datname=current_database()"
````
<details><summary>result, 2305 chars</summary>

````
tests/api/routes/test_mail_preferences.py: 6 warnings
tests/api/routes/test_overview.py: 12 warnings
tests/api/routes/test_tasks.py: 29 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 14 warnings
tests/api/routes/test_item_comments.py: 25 warnings
tests/api/routes/test_item_history.py: 21 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_item_transfer.py: 15 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_mail_preferences.py: 7 warnings
tests/api/routes/test_overview.py: 19 warnings
tests/api/routes/test_tasks.py: 35 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all
FAILED tests/api/routes/test_overview.py::test_reminder_lists_what_is_overdue_or_due_today
FAILED tests/api/routes/test_overview.py::test_reminder_goes_by_the_recipients_day
3 failed, 230 passed, 393 warnings in 169.25s (0:02:49)

[exited with code 0]
  pid  | state  | wait_event | ?column? |                                                        left                                                         
-------+--------+------------+----------+---------------------------------------------------------------------------------------------------------------------
 18361 | active |            | 00:00:00 | select pid,state,wait_event,now()-xact_start,left(query,150) from pg_stat_activity where datname=current_database()
(1 row)
````
</details>

**20. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) The full `pytest` run takes about 3 minutes, longer than the tool's default 2 minute timeout; the first run moved to the background. No workaround needed beyond waiting.
EOF
cd /work/full-stack-fastapi-template/backend; timeout 500 pytest -q -p no:warnings tests/api/routes/test_items_sharing.py tests/api/routes/test_overview.py 2>&1 | grep -v "^ *$" | grep -E "^E|Error|def test|passed|failed|^>" | head -60; grep -n -B5 -A20 "def test_list_items_default_superuser_sees_all" tests/api/routes/test_items_sharing.py
````
<details><summary>result, 1994 chars</summary>

````
    def test_reminder_lists_what_is_overdue_or_due_today(
>       assert remind(client, superuser_token_headers) == 2
E       AssertionError: assert 0 == 2
E        +  where 0 = remind(<starlette.testclient.TestClient object at 0x7f7eb8d296d0>, {'Authorization': 'Bearer <token of a local test login>'})
tests/api/routes/test_overview.py:235: AssertionError
    def test_reminder_goes_by_the_recipients_day(
>       assert remind(client, superuser_token_headers) == 1
E       AssertionError: assert 0 == 1
E        +  where 0 = remind(<starlette.testclient.TestClient object at 0x7f7eb8d296d0>, {'Authorization': 'Bearer <token of a local test login>'})
tests/api/routes/test_overview.py:266: AssertionError
2 failed, 37 passed in 12.91s
286-
287-    assert content["count"] == 1
288-    assert entries(content) == {str(own.id): "owner"}
289-
290-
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
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n "fixture" -A14 tests/api/routes/test_item_archive.py | head -60; grep -rn "archived_at" tests | head -30
````
<details><summary>result, 2613 chars</summary>

````
30:@pytest.fixture(autouse=True)
31-def send_email() -> Generator[MagicMock]:
32-    with patch("app.api.routes.item_shares.send_email") as mock:
33-        yield mock
34-
35-
36-class Shared:
37-    """An item with its owner, an editor, a viewer, a superuser and a stranger."""
38-
39-    def __init__(self, client: TestClient, db: Session) -> None:
40-        self.item, self.owner = make_item(db)
41-        self.item_id = self.item.id
42-        self.url = f"{ITEMS}/{self.item_id}"
43-        self.editor = make_user(db)
44-        self.viewer = make_user(db)
tests/api/routes/test_tasks.py:97:        archived_at=get_datetime_utc() if archived else None,
tests/api/routes/test_item_archive.py:61:        .values(archived_at=get_datetime_utc())
tests/api/routes/test_item_archive.py:82:        assert datetime.fromisoformat(archived["archived_at"]).tzinfo
tests/api/routes/test_item_archive.py:92:        assert restored["archived_at"] is None
tests/api/routes/test_item_archive.py:130:        "archived_at": "2020-01-01T00:00:00Z",
tests/api/routes/test_item_archive.py:137:    assert response.json()["archived_at"] is None
tests/api/routes/test_item_archive.py:144:def test_archived_at_is_only_set_by_archiving(client: TestClient, db: Session) -> None:
tests/api/routes/test_item_archive.py:146:    sent = {"title": "Tea", "archived_at": "2020-01-01T00:00:00Z"}
tests/api/routes/test_item_archive.py:149:    assert response.json()["archived_at"] is None
tests/api/routes/test_item_archive.py:152:    assert response.json()["archived_at"] is None
tests/api/routes/test_item_archive.py:153:    assert client.get(url, headers=headers).json()["archived_at"] is None
tests/api/routes/test_item_archive.py:270:        assert response.json()["archived_at"]
tests/api/routes/test_item_archive.py:313:        .values(archived_at=get_datetime_utc()),
tests/api/routes/test_item_archive.py:331:        update(Item).where(col(Item.id) == item.id).values(archived_at=value),
tests/api/routes/test_item_archive.py:335:    stored = state(db, item.id)["archived_at"]
tests/api/routes/test_item_archive.py:354:    assert response.json()["archived_at"] is None
tests/api/routes/test_item_comments.py:47:    db.exec(update(Item).values(archived_at=None))
tests/api/routes/test_item_comments.py:104:            .values(archived_at=get_datetime_utc())
tests/api/routes/test_item_comments.py:320:        .values(archived_at=get_datetime_utc()),
tests/api/routes/test_item_transfer.py:191:    item.archived_at = get_
... [113 more characters]
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 40,52p tests/api/routes/test_item_comments.py; python - <<'EOF'
p="app/api/routes/overview.py"
s=open(p).read()
s=s.replace("latest_today = get_datetime_utc().date() + timedelta(days=1)",'latest_today = crud.today_in("UTC") + timedelta(days=1)')
s=s.replace("    User,\n    get_datetime_utc,\n)","    User,\n)")
open(p,"w").write(s)
cleanup='''@pytest.fixture(autouse=True)
def unarchive(db: Session) -> Generator[None]:
    """Other tests count every item: leave none archived."""
    yield
    db.exec(update(Item).values(archived_at=None))
    db.commit()


'''
p="tests/api/routes/test_overview.py"
s=open(p).read()
s=s.replace("@pytest.fixture\ndef now()",cleanup+"@pytest.fixture\ndef now()")
open(p,"w").write(s)
p="tests/api/routes/test_item_transfer.py"
s=open(p).read()
s=s.replace("def transfer(\n",cleanup+"def transfer(\n",1).replace("from sqlmodel import Session\n","from sqlmodel import Session, update\n")
open(p,"w").write(s)
EOF
ruff format app tests; ruff check app tests; ruff format app --check; mypy app | tail -1; ty check app | tail -1; timeout 500 pytest -q -p no:warnings 2>&1 | tail -8
````
<details><summary>result, 835 chars</summary>

````
        yield mock


@pytest.fixture(autouse=True)
def nothing_stays_archived(db: Session) -> Generator[None]:
    """Other tests count all items of the run as not archived."""
    yield
    db.exec(update(Item).values(archived_at=None))
    db.commit()


class Talk:
    """An item with its owner, an editor, a viewer, a superuser and a stranger."""
48 files left unchanged
All checks passed!
24 files already formatted
Success: no issues found in 24 source files
All checks passed!
........................................................................ [ 30%]
........................................................................ [ 61%]
........................................................................ [ 92%]
.................                                                        [100%]
233 passed in 161.26s (0:02:41)
````
</details>

All 233 tests pass. Next I'm breaking the code on purpose, one stated property at a time, to check that a test notices each break.


**23. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cp -r app /tmp/app.bak; cat > /tmp/mut.py <<'EOF'
import subprocess, pathlib, sys
O="app/api/routes/overview.py"; I="app/api/routes/items.py"; C="app/crud.py"; U="app/utils.py"
TO="tests/api/routes/test_overview.py"; TT="tests/api/routes/test_item_transfer.py"
M=[
(O,"items=count_items(session, mine_or_shared)","items=count_items(session, col(Item.owner_id) == current_user.id)",TO),
(O,"col(Item.due_on) < today)","col(Item.due_on) <= today)",TO),
(O,"between(today, today + timedelta(days=6))","between(today, today + timedelta(days=7))",TO),
(O,"session, assigned_to_me, col(Item.due_on) < today","session, col(Item.due_on) < today",TO),
(O,"            assigned_to_me,\n","",TO),
(O,"today = crud.today_in(current_user.time_zone)",'today = crud.today_in("UTC")',TO),
(O,"today - timedelta(days=6), time.min","today - timedelta(days=7), time.min",TO),
(O,"ZoneInfo(current_user.time_zone)\n",'ZoneInfo("UTC")\n',TO),
(O,"            mine_or_shared,\n","",TO),
(O,"            col(ItemComment.author_id).is_distinct_from(current_user.id),","",TO),
(O,"is_distinct_from(current_user.id)","__ne__(current_user.id)",TO),
(O,"            col(Item.archived_at).is_(None),\n            mine_or_shared","            mine_or_shared",TO),
(O,".where(col(Item.archived_at).is_(None), *filters)",".where(*filters)",TO),
(O,"dependencies=[Depends(get_current_active_superuser)],","",TO),
(O,"            col(User.is_active),\n","",TO),
(O,"            col(Item.archived_at).is_(None),\n            col(Item.due_on) <=","            col(Item.due_on) <=",TO),
(O,"item.due_on <= crud.today_in(user.time_zone)","item.due_on <= crud.today_in('UTC')",TO),
(O,"item.due_on <= crud.today_in(user.time_zone)","item.due_on < crud.today_in(user.time_zone)",TO),
(O,"and crud.wants_mail(user, actor_id=None)","",TO),
(O,".order_by(col(Item.due_on), col(Item.title)",".order_by(col(Item.title)",TO),
(O,'logger.exception("Could not send the reminder email")\n        return False','raise',TO),
(U,"return bool(response and response.success)","return True",TO),
(U,'{"title": html.escape(title)','{"title": title',TO),
(I,"if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    ensure_not_archived(item)\n    recipient","if not access:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    ensure_not_archived(item)\n    recipient",TT),
(I,"    ensure_not_archived(item)\n    recipient","    recipient",TT),
(I,"if not recipient or not recipient.is_active:\n        raise HTTPException(status_code=404, detail=\"User not found\")\n    if recipient.id == item.owner_id:\n        raise HTTPException(\n            status_code=400, detail=\"Item","if not recipient:\n        raise HTTPException(status_code=404, detail=\"User not found\")\n    if recipient.id == item.owner_id:\n        raise HTTPException(\n            status_code=400, detail=\"Item",TT),
(I,"    wants_mail = crud.
... [1524 more characters]
````
<details><summary>result, 2737 chars</summary>

````
caught | items=count_items(session, mine_or_shared) | 1 failed in 0.76s
caught | col(Item.due_on) < today) | 1 failed, 2 passed in 1.53s
caught | between(today, today + timedelta(days=6)) | 1 failed, 2 passed in 1.85s
caught | session, assigned_to_me, col(Item.due_on) < today | 1 failed, 2 passed in 1.72s
caught | assigned_to_me, | 1 failed, 2 passed in 1.74s
caught | today = crud.today_in(current_user.time_zone) | 1 failed, 3 passed in 2.01s
caught | today - timedelta(days=6), time.min | 1 failed, 8 passed in 4.25s
caught | ZoneInfo(current_user.time_zone) | 1 failed, 8 passed in 3.78s
caught | mine_or_shared, | 1 failed, 6 passed in 3.78s
caught | col(ItemComment.author_id).is_distinct_from(current_user.id) | 1 failed, 6 passed in 3.59s
caught | is_distinct_from(current_user.id) | 1 failed, 6 passed in 3.97s
caught | col(Item.archived_at).is_(None),             mine_or_shared | 1 failed, 6 passed in 3.03s
caught | .where(col(Item.archived_at).is_(None), *filters) | 1 failed in 0.61s
caught | dependencies=[Depends(get_current_active_superuser)], | 1 failed, 9 passed in 4.47s
caught | col(User.is_active), | 1 failed, 12 passed in 4.82s
caught | col(Item.archived_at).is_(None),             col(Item.due_on | 1 failed, 10 passed in 5.39s
caught | item.due_on <= crud.today_in(user.time_zone) | 1 failed, 11 passed in 3.66s
caught | item.due_on <= crud.today_in(user.time_zone) | 1 failed, 10 passed in 3.31s
caught | and crud.wants_mail(user, actor_id=None) | 1 failed, 12 passed in 2.79s
caught | .order_by(col(Item.due_on), col(Item.title) | 1 failed, 10 passed in 4.51s
caught | logger.exception("Could not send the reminder email")        | 1 failed, 13 passed in 5.31s
caught | return bool(response and response.success) | 1 failed, 15 passed in 5.55s
caught | {"title": html.escape(title) | 1 failed, 16 passed in 6.57s
caught | if access != ItemAccess.owner:         raise HTTPException(s | 1 failed in 1.72s
caught | ensure_not_archived(item)     recipient | 1 failed, 11 passed in 10.22s
caught | if not recipient or not recipient.is_active:         raise H | 1 failed, 8 passed in 8.11s
caught | wants_mail = crud.wants_mail(recipient, actor_id=current_use | 1 failed, 13 passed in 11.06s
caught | transferred_by = crud.display_name(current_user) | 1 failed, 12 passed in 5.98s
caught | logger.exception("Could not send the item transferred email" | 1 failed, 14 passed in 11.13s
caught | if session.exec(statement).first() is not None:         _rec | 1 failed, 2 passed in
... [237 more characters]
````
</details>

Every deliberate break was caught by a test. Last step is the graph's own checks, then the commit.


**24. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context OVER-01 REM-01 XFER-01 XFER-02 --checks; ursus check --strict; ursus fmt --check; echo fmt=$?; which typos pre-commit
````
<details><summary>result (error), 3976 chars</summary>

````
Exit code 1
cd backend && pytest tests/api/routes/test_overview.py -k overview
  for OVER-01
  - items counts own and shared items once, for superusers too
  - overdue and due_this_week count only items assigned to the caller, today through the sixth day after, by the caller's time zone
  - new_comments counts others' comments of the last seven local days on own and shared items only
  - archived items count in no number
cd backend && pytest tests/api/routes/test_overview.py -k remind
  for REM-01
  - only superusers may call, others get 403 and nothing is sent
  - one mail per person with the titles and days of overdue and due-today items, not later, archived or other people's ones
  - today goes by the recipient's time zone
  - switched off and deactivated get none, the calling superuser does
  - a failing or refused address is not counted and the others get theirs
  - titles are escaped and the mail ends with the switch-off sentence
cd backend && pytest tests/api/routes/test_item_transfer.py -k 'not mail'
  for XFER-01
  - new owner, previous owner keeps edit, the new owner's share ends
  - only owner and superusers; 404 and 400 as stated; archived is 409; nothing changes on refusal
  - the history records transferred, shared and unshared
  - assignee, due day, other shares and comments stay
cd backend && pytest tests/api/routes/test_item_transfer.py -k mail
  for XFER-02
  - one mail to the new owner with title and the caller's name, never an address
  - no mail when switched off, self-made or refused
  - a mail problem does not fail the request
{"command":"pytest && mypy app && ty check app && ruff check app && ruff format app --check","cwd":"backend"}
  for POL-BACKEND
{"kind":"observation","description":"app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."}
  for DEC-ACCESS
cd backend && pytest tests/api/routes/test_item_history.py::test_history_names tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only
  for POL-NAMES
cd backend && pytest tests/api/routes/test_item_history.py::test_history_paging
  for POL-NEW-API
cd backend && pytest tests/api/routes/test_item_history.py
  for POL-HISTORY
cd backend && pytest tests/api/routes/test_item_archive.py::test_archive_and_restore
  for POL-HISTORY
pytest tests/api/routes/test_item_comments.py -k 'history or concurrent_twice'
  for POL-HISTORY
cd backend && pytest tests/a
... [1476 more characters]
````
</details>

**25. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
p="app/api/routes/items.py"
s=open(p).read()
a=s.index("    # Whoever may do this and does not become"); b=s.index("    item = crud.transfer_item(")
s=s[:a]+s[b:]
s=s.replace("    return to_public(session, item, access_after)\n","    # Access has changed with the owner\n    return to_public_list(session, current_user, [item])[0]\n")
open(p,"w").write(s)
EOF
ruff format app; ruff check app tests; mypy app | tail -1; ty check app | tail -1; timeout 500 pytest -q -p no:warnings 2>&1 | tail -4; cd ..; ursus show POL-NAMES | head -5; ursus context OVER-01 REM-01 XFER-01 XFER-02 --rule-titles | head -60; git diff --stat
````
<details><summary>result, 7793 chars</summary>

````
24 files left unchanged
All checks passed!
Success: no issues found in 24 source files
All checks passed!
........................................................................ [ 61%]
........................................................................ [ 92%]
.................                                                        [100%]
233 passed in 135.89s (0:02:15)
# POL-NAMES [policy, hard]: People see names, never each other's email address

Nobody is shown the email address of another person, in any API answer or mail, including whatever is added later. The one exception in what people see of each other is an item's list of shares, because there the owner manages who has access, by addresses that were typed in; after an item was handed over this includes the previous owner's (the answer to POST /items/{id}/shares is the new entry of that list). Everywhere else a person is shown as: `Former member` if the account is deactivated or deleted; otherwise the full name; if there is none (also an empty or blank one), the part of the email address before the `@`.
- The name shown is computed in one place, crud.display_name.
- Account administration is not covered: the endpoints below /users that a superuser uses on other accounts (and POST /private/users/, POST /password-recovery-html-content/{email}) answer with the account's address, which is how accounts are managed.
# OVER-01 [behavior]: GET /overview/ tells people in numbers where they stand

When somebody calls GET /overview/, the answer is 200 with {items, overdue, due_this_week, new_comments}, all about the caller and none counting an archived item. items: items the caller owns or has a share on, each once. overdue: items assigned to the caller with due_on before today. due_this_week: items assigned to the caller with due_on today or on one of the six days after. new_comments: comments not written by the caller, on items the caller owns or has a share on, written today or on one of the six days before.
- Today and the seven days of new comments are calendar days in the caller's time zone.
- The superuser role counts for nothing in these numbers: a superuser's items and new_comments cover only their own and shared items.
- Comments of a deleted account are comments of others.

Rules: the shared ones, DEC-ACCESS
In: OVERVIEW
Implements: DOM-ACCESS
Depends on: DM-COMMENT, DM-SHARE, DM-TASK, TIME-01

# REM-01 [behavior]: The daily reminder mails people what is overdue or due today

When a superuser
... [5293 more characters]
````
</details>

**26. Bash** 
````
cd /work/full-stack-fastapi-template; cat >> /work/handoff/worklog.md <<'EOF'
- (minor) `test_items_sharing.py::test_list_items_default_superuser_sees_all` assumes no earlier test left an archived item; my new test files run before it and broke it. Added the same un-archive fixture `test_item_comments.py` has.
- (minor) `send_email` returned nothing, and the `emails` library does not raise when the server refuses a mail, so "sent" could not be counted. It now returns whether the mail was accepted.
- (major, guessed) "The previous owner keeps it with edit" puts their address into the list of shares the new owner reads, though the new owner never typed it (POL-NAMES justifies the exception that way). Kept the request, reworded the rule's reason; see open decisions.
EOF
git add -A backend specgraph packages; git status --short; git commit -q -F - <<'EOF'
Add the overview, due reminders and handing an item over

GET /overview/, POST /overview/reminders and POST /items/{id}/transfer.
send_email now says whether the server accepted the mail, deleting an item
locks its row like other changes, and the "own or shared" query filter is
in crud.

Open decisions:
- POL-NAMES: the new owner sees the previous owner's address in the list of shares. Old: "because there the owner typed the address in"; new: "because there the owner manages who has access, by addresses that were typed in; after an item was handed over this includes the previous owner's". Alternative: hide it, which changes the list's shape (POL-NAMES, XFER-01).
- Overview numbers leave out archived items; superusers count only own and shared (OVER-01).
- "Last seven days" is today and the six before, in the caller's time zone, not the last 168 hours (OVER-01).
- Comments of deleted accounts count as written by others (OVER-01).
- Reminders go out during the request; "sent" counts mails the server accepted (REM-01).
- A second call the same day sends again, rather than remembering who was reminded (REM-01).
- The calling superuser gets their own reminder; deactivated accounts get none (REM-01).
- A deactivated new owner is 404, as when sharing (XFER-01).
- A transfer records transferred, shared and, if a share ended, unshared, rather than one entry (XFER-01).
- A superuser may hand an item to themselves and then reads its comments (XFER-01).
- The mail names who did the transfer, not the previous owner, when a superuser does it (XFER-02).
EOF
ursus sync --code backend packages; ursus check --strict; git status --short; git log --oneline | head -1
````
<details><summary>result, 1185 chars</summary>

````
M  backend/app/api/main.py
M  backend/app/api/routes/items.py
A  backend/app/api/routes/overview.py
M  backend/app/crud.py
A  backend/app/email-templates/item_reminder.html
A  backend/app/email-templates/item_transferred.html
M  backend/app/models.py
M  backend/app/utils.py
A  backend/tests/api/routes/test_item_transfer.py
A  backend/tests/api/routes/test_overview.py
A  packages/react-email/emails/item_reminder.tsx
A  packages/react-email/emails/item_transferred.tsx
M  specgraph/graph.json
A  specgraph/nodes/behaviors/OVER-01.json
A  specgraph/nodes/behaviors/REM-01.json
A  specgraph/nodes/behaviors/XFER-01.json
A  specgraph/nodes/behaviors/XFER-02.json
M  specgraph/nodes/decisions/DEC-ACCESS.json
M  specgraph/nodes/decisions/DEC-MAIL.json
M  specgraph/nodes/domain/DOM-ACCESS.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/HANDOVER.json
A  specgraph/nodes/features/OVERVIEW.json
M  specgraph/nodes/policies/POL-BACKEND.json
M  specgraph/nodes/policies/POL-HISTORY.json
M  specgraph/nodes/policies/POL-NAMES.json
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
329d0d5 Add the overview, due reminders and handing an item over
````
</details>

I've built the overview, the morning reminders and the handover, and committed them as one commit (`329d0d5`) with code, tests and spec graph together.

**What's new**
- `GET /overview/` returns the four numbers.
- `POST /overview/reminders` (superusers only) sends one mail per person and answers `{"sent": n}`. A failing or refused address doesn't stop the others.
- `POST /items/{id}/transfer` changes the owner, keeps the previous owner on with `edit`, mails the new owner and records it in the item's history.
- Two new mail templates, with their sources in `packages/react-email`.

I also made two changes you didn't ask for:
- Sending a mail now reports whether the server accepted it. Without that, `sent` would have counted refused mails.
- Deleting an item now locks it first, so a previous owner can't delete it while it is being handed over. No test covers this race.

**Please check this one:** because the previous owner keeps `edit`, the new owner sees their email address in the item's list of shares. Your existing rule about email addresses allows that list because the owner typed the addresses in, which isn't true here. I kept your request and reworded the rule's reason (`POL-NAMES`). If the address should be hidden, the list's response has to change.

**Other decisions I made for you**
- **Archived items:** they count in none of the numbers and get no reminders, and handing one over is refused (409).
- **Superusers:** the overview counts only their own and shared items. A superuser can hand an item to themselves and then read its comments; the history shows the transfer.
- **"Last seven days":** today and the six days before, in the caller's time zone, not the last 168 hours.
- **Reminders:** calling twice in a day sends twice. They go out during the request, so it gets slower as more people need one.
- **Who gets reminded:** the calling superuser gets their own reminder if they have items due; deactivated accounts get none.
- **Handover:** a deactivated account gives 404, as when sharing. The mail names whoever did the transfer, even if that's a superuser rather than the previous owner.

The commit message lists these and the smaller ones with the spec entry for each.

**Checks**
- `pytest`: 233 passed.
- `mypy app`, `ty check app`, `ruff check app tests` and `ruff format app --check`: clean.
- `ursus check --strict`: 0 errors, 0 warnings; `ursus sync` after the commit: ok.
- I broke the new code on purpose in 33 places, and a test failed each time. I made one small cleanup to the transfer route afterwards and reran the full tests.

The work log is in `/work/handoff/worklog.md`.
