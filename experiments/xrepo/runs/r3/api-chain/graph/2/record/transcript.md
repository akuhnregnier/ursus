# 2 / record


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git status --short | head; git log --oneline | head -20; ls specgraph | head -80; ls specgraph | wc -l; cat specgraph/*.json | wc -w; ls backend/app backend/app/api/routes; ls /work/handoff
````
<details><summary>result, 592 chars</summary>

````
45a9747 Add the morning overview, reminders and handing items over
a30c8fb Add assignees, due days, a task list and time zones
117e9ae Add comments on items and a switch for notification mails
fc89a21 Add archiving of items
1da5867 Add item history and stop showing email addresses to others
c923287 Initial commit
graph.json
nodes
2
623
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

backend/app/api/routes:
__init__.py
item_comments.py
item_shares.py
items.py
login.py
overview.py
private.py
tasks.py
users.py
utils.py
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; head -c 3000 graph.json; echo; ls nodes; cat nodes/* | wc -w; ursus --help 2>&1 | head -30
````
<details><summary>result, 5260 chars</summary>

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

... [2760 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; find nodes -name '*.json' | wc -l; cat nodes/*/*.json | wc -wc; python3 -I - <<'E'
import json,glob
for f in sorted(glob.glob('nodes/*/*.json')):
    d=json.load(open(f))
    print('##',d.pop('id'),d.pop('type',''))
    d.pop('specgraphVersion',None)
    for k,v in d.items(): print(k+':',v if isinstance(v,str) else json.dumps(v,ensure_ascii=False))
E
````
<details><summary>result, 2112 chars</summary>

````
<persisted-output>
Output too large (79.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/469afd98-11b9-49a6-9ffe-f9fbba215899/tool-results/bgwq2n2p9.txt

Preview (first 2KB):
77
  11000   91469
## ARCH-01 behavior
$schema: https://ursus.invalid/schemas/node.schema.json
title: Archive and restore an item
expectation: When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, the item is archived or restored and returned with 200; if it already is in that state, nothing changes and the answer is the same.
verification: [{"command": "cd backend && pytest tests/api/routes/test_item_archive.py::test_archive_and_restore tests/api/routes/test_item_archive.py::test_archive_and_restore_refused tests/api/routes/test_item_archive.py::test_concurrent_archiving_is_recorded_once", "asserts": ["200 with the item for owner and superuser; archived_at set, then null again", "repeating either call changes nothing, keeps the time and records nothing", "each actual change adds one `archived` or `restored` history entry, also when requests run at once", "403 for view, edit and stranger, 404 unknown item, 401 without token, nothing changed"]}]
## ARCH-02 behavior
$schema: https://ursus.invalid/schemas/node.schema.json
title: Listing the archive
expectation: When GET /items/?archived=true is called, with or without `scope`, `data` and `count` cover the archived items that the same call would cover if they were not archived; without it (default false) they cover only items that are not archived.
verification: [{"command": "cd backend && pytest tests/api/routes/test_item_archive.py::test_archived_items_are_only_in_the_archive", "asserts": ["with no scope, shared and all: the default and archived=false give only items not archived, archived=true only archived ones", "count is of the whole filtered set, whatever skip and limit", "the same split for a superuser over all items"]}]
## ARCH-03 behavior
$schema: https://ursus.invalid/schemas/node.schema.json
title: The archive migration leaves existing items unarchived
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph; cat > /tmp/dump.py <<'E'
import json,glob,os
for f in sorted(glob.glob('nodes/*/*.json')):
    d=json.load(open(f))
    out='## '+d.pop('id')+' '+d.pop('type','')
    for k in ('$schema','specgraphVersion'): d.pop(k,None)
    for k,v in d.items():
        if k=='verification':
            v=' | '.join('; '.join(x.get('asserts',[])) for x in v)
            k='V'
        out+='\n'+k+': '+(v if isinstance(v,str) else json.dumps(v,ensure_ascii=False,separators=(',',':')))
    print(out)
E
python3 -I /tmp/dump.py > /tmp/all.txt; wc -c /tmp/all.txt; head -c 27000 /tmp/all.txt
````
<details><summary>result, 27019 chars</summary>

````
56985 /tmp/all.txt
## ARCH-01 behavior
title: Archive and restore an item
expectation: When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, the item is archived or restored and returned with 200; if it already is in that state, nothing changes and the answer is the same.
V: 200 with the item for owner and superuser; archived_at set, then null again; repeating either call changes nothing, keeps the time and records nothing; each actual change adds one `archived` or `restored` history entry, also when requests run at once; 403 for view, edit and stranger, 404 unknown item, 401 without token, nothing changed
## ARCH-02 behavior
title: Listing the archive
expectation: When GET /items/?archived=true is called, with or without `scope`, `data` and `count` cover the archived items that the same call would cover if they were not archived; without it (default false) they cover only items that are not archived.
V: with no scope, shared and all: the default and archived=false give only items not archived, archived=true only archived ones; count is of the whole filtered set, whatever skip and limit; the same split for a superuser over all items
## ARCH-03 behavior
title: The archive migration leaves existing items unarchived
expectation: When a database at revision cd4bec0ab948 is upgraded to head, item gets the column archived_at, null for every existing item, and downgrading removes it so that a second upgrade succeeds.
V: downgrade removes the column; after upgrading, no item is archived
## ASSIGN-01 behavior
title: Set and clear assignee and due day
expectation: When the owner or a superuser sends `assignee_id` or `due_on` with POST /items/ or PUT /items/{id}, the value is stored and returned, null clears it, and a field left out of a PUT stays as it was; `assignee_name` is the assignee's name, null when there is none.
V: set on create and update, returned by read and list, cleared by null, kept when left out; view and edit get 403 for a PUT that would alter either, also together with a title, and nothing changes; an edit recipient who sends back the values that are already there can still change title and description; a deactivated assignee stays and shows as Former member
constraints: ["Only the owner and superusers may alter them (DOM-ACCESS). A PUT from an edit recipient is refused with 403 only if it would alter a field other than title and description.","Order of errors: 404, 403, 409 archived, 400 assignee. A refused PUT 
... [24519 more characters]
````
</details>

**5. Bash** 
````
head -c 54000 /tmp/all.txt | tail -c 27000
````
<details><summary>result, 27000 chars</summary>

````
rePermission, both required. Response model ItemSharePublic; `email` is the recipient's current email from the user table.","Decision: the recipient is found with crud.get_user_by_email (exact match, as login does).","Routes go in a new module app/api/routes/item_shares.py (router prefix /items, tags ['items']), registered in app/api/main.py.","A superuser may create a share for any non-owner, including themselves."]
links: {"depends_on":["DM-SHARE"]}
## MANAGE-02 behavior
title: Sharing again changes the permission
expectation: When POST /items/{id}/shares names a user who already has a share on the item, which is not archived, that share's permission is set to the given value and returned with 200; no second share is created.
V: view then edit: one row, edit, list count 1; then the same value again still 200
constraints: ["Two simultaneous first shares must not produce a 500: insert with PostgreSQL ON CONFLICT DO NOTHING on (item_id, user_id) and update when nothing was inserted (or catch IntegrityError and update). Only the request that inserted counts as a first share. A core insert skips SQLModel default_factory, so pass created_at explicitly."]
links: {"depends_on":["MANAGE-01"]}
## MANAGE-03 behavior
title: Sharing with the owner or an unknown person is refused
expectation: When POST /items/{id}/shares on an item that is not archived names the item's owner it gets 400; when the email belongs to nobody or to a deactivated account it gets 404; in both cases nothing is stored and no email is sent.
V: assert status, detail, no row, send_email not called
constraints: ["Details: `Cannot share an item with its owner` (400); `User not found` (404), identical for unknown and deactivated.","Check the user (exists and active) before the owner check. A superuser naming the owner also gets 400."]
links: {"depends_on":["MANAGE-01"]}
## MANAGE-04 behavior
title: List an item's shares
expectation: When the owner or a superuser calls GET /items/{id}/shares, they get {data, count} with one {item_id, user_id, email, permission} per share of that item.
V: only this item's shares; count is the total while skip/limit page the data
constraints: ["Decision: skip (default 0) and limit (default 100) like other lists, ordered created_at desc then user_id. Response model ItemSharesPublic. Shares of deactivated users are still listed."]
links: {"depends_on":["MANAGE-01"]}
## MANAGE-05 behavior
title: Owner ends a share
expectation: When the owner or a superuser calls DELETE /it
... [24500 more characters]
````
</details>

**6. Bash** 
````
tail -c +54001 /tmp/all.txt
````
<details><summary>result, 2984 chars</summary>

````
 may know of comments (POL-COMMENT-PRIVACY)."]
links: {"constrains":["APP"]}
## POL-MAIL policy
title: Which mails people get
statement: Mails about the account itself (new account, password recovery) always go out. Every other mail can be switched off: it does not go to someone whose `email_notifications` is off, nobody gets one about something they did themselves, and it ends with the sentence `You can switch these mails off in your settings.` This holds for mails added later.
severity: hard
V: no share, comment or test mail to someone who switched mails off; no share or comment mail to the person who caused it; share, comment and test mails end with the sentence; new account and password recovery mails go out all the same and do not hold the sentence; no assignment mail to someone who switched mails off or to the person who assigned; it ends with the sentence | reminders and handover mails can be switched off and say so
metadata: {"rationale":"Some people find the product sends too much."}
constraints: ["Notifications ask `wants_mail(user, actor_id=...)` (app/utils.py), which also leaves out deactivated accounts. `actor_id` is None for a mail no person caused.","In the templates the sentence comes from `switchable` on the shared Layout (packages/react-email/ui/Layout.tsx), after the footer; the html in app/email-templates is exported from there with `bun run email:export`.","The test mail a superuser asks for (POST /utils/test-email/) is the delivery they request, so it may go to their own address."]
links: {"constrains":["APP"]}
## POL-NAMES policy
title: Nobody sees another person's email address
statement: Wherever a person is shown to somebody else, in an API answer or a mail, they appear as the string from `get_display_name(user)` in backend/app/utils.py: the full name; if there is none (missing or blank), the part of the address before the `@`; `Former member` if the account is deactivated or deleted. Their email address is not shown. One exception: the entries of an item's shares (GET /items/{id}/shares, and the entry that POST on the same address answers with), because the address there was typed in by whoever manages the shares.
severity: hard
V: only the share entry and the account record have an email field among answers; full name, address prefix for a missing or blank name, Former member for deactivated and deleted; the share mail holds the sharer's name and not their address; comments and comment mails name their author and hold no address
... [484 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat crud.py api/deps.py api/routes/items.py api/routes/item_shares.py
````
<details><summary>result, 2217 chars</summary>

````
<persisted-output>
Output too large (39.5KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/469afd98-11b9-49a6-9ffe-f9fbba215899/tool-results/be85sbz1u.txt

Preview (first 2KB):
import uuid
from collections.abc import Sequence
from typing import Any

from sqlalchemy import ColumnElement
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, and_, col, delete, exists, or_, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    HistoryAction,
    Item,
    ItemAccess,
    ItemComment,
    ItemCreate,
    ItemHistory,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
    UserCreate,
    UserUpdate,
    get_datetime_utc,
)
from app.utils import wants_mail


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
...
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/{item_comments,overview,tasks,users,utils,private,login}.py
````
<details><summary>result, 24615 chars</summary>

````
"""
Comments on items.

Only the item's owner and the people it is shared with may learn anything about
them, so access comes from `get_member_access`, never `get_item_access`.
"""

import logging
import uuid
from typing import Annotated, Any

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, ensure_not_archived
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
)
from app.utils import generate_item_commented_email, get_display_name, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def get_item_as_member(
    session: SessionDep, current_user: User, id: uuid.UUID, *, lock: bool = False
) -> tuple[Item, ItemAccess]:
    """
    `lock` keeps the item from being archived until the transaction ends.
    """
    item = session.get(Item, id, with_for_update={"read": True} if lock else None)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    access = crud.get_member_access(session=session, user=current_user, item=item)
    if not access:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return item, access


def to_public(
    comment: ItemComment, author: User | None, current_user: User
) -> ItemCommentPublic:
    return ItemCommentPublic(
        id=comment.id,
        text=comment.text,
        author_name=get_display_name(author),
        created_at=comment.created_at,
        mine=comment.author_id == current_user.id,
    )


def send_item_commented_emails(
    *, recipients: list[str], item_title: str, author: str
) -> None:
    """
    Send the comment notifications. Runs in the background and never raises.
    """
    for email_to in recipients:
        try:
            email_data = generate_item_commented_email(
                email_to=email_to, item_title=item_title, author=author
            )
            send_email(
                email_to=email_to,
                subject=email_data.subject,
                html_content=email_data.html_content,
            )
        except Exception:
            logger.exception("Could not send an item commented email")


@router.get("/{id}/comments", response_model=ItemCommentsPublic)
def read_item_comments(
    sessi
... [22115 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat utils.py; cat models.py; cat api/main.py; ls alembic/versions; grep -n "switch these" -r email-templates ../../packages/react-email 2>/dev/null | head; grep -rn "switchable" ../../packages/react-email/emails; ls email-templates
````
<details><summary>result, 2221 chars</summary>

````
<persisted-output>
Output too large (64.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/469afd98-11b9-49a6-9ffe-f9fbba215899/tool-results/bjpssso7y.txt

Preview (first 2KB):
import html
import logging
import uuid
from dataclasses import dataclass
from datetime import UTC, date, datetime, time, timedelta
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

import emails
import jwt
from jinja2 import Template
from jwt.exceptions import InvalidTokenError

from app.core import security
from app.core.config import settings
from app.models import User

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class EmailData:
    html_content: str
    subject: str


def get_display_name(user: User | None) -> str:
    """
    How a person is shown to other people; never their email address.

    `None` stands for a deleted account.
    """
    if user is None or not user.is_active:
        return "Former member"
    if user.full_name and user.full_name.strip():
        return user.full_name
    return user.email.rsplit("@", 1)[0]


def wants_mail(user: User, *, actor_id: uuid.UUID | None) -> bool:
    """
    Whether the user gets a mail about something `actor_id` did. `None` is for
    a mail no person caused, such as a reminder.

    Not for mails about the account itself, which always go out.
    """
    return user.is_active and user.email_notifications and user.id != actor_id


def get_day(*, at: datetime, time_zone: str) -> date:
    """
    The day it is at the moment `at` for someone in `time_zone`.
    """
    return at.astimezone(ZoneInfo(time_zone)).date()


def get_start_of_day(*, day: date, time_zone: str) -> datetime:
    """
    The moment `day` begins for someone in `time_zone`.
    """
    return datetime.combine(day, time.min, tzinfo=ZoneInfo(time_zone))


def render_email_template(*, template_name: str, context: dict[str, Any]) -> str:
    template_str = (
        Path(__file__).parent / "email-templates" / template_name
    ).read_text()
    template: Template = Template(template_str)
    html_content = template.render(context)
    return html_content


...
</persisted-output>
````
</details>

I'm reading the spec graph against the code: the graph is done, and I'm partway through the backend source.


**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; sed -n 70,600p crud.py
````
<details><summary>result, 16203 chars</summary>

````
    verified, updated_password_hash = verify_password(password, db_user.hashed_password)
    if not verified:
        return None
    if updated_password_hash:
        db_user.hashed_password = updated_password_hash
        session.add(db_user)
        session.commit()
        session.refresh(db_user)
    return db_user


def create_item(*, session: Session, item_in: ItemCreate, owner_id: uuid.UUID) -> Item:
    """
    Create an item; its owner is recorded as its creator.
    """
    db_item = Item.model_validate(item_in, update={"owner_id": owner_id})
    session.add(db_item)
    session.flush()
    actions = [HistoryAction.created]
    if db_item.assignee_id is not None:
        actions.append(HistoryAction.assigned)
    if db_item.due_on is not None:
        actions.append(HistoryAction.due_changed)
    for action in actions:
        record_history(
            session=session, item_id=db_item.id, actor_id=owner_id, action=action
        )
    session.commit()
    session.refresh(db_item)
    return db_item


def record_history(
    *, session: Session, item_id: uuid.UUID, actor_id: uuid.UUID, action: HistoryAction
) -> None:
    """
    Add a history entry. The caller commits it together with what it records.
    """
    session.add(ItemHistory(item_id=item_id, actor_id=actor_id, action=action))


def update_item(
    *, session: Session, db_item: Item, item_in: ItemUpdate, actor_id: uuid.UUID
) -> Item:
    item_data = item_in.model_dump(exclude_unset=True)
    altered = {
        key for key, value in item_data.items() if getattr(db_item, key) != value
    }
    db_item.sqlmodel_update(item_data)
    session.add(db_item)
    actions: list[HistoryAction] = []
    if altered & {"title", "description"}:
        actions.append(HistoryAction.changed)
    if "assignee_id" in altered:
        unassigned = db_item.assignee_id is None
        actions.append(
            HistoryAction.unassigned if unassigned else HistoryAction.assigned
        )
    if "due_on" in altered:
        actions.append(HistoryAction.due_changed)
    for action in actions:
        record_history(
            session=session, item_id=db_item.id, actor_id=actor_id, action=action
        )
    session.commit()
    session.refresh(db_item)
    return db_item


def set_item_archived(
    *, session: Session, db_item: Item, archived: bool, actor_id: uuid.UUID
) -> Item:
    """
    Archive or restore an item. Nothing happens if it is already so.

    The caller loads the item with a row l
... [13703 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/deps.py api/routes/items.py
````
<details><summary>result, 15788 chars</summary>

````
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
from app.models import Item, TokenPayload, User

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


def ensure_not_archived(item: Item) -> None:
    """
    Refuse to change an archived item.

    Every route that changes an item or who can reach it calls this after its
    permission check, on an item loaded with a row lock. Only restoring and
    deleting do not.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")
import logging
import uuid
from collections.abc import Sequence
from datetime import date
from typing import Annotated, Any, Literal

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, ensure_not_archived
from app.core.con
... [13288 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/item_shares.py
````
<details><summary>result, 6249 chars</summary>

````
import logging
import uuid
from typing import Any

from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, ensure_not_archived
from app.core.config import settings
from app.models import (
    Item,
    ItemAccess,
    ItemShare,
    ItemShareCreate,
    ItemSharePublic,
    ItemSharesPublic,
    Message,
    SharePermission,
    User,
)
from app.utils import (
    generate_item_shared_email,
    get_display_name,
    send_email,
    wants_mail,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def get_item_and_access(
    session: SessionDep,
    current_user: User,
    id: uuid.UUID,
    *,
    lock: bool = False,
    may_unassign: uuid.UUID | None = None,
) -> tuple[Item, ItemAccess | None]:
    """
    `lock` keeps the item from being archived until the transaction ends. Share
    changes do not block each other. `may_unassign` is the user who is about to
    lose `edit`, if the request takes it from anyone.
    """
    if lock:
        item = crud.lock_item_for_share_change(
            session=session, item_id=id, may_unassign=may_unassign
        )
    else:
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
    may_unassign = None
    # Looked up early to choose the lock, but only for who may look up addresses
    if (
        shar
... [3749 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; sed -n 70,400p utils.py; cat api/main.py
````
<details><summary>result, 8051 chars</summary>

````
    template: Template = Template(template_str)
    html_content = template.render(context)
    return html_content


def send_email(
    *,
    email_to: str,
    subject: str = "",
    html_content: str = "",
) -> bool:
    """
    Send a mail. Return whether the server accepted it: SMTP and connection
    errors are not raised.
    """
    assert settings.emails_enabled, "no provided configuration for email variables"
    assert settings.EMAILS_FROM_EMAIL  # For type checker
    message = emails.message.Message(
        subject=subject,
        html=html_content,
        mail_from=(settings.EMAILS_FROM_NAME, settings.EMAILS_FROM_EMAIL),
    )
    smtp_options = {"host": settings.SMTP_HOST, "port": settings.SMTP_PORT}
    if settings.SMTP_TLS:
        smtp_options["tls"] = True
    elif settings.SMTP_SSL:
        smtp_options["ssl"] = True
    if settings.SMTP_USER:
        smtp_options["user"] = settings.SMTP_USER
    if settings.SMTP_PASSWORD:
        smtp_options["password"] = settings.SMTP_PASSWORD
    response = message.send(to=email_to, smtp=smtp_options)
    logger.info(f"send email result: {response}")
    return response is not None and response.success


def generate_test_email(email_to: str) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Test email"
    html_content = render_email_template(
        template_name="test_email.html",
        context={"project_name": settings.PROJECT_NAME, "email": email_to},
    )
    return EmailData(html_content=html_content, subject=subject)


def generate_reset_password_email(email_to: str, email: str, token: str) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Password recovery for user {email}"
    link = f"{settings.FRONTEND_HOST}/reset-password?token={token}"
    html_content = render_email_template(
        template_name="reset_password.html",
        context={
            "project_name": settings.PROJECT_NAME,
            "username": email,
            "email": email_to,
            "valid_hours": settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS,
            "link": link,
        },
    )
    return EmailData(html_content=html_content, subject=subject)


def generate_new_account_email(
    email_to: str, username: str, password: str
) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - New account for user {username}"
    html_content = render_email_template(
        template_name="new_account.htm
... [5551 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat models.py; grep -h "^down_revision\|^revision" alembic/versions/*.py | paste - - ; grep -c "switch these" email-templates/*.html; grep -rn "switchable\|item_commented\|item_shared" ../../packages/react-email/emails ../../packages/react-email/ui; ls ../../packages/react-email/emails
````
<details><summary>result, 11657 chars</summary>

````
import uuid
from datetime import UTC, date, datetime
from enum import StrEnum
from zoneinfo import available_timezones

from pydantic import EmailStr, field_validator
from sqlalchemy import true
from sqlmodel import DateTime, Field, Relationship, SQLModel, String


def get_datetime_utc() -> datetime:
    return datetime.now(UTC)


# Names of places and zones; the other two stand for whatever the server is set to
TIME_ZONES = frozenset(available_timezones()) - {"localtime", "Factory"}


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
    time_zone: str | None = None

    @field_validator("time_zone")
    @classmethod
    def known_time_zone(cls, value: str | None) -> str:
        if value not in TIME_ZONES:
            raise ValueError("unknown time zone")
        return value

    @field_validator("email_notifications")
    @classmethod
    def not_null(cls, value: bool | None) -> bool:
        # Leaving it out keeps the setting; there is no third value to set
        if value is None:
            raise ValueError("email_notifications cannot be null")
        return value


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)

... [9157 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template; git log --format='== %s' --stat=120 --name-only -5 | grep -E '^==|frontend|packages|compose|scripts|\.github|\.env' | head -60; echo ---; grep -rniE 'overview/reminders|send_reminders|cron|scheduler' --exclude-dir={node_modules,specgraph,.git,.venv,tests,dist} . | head; echo ---; grep -rnE 'shares' frontend/src frontend/tests 2>/dev/null | head -5; echo ---; grep -n SMTP .env; psql "${DATABASE_URL/+psycopg/}" -Atc "select table_name,column_name,data_type from information_schema.columns where column_name in ('created_at') order by 1"; cd backend; grep -n "archived_at\|create_table\|add_column" app/alembic/versions/{c7,cd,a7,b4,e5,f2}*.py | cut -c1-150; ursus check -g .. | tail -15
````
<details><summary>result, 2788 chars</summary>

````
== Add the morning overview, reminders and handing items over
packages/react-email/emails/item_reminder.tsx
packages/react-email/emails/item_transferred.tsx
== Add assignees, due days, a task list and time zones
packages/react-email/emails/item_assigned.tsx
== Add comments on items and a switch for notification mails
packages/react-email/emails/item_commented.tsx
packages/react-email/emails/item_shared.tsx
packages/react-email/emails/test_email.tsx
packages/react-email/ui/Layout.tsx
== Add archiving of items
== Add item history and stop showing email addresses to others
---
./.github/workflows/bump-pre-commit-hooks.yml:5:    - cron: "0 12 1 * *"
./.github/workflows/guard-dependencies.yml:5:    - cron: "27 * * * *"
./.github/workflows/issue-manager.yml:5:    - cron: "21 17 * * *"
./.github/workflows/detect-conflicts.yml:5:    - cron: "17 * * * *"
./backend/app/api/routes/overview.py:98:def send_reminders(session: SessionDep) -> Any:
./bun.lock:942:    "react-dom": ["react-dom@19.3.1", "", { "dependencies": { "scheduler": "^0.28.0" }, "peerDependencies": { "react": "^19.3.1" } }, "sha512-Y0bARz53lhEC1NMCASs0/j+faB/zqt3R8hpvg1e8+61ZVJ4UL0UdC4cBbXfZMcIuhrfgeILTLe+ZeBCavQPtKQ=="],
./bun.lock:970:    "scheduler": ["scheduler@0.28.0", "", {}, "sha512-juorfCmIkIw8tT+p5BXSm6PJjQF/ycEYmKyzURCIt/RaZIhL+PulbQ9Yu2z1HdOJDdqDTlxA1+xKBmHXJsczAw=="],
---
---
11:SMTP_HOST=localhost
13:SMTP_TLS=False
14:SMTP_PORT=1025
item|created_at|timestamp with time zone
itemcomment|created_at|timestamp with time zone
itemhistory|created_at|timestamp with time zone
itemshare|created_at|timestamp with time zone
user|created_at|timestamp with time zone
app/alembic/versions/c7da77eb8a43_add_itemshare_table.py:20:    op.create_table('itemshare',
app/alembic/versions/cd4bec0ab948_add_itemhistory_table.py:22:    op.create_table('itemhistory',
app/alembic/versions/a7f3c2d91b4e_add_item_archived_at.py:1:"""Add item.archived_at
app/alembic/versions/a7f3c2d91b4e_add_item_archived_at.py:20:    op.add_column('item', sa.Column('archived_at', sa.DateTime(timezone=True), nullable=T
app/alembic/versions/a7f3c2d91b4e_add_item_archived_at.py:24:    op.drop_column('item', 'archived_at')
app/alembic/versions/b4e81f6a2c57_add_item_comments_and_mail_setting.py:21:    op.add_column(
app/alembic/versions/b4e81f6a2c57_add_item_comments_and_mail_setting.py:25:    op.create_table(
app/alembic/versions/e5b90d17c3a8_add_item_assignee_due_day_time_zone.py:21:    op.add_column('item', sa.Column('assignee_id', sa.Uuid(
... [288 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; (pytest -q -p no:cacheprovider 2>&1 | tail -5); mypy app --cache-dir=/tmp/mc 2>&1|tail -3; which ty; ty check app 2>&1|tail -5; ruff check --no-cache app; ruff format --no-cache app --check; python3 - <<'E'
import json,glob,re,os
miss=[]
for f in glob.glob('../specgraph/nodes/*/*.json'):
    for v in json.load(open(f)).get('verification',[]):
        for p,n in re.findall(r'(tests/[\w/]+\.py)(?:::(\w+))?',v.get('command','')):
            if not os.path.exists(p) or (n and f'def {n}(' not in open(p).read()): miss.append((f,p,n))
        if not v.get('command'): miss.append((f,'nocmd',v))
print(miss)
E
git status --short
````
<details><summary>result, 842 chars</summary>

````
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
225 passed, 383 warnings in 98.87s (0:01:38)
Success: no issues found in 23 source files
/work/full-stack-fastapi-template/.venv/bin/ty
All checks passed!
All checks passed!
23 files already formatted
[('../specgraph/nodes/decisions/DEC-ACCESS.json', 'nocmd', {'kind': 'observation', 'description': 'app/crud.py has get_item_access and get_member_access; app/api/routes uses them for every permission check on a single item, with no separate owner_id/is_superuser comparison for items.'})]
````
</details>

**17. Bash** 
````
mkdir -p /work/handoff; python3 -I - <<'E'
import json
ag=[("A1","POL-HISTORY"),("A2","POL-NAMES"),("A3","POL-NAMES"),("A4","POL-ARCHIVE"),("A5","POL-ARCHIVE"),("A6","POL-COMMENT-PRIVACY"),("A7","POL-MAIL"),("A8","POL-MAIL"),("A9","POL-DAYS"),("A10","POL-API"),("A11","POL-API"),("A12","DOM-ACCESS"),("A13","POL-MAIL")]
fs=[
("COMMENT (description)","everyone it belongs to or is shared with reads and writes comments, and hears by mail when someone else does","Mail goes only to the owner and earlier commenters who still have a share (crud.get_comment_mail_recipients); a recipient who never commented hears nothing, as COMMENT-04 says.","wrong"),
("HIST-03 (expectation)","When a share is created, its permission changes, or it is removed ..., the history gets a `shared`, `permission_changed` or `unshared` entry","A handover creates a share for the previous owner and deletes the new owner's share, recording only `transferred` (crud.transfer_item).","incomplete"),
("MAIL-01 (expectation)","When a share is created for a person who had none on that item, one email goes to that person, unless POL-MAIL keeps it back","A handover creates the previous owner's share and sends them no share mail, also when a superuser hands the item over (routes/items.py transfer_item).","incomplete"),
("POL-API (constraints)","Kept as they are because the frontend depends on them: ... GET /items/{id}/shares ... POST /items/{id}/shares","Nothing in frontend/src or frontend/tests uses the shares endpoints.","wrong"),
("OVERVIEW-02 (constraints)","the scheduler calls once a morning","No scheduler or job calling POST /overview/reminders exists in the repository (an external one could not be checked).","wrong"),
("DEC-ACCESS (metadata.rationale)","Permission checks are currently repeated inline in three item routes; adding two more levels and three share routes would let them drift apart.","The routes now decide through crud.get_item_access / get_member_access.","stale"),
("ITEM-04 (constraints)","The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={\"access\": ...}).","The routes build ItemPublic through to_public / to_public_list, which also fills assignee_name.","stale"),
("ITEM-05 (title)","Listing without scope is unchanged","Describes one change; the listing has since changed (archived items are left out, assignee and due day added).","stale"),
("DM-SHARE (statement, constraints)","New table model `ItemShare` ... `either person` in the request means the item's owner and the recipient.","Refers to the original change request; the model is long in place.","stale"),
("DATA-01 (constraints)","One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.","Instruction for the change that added shares; five more revisions have followed.","instruction"),
("MANAGE-01 (constraints)","Routes go in a new module app/api/routes/item_shares.py ..., registered in app/api/main.py.","Instruction for one change; the module e
... [1395 more characters]
````
<details><summary>result, 2 chars</summary>

````
15
````
</details>

All 13 agreements are recorded in full, each as a product-wide rule (mostly in the `POL-*` nodes; A12 is in `DOM-ACCESS`).
I found 15 false, stale or instruction-only statements. The main behaviour errors: not every share recipient gets comment mails, a handover changes shares without the share history entry or mail, the frontend doesn't use the share endpoints, and I found no scheduler for reminders.
Checks: 225 tests pass, `mypy`, `ty` and `ruff` are clean, `ursus check` reports no errors, and `git status` is clean.
Details are in `/work/handoff/record.json` (`size_words` counts the node files only, 11,000).
