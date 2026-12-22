You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: dependencies are installed and the project's virtual environment is on PATH. PostgreSQL is running with a database of your own, already set in DATABASE_URL and migrated to the current head. In `backend/`, `pytest`, `mypy app`, `ruff` and `alembic` work directly. Docker is not available.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U1: Sharing becomes an invitation):

# DATA-01 [behavior]: Migration adds the share table and is reversible

{
  "expectation": "When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.",
  "constraints": [
    "Revision c7da77eb8a43 (down_revision 'fe56fa70289e') creates and drops itemshare and alters no existing table or row. It exists; do not edit it."
  ],
  "verification": [
    {
      "command": "cd backend && alembic upgrade head && python -c \"import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')\" && alembic downgrade fe56fa70289e && python -c \"import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')\" && alembic upgrade head && alembic check"
    }
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-DATA, SHARE (2 hops)

# DATA-02 [behavior]: Shares disappear with the item or either account

{
  "expectation": "When an item, its owner's account or a recipient's account is deleted, every share and invitation involved is gone and the deletion itself succeeds.",
  "constraints": [
    "Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.",
    "Deactivating an account (is_active=false) removes nothing."
  ],
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api/routes/test_items_sharing.py::test_shares_removed_with_recipient_account",
      "asserts": [
        "each deletes through the API (users: both /users/me and /users/{id} across the two account tests), gets 200 and finds no ItemShare rows",
        "recipient test also finds the item still there"
      ]
    }
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-DATA, SHARE (2 hops)

# DATA-03 [behavior]: Migration keeps existing shares accepted

{
  "expectation": "When a database at revision c7da77eb8a43 that holds shares is upgraded to head, every share is still there with the same permission and is accepted (`expires_at` null), so nobody has to accept anything.",
  "verification": [
    {
      "command": "cd backend && pytest tests/scripts/test_share_invitation_migration.py && alembic check",
      "asserts": [
        "downgrade to c7da77eb8a43, insert a view and an edit share by SQL, upgrade to head: both rows remain, permissions unchanged, expires_at and invited_by_id null",
        "with one accepted, one pending and one lapsed row at head, downgrade to c7da77eb8a43 leaves only the accepted one, and a second upgrade succeeds",
        "the test runs alembic as a subprocess, commits the shared `db` session before each run (an open transaction would block ALTER TABLE) and ends at head even when it fails"
      ]
    }
  ],
  "constraints": [
    "One new Alembic revision with down_revision 'c7da77eb8a43' that only changes itemshare: adds expires_at and invited_by_id (with its foreign key), both nullable and without a server default.",
    "Decision: downgrading to c7da77eb8a43 first deletes every row whose expires_at is not null (pending and lapsed), then drops the two columns. Otherwise the older code would treat invitations nobody accepted as shares."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-DATA, SHARE (2 hops)

# DATA-04 [behavior]: Deleting the inviter keeps the invitation

{
  "expectation": "When the account of a superuser who invited someone to another person's item is deleted, the deletion succeeds, the share or invitation stays, and GET /invitations/ then shows the item owner's email as `invited_by`.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_inviter_account_deleted",
      "asserts": [
        "a superuser invites, then is deleted through DELETE /users/{user_id} with 200; the row remains, invited_by is the owner's email and accepting still works"
      ]
    }
  ],
  "constraints": [
    "Decision: an invitation belongs to the item, not to the account that sent it. invited_by_id becomes null (ondelete SET NULL), and a null inviter is reported as the item's owner."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: INVITE-02, INVITE-01 (2 hops), MANAGE-01 (3 hops), DM-SHARE (4 hops)
Within: SHARE-DATA, SHARE (2 hops)

# INVITE-01 [behavior]: Invited person lists their open invitations

{
  "expectation": "When a signed-in user calls GET /invitations/, they get 200 with {data, count}: one {item_id, item_title, permission, invited_by, expires_at} for each invitation to them that is open, and nothing else.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_read_invitations",
      "asserts": [
        "each entry has exactly those five fields with the right values, invited_by being a superuser's email when a superuser invited",
        "accepted shares, lapsed invitations and other people's invitations are in neither data nor count, also for a superuser",
        "order, and count with skip/limit"
      ]
    }
  ],
  "constraints": [
    "invited_by is the inviter's current email (the item owner's if invited_by_id is null, see DATA-04); item_title and permission are the current values.",
    "Decision: skip (default 0) and limit (default 100) like other lists, ordered created_at desc then item_id; count is the number of all open invitations regardless of skip and limit.",
    "Decision: a superuser sees only invitations addressed to them.",
    "Routes go in a new module app/api/routes/invitations.py (router prefix /invitations, tags ['invitations']), registered in app/api/main.py. Response models InvitationPublic and InvitationsPublic in app/models.py."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: MANAGE-01, DM-SHARE (2 hops)
Within: SHARE-INVITE, SHARE (2 hops)

# INVITE-02 [behavior]: Invited person accepts an invitation

{
  "expectation": "When a user with an open invitation on the item calls POST /invitations/{item_id}/accept, the share becomes accepted with its current permission and the response is 200; without an open invitation (none, lapsed, already accepted, withdrawn, declined or unknown item) the response is 404 and nothing changes.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_accept_invitation tests/api/routes/test_invitations.py::test_accept_without_open_invitation",
      "asserts": [
        "for view and edit: 200, then GET the item gives that access, it is in scope=shared, the share list says accepted with expires_at null, the invitation list no longer has it",
        "each of the cases without an open invitation gives 404 with that detail and leaves the rows as they were; the owner or a superuser calling it for someone else's invitation gets 404"
      ]
    }
  ],
  "constraints": [
    "Decision: the 200 body is Message `Invitation accepted`; the 404 detail is `Invitation not found` in every case, so it does not reveal whether the item exists. The item error order of DOM-ACCESS does not apply here.",
    "Set expires_at to null with one conditional UPDATE (this user, this item, expires_at > now) RETURNING, so that a concurrent withdrawal or lapse cannot be overwritten."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: INVITE-01, MANAGE-01 (2 hops), DM-SHARE (3 hops)
Within: SHARE-INVITE, SHARE (2 hops)

# INVITE-03 [behavior]: Invited person declines an invitation

{
  "expectation": "When a user with an open invitation on the item calls POST /invitations/{item_id}/decline, the invitation is removed and the response is 200; without an open invitation the response is 404 and nothing changes. The person can afterwards be invited again, as if for the first time.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_decline_invitation",
      "asserts": [
        "200, row gone, accept then gives 404",
        "declining an accepted share or a lapsed invitation gives 404 and the row stays",
        "inviting again gives a new pending invitation with a new expires_at and a second email"
      ]
    }
  ],
  "constraints": [
    "Decision: the 200 body is Message `Invitation declined`; the 404 detail is `Invitation not found`. An accepted share cannot be declined (404); the recipient removes it with DELETE /items/{id}/shares/{user_id}.",
    "Decision: nothing about a decline is kept and the owner is not notified; the invitation just disappears from the share list."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: INVITE-01, MANAGE-01 (2 hops), DM-SHARE (3 hops)
Within: SHARE-INVITE, SHARE (2 hops)

# INVITE-04 [behavior]: A lapsed invitation can be sent again

{
  "expectation": "When POST /items/{id}/shares names a user whose invitation on the item has lapsed, a new pending invitation replaces it: the given permission, expires_at 14 days from now, the caller as inviter, and one new email.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_share_again_after_lapse",
      "asserts": [
        "set expires_at in the past in the database, share again: 200 pending, one row with the new permission, expires_at about 14 days ahead, new created_at and inviter",
        "exactly one further email",
        "the invited person can then accept it"
      ]
    }
  ],
  "constraints": [
    "The new invitation also gets a new created_at, so it is listed as a new one."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: MANAGE-02, MANAGE-01 (2 hops), DM-SHARE (3 hops)
Within: SHARE-INVITE, SHARE (2 hops)

# ITEM-01 [behavior]: Shared users can read the item

{
  "expectation": "When a user holding an accepted view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_read_item_shared_view tests/api/routes/test_items_sharing.py::test_read_item_shared_edit",
      "asserts": [
        "shares inserted directly as ItemShare rows",
        "asserts 200, access view/edit",
        "the existing test_read_item_not_enough_permissions covers the stranger"
      ]
    }
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-ITEMS, SHARE (2 hops)

# ITEM-02 [behavior]: Edit permission allows changing the item

{
  "expectation": "When a user holding an accepted edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_update_item_shared_edit tests/api/routes/test_items_sharing.py::test_update_item_shared_view_forbidden",
      "asserts": [
        "the second re-reads the row and finds title and description unchanged"
      ]
    }
  ],
  "constraints": [
    "The owner_id of the item does not change."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-ITEMS, SHARE (2 hops)

# ITEM-03 [behavior]: Shared users cannot delete the item

{
  "expectation": "When a user holding an accepted view or edit share (and not a superuser) calls DELETE /items/{id}, they get 403 and the item and share remain.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_delete_item_shared_forbidden",
      "asserts": [
        "for both permissions: 403, item row and ItemShare row still exist"
      ]
    }
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-ITEMS, SHARE (2 hops)

# ITEM-04 [behavior]: Every returned item says what the caller may do

{
  "expectation": "Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_item_access_field",
      "asserts": [
        "owner gets owner from POST, GET one, PUT and list",
        "a recipient gets view/edit from GET one and list",
        "a superuser gets owner on another user's item"
      ]
    }
  ],
  "constraints": [
    "`ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={\"access\": ...}).",
    "For lists, load the caller's shares for the page in one query, not one query per item."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-ITEMS, SHARE (2 hops)

# ITEM-05 [behavior]: Listing without scope is unchanged

{
  "expectation": "When GET /items/ is called without `scope`, it returns what it did before this change: a normal user gets only their own items (not shared ones), a superuser gets all items, newest first, with skip (default 0), limit (default 100) and a count of the whole filtered set.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_default_excludes_shared tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all",
      "asserts": [
        "first: a recipient's data and count hold only own items",
        "second: count equals the number of rows in item. Both also assert access on every entry"
      ]
    }
  ],
  "constraints": [
    "The only allowed differences are the added `access` field and, decision, a tie-break order by id desc after created_at desc (all scopes) so that pages are stable."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-ITEMS, SHARE (2 hops)

# ITEM-06 [behavior]: scope=shared lists items others shared with me

{
  "expectation": "When GET /items/?scope=shared is called, `data` holds only items the caller has an accepted share on and does not own, newest first, and `count` is the number of all such items regardless of skip and limit.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_scope_shared",
      "asserts": [
        "3 shared, 2 own, 1 unrelated: pages of limit=2 cover exactly the 3 once, count 3 on every page including one past the end",
        "a superuser with one share gets only that item"
      ]
    }
  ],
  "constraints": [
    "`scope` is an optional query parameter typed Literal['shared','all'] | None; any other value is rejected with FastAPI's 422. Decision: there is no `own` value; omitting scope is the current behaviour.",
    "Decision: scope means the same for superusers as for everyone (only real shares count), and their access on these items is still `owner`."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-ITEMS, SHARE (2 hops)

# ITEM-07 [behavior]: scope=all lists own and shared items together

{
  "expectation": "When GET /items/?scope=all is called, `data` holds the caller's own items and those shared with them by an accepted share, each once, in one newest-first order across both, and `count` is the number of all of them regardless of skip and limit.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_scope_all",
      "asserts": [
        "own and shared items created interleaved, one also shared onward to a third user (no duplicate rows): pages of limit=2 concatenate to the exact newest-first list, count right on every page",
        "a superuser gets own+shared only, not every item"
      ]
    }
  ],
  "constraints": [
    "`scope` is the same parameter as in ITEM-06. Decision: for superusers `all` is own plus shared with them, NOT every item in the system (that remains the no-scope listing).",
    "Filter with OR / EXISTS (not a join that can multiply rows) and use the same filter for count and page."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-ITEMS, SHARE (2 hops)

# ITEM-08 [behavior]: An unaccepted invitation gives no access

{
  "expectation": "When a user who is not a superuser holds only a pending or lapsed invitation (view or edit) on an item, the item is in none of their lists, and reading, changing, deleting it, listing or creating its shares and removing their own share all get 403 `Not enough permissions`; nothing changes.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_invitation_gives_no_access",
      "asserts": [
        "for pending and lapsed, view and edit: GET, PUT, DELETE item, GET and POST shares and DELETE of the own share give 403; item and row unchanged",
        "GET /items/ without scope, with scope=shared and with scope=all: the item is absent and count does not include it",
        "a superuser with a pending invitation does not get the item from scope=shared or scope=all"
      ]
    }
  ],
  "constraints": [
    "get_item_access and get_item_accesses count only rows with expires_at null, and so does the filter of GET /items/ for scope=shared and scope=all, so that `count` leaves invitations out too.",
    "Decision: a superuser's invitation that is not accepted does not appear in their scope=shared or scope=all either; their listing without scope still shows every item."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-ITEMS, SHARE (2 hops)

# MAIL-01 [behavior]: Each new invitation emails the invited person once

{
  "expectation": "When POST /items/{id}/shares creates an invitation, one email goes to that person saying that it is an invitation which they have to accept, naming the item title, who shared it and until when it can be accepted; a request that only changes or repeats an accepted share or open invitation sends nothing.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_once_per_invitation tests/api/routes/test_item_shares.py::test_share_email_escapes_html",
      "asserts": [
        "one call to the recipient; subject exact; html has title, sharer, the word invitation, accept-by equal to the response's expires_at in that format, the FRONTEND_HOST link and no `{{`",
        "none after a permission change of a pending invitation or an accepted share",
        "another after the share was ended and created again",
        "a title and full_name containing <b> and & appear escaped in html"
      ]
    }
  ],
  "constraints": [
    "`Who shared it` is the caller (also when a superuser shares another's item): `Full Name (email)`, or just the email without a full name.",
    "A new invitation is one for a person with no share: the first time, and again after a decline, a withdrawal, an ended share or a lapse.",
    "Decision: `until when` is the invitation's expires_at in UTC, written `YYYY-MM-DD HH:MM UTC`.",
    "app/utils.py: generate_item_shared_email(*, email_to, item_title, shared_by, accept_by) -> EmailData, accept_by being that formatted string. Decision: subject `{PROJECT_NAME} - {shared_by} invited you to \"{item_title}\"`, with runs of whitespace/newlines collapsed to one space. The body says the item appears only after accepting and links to settings.FRONTEND_HOST; it must no longer claim that access has been given.",
    "Decision: the frontend has no page for invitations and this work adds none, so the body does not promise an accept button or link to an accept page.",
    "render_email_template does not autoescape and title and name are user input: pass html.escape()d item_title and shared_by to the template (not to the subject).",
    "Template source packages/react-email/emails/item_shared.tsx (add the placeholder accept_by), exported to backend/app/email-templates/item_shared.html with `bun run email:export` (run `bun install` first). Keep only the changed html file; revert changes export makes to other templates. If bun cannot install packages, edit the html by hand, keep the tsx in step and say so in the commit message."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-MAIL [inherited], DOM-INVITE [inherited]
Depends on: MANAGE-02, MANAGE-01 (2 hops), DM-SHARE (3 hops)
Within: SHARE-MAIL, SHARE (2 hops)

# MAIL-02 [behavior]: A mail problem never fails sharing

{
  "expectation": "When rendering or sending the share email raises, or email is not configured, POST /items/{id}/shares still returns 200 and the share is stored.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share tests/api/routes/test_item_shares.py::test_share_without_email_configured",
      "asserts": [
        "first: send_email patched to raise",
        "second: SMTP_HOST patched to None, send_email not called"
      ]
    }
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-MAIL [inherited], DOM-INVITE [inherited]
Depends on: MANAGE-01, DM-SHARE (2 hops)
Within: SHARE-MAIL, SHARE (2 hops)

# MANAGE-01 [behavior]: Owner shares an item by email

{
  "expectation": "When the owner or a superuser sends POST /items/{id}/shares with `email` and `permission` for an active user who has no share yet, a pending invitation is stored (the caller recorded as inviter) and returned with 200 as {item_id, user_id, email, permission, status, expires_at} with status `pending` and expires_at 14 days after the request.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_create_share tests/api/routes/test_item_shares.py::test_create_share_as_superuser tests/api/routes/test_item_shares.py::test_create_share_invalid_body",
      "asserts": [
        "body has status pending and an expires_at between request start + 14 days and request end + 14 days",
        "the row stores the caller as invited_by_id, also when a superuser shares another's item",
        "the recipient gets 403 on the item until accepting",
        "bad permission or bad email gives 422"
      ]
    }
  ],
  "constraints": [
    "Request model ItemShareCreate: email EmailStr (max 255), permission SharePermission, both required. Response model ItemSharePublic, which gains `status: ShareStatus` and `expires_at: datetime | None`, both always present in the JSON; `email` is the recipient's current email from the user table.",
    "Decision: the recipient is found with crud.get_user_by_email (exact match, as login does).",
    "Routes go in a new module app/api/routes/item_shares.py (router prefix /items, tags ['items']), registered in app/api/main.py.",
    "A superuser may create a share for any non-owner, including themselves."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-MANAGE, SHARE (2 hops)

# MANAGE-02 [behavior]: Sharing again changes the permission

{
  "expectation": "When POST /items/{id}/shares names a user who already has an accepted share or an open invitation on the item, only its permission is set to the given value and it is returned with 200; no second row is created, no email is sent, and its status, expires_at and inviter stay as they were.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_create_share_again_updates_permission tests/api/routes/test_item_shares.py::test_create_share_again_keeps_invitation tests/api/routes/test_item_shares.py::test_concurrent_first_shares_insert_once",
      "asserts": [
        "accepted share, view then edit then edit: one row, status accepted, expires_at null, recipient has edit access at once, list count 1",
        "pending invitation shared again with another permission by a superuser: same expires_at and inviter, status pending, no second email",
        "parallel set_item_share calls for a new person, and for a person with a lapsed invitation: exactly one reports a new invitation, one row"
      ]
    }
  ],
  "constraints": [
    "An accepted share stays accepted: the new permission works at once, without consent.",
    "Decision: repeating an open invitation does not extend the 14 days and sends no reminder; accepting it gives the latest permission. To send a fresh one the owner withdraws it and shares again.",
    "Simultaneous requests for a person with no share or a lapsed one must not produce a 500, and exactly one of them counts as creating the invitation (and sends the email). Extend crud.set_item_share (it also takes invited_by_id): INSERT ... ON CONFLICT (item_id, user_id) DO UPDATE ... WHERE the stored expires_at <= now RETURNING, which covers both new and lapsed (a lapsed row gets the new permission, created_at, expires_at and invited_by_id); if it returns nothing, update the permission of the row that is accepted or still open; if that matches nothing, repeat. A core insert skips SQLModel default_factory, so pass created_at explicitly."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: MANAGE-01, DM-SHARE (2 hops)
Within: SHARE-MANAGE, SHARE (2 hops)

# MANAGE-03 [behavior]: Sharing with the owner or an unknown person is refused

{
  "expectation": "When POST /items/{id}/shares names the item's owner it gets 400; when the email belongs to nobody or to a deactivated account it gets 404; in both cases nothing is stored and no email is sent.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_create_share_with_owner_refused tests/api/routes/test_item_shares.py::test_create_share_unknown_email tests/api/routes/test_item_shares.py::test_create_share_inactive_user",
      "asserts": [
        "assert status, detail, no row, send_email not called"
      ]
    }
  ],
  "constraints": [
    "Details: `Cannot share an item with its owner` (400); `User not found` (404), identical for unknown and deactivated.",
    "Check the user (exists and active) before the owner check. A superuser naming the owner also gets 400."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: MANAGE-01, DM-SHARE (2 hops)
Within: SHARE-MANAGE, SHARE (2 hops)

# MANAGE-04 [behavior]: List an item's shares

{
  "expectation": "When the owner or a superuser calls GET /items/{id}/shares, they get {data, count} with one {item_id, user_id, email, permission, status, expires_at} per accepted share or open invitation of that item; lapsed invitations are not listed.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_read_shares tests/api/routes/test_item_shares.py::test_read_shares_paging",
      "asserts": [
        "only this item's shares",
        "accepted entries have status accepted and expires_at null, pending ones status pending and their expires_at",
        "a lapsed invitation is in neither data nor count",
        "count is the total while skip/limit page the data"
      ]
    }
  ],
  "constraints": [
    "Decision: skip (default 0) and limit (default 100) like other lists, ordered created_at desc then user_id. Response model ItemSharesPublic. Shares and invitations of deactivated users are still listed."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: MANAGE-01, DM-SHARE (2 hops)
Within: SHARE-MANAGE, SHARE (2 hops)

# MANAGE-05 [behavior]: Owner ends a share or withdraws an invitation

{
  "expectation": "When the owner or a superuser calls DELETE /items/{id}/shares/{user_id} for an accepted share or an open invitation, it is removed with 200 and the recipient can neither use nor accept it any more; if there is none, or only a lapsed invitation, the response is 404.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_delete_share tests/api/routes/test_item_shares.py::test_delete_share_not_found tests/api/routes/test_item_shares.py::test_withdraw_invitation",
      "asserts": [
        "after ending an accepted share the recipient gets 403 on the item",
        "after withdrawing a pending one, accept gives 404 and GET /invitations/ does not list it",
        "no row, and a lapsed invitation, give 404 `Share not found`"
      ]
    }
  ],
  "constraints": [
    "Response is the existing Message model, `Share removed successfully`; 404 detail `Share not found`."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: MANAGE-01, DM-SHARE (2 hops)
Within: SHARE-MANAGE, SHARE (2 hops)

# MANAGE-06 [behavior]: Recipients can remove themselves

{
  "expectation": "When a user with an accepted view or edit share calls DELETE /items/{id}/shares/{their own user_id}, their share is removed with 200; other shares stay.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_delete_own_share",
      "asserts": [
        "for view and for edit recipients",
        "a second recipient's share remains"
      ]
    }
  ],
  "constraints": [
    "Response as for the owner removing a share: Message `Share removed successfully`."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: MANAGE-05, MANAGE-01 (2 hops), DM-SHARE (3 hops)
Within: SHARE-MANAGE, SHARE (2 hops)

# MANAGE-07 [behavior]: Others cannot manage shares

{
  "expectation": "When anyone other than the owner or a superuser (a recipient with an accepted view or edit share, or a stranger) calls POST or GET /items/{id}/shares, or DELETE on a share that is not their own existing share, they get 403 and nothing changes.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_manage_shares_forbidden tests/api/routes/test_item_shares.py::test_manage_shares_item_not_found",
      "asserts": [
        "forbidden: view, edit and stranger on all three calls, incl. a stranger deleting their own non-existent share (403) and POST with an unknown email (403, not 404). not_found: all three give 404 `Item not found`"
      ]
    }
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: MANAGE-04, MANAGE-05, MANAGE-01 (2 hops), DM-SHARE (3 hops)
Within: SHARE-MANAGE, SHARE (2 hops)

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## POL-BACKEND [policy]: Backend conventions for the sharing work

{
  "severity": "hard",
  "statement": "All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers for any user). The `db` fixture is one session for the whole run: call db.expire_all() before re-reading rows that the API changed. Existing tests keep passing; change an existing test only where it asserts behaviour that a node now describes differently (for example that a share gives access at once, the share response fields, or the email subject). `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.",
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
  "statement": "A user's access to an item is exactly one of: `owner` (the user is the item's owner OR is a superuser, whether or not a share also exists), `edit` or `view` (the permission of the user's ACCEPTED share on that item), or none. A pending or lapsed invitation gives nothing: for access, listing and removing one's own share such a user is the same as a stranger. A superuser's rights do not depend on any invitation. owner may read, change, delete and manage shares. edit may read and change. view may only read. Neither edit nor view may delete the item or share it on (manage shares), with one exception: any user may remove their own accepted share (a pending invitation is answered through /invitations instead). Error order on every endpoint that takes an item id: unknown item -> 404 `Item not found`; then existing item but insufficient access -> 403 `Not enough permissions` (the codes and texts the item routes already use); only then anything else (share lookup, user lookup by email), so people without the right cannot probe emails or shares. Decision: superusers report `owner` on items they do not own, because `access` says what the caller may do and they may do everything.",
  "verification": [
    {
      "kind": "command",
      "command": "pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py tests/api/routes/test_invitations.py",
      "cwd": "backend"
    }
  ]
}

## DOM-INVITE [domain]: Share invitation lifecycle

{
  "statement": "Between an item and a user who is not its owner there is at most one share, in exactly one state: `pending` (an open invitation: it can be accepted until `expires_at`) or `accepted` (`expires_at` is null). Otherwise there is none. Sharing with someone who has none creates a pending share with `expires_at` = the time of that request + 14 days. The invited person accepting makes it accepted; declining removes it; the owner withdrawing it (the same call that ends a share) removes it. A pending share is open only while now < `expires_at`; from then on it has lapsed. A lapsed invitation is treated everywhere exactly as if it had never been sent: no endpoint lists it, accepts it, declines it, withdraws it or changes it, and sharing with that person again creates a new invitation. Only the invited person can accept or decline; nobody can accept for them, not the owner and not a superuser. An accepted share never lapses and never returns to pending: changing its permission needs no new consent. Shares that existed before invitations are accepted.",
  "verification": [
    {
      "kind": "command",
      "command": "pytest tests/api/routes/test_invitations.py tests/api/routes/test_item_shares.py",
      "cwd": "backend"
    }
  ],
  "constraints": [
    "Decision: the 14 days are a fixed constant in the code, not a setting.",
    "Decision: lapsing is decided when a row is read, by comparing `expires_at` with the current time. There is no cleanup job; a lapsed row may stay in the table until the person is invited again or the item or account is deleted."
  ]
}

## DEC-ACCESS [decision]: One function decides item access

{
  "category": "architecture",
  "statement": "Access is computed in one place, `get_item_access(*, session, user, item) -> ItemAccess | None` in backend/app/crud.py. Read, update, delete and share-management routes all decide from its result instead of comparing owner_id inline. `ItemAccess` (StrEnum: owner, edit, view) is in app/models.py.",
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
  "statement": "Table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py: item_id UUID (FK item.id, ondelete CASCADE, primary key); user_id UUID (FK user.id, ondelete CASCADE, primary key, indexed); permission `SharePermission` (StrEnum: view, edit) stored as `sa_type=String(4)`, not null; created_at declared like Item.created_at (timezone aware), not null; expires_at timezone-aware datetime, nullable, default None; invited_by_id UUID, nullable, default None (FK user.id, ondelete SET NULL). `expires_at` NULL means the share is accepted, a value means it is an invitation (open or lapsed, see DOM-INVITE); there is no status column. invited_by_id is who sent the invitation (the owner or a superuser). At most one row per (item, user). The item's owner never has a row. Shares and invitations exist only as rows here.",
  "constraints": [
    "Define no ORM Relationship between ItemShare and Item or User: rows are removed by the database cascades. (A relationship without passive_deletes would make SQLAlchemy try to null the primary-key columns when an item or user is deleted.)",
    "A row inserted without expires_at is an accepted share; the existing test helpers that add ItemShare rows directly rely on this.",
    "The API models derive `status` (StrEnum `ShareStatus`: pending, accepted) from expires_at."
  ]
}

# Groups these nodes are in

## SHARE-DATA [feature]: Share storage

{
  "description": "The share table, its migration and its lifetime."
}

## SHARE [feature]: Share items with other users

{
  "description": "Owners share single items with other users as view or edit. A share starts as an invitation and takes effect only when the invited person accepts it. Backend only (backend/); all paths are below /api/v1."
}

## SHARE-INVITE [feature]: Invitations

{
  "description": "What an invited person does under /invitations, and how an invitation lapses."
}

## SHARE-ITEMS [feature]: Item endpoints for shared users

{
  "description": "What the existing /items endpoints do once items can be shared."
}

## SHARE-MAIL [feature]: Share notification email

{
  "description": "The email a person gets when they are invited to an item."
}

## SHARE-MANAGE [feature]: Share management endpoints

{
  "description": "Endpoints under /items/{id}/shares."
}


