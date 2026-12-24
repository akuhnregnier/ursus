# 3 / s5


**1. Bash** 
````
git status --short && git log --oneline | head -5 && ls . .claude/skills specgraph specgraph/nodes backend backend/app /work/handoff && cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 13825 chars</summary>

````
cf5ee25 Assign items to people, with a due day, and list my tasks
e275990 Add comments on items and a switch for notification mails
1a56298 Add archiving of items
165c5e8 Add item history and stop showing email addresses to others
f050540 Initial commit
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
node_modules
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

/work/handoff:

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
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context.** `ursus context ID...` with all nodes of the task in one call, those you just wrote included. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - Do not read the node files instead: they do not show which rules reach a node. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read i
... [11325 more characters]
````
</details>

**2. Bash** 
````
ursus context --outline; cat specgraph/graph.json | head -40; find specgraph/nodes -type f | sort; cat /opt/ursus/docs/constraints.md; ls /opt/ursus/docs
````
<details><summary>result, 22879 chars</summary>

````
# Nodes

APP [feature]: Items application
  ARCHIVE [feature]: Put items away
    ARCH-01 [behavior]: Archive and restore an item
    ARCH-02 [behavior]: The archive is listed only on request
    ARCH-04 [behavior]: Migration adds archived_at and is reversible
    DM-ARCHIVE [data_model]: When an item was archived
  COMMENTS [feature]: Comments on items
    CMT-01 [behavior]: List an item's comments
    CMT-02 [behavior]: Add a comment
    CMT-03 [behavior]: Delete a comment
    CMT-04 [behavior]: A comment mails the owner and earlier commenters
    CMT-05 [behavior]: Migration adds the comment table and is reversible
    DM-COMMENT [data_model]: ItemComment table
  HISTORY [feature]: What happened to an item
    DM-HISTORY [data_model]: ItemHistory table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Changes to an item and its shares are recorded
    HIST-03 [behavior]: Deleting an account records the shares it ends
    HIST-04 [behavior]: Migration adds the history table and is reversible
  NAMES [feature]: How people are shown to each other
    NAME-01 [behavior]: User addresses of others are left out
  NOTIFY [feature]: Mails and who gets them
    MAIL-03 [behavior]: The test mail respects the switch
    PREF-01 [behavior]: Switch mails off and on
  POL-ARCHIVE [policy]: What is archived is out of the way and frozen
  POL-HISTORY [policy]: An item's history is complete
  POL-NAMES [policy]: Nobody is shown somebody else's email address
  POL-NEW-API [policy]: Rules for new parts of the API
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
      ITEM-05 [behavior]: Listing without scope: own items, superusers all
      ITEM-06 [behavior]: scope=shared lists items others shared with me
      ITEM-07 [behavior]: scope=all lists own and shared items together
    SHARE-MAIL [feature]: Share notification email
      MAIL-01 [behavior]: First share emails the recipient
      MAIL-02 [behavior]:
... [20379 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend && find app tests -name '*.py' | grep -v __pycache__ | xargs wc -l; cat app/models.py app/api/main.py app/utils.py; cat app/api/routes/items.py
````
<details><summary>result, 27865 chars</summary>

````
   527 app/crud.py
    57 app/api/deps.py
   123 app/api/routes/login.py
   235 app/api/routes/users.py
   162 app/api/routes/item_shares.py
    35 app/api/routes/utils.py
     0 app/api/routes/__init__.py
    52 app/api/routes/tasks.py
   154 app/api/routes/item_comments.py
   279 app/api/routes/items.py
    39 app/api/routes/private.py
    26 app/api/main.py
     0 app/api/__init__.py
    23 app/initial_data.py
    31 app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
    37 app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
    57 app/alembic/versions/746f989ad17b_add_item_comments_and_the_email_.py
    29 app/alembic/versions/6ced93e5612e_add_archived_at_to_item.py
    54 app/alembic/versions/e2412789c190_initialize_models.py
    41 app/alembic/versions/2d85e18e2c3a_add_itemhistory_table.py
    69 app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
    48 app/alembic/versions/b3f1c8a2d5e7_add_assignee_due_day_and_time_zone.py
    34 app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
    90 app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
    86 app/alembic/env.py
    36 app/main.py
   187 app/utils.py
     0 app/__init__.py
    91 app/core/config.py
     0 app/core/__init__.py
    33 app/core/db.py
    36 app/core/security.py
   316 app/models.py
   552 tests/api/routes/test_tasks.py
    26 tests/api/routes/test_private.py
   191 tests/api/routes/test_login.py
   403 tests/api/routes/test_item_archive.py
   514 tests/api/routes/test_item_shares.py
    63 tests/api/routes/test_api_rules.py
   522 tests/api/routes/test_users.py
   438 tests/api/routes/test_item_comments.py
   177 tests/api/routes/test_notifications.py
   253 tests/api/routes/test_item_history.py
   106 tests/api/routes/test_names.py
     0 tests/api/routes/__init__.py
   392 tests/api/routes/test_items_sharing.py
   164 tests/api/routes/test_items.py
     0 tests/api/__init__.py
     0 tests/scripts/__init__.py
    26 tests/utils/utils.py
    49 tests/utils/user.py
     0 tests/utils/__init__.py
    13 tests/utils/mail.py
    16 tests/utils/item.py
   130 tests/crud/test_user.py
     0 tests/crud/__init__.py
     0 tests/__init__.py
    42 tests/conftest.py
  7064 total
import uuid
from datetime import UTC, date, datetime
from enum import StrEnum
from functools import cache
from zoneinfo import available_timezones

from pydantic import EmailStr, field_validator
from sqlalchemy import true
from sqlm
... [25365 more characters]
````
</details>

**4. Bash** 
````
cat app/crud.py; cat app/api/routes/item_shares.py app/api/routes/tasks.py app/api/routes/item_comments.py app/api/deps.py
````
<details><summary>result, 2230 chars</summary>

````
<persisted-output>
Output too large (29.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/72c14a0b-ea0b-42ad-9f5b-6d4aed37e2a8/tool-results/bdqvz70hp.txt

Preview (first 2KB):
import uuid
from collections.abc import Callable, Sequence
from datetime import date
from typing import Any
from zoneinfo import ZoneInfo

from fastapi import HTTPException
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, and_, col, delete, or_, select

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemComment,
    ItemCreate,
    ItemHistory,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
    UserPublic,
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


def get_display_name(user: User | None) -> str:
    """
    How other people see this person. Never the full email address.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.rsplit("@", 1)[0]


def wants_mail(user: User, *, actor_id: uuid.UUID) -> bool:
    """
    Whether to mail this person about something `actor_id` did.

    Every mail asks this, except those about the account itself.
    """
    return user.id != actor_id and user.is_active and user.email_notifications


def today_in(time_zone: str) -> date:
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template && ursus context DOM-ACCESS APP POL-ARCHIVE POL-HISTORY POL-MAIL POL-DAYS POL-NAMES POL-NEW-API POL-COMMENTS TASK-02 TASK-03 TASK-04 TASK-05 CMT-04 MANAGE-01 MANAGE-02 MANAGE-03 HIST-02 DM-HISTORY MAIL-01 DM-SHARE DATA-02
````
<details><summary>result, 25085 chars</summary>

````
# DOM-ACCESS [domain]: Item access levels

A user's access to an item is exactly one of: `owner` (the user is the item's owner OR is a superuser, whether or not a share also exists), `edit` or `view` (the permission of the user's share on that item), or none. owner may read, change, delete, manage shares, archive and restore. edit may read and change the item's content, that is its title and description, and nothing else. Everything else about an item, such as whether it is put away, who gets to see it and who is in charge of it, is up to owner alone, and so is whatever is added to items later. view may only read. The one exception are comments: the item's owner and everyone it is shared with, with `view` too, may read and add them and delete their own, only the item's owner may delete anybody's, and superuser powers give nothing there (POL-COMMENTS). Neither edit nor view may delete the item or share it on (manage shares), with one exception: any user may remove their own share (unless the item is archived, see POL-ARCHIVE). Error order on every endpoint that takes an item id: unknown item -> 404 `Item not found`; then existing item but insufficient access -> 403 `Not enough permissions` (the codes and texts the item routes already use); only then anything else (the archive check before any share lookup, user lookup by email), so people without the right cannot probe emails or shares. Decision: superusers report `owner` on items they do not own, because `access` says what the caller may do and they may do everything with the item; its comments are not theirs to see.


# APP [feature]: Items application

The product: users keep items, share them and see what happened to them. Backend API below /api/v1.

Rules: DOM-ACCESS, POL-NAMES, POL-NEW-API, POL-HISTORY, POL-ARCHIVE, POL-COMMENTS, POL-MAIL, POL-DAYS
Contains: ARCHIVE, COMMENTS, HISTORY, NAMES, NOTIFY, POL-ARCHIVE, POL-HISTORY, POL-NAMES, POL-NEW-API, SHARE, TASKS

# POL-ARCHIVE [policy, hard]: What is archived is out of the way and frozen

What is archived is out of the way, for everyone, superusers included: an archived item is in no list of items and counts in no number. Only those who ask for the archive get it. An archived item is frozen: whoever could open it still can, by its address, but nothing about it can be changed any more, by anyone, superusers included, and that holds for whatever is added to items later too. Trying it gives 409 `Item is archived`. Only restoring and deleting it are possi
... [22585 more characters]
````
</details>

**6. Bash** 
````
ls packages packages/* hooks scripts; cat .pre-commit-config.yaml; cat backend/tests/api/routes/test_api_rules.py backend/tests/api/routes/test_notifications.py backend/tests/utils/*.py backend/tests/conftest.py; ls backend/app/email-templates/*; grep -rn "email-templates\|react-email\|emails" package.json packages/*/package.json development.md | head -30
````
<details><summary>result, 17524 chars</summary>

````
hooks:
post_gen_project.py

packages:
react-email

packages/react-email:
biome.json
emails
package.json
tsconfig.json
ui

scripts:
add_latest_release_date.py
generate-client.sh
prepare_release.py
test-local.sh
test.sh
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
        
... [15024 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend && sed -n 60,527p app/crud.py
````
<details><summary>result, 15445 chars</summary>

````
    return (user.full_name or "").strip() or user.email.rsplit("@", 1)[0]


def wants_mail(user: User, *, actor_id: uuid.UUID) -> bool:
    """
    Whether to mail this person about something `actor_id` did.

    Every mail asks this, except those about the account itself.
    """
    return user.id != actor_id and user.is_active and user.email_notifications


def today_in(time_zone: str) -> date:
    """
    Which day it is right now in that time zone.
    """
    return get_datetime_utc().astimezone(ZoneInfo(time_zone)).date()


def to_user_public(user: User, *, show_email: bool) -> UserPublic:
    return UserPublic.model_validate(
        user,
        update={
            "email": user.email if show_email else None,
            "name": get_display_name(user),
        },
    )


def delete_user(*, session: Session, user: User, actor_id: uuid.UUID) -> None:
    """
    Delete an account with its items, recording the shares this ends.
    """
    # Blocks new shares for this user until the account is gone
    session.exec(select(User.id).where(User.id == user.id).with_for_update())
    ended_shares = session.exec(
        delete(ItemShare)
        .where(col(ItemShare.user_id) == user.id)
        .returning(col(ItemShare.item_id))
    ).all()
    for (item_id,) in ended_shares:
        record_item_action(
            session=session,
            item_id=item_id,
            actor_id=actor_id,
            action=ItemAction.unshared,
        )
    # The entries must exist before the actor may be deleted
    session.flush()
    session.exec(delete(Item).where(col(Item.owner_id) == user.id))
    session.delete(user)
    session.commit()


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
        verify_p
... [12945 more characters]
````
</details>

**8. Bash** 
````
cat app/api/routes/item_shares.py app/api/routes/tasks.py; sed -n 90,154p app/api/routes/item_comments.py; cat app/api/deps.py; cd ../packages/react-email; cat emails/item_assigned.tsx; ls emails ui ui/* node_modules/.bin 2>/dev/null | head -30; ls ../../node_modules/.bin | grep -i email; which bun
````
<details><summary>result, 12525 chars</summary>

````
import logging
import uuid
from typing import Any

from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlmodel import col, func, select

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
    User,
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


def send_item_shared_email(*, email_to: str, item_title: str, shared_by: str) -> None:
    """
    Send the share notification. Runs in the background and never raises.
    """
    try:
        email_data = generate_item_shared_email(
            email_to=email_to, item_title=item_title, shared_by=shared_by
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
    Share an item with a user, or change the permission of an existing share.
    """
    item, access = get_item_and_access(session, current_user, id)
    if access != ItemAccess.owner:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    # Before looking at the request: an archived item cannot be shared at all
    crud.ensure_not_archived(item)
    recipient = crud.get_user_by_email(session=session, email=share_in.email)
    if not recipient or not recipient.is_active:
        raise HTTPException(status_code=404, detail="User not found")
    if recipient.id == item.owner_id:
        raise HTTPException(
            status_code=400, detail="Cannot share an item with its owner"
        )

    # Read before the commit expires the ob
... [10025 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template && cat specgraph/nodes/behaviors/TASK-04.json specgraph/nodes/behaviors/TASK-05.json specgraph/nodes/features/APP.json specgraph/nodes/features/TASKS.json specgraph/nodes/decisions/DEC-MAIL.json specgraph/nodes/policies/POL-HISTORY.json; ursus context TASK-04 TASK-05 CMT-01 --checks | head -60; ursus new behavior --help; ursus check --strict
````
<details><summary>result, 12952 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "TASK-04",
  "type": "behavior",
  "title": "The assignee is told by mail",
  "expectation": "When somebody gets an item assigned who was not its assignee before, they get one mail with the item's title and the day it is due; POL-MAIL says who gets none.",
  "constraints": [
    "Subject `{PROJECT_NAME} - \"{title}\" is assigned to you`, whitespace collapsed; the title is html escaped in the body. The day is written as YYYY-MM-DD, or `No due date`; title and day are those after the request.",
    "Changing only the due day or the title sends nothing. Template item_assigned (source in packages/react-email/emails)."
  ],
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_tasks.py::test_the_new_assignee_is_mailed tests/api/routes/test_tasks.py::test_who_gets_no_assignment_mail tests/api/routes/test_tasks.py::test_no_assignment_mail_without_mail_settings",
      "asserts": [
        "one mail to the new assignee with title, due day and the switch-off sentence, escaped, without the actor's address",
        "no mail for an unchanged assignee, oneself, a switched-off or deactivated account, or without mail settings"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "TASK-02",
      "PREF-01"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "TASK-05",
  "type": "behavior",
  "title": "List my tasks",
  "expectation": "When a user calls GET /tasks/, they get the items assigned to them as {data, count}, with skip and limit, the earliest due first and those without a date last; each entry is the item as elsewhere plus `overdue`, true when due_on is before today.",
  "constraints": [
    "limit defaults to 100. Items due the same day, and undated ones, are ordered newest first, then by id desc. `count` is of all the caller's tasks. Archived items are left out.",
    "Superusers too get only what is assigned to them. An item due today or undated is not overdue."
  ],
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_tasks.py::test_tasks_lists_what_is_assigned_to_me tests/api/routes/test_tasks.py::test_overdue_goes_by_the_day_where_the_reader_is tests/api/routes/test_tasks.py::test_undated_task_is_not_overdue tests/api/routes/test_tasks.py::test_tasks_of_the_same_day_are_newest_first tests/api/routes/test_tasks.py::test_tasks_limit_defaults_to_100",
      "asserts": [
        "ties 
... [10452 more characters]
````
</details>

**10. MarkChapter** 
````
{
 "title": "Spec for overview, reminders, transfer"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend && python - <<'E'
import inspect
from emails.backend.response import SMTPResponse, Response
from emails.backend.smtp.backend import SMTPBackend
print(inspect.getsource(Response)); print(inspect.getsource(SMTPResponse)); print(inspect.getsource(SMTPBackend)[:5000])
E
cat ../packages/react-email/ui/Callout.tsx; grep -n emails_enabled -A3 app/core/config.py
cd ../specgraph/nodes; cat domain/DOM-ACCESS.json behaviors/HIST-02.json behaviors/MANAGE-03.json policies/POL-MAIL.json decisions/DEC-ACCESS.json data-models/DM-HISTORY.json
````
<details><summary>result, 15370 chars</summary>

````
class Response:

    def __init__(self, exception: Exception | None = None, backend: Any = None) -> None:
        self.backend = backend
        self.set_exception(exception)
        self.from_addr: str | None = None
        self.to_addrs: list[str] | None = None
        self._finished: bool = False

    def set_exception(self, exc: Exception | None) -> None:
        self._exc = exc

    def raise_if_needed(self) -> None:
        if self._exc:
            raise self._exc

    @property
    def error(self) -> Exception | None:
        return self._exc

    @property
    def success(self) -> bool:
        return self._finished

class SMTPResponse(Response):

    def __init__(self, exception: Exception | None = None, backend: Any = None) -> None:

        super(SMTPResponse, self).__init__(exception=exception, backend=backend)

        self.responses: list[list] = []

        self.esmtp_opts: list[str] | None = None
        self.rcpt_options: list[str] | None = None

        self.status_code: int | None = None
        self.status_text: bytes | None = None
        self.last_command: str | None = None
        self.refused_recipients: dict[str, tuple[int, bytes]] = {}

    def set_status(self, command: str, code: int, text: bytes, **kwargs: Any) -> None:
        self.responses.append([command, code, text, kwargs])
        self.status_code = code
        self.status_text = text
        self.last_command = command

    @property
    def success(self) -> bool:
        return self._finished and self.status_code is not None and self.status_code == 250

    def __repr__(self) -> str:
        return "<emails.backend.SMTPResponse status_code=%s status_text=%s>" % (self.status_code.__repr__(),
                                                                                self.status_text.__repr__())

class SMTPBackend:

    """
    SMTPBackend manages a smtp connection.
    """

    DEFAULT_SOCKET_TIMEOUT = 5

    connection_cls = SMTPClientWithResponse
    connection_ssl_cls = SMTPClientWithResponse_SSL
    response_cls = SMTPResponse

    def __init__(self, ssl: bool = False, fail_silently: bool = True,
                 mail_options: list[str] | None = None, **kwargs: Any) -> None:

        self.smtp_cls = self.connection_ssl_cls if ssl else self.connection_cls

        self.ssl = ssl
        self.tls = kwargs.get('tls')
        if self.ssl and self.tls:
            raise ValueError(
                "ssl/tls are mutually exclusive, so only set "
                "one o
... [12870 more characters]
````
</details>

I've read the code and the rules. Next I'm writing the overview, reminders and handover into the spec graph, then the code.


**12. Bash** 
````
cd /work/full-stack-fastapi-template && cat > /tmp/graph.sh <<'EOF'
set -e
T=tests/api/routes
ursus new feature OVERVIEW --title "Where people stand" --description "A morning overview in numbers, and a daily reminder mail of what is due. Backend only (backend/)." --parent APP
ursus new feature HANDOVER --title "Hand an item over" --description "Give an item to somebody else. Backend only (backend/)." --parent APP

ursus new behavior OVER-01 --parent OVERVIEW --title "The overview gives my numbers" \
 --expectation 'When a user calls GET /overview/, they get {items, overdue, due_this_week, new_comments}: the items that are theirs or shared with them; the items assigned to them that are overdue; those assigned to them that are due today or in the six days after; and the comments that others wrote in the last seven days on items they can open.' \
 --constraint 'Superuser powers add nothing to any of the four numbers: `items` and `new_comments` count only items the caller owns or has a share on (view or edit), `overdue` and `due_this_week` only what is assigned to the caller.' \
 --constraint 'Archived items and their comments count nowhere. Overdue means due_on before today; an item due today is in due_this_week, an undated one in neither.' \
 --constraint '`The last seven days` are calendar days where the caller is: today and the six before, so a comment counts from 00:00 of the sixth day before today. Comments of deleted or deactivated accounts are written by others and count.' \
 --verification "cd backend && pytest $T/test_overview.py -k overview" \
 --assert "items counts own and shared, not others' items, superusers too" \
 --assert "overdue and due_this_week count the caller's assigned items with the bounds today and today+6, by the caller's day" \
 --assert "new_comments counts others' comments of the last seven days of the caller on items owned or shared, never by superuser powers" \
 --assert "archived items count nowhere"
ursus link OVER-01 depends_on TASK-05
ursus link OVER-01 depends_on CMT-02

ursus new behavior REM-01 --parent OVERVIEW --title "The morning reminder mails what is due" \
 --expectation 'When a superuser calls POST /overview/reminders, everyone who has items assigned that are overdue or due today gets one mail that lists the titles and due days of those items, and the answer is {"sent": <number of mails>} with status 200. Anybody else gets 403 and no mail goes out.' \
 --constraint 'Today is the recipient'"'"'s day. Archived items are left out; the items are listed by due day, the earliest first. Days are written as YYYY-MM-DD. POL-MAIL says who gets none; no actor is passed, so the calling superuser gets their own reminder too.' \
 --constraint 'The mails are sent within the request, one after the other, because the answer counts them. `sent` counts the mails the mail server accepted; a mail that cannot be rendered or sent is logged and the others still go out. Without mail settings nothing is sent and `sent` is 0.' \
 
... [6062 more characters]
````
<details><summary>result, 1967 chars</summary>

````
created nodes/features/OVERVIEW.json
created nodes/features/HANDOVER.json
created nodes/behaviors/OVER-01.json
linked
linked
created nodes/behaviors/REM-01.json
linked
linked
created nodes/behaviors/HAND-01.json
linked
linked
created nodes/behaviors/HAND-02.json
linked
linked
linked
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, MANAGE-03, DEC-MAIL, POL-HISTORY, DM-HISTORY, HIST-02, POL-MAIL, OVERVIEW, HANDOVER, OVER-01, REM-01, HAND-01, HAND-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DM-HISTORY
HIST-04	Migration adds the history table and is reversible	via DM-HISTORY
HIST-03	Deleting an account records the shares it ends	via DM-HISTORY, HIST-02

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 56 nodes
DEC-ACCESS	One function decides item access	binds 31 nodes
DEC-MAIL	Notification emails are sent in the background and may fail silently	binds SHARE-MAIL, MAIL-01, MAIL-02, CMT-04, TASK-04
POL-HISTORY	An item's history is complete	binds 56 nodes
POL-MAIL	Who gets mail	binds 56 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
 specgraph/graph.json                        | 30 +++++++++++++++++++++++++++++
 specgraph/nodes/behaviors/HIST-02.json      |  2 +-
 specgraph/nodes/behaviors/MANAGE-03.json    |  2 +-
 specgraph/nodes/data-models/DM-HISTORY.json |  2 +-
 specgraph/nodes/decisions/DEC-ACCESS.json   |  5 +++--
 specgraph/nodes/decisions/DEC-MAIL.json     |  7 ++++---
 specgraph/nodes/domain/DOM-ACCESS.json      |  2 +-
 specgraph/nodes/features/APP.json           |  4 +++-
 specgraph/nodes/policies/POL-HISTORY.json   |  2 +-
 specgraph/nodes/policies/POL-MAIL.json      |  2 +-
 10 files changed, 46 insertions(+), 12 deletions(-)
````
</details>

**13. MarkChapter** 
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

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat > /tmp/impl.py <<'EOF'
import re
def sub(p, old, new, count=1):
    s=open(p).read(); assert s.count(old)>=1,(p,old)
    open(p,'w').write(s.replace(old,new,count))

m='app/models.py'
sub(m,'    restored = "restored"\n','    restored = "restored"\n    transferred = "transferred"\n')
sub(m,'class ItemsPublic(SQLModel):','''class ItemTransfer(SQLModel):
    email: EmailStr = Field(max_length=255)


class ItemsPublic(SQLModel):''')
sub(m,'# Generic message\n','''# Where the caller stands, in numbers
class OverviewPublic(SQLModel):
    items: int
    overdue: int
    due_this_week: int
    new_comments: int


class RemindersSent(SQLModel):
    sent: int


# Generic message
''')

c='app/crud.py'
sub(c,'from datetime import date\n','from datetime import date, datetime, time, timedelta\n')
sub(c,'def wants_mail(user: User, *, actor_id: uuid.UUID) -> bool:','def wants_mail(user: User, *, actor_id: uuid.UUID | None) -> bool:')
sub(c,'''    Whether to mail this person about something `actor_id` did.
''','''    Whether to mail this person about something `actor_id` did, or with None
    about something nobody did.
''')
sub(c,'''def to_user_public(''','''def start_of_day(day: date, time_zone: str) -> datetime:
    """
    The moment that day begins in that time zone.
    """
    return datetime.combine(day, time.min, tzinfo=ZoneInfo(time_zone))


def get_overview(*, session: Session, user: User) -> OverviewPublic:
    """
    The user's numbers. Superuser powers add nothing; the archive counts nowhere.
    """
    is_mine_or_shared = or_(
        col(Item.owner_id) == user.id,
        col(Item.id).in_(
            select(ItemShare.item_id).where(ItemShare.user_id == user.id)
        ),
    )
    not_archived = col(Item.archived_at).is_(None)
    today = today_in(user.time_zone)
    week_ago = start_of_day(today - timedelta(days=6), user.time_zone)

    def count_items(*filters: ColumnElement[bool] | bool) -> int:
        statement = select(func.count()).select_from(Item)
        return session.exec(statement.where(not_archived, *filters)).one()

    assigned = col(Item.assignee_id) == user.id
    new_comments = (
        select(func.count())
        .select_from(ItemComment)
        .join(Item, col(Item.id) == col(ItemComment.item_id))
        .where(
            not_archived,
            is_mine_or_shared,
            # The author of a deleted account is empty, and is not the user
            col(ItemComment.author_id).is_distinct_from(user.id),
            col(ItemComment.created_at) >= week_ago,
        )
    )
    return OverviewPublic(
        items=count_items(is_mine_or_shared),
        overdue=count_items(assigned, col(Item.due_on) < today),
        due_this_week=count_items(
            assigned,
            col(Item.due_on).between(today, today + timedelta(days=6)),
        ),
        new_comments=session.exec(new_comments).one(),
    )


def get_due_reminders(*, session: Session) -> list[tuple[Us
... [13434 more characters]
````
<details><summary>result, 1438 chars</summary>

````
rendering reset_password.cjs
rendering test_email.cjs
✔ Rendered all files
Copying static files
✔ Copying static files
email-templates
├── due_reminder.html
├── item_assigned.html
├── item_commented.html
├── item_shared.html
├── item_transferred.html
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M backend/tests/api/routes/test_api_rules.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/HIST-02.json
 M specgraph/nodes/behaviors/MANAGE-03.json
 M specgraph/nodes/data-models/DM-HISTORY.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-HISTORY.json
 M specgraph/nodes/policies/POL-MAIL.json
?? backend/app/api/routes/overview.py
?? backend/app/email-templates/due_reminder.html
?? backend/app/email-templates/item_transferred.html
?? packages/react-email/emails/due_reminder.tsx
?? packages/react-email/emails/item_transferred.tsx
?? specgraph/nodes/behaviors/HAND-01.json
?? specgraph/nodes/behaviors/HAND-02.json
?? specgraph/nodes/behaviors/OVER-01.json
?? specgraph/nodes/behaviors/REM-01.json
?? specgraph/nodes/features/HANDOVER.json
?? specgraph/nodes/features/OVERVIEW.json
````
</details>

**15. Bash** 
````
sed -i 's/test_overview.py -k overview/test_overview.py -k numbers/' specgraph/nodes/behaviors/OVER-01.json && cat > backend/tests/api/routes/test_overview.py <<'EOF'
from collections.abc import Generator
from datetime import UTC, date, datetime, timedelta
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, update

from app import crud
from app.core.config import settings
from app.models import Item, ItemComment, ItemCreate, SharePermission, User
from app.utils import send_email
from tests.api.routes.test_item_shares import headers_for, make_user
from tests.utils.mail import SWITCH_OFF_SENTENCE, visible_text

API = settings.API_V1_STR
OVERVIEW = f"{API}/overview/"
REMINDERS = f"{API}/overview/reminders"
SEND = "app.api.routes.overview.send_email"
# 10 March in UTC and Honolulu, already 11 March in Auckland
NOW = datetime(2030, 3, 10, 11, 0, tzinfo=UTC)
TODAY = date(2030, 3, 10)


@pytest.fixture(autouse=True)
def frozen_now() -> Generator[None]:
    with patch("app.crud.get_datetime_utc", return_value=NOW):
        yield


def user_in(db: Session, time_zone: str = "UTC", **fields: Any) -> User:
    user = make_user(db, **fields)
    user.time_zone = time_zone
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def make_item(
    db: Session,
    owner: User,
    *,
    title: str = "Plan",
    assignee: User | None = None,
    due_on: date | None = None,
    share_with: tuple[User, ...] = (),
    archived: bool = False,
) -> Item:
    item = crud.create_item(
        session=db, item_in=ItemCreate(title=title), owner_id=owner.id
    )
    for user in share_with:
        crud.set_item_share(
            session=db,
            item_id=item.id,
            user_id=user.id,
            permission=SharePermission.edit,
            actor_id=owner.id,
        )
    item.assignee_id = assignee.id if assignee else None
    item.due_on = due_on
    item.archived_at = NOW if archived else None
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def add_comment(db: Session, item: Item, author: User | None, at: datetime) -> None:
    db.add(
        ItemComment(
            item_id=item.id,
            author_id=author.id if author else None,
            text="x",
            created_at=at,
        )
    )
    db.commit()


def numbers(client: TestClient, db: Session, user: User) -> dict[str, int]:
    response = client.get(OVERVIEW, headers=headers_for(client, db, user))
    assert response.status_code == 200
    result: dict[str, int] = response.json()
    return result


@pytest.mark.parametrize("is_superuser", [False, True])
def test_numbers_count_own_and_shared_items_only(
    client: TestClient, db: Session, is_superuser: bool
) -> None:
    me, other = user_in(db, is_superuser=is_superuser), user_in(db)
    make_item(db, me)
    make_item(db, other, share_with=(me,))
    theirs = make_item(db, other, assigne
... [17230 more characters]
````
<details><summary>result, 1408 chars</summary>

````
41:def make_user(
42-    db: Session,
43-    *,
44-    full_name: str | None = None,
45-    is_active: bool = True,
46-    is_superuser: bool = False,
47-) -> User:
48-    user_in = UserCreate(
49-        email=random_email(),
50-        password=random_lower_string(),
51-        full_name=full_name,
52-        is_active=is_active,
53-        is_superuser=is_superuser,
54-    )
55-    return crud.create_user(session=db, user_create=user_in)
--
58:def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
59-    return authentication_token_from_email(client=client, email=user.email, db=db)
60-
61-
62-def make_item(db: Session) -> tuple[Item, User]:
63-    item = create_random_item(db)
64-    return item, db.get_one(User, item.owner_id)
65-
66-
67-def add_share(
68-    db: Session,
69-    item: Item,
70-    user: User,
71-    permission: SharePermission = SharePermission.view,
72-) -> None:
Command did not complete within its 120s timeout and was moved to the background (ID: bx793kunh). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/72c14a0b-ea0b-42ad-9f5b-6d4aed37e2a8/tasks/bx793kunh.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**16. Bash** 
````
sleep 100; cat /tmp/claude-0/-work-full-stack-fastapi-template/72c14a0b-ea0b-42ad-9f5b-6d4aed37e2a8/tasks/bx793kunh.output; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,wait_event,now()-query_start age,left(query,200) from pg_stat_activity where datname=current_database()"
````
<details><summary>result, 3825 chars</summary>

````
41:def make_user(
42-    db: Session,
43-    *,
44-    full_name: str | None = None,
45-    is_active: bool = True,
46-    is_superuser: bool = False,
47-) -> User:
48-    user_in = UserCreate(
49-        email=random_email(),
50-        password=random_lower_string(),
51-        full_name=full_name,
52-        is_active=is_active,
53-        is_superuser=is_superuser,
54-    )
55-    return crud.create_user(session=db, user_create=user_in)
--
58:def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
59-    return authentication_token_from_email(client=client, email=user.email, db=db)
60-
61-
62-def make_item(db: Session) -> tuple[Item, User]:
63-    item = create_random_item(db)
64-    return item, db.get_one(User, item.owner_id)
65-
66-
67-def add_share(
68-    db: Session,
69-    item: Item,
70-    user: User,
71-    permission: SharePermission = SharePermission.view,
72-) -> None:
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_notifications.py: 8 warnings
tests/api/routes/test_overview.py: 9 warnings
tests/api/routes/test_tasks.py: 22 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 22 warnings
tests/api/routes/test_item_comments.py: 26 warnings
tests/api/routes/test_item_history.py: 14 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_item_transfer.py: 16 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_notifications.py: 8 warnings
tests/api/routes/test_overview.py: 13 warnings
tests/api/routes/test_tasks.py: 27 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
====
... [1325 more characters]
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend && ruff format app && cat tests/api/routes/test_names.py
````
<details><summary>result, 3712 chars</summary>

````
1 file reformatted, 22 files left unchanged
from typing import Any
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.main import app
from app.models import User
from tests.api.routes.test_item_shares import headers_for, make_user
from tests.utils.utils import random_email, random_lower_string

USERS = f"{settings.API_V1_STR}/users"


@pytest.mark.parametrize(
    "full_name, is_active, expected",
    [
        ("Ada Lovelace", True, "Ada Lovelace"),
        (None, True, "ada.private"),
        ("", True, "ada.private"),
        ("   ", True, "ada.private"),
        ("Ada Lovelace", False, "Former member"),
    ],
)
def test_display_name(full_name: str | None, is_active: bool, expected: str) -> None:
    user = User(
        email="ada.private@example.com",
        full_name=full_name,
        is_active=is_active,
        hashed_password="x",
    )
    assert crud.get_display_name(user) == expected


def test_display_name_of_deleted_account() -> None:
    assert crud.get_display_name(None) == "Former member"


def test_superuser_sees_no_address_of_others(client: TestClient, db: Session) -> None:
    admin = make_user(db, is_superuser=True)
    other = make_user(db, full_name="Otto Other")
    headers = headers_for(client, db, admin)

    def check(body: dict[str, Any]) -> None:
        assert body["email"] is None
        assert body["name"] == "Otto Other"
        assert other.email not in str(body)

    check(client.get(f"{USERS}/{other.id}", headers=headers).json())
    response = client.patch(
        f"{USERS}/{other.id}", headers=headers, json={"is_superuser": False}
    )
    check(response.json())
    listed = client.get(f"{USERS}/?limit=100000", headers=headers).json()["data"]
    by_id = {user["id"]: user for user in listed}
    check(by_id[str(other.id)])
    assert [user["email"] for user in listed if user["email"]] == [admin.email]


def test_own_and_typed_in_addresses_are_returned(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:
    me = make_user(db)
    headers = headers_for(client, db, me)
    for response in (
        client.get(f"{USERS}/me", headers=headers),
        client.get(f"{USERS}/{me.id}", headers=headers),
        client.patch(f"{USERS}/me", headers=headers, json={"full_name": "Me"}),
        client.post(f"{settings.API_V1_STR}/login/test-token", headers=h
... [1212 more characters]
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template && sed -i 's/requests |= {"ItemShareCreate", "PrivateUserCreate"}/requests |= {"ItemShareCreate", "ItemTransfer", "PrivateUserCreate"}/' backend/tests/api/routes/test_names.py && python3 - <<'P'
import json
T='tests/api/routes'
def add(path, tests, asserts=()):
    p='specgraph/nodes/'+path; d=json.load(open(p)); v=d['verification'][0]
    v['command']+=''.join(f' {T}/{t}' for t in tests)
    if asserts: v.setdefault('asserts',[]).extend(asserts)
    json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
add('domain/DOM-ACCESS.json',['test_item_transfer.py::test_only_the_owner_hands_over'],['only owner and superusers hand an item over'])
add('policies/POL-HISTORY.json',['test_item_transfer.py::test_owner_hands_item_over'])
add('behaviors/HIST-02.json',['test_item_transfer.py::test_owner_hands_item_over'])
add('policies/POL-ARCHIVE.json',['test_item_transfer.py::test_archived_item_stays_where_it_is','test_overview.py::test_numbers_count_own_and_shared_items_only','test_overview.py::test_reminder_lists_what_is_overdue_or_due_today'])
add('policies/POL-COMMENTS.json',['test_overview.py::test_numbers_count_own_and_shared_items_only'])
add('policies/POL-DAYS.json',['test_overview.py::test_numbers_of_due_items_go_by_my_day','test_overview.py::test_numbers_of_new_comments_cover_seven_of_my_days','test_overview.py::test_reminder_goes_by_the_recipients_day'])
add('policies/POL-MAIL.json',['test_overview.py::test_reminder_respects_who_gets_mail','test_item_transfer.py::test_no_handover_mail'],['no reminder or handover mail to someone who switched off'])
P
ursus fmt; ursus check --strict; cd backend; pytest -q -p no:warnings 2>&1 | tail -4; mypy app; ty check app; ruff check app tests; ruff format --check app tests
````
<details><summary>result, 426 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
........................................................................ [ 59%]
........................................................................ [ 88%]
............................                                             [100%]
244 passed in 91.95s (0:01:31)
Success: no issues found in 23 source files
All checks passed!
All checks passed!
50 files already formatted
````
</details>

All 244 tests and the lint and type checks pass. Now I'm breaking each stated property in the code on purpose, to confirm that a test catches it.


**19. Bash** 
````
cat > /tmp/mut.py <<'EOF'
import subprocess
T='tests/api/routes/test_overview.py tests/api/routes/test_item_transfer.py'
C='app/crud.py'; O='app/api/routes/overview.py'; I='app/api/routes/items.py'; U='app/utils.py'
M=[
 (C,'col(Item.owner_id) == user.id,\n        col','col(Item.owner_id) != None,\n        col'),
 (C,'not_archived = col(Item.archived_at).is_(None)','not_archived = col(Item.id).is_not(None)'),
 (C,'assigned = col(Item.assignee_id) == user.id','assigned = col(Item.id).is_not(None)'),
 (C,'col(Item.due_on) < today)','col(Item.due_on) <= today)'),
 (C,'today + timedelta(days=6)','today + timedelta(days=7)'),
 (C,'between(today, ','between(today + timedelta(days=1), '),
 (C,'timedelta(days=6), user.time_zone','timedelta(days=7), user.time_zone'),
 (C,'timedelta(days=6), user.time_zone','timedelta(days=6), "UTC"'),
 (C,'today = today_in(user.time_zone)\n    week','today = today_in("UTC")\n    week'),
 (C,'col(ItemComment.author_id).is_distinct_from(user.id),','col(ItemComment.author_id) != user.id,'),
 (C,'col(ItemComment.author_id).is_distinct_from(user.id),',''),
 (C,'            is_mine_or_shared,\n',''),
 (C,'timedelta(days=1)\n    statement','timedelta(days=0)\n    statement'),
 (C,'.where(col(Item.archived_at).is_(None), col(Item.due_on) <= latest_today)','.where(col(Item.due_on) <= latest_today)'),
 (C,'item.due_on <= today_in(user.time_zone)','item.due_on <= today_in("UTC")'),
 (C,'item.due_on <= today_in(user.time_zone)','item.due_on < today_in(user.time_zone)'),
 (C,'wants_mail(user, actor_id=None) and ',''),
 (C,'.order_by(col(Item.due_on), col','.order_by(col(Item.due_on).desc(), col'),
 (O,'    dependencies=[Depends(get_current_active_superuser)],\n',''),
 (O,'    if not settings.emails_enabled:\n        return RemindersSent(sent=sent)\n',''),
 (O,'            ):\n                sent += 1','            ) or True:\n                sent += 1'),
 (O,'logger.exception("Could not send a due reminder email")','raise'),
 (U,'return bool(response and response.success)','return True'),
 (U,'"title": html.escape(title)','"title": title'),
 (C,'        if access != ItemAccess.owner:\n            raise HTTPException(status_code=403, detail="Not enough permissions")\n\n    item = lock','        pass\n\n    item = lock'),
 (C,'    if item.owner_id == user_id:\n        raise','    if False:\n        raise'),
 (C,'    if previous_owner_id == new_owner_id:','    if False:'),
 (C,'            col(ItemShare.user_id) == new_owner_id,\n','            col(ItemShare.user_id) == previous_owner_id,\n'),
 (C,'            col(ItemShare.user_id) == new_owner_id,\n',''),
 (C,'permission=SharePermission.edit,\n        )\n    )','permission=SharePermission.view,\n        )\n    )'),
 (C,'action=ItemAction.transferred','action=ItemAction.changed'),
 (I,'    crud.ensure_not_archived(item)\n    new_owner','    new_owner'),
 (I,'if not new_owner or not new_owner.is_active:','if not new_owner:'),
 (I,'    access = crud.get_item_access(session=session, user=
... [1405 more characters]
````
<details><summary>result, 4293 chars</summary>

````
killed 1 failed in 0.66s | col(Item.owner_id) == user.id,         c
killed 1 failed in 0.44s | not_archived = col(Item.archived_at).is_
killed 1 failed in 0.52s | assigned = col(Item.assignee_id) == user
killed 1 failed, 2 passed in 0.87s | col(Item.due_on) < today)
killed 1 failed, 2 passed in 0.86s | today + timedelta(days=6)
killed 1 failed, 2 passed in 1.41s | between(today, 
killed 1 failed, 4 passed in 1.50s | timedelta(days=6), user.time_zone
killed 1 failed, 5 passed in 1.59s | timedelta(days=6), user.time_zone
killed 1 failed, 3 passed in 1.13s | today = today_in(user.time_zone)     wee
killed 1 failed, 4 passed in 2.10s | col(ItemComment.author_id).is_distinct_f
killed 1 failed, 4 passed in 1.36s | col(ItemComment.author_id).is_distinct_f
killed 1 failed in 0.45s |             is_mine_or_shared, 
killed 1 failed, 7 passed in 2.60s | timedelta(days=1)     statement
killed 1 failed, 6 passed in 2.09s | .where(col(Item.archived_at).is_(None), 
killed 1 failed, 7 passed in 1.86s | item.due_on <= today_in(user.time_zone)
killed 1 failed, 6 passed in 1.79s | item.due_on <= today_in(user.time_zone)
killed 1 failed, 8 passed in 2.18s | wants_mail(user, actor_id=None) and 
killed 1 failed, 6 passed in 2.83s | .order_by(col(Item.due_on), col
killed 1 failed, 9 passed in 2.69s |     dependencies=[Depends(get_current_ac
killed 1 failed, 12 passed in 3.49s |     if not settings.emails_enabled:     
killed 1 failed, 11 passed in 4.04s |             ):                 sent += 1
killed 1 failed, 10 passed in 4.84s | logger.exception("Could not send a due r
killed 1 failed, 14 passed in 5.87s | return bool(response and response.succes
killed 1 failed, 6 passed in 3.94s | "title": html.escape(title)
killed 1 failed, 25 passed in 10.55s |         if access != ItemAccess.owner:  
killed 1 failed, 26 passed in 7.56s |     if item.owner_id == user_id:        
killed 1 failed, 23 passed in 6.25s |     if previous_owner_id == new_owner_id
killed 1 failed, 16 passed in 3.19s |             col(ItemShare.user_id) == ne
killed 1 failed, 15 passed in 2.80s |             col(ItemShare.user_id) == ne
killed 1 failed, 15 passed in 2.73s | permission=SharePermission.edit,        
killed 1 failed, 15 passed in 2.81s | action=ItemAction.transferred
killed 1 failed, 24 passed in 5.92s |     crud.ensure_not_archived(item)     n
killed 1 failed, 22 passed in 5.35s | if not new_owner or not new_owner.is_act
killed 1 failed, 18 passed in 4.67s |     access = crud.get_item_access(sessio
... [1793 more characters]
````
</details>

**20. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor, repo) Reminders must count sent mails and survive a bad address, but `app.utils.send_email` returned nothing and the `emails` library swallows SMTP errors. Read the library source; `send_email` now returns whether the server accepted the mail.
- (minor, guess) "The last seven days" of new comments: chose calendar days in the reader's time zone (POL-DAYS) over a rolling 168 hours.
- (minor, guess) POL-MAIL only knew mails with an actor (and the test mail). Decided the reminder has no actor, so the calling superuser gets their own; edited the policy.
- (minor, repo) `test_names.py` lists every request schema with an `email` field by hand; the graph does not point to it, so it showed up only in the full test run. Added `ItemTransfer`.
EOF
cd /work/full-stack-fastapi-template && for f in OVER-01 REM-01 HAND-01 HAND-02; do (cd backend; c=$(python -c "import json;print(json.load(open('../specgraph/nodes/behaviors/$f.json'))['verification'][0]['command'].removeprefix('cd backend && '))"); echo "$f: $(eval "$c -q -p no:warnings" | tail -1)"); done; typos --version 2>/dev/null; git add -A && git commit -q -F - <<'EOF'
Add the morning overview, due reminders and handing items over

GET /overview/ gives a user's numbers, POST /overview/reminders mails what
is overdue or due today, POST /items/{id}/transfer changes the owner.

send_email now returns whether the mail server accepted the mail, and
sharing rechecks the owner under the item lock, since owners can change.

Open decisions:
- New comments of "the last seven days" are today and six days before by the reader's day; alternative: 168 hours (OVER-01)
- items and new_comments never count by superuser powers, archived items count nowhere; alternative: "can open" includes everything for superusers, which POL-COMMENTS forbids (OVER-01)
- The calling superuser gets their own reminder; POL-MAIL old: "(the test mail, which has no actor, looks at the switch alone)", new: also says a mail nobody's action causes passes no actor (POL-MAIL)
- Reminders are sent within the request and count accepted mails; alternative: background and count queued ones (REM-01)
- Every call of the reminders sends again; alternative: once per day and person (REM-01)
- A deactivated address gets 404 like an unknown one (HAND-01)
- Handover keeps assignee, due day, comments and other shares; alternative: reset them (HAND-01)
- One `transferred` history entry, none for the two shares that change (HAND-01, POL-HISTORY)
- The mail names the caller, not the previous owner; the previous owner gets no mail (HAND-02)
- Neither new POST creates anything, so both answer 200 (REM-01, HAND-01)
EOF
ursus sync --code backend/app; ursus check --strict; git status --short; git log --stat --oneline -1 | tail -3
````
<details><summary>result, 414 chars</summary>

````
OVER-01: 6 passed, 9 deselected in 2.61s
REM-01: 9 passed, 6 deselected in 2.35s
HAND-01: 12 passed, 6 deselected in 5.62s
HAND-02: 6 passed, 12 deselected in 3.28s
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
 specgraph/nodes/policies/POL-HISTORY.json         |   4 +-
 specgraph/nodes/policies/POL-MAIL.json            |   7 +-
 33 files changed, 1247 insertions(+), 30 deletions(-)
````
</details>

I built the overview, the morning reminders and handing over, and committed it all as one commit, with the spec graph updated to match.

**What you get**
- `GET /api/v1/overview/` returns the four numbers.
- `POST /api/v1/overview/reminders` (superusers only) mails everyone who has something overdue or due today and returns `{"sent": n}`.
- `POST /api/v1/items/{id}/transfer` changes the owner, keeps the previous owner with `edit` and mails the new one.
- There are two new mail templates (react-email source and exported HTML). No database migration was needed.

**Two changes to existing behaviour**
- `send_email` now returns whether the mail server accepted the mail. Without that, failed mails would have been counted as sent.
- Sharing now checks the owner again while the item is locked, so a share made during a handover can't give the new owner a share on their own item.

**Decisions I made for you**
- **Superusers:** the overview counts only their own and shared items and the comments on those, because the comment privacy rule forbids more.
- **Archive:** archived items and their comments count nowhere.
- **Days:** "the last seven days" means today and the six days before, in the reader's time zone, not the last 168 hours.
- **Reminders:**
  - The superuser who calls the endpoint gets their own reminder too; I adjusted the mail policy to say so.
  - Mails go out during the request, so a slow mail server makes the call slow.
  - Calling it twice sends twice.
- **Handing over:**
  - A deactivated account's address gets 404, like an unknown one.
  - The assignee, due day, comments and other shares stay as they are.
  - The history gets one new `transferred` entry. The frontend may need a label for it.
  - The mail names whoever did the handover, and the previous owner gets none.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 244 passed |
| `mypy app`, `ty check app` | clean |
| `ruff check`, `ruff format --check` | clean |
| `ursus check --strict`, `ursus sync --code backend/app` | ok |
| Deliberately breaking the new code (40 changes) | a test failed every time |

I didn't send mail to a real mail server; the tests replace the sending.

**Not covered:** handing over makes it possible for an old owner's request already in progress (delete, archive or share management) to still go through just after the transfer. The window is very small. Closing it means rechecking rights under the lock on those routes too.

The work log is in `/work/handoff/worklog.md`.
