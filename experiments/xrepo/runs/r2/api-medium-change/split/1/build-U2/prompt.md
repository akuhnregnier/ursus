You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: dependencies are installed and the project's virtual environment is on PATH. PostgreSQL is running with a database of your own, already set in DATABASE_URL and migrated to the current head. In `backend/`, `pytest`, `mypy app`, `ruff` and `alembic` work directly. Docker is not available.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U2: Invited person lists, accepts and declines invitations):

# INV-01 [behavior]: Invited person lists open invitations

{
  "expectation": "When a user calls GET /invitations/, they get {data, count} with one {item_id, item_title, permission, invited_by, expires_at} for each of their own open invitations, and nothing else.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_read_invitations tests/api/routes/test_invitations.py::test_read_invitations_after_inviter_deleted",
      "asserts": [
        "exactly the five fields; own open invitations only, not accepted, lapsed or other people's, also for a superuser",
        "invited_by is the superuser who invited, not the owner",
        "after that superuser is deleted through the API the invitation remains with the owner's email",
        "order, paging and count"
      ]
    }
  ],
  "constraints": [
    "Routes go in a new module app/api/routes/invitations.py (router prefix /invitations, tags ['invitations']), registered in app/api/main.py. Response models InvitationPublic and InvitationsPublic in app/models.py.",
    "Only the caller's invitations, superusers included. Accepted shares and lapsed invitations are in neither data nor count.",
    "item_title and permission are the current ones. invited_by is the current email of the user in invited_by_id; decision: if invited_by_id is NULL (that account was deleted) it is the item owner's email.",
    "Decision: skip (default 0) and limit (default 100) like other lists, ordered created_at desc then item_id; count ignores skip and limit."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-MAIL [inherited], DOM-INVITE [inherited], DEC-INVITE [inherited]
Depends on: MANAGE-01, DM-SHARE (2 hops)
Within: SHARE-INVITE, SHARE (2 hops)

# INV-02 [behavior]: Accepting an invitation makes the share take effect

{
  "expectation": "When a user calls POST /invitations/{item_id}/accept for their open invitation, it becomes an accepted share with its current permission and they get 200; without an open invitation they get 404 and nothing changes.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_accept_invitation tests/api/routes/test_invitations.py::test_accept_invitation_not_found",
      "asserts": [
        "invited through POST shares, then accepted: GET item gives the invited access, the item is in scope=shared, the shares list says accepted with expires_at null, GET /invitations/ no longer has it",
        "404 with that detail for unknown item, stranger, lapsed, already accepted, and for a superuser accepting another's invitation; rows unchanged"
      ]
    }
  ],
  "constraints": [
    "Decision: the 200 body is Message `Invitation accepted`; the 404 detail is `Invitation not found`, the same for an unknown item, no invitation, a lapsed one and an already accepted share.",
    "Check and change in one conditional statement (UPDATE ... WHERE item_id, user_id = caller and expires_at > now), so a concurrent withdrawal, decline or lapse cannot be overridden."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-MAIL [inherited], DOM-INVITE [inherited], DEC-INVITE [inherited]
Depends on: INV-01, MANAGE-01 (2 hops), DM-SHARE (3 hops)
Within: SHARE-INVITE, SHARE (2 hops)

# INV-03 [behavior]: Declining an invitation discards it

{
  "expectation": "When a user calls POST /invitations/{item_id}/decline for their open invitation, it is removed and they get 200; without an open invitation they get 404 and nothing changes.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_decline_invitation tests/api/routes/test_invitations.py::test_decline_invitation_not_found",
      "asserts": [
        "no row afterwards, no access, not in the invitations or shares lists",
        "the owner can invite the same person again with a new expiry and a second email",
        "404 with that detail for stranger, lapsed, unknown item and an accepted share, which stays"
      ]
    }
  ],
  "constraints": [
    "Decision: the 200 body is Message `Invitation declined`; the 404 detail is `Invitation not found`, as for accept.",
    "Delete in one conditional statement (WHERE item_id, user_id = caller and expires_at > now): declining must never remove an accepted share. Leaving an accepted share stays DELETE /items/{id}/shares/{user_id}."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-MAIL [inherited], DOM-INVITE [inherited], DEC-INVITE [inherited]
Depends on: INV-01, MANAGE-01 (2 hops), DM-SHARE (3 hops)
Within: SHARE-INVITE, SHARE (2 hops)

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## POL-BACKEND [policy]: Backend conventions for the sharing work

{
  "severity": "hard",
  "statement": "All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers for any user). The `db` fixture is one session for the whole run: call db.expire_all() before re-reading rows that the API changed. Existing tests keep passing; change one only where it asserts behaviour that a node now states differently (e.g. the exact share response or email subject). `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.",
  "verification": [
    {
      "kind": "command",
      "command": "pytest && mypy app && ty check app && ruff check app && ruff format app --check",
      "cwd": "backend"
    }
  ]
}

## DOM-ACCESS [domain]: Item access levels

{
  "statement": "A user's access to an item is exactly one of: `owner` (the user is the item's owner OR is a superuser, whether or not a share also exists), `edit` or `view` (the permission of the user's accepted share on that item), or none. A pending invitation, open or lapsed, counts as no share for access; wherever access rules or item behaviors speak of a user's share, they mean an accepted one. It takes nothing from a superuser or owner. owner may read, change, delete and manage shares. edit may read and change. view may only read. Neither edit nor view may delete the item or share it on (manage shares), with one exception: any user may remove their own share. Error order on every endpoint under /items that takes an item id (the /invitations endpoints have their own single 404): unknown item -> 404 `Item not found`; then existing item but insufficient access -> 403 `Not enough permissions` (the codes and texts the item routes already use); only then anything else (share lookup, user lookup by email), so people without the right cannot probe emails or shares. Decision: superusers report `owner` on items they do not own, because `access` says what the caller may do and they may do everything.",
  "verification": [
    {
      "kind": "command",
      "cwd": "backend",
      "command": "pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py"
    }
  ]
}

## DEC-MAIL [decision]: Share email is sent in the background and may fail silently

{
  "category": "pattern",
  "statement": "After the share is committed, the POST route schedules the mail with FastAPI BackgroundTasks, only when settings.emails_enabled. The task gets plain values, strings and the expiry datetime (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. The route module imports send_email from app.utils by name, so tests patch `app.api.routes.item_shares.send_email`. Tests of sharing must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.",
  "verification": [
    {
      "kind": "command",
      "command": "pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share",
      "cwd": "backend"
    }
  ],
  "metadata": {
    "rationale": "A slow or broken mail server must not delay or fail sharing; send_email asserts configuration and rendering can raise, so both are guarded.",
    "rejected_alternatives": [
      {
        "title": "Send inline like create_user does",
        "reason": "An exception or a slow SMTP server would fail or stall the share request."
      },
      {
        "title": "Task queue with retries",
        "reason": "No queue exists in the project and delivery guarantees were not requested."
      }
    ]
  }
}

## DOM-INVITE [domain]: A share starts as an invitation

{
  "statement": "A share (one per item and person) is in exactly one state: `pending` (an invitation the person has not answered; it has an `expires_at`) or `accepted` (no expiry). Every share the API creates starts as pending with expires_at = time of inviting + 14 days. A pending share is OPEN while now < expires_at and LAPSED from expires_at on. Only the invited person can accept, and only an open invitation; accepted stays accepted until the share is removed and never lapses. Declining (invited person) or withdrawing (owner or superuser) removes the share. A lapsed invitation behaves in every API response exactly as if it had never been sent. Only an accepted share grants anything.",
  "verification": [
    {
      "kind": "command",
      "command": "cd backend && pytest tests/api/routes"
    }
  ],
  "constraints": [
    "Decision: the lifetime is a fixed constant `INVITATION_LIFETIME = timedelta(days=14)` in app/models.py, not a setting. Times are compared with app.models.get_datetime_utc().",
    "Decision: after a decline or lapse there is no memory of the earlier invitation and no limit on how often someone may be invited again.",
    "Decision: superusers get no power to accept or decline for someone else."
  ]
}

## DEC-INVITE [decision]: An invitation is a pending itemshare row

{
  "statement": "Invitations live in the existing `itemshare` table. `expires_at IS NULL` means accepted; a non-null `expires_at` means pending (open if in the future, lapsed otherwise). There is no status column and no invitation table; the API's `status` is derived from `expires_at`. Accepting sets expires_at to NULL; declining and withdrawing delete the row. Lapsed rows stay in the table, ignored by every read, until a new invitation reuses them; nothing cleans them up.",
  "category": "architecture",
  "verification": [
    {
      "kind": "observation",
      "description": "app/models.py ItemShare has expires_at and no status column; no invitation table and no scheduled cleanup exist."
    }
  ],
  "metadata": {
    "rationale": "Existing rows get NULL and so stay shared without any data update, the primary key keeps one share or invitation per person, and lapsing needs no background job.",
    "rejected_alternatives": [
      {
        "title": "Separate invitation table",
        "reason": "Two tables would have to be kept exclusive per item and person, and accepting would move rows."
      },
      {
        "title": "Stored status column",
        "reason": "It can contradict expires_at and lapsing would need a job to update it."
      }
    ]
  }
}

## MANAGE-01 [behavior]: Owner invites a person to an item by email

{
  "expectation": "When the owner or a superuser sends POST /items/{id}/shares with `email` and `permission` for an active user who has no share or invitation on the item, a pending invitation expiring in 14 days is stored and returned with 200 as {item_id, user_id, email, permission, status: \"pending\", expires_at}.",
  "constraints": [
    "Request model ItemShareCreate: email EmailStr (max 255), permission SharePermission, both required.",
    "Response model ItemSharePublic (also used by the list): adds `status` (StrEnum ShareStatus: pending, accepted) and `expires_at: datetime | None`, both always present; expires_at is null exactly when accepted. `email` is the recipient's current email.",
    "Decision: the recipient is found with crud.get_user_by_email (exact match, as login does).",
    "Routes are in app/api/routes/item_shares.py.",
    "A superuser may invite any non-owner, including themselves; that too is pending until accepted."
  ]
}

## DM-SHARE [data_model]: ItemShare table

{
  "statement": "Table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py: item_id UUID (FK item.id, ondelete CASCADE, primary key); user_id UUID (the invited person or recipient; FK user.id, ondelete CASCADE, primary key, indexed); permission `SharePermission` (StrEnum: view, edit) stored as `sa_type=String(4)`, not null; created_at declared like Item.created_at (timezone aware), not null; expires_at timezone aware, nullable, default None (None = accepted); invited_by_id UUID, nullable, default None (FK user.id, ondelete SET NULL): who sent the invitation. At most one row per (item, user). The item's owner never has one.",
  "constraints": [
    "Define no ORM Relationship between ItemShare and Item or User: rows are removed by the database cascades. (A relationship without passive_deletes would make SQLAlchemy try to null the primary-key columns when an item or user is deleted.)",
    "expires_at defaults to None, so a row built without it (existing tests do this) is an accepted share. The code that creates invitations must always set expires_at and invited_by_id.",
    "invited_by_id is the caller who created the invitation (the owner or a superuser). It may be NULL: rows from before invitations, or the inviter's account was deleted. Deleting the inviter's account must not remove the share or invitation.",
    "When an invitation reuses a lapsed row, permission, created_at, expires_at and invited_by_id are all set anew."
  ]
}

# Groups these nodes are in

## SHARE-INVITE [feature]: Invitations

{
  "description": "Sharing takes effect only once the invited person accepts: /invitations endpoints for the invited person."
}

## SHARE [feature]: Share items with other users

{
  "description": "Owners share single items with other users as view or edit; a share takes effect once the invited person accepts. Backend only (backend/); all paths are below /api/v1."
}


