You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: dependencies are installed and the project's virtual environment is on PATH. PostgreSQL is running with a database of your own, already set in DATABASE_URL and migrated to the current head. In `backend/`, `pytest`, `mypy app`, `ruff` and `alembic` work directly. Docker is not available.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U1: Sharing creates an invitation: storage, access, owner endpoints, email):

# DATA-03 [behavior]: Migration keeps existing shares accepted

{
  "expectation": "When a database at revision c7da77eb8a43 that holds shares is upgraded to head, every one of them is an accepted share (expires_at NULL); downgrading to c7da77eb8a43 deletes the pending rows, keeps the accepted ones and drops the two new columns.",
  "verification": [
    {
      "command": "cd backend && pytest tests/scripts/test_invitation_migration.py::test_invitation_migration",
      "asserts": [
        "a share inserted at c7da77eb8a43 has expires_at NULL and invited_by_id NULL after upgrade, permission unchanged",
        "after downgrade an open and a lapsed invitation are gone, the accepted share remains and both columns are absent",
        "upgrading again succeeds and `alembic check` reports no difference"
      ]
    }
  ],
  "constraints": [
    "One new Alembic revision with down_revision 'c7da77eb8a43' adds itemshare.expires_at and itemshare.invited_by_id (with its foreign key). It updates no existing rows: invited_by_id stays NULL for them.",
    "Decision: downgrade first deletes all rows with expires_at not NULL (open and lapsed), because the older code would treat them as granted access.",
    "The test drives alembic itself and must leave the database at head, also when it fails. Commit the shared `db` session before altering tables, or the ALTER waits on its locks. Insert the old-revision rows with SQL, not with the models."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DOM-INVITE [inherited], DEC-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-DATA, SHARE (2 hops)

# ITEM-08 [behavior]: An unaccepted invitation gives no access

{
  "expectation": "When a user (not a superuser, not the owner) has only a pending invitation to an item, open or lapsed, GET, PUT and DELETE on the item and every call under /items/{id}/shares get 403, and the item appears in none of GET /items/ without scope, scope=shared or scope=all, neither in data nor in count.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_pending_invitation_gives_no_access",
      "asserts": [
        "open and lapsed, view and edit, rows inserted directly: 403 on GET, PUT, DELETE item, on POST and GET shares and on DELETE of the own share",
        "item and row unchanged afterwards",
        "absent from data and count of all three listings",
        "a superuser with a pending invitation does not get the item from scope=shared or scope=all"
      ]
    }
  ],
  "constraints": [
    "This includes DELETE /items/{id}/shares/{their own user_id}: an invited person declines through /invitations, not there.",
    "A superuser with a pending invitation keeps owner access, but GET /items/?scope=shared and scope=all do not list the item because of the invitation."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited], DEC-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-ITEMS, SHARE (2 hops)

# MANAGE-01 [behavior]: Owner invites a person to an item by email

{
  "expectation": "When the owner or a superuser sends POST /items/{id}/shares with `email` and `permission` for an active user who has no share or invitation on the item, a pending invitation expiring in 14 days is stored and returned with 200 as {item_id, user_id, email, permission, status: \"pending\", expires_at}.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_create_share tests/api/routes/test_item_shares.py::test_create_share_as_superuser tests/api/routes/test_item_shares.py::test_create_share_invalid_body",
      "asserts": [
        "response has status pending and expires_at within a minute of now + 14 days",
        "the stored row has that expires_at and invited_by_id = the caller, also when the caller is a superuser",
        "the recipient gets 403 on the item",
        "bad permission or bad email gives 422"
      ]
    }
  ],
  "constraints": [
    "Request model ItemShareCreate: email EmailStr (max 255), permission SharePermission, both required.",
    "Response model ItemSharePublic (also used by the list): adds `status` (StrEnum ShareStatus: pending, accepted) and `expires_at: datetime | None`, both always present; expires_at is null exactly when accepted. `email` is the recipient's current email.",
    "Decision: the recipient is found with crud.get_user_by_email (exact match, as login does).",
    "Routes are in app/api/routes/item_shares.py.",
    "A superuser may invite any non-owner, including themselves; that too is pending until accepted."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited], DEC-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-MANAGE, SHARE (2 hops)

# MANAGE-02 [behavior]: Sharing again changes the permission

{
  "expectation": "When POST /items/{id}/shares names a user who has an accepted share or an open invitation on the item, only its permission is set to the given value: it is returned with 200 with its status and expires_at unchanged, and no second row is created.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_create_share_again_updates_permission tests/api/routes/test_item_shares.py::test_reshare_keeps_pending_invitation tests/api/routes/test_item_shares.py::test_concurrent_first_shares_insert_once",
      "asserts": [
        "accepted share, view then edit: one row, still accepted, expires_at null, list count 1",
        "open invitation shared again with another permission: same expires_at and invited_by_id, still pending, no email",
        "concurrent first invitations: exactly one call reports creating it, one pending row"
      ]
    }
  ],
  "constraints": [
    "An accepted share needs no new consent. Decision: changing an open invitation's permission (also view to edit) keeps its expiry and inviter and sends no email; the invited person sees the current permission in GET /invitations/.",
    "Simultaneous POSTs for the same person must not produce a 500, and only the one that actually creates the invitation (inserts the row, or renews a lapsed one) counts as inviting and may send the email. Keep the insert ON CONFLICT DO NOTHING on (item_id, user_id) and make the follow-up updates conditional in the database (WHERE on expires_at). A core insert skips SQLModel default_factory, so pass created_at explicitly.",
    "The response's status and expires_at are those of the row as stored by this request.",
    "The signature and return value of crud.set_item_share may change as needed; adapt test_concurrent_first_shares_insert_once to it, keeping what it asserts."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited], DEC-INVITE [inherited]
Depends on: MANAGE-01, DM-SHARE (2 hops)
Within: SHARE-MANAGE, SHARE (2 hops)

# MANAGE-04 [behavior]: List an item's shares

{
  "expectation": "When the owner or a superuser calls GET /items/{id}/shares, they get {data, count} with one {item_id, user_id, email, permission, status, expires_at} per accepted share and open invitation of that item; lapsed invitations are in neither data nor count.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_read_shares tests/api/routes/test_item_shares.py::test_read_shares_paging",
      "asserts": [
        "only this item's rows, accepted with status accepted and expires_at null, open ones pending with their expires_at",
        "a lapsed invitation is left out of data and count",
        "count is the total while skip/limit page the data"
      ]
    }
  ],
  "constraints": [
    "Decision: skip (default 0) and limit (default 100) like other lists, ordered created_at desc then user_id. Response model ItemSharesPublic. Shares of deactivated users are still listed. Declined invitations are gone and so not listed."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited], DEC-INVITE [inherited]
Depends on: MANAGE-01, DM-SHARE (2 hops)
Within: SHARE-MANAGE, SHARE (2 hops)

# MANAGE-05 [behavior]: Owner ends a share or withdraws an invitation

{
  "expectation": "When the owner or a superuser calls DELETE /items/{id}/shares/{user_id} for an accepted share or an open invitation, it is removed with 200 and the person has no access and no invitation; if there is neither, also when only a lapsed invitation is left, the response is 404.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_delete_share tests/api/routes/test_item_shares.py::test_delete_share_not_found tests/api/routes/test_item_shares.py::test_withdraw_invitation",
      "asserts": [
        "accepted recipient then gets 403 on the item",
        "a withdrawn invitation leaves no row",
        "a lapsed invitation gives 404 `Share not found`"
      ]
    }
  ],
  "constraints": [
    "Response is the existing Message model, `Share removed successfully`; 404 detail `Share not found`."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited], DEC-INVITE [inherited]
Depends on: MANAGE-01, DM-SHARE (2 hops)
Within: SHARE-MANAGE, SHARE (2 hops)

# MANAGE-08 [behavior]: A lapsed invitation can be sent anew

{
  "expectation": "When POST /items/{id}/shares names a user whose invitation on the item has lapsed, a new pending invitation with the given permission and 14 days from now replaces it, is returned with 200 and is emailed once.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_reinvite_after_lapse tests/api/routes/test_item_shares.py::test_concurrent_reinvites_renew_once",
      "asserts": [
        "one row with the new permission, expires_at about now + 14 days, created_at renewed, invited_by_id = the new caller",
        "response status pending and one email",
        "concurrent calls on a lapsed row: exactly one counts as inviting"
      ]
    }
  ],
  "constraints": [
    "The same holds after a decline or withdrawal, where no row is left. It can then be accepted like a first invitation."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited], DEC-INVITE [inherited]
Depends on: MANAGE-01, DM-SHARE (2 hops)
Within: SHARE-MANAGE, SHARE (2 hops)

# MAIL-01 [behavior]: Each new invitation sends one email

{
  "expectation": "When POST /items/{id}/shares creates an invitation (first one, or after a lapse, decline or withdrawal), one email goes to the invited person saying that it is an invitation, naming the item title and who invited them, and until when it can be accepted; changing or repeating an accepted share or open invitation sends nothing.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html",
      "asserts": [
        "one call to the recipient, title and inviter in the new subject and html",
        "html says it is an invitation, contains the formatted expires_at of the response and no `{{`, and no longer says access was given",
        "none after a permission change of an open invitation or accepted share",
        "another one after withdrawal and re-inviting",
        "a title and full_name containing <b> and & appear escaped in html"
      ]
    }
  ],
  "constraints": [
    "`Who invited` is the caller (also when a superuser shares another's item): `Full Name (email)`, or just the email without a full name.",
    "app/utils.py: generate_item_shared_email(*, email_to, item_title, shared_by, expires_at: datetime) -> EmailData. Subject `{PROJECT_NAME} - {shared_by} invited you to \"{item_title}\"`, with runs of whitespace/newlines collapsed to one space. The body links to settings.FRONTEND_HOST.",
    "Decision: the body gives the deadline as the stored expires_at converted to UTC, formatted `%Y-%m-%d %H:%M UTC`.",
    "Decision: the text must not claim access was already given. It says the person is invited and must accept by the deadline. There is no invitation page in the frontend and none is part of this work, so it promises no particular button or page for accepting.",
    "render_email_template does not autoescape and title and name are user input: pass html.escape()d item_title and shared_by to the template (not to the subject).",
    "Edit the template source packages/react-email/emails/item_shared.tsx (new placeholder expires_at) and export it to backend/app/email-templates/item_shared.html with `bun run email:export` (run `bun install` first). Keep only that html file's changes; revert changes export makes to other templates. If bun cannot install packages, edit the html by hand and say so in the commit message."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-MAIL [inherited], DOM-INVITE [inherited], DEC-INVITE [inherited]
Depends on: MANAGE-02, MANAGE-01 (2 hops), DM-SHARE (3 hops)
Within: SHARE-MAIL, SHARE (2 hops)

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

## DEC-ACCESS [decision]: One function decides item access

{
  "category": "architecture",
  "statement": "Access is computed in one place, `get_item_access(*, session, user, item) -> ItemAccess | None` in backend/app/crud.py. Read, update, delete and share-management routes all decide from its result instead of comparing owner_id inline. `ItemAccess` (StrEnum: owner, edit, view) is in app/models.py. Only accepted shares (expires_at IS NULL) are considered, by get_item_access, by get_item_accesses and by the `scope` filters of GET /items/, which select shared items in SQL.",
  "verification": [
    {
      "kind": "observation",
      "description": "app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."
    }
  ],
  "metadata": {
    "rationale": "Permission checks are currently repeated inline in three item routes; adding two more levels and three share routes would let them drift apart."
  }
}

## DEC-MAIL [decision]: Share email is sent in the background and may fail silently

{
  "category": "pattern",
  "statement": "After the share is committed, the POST route schedules the mail with FastAPI BackgroundTasks, only when settings.emails_enabled. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. The route module imports send_email from app.utils by name, so tests patch `app.api.routes.item_shares.send_email`. Tests of sharing must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.",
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

## SHARE-DATA [feature]: Share storage

{
  "description": "The share table, its migration and its lifetime."
}

Also contains, not part of this brief: DATA-01 (Migration adds the share table and is reversible), DATA-02 (Shares disappear with the item or either account)

## SHARE [feature]: Share items with other users

{
  "description": "Owners share single items with other users as view or edit; a share takes effect once the invited person accepts. Backend only (backend/); all paths are below /api/v1."
}

## SHARE-ITEMS [feature]: Item endpoints for shared users

{
  "description": "What the existing /items endpoints do once items can be shared."
}

Also contains, not part of this brief: ITEM-01 (Shared users can read the item), ITEM-02 (Edit permission allows changing the item), ITEM-03 (Shared users cannot delete the item), ITEM-04 (Every returned item says what the caller may do), ITEM-05 (Listing without scope is unchanged), ITEM-06 (scope=shared lists items others shared with me), ITEM-07 (scope=all lists own and shared items together)

## SHARE-MANAGE [feature]: Share management endpoints

{
  "description": "Owner-side endpoints under /items/{id}/shares."
}

Also contains, not part of this brief: MANAGE-03 (Sharing with the owner or an unknown person is refused), MANAGE-06 (Recipients can remove themselves), MANAGE-07 (Others cannot manage shares)

## SHARE-MAIL [feature]: Share notification email

{
  "description": "The email a person gets when they are invited to an item."
}

Also contains, not part of this brief: MAIL-02 (A mail problem never fails sharing)


