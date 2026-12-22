You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: dependencies are installed and the project's virtual environment is on PATH. PostgreSQL is running with a database of your own, already set in DATABASE_URL and migrated to the current head. In `backend/`, `pytest`, `mypy app`, `ruff` and `alembic` work directly. Docker is not available.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U1: Sharing becomes an invitation):

# DATA-03 [behavior]: Invitation migration keeps every existing share

{
  "expectation": "When a database at revision c7da77eb8a43 that holds shares is upgraded to head, every share stays in effect as accepted (expires_at NULL) with nothing for anyone to do.",
  "verification": [
    {
      "command": "cd backend && pytest tests/scripts/test_invitation_migration.py::test_existing_shares_stay_accepted tests/scripts/test_invitation_migration.py::test_downgrade_drops_unaccepted",
      "asserts": [
        "a row inserted by SQL at c7da77eb8a43 is unchanged after upgrade, with expires_at and invited_by_id NULL",
        "downgrade to c7da77eb8a43 with one accepted, one pending and one lapsed row keeps only the accepted one, and upgrading again succeeds"
      ]
    }
  ],
  "constraints": [
    "One new Alembic revision with down_revision 'c7da77eb8a43' adds the two nullable columns and the foreign key, without server default and without backfill.",
    "Decision: downgrade first deletes every row with expires_at not NULL, then drops the columns; otherwise unanswered invitations would turn into effective shares.",
    "The tests run `alembic` as a subprocess, commit the session-wide `db` session first (its open transaction would block ALTER TABLE), and upgrade to head again in a `finally`."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-DATA, SHARE (2 hops)

# DATA-04 [behavior]: Deleting the sender's account keeps the share

{
  "expectation": "When the account of a superuser who invited someone to another user's item is deleted, the deletion succeeds and the pending invitation or accepted share stays.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_inviter_account_deleted",
      "asserts": [
        "one pending and one accepted row sent by that superuser: DELETE /users/{id} gets 200, both rows remain with invited_by_id NULL",
        "GET /invitations/ then reports the item owner's email as invited_by"
      ]
    }
  ],
  "constraints": [
    "Decision: an invitation whose sender no longer exists (invited_by_id NULL) names the item's owner as `invited_by`."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: INVITE-01, DM-SHARE (2 hops)
Within: SHARE-DATA, SHARE (2 hops)

# ITEM-08 [behavior]: An unaccepted invitation gives no access to the item

{
  "expectation": "When a user (not a superuser) whose invitation is pending or lapsed calls GET, PUT or DELETE /items/{id}, or DELETE /items/{id}/shares/{their own user_id}, they get 403 `Not enough permissions` and nothing changes.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_unaccepted_invitation_gives_no_access",
      "asserts": [
        "for view and edit, pending and lapsed: all four calls get 403, the item is unchanged and the ItemShare row is still there",
        "the same user's GET and POST /items/{id}/shares get 403 too"
      ]
    }
  ],
  "constraints": [
    "Decision: an invited person ends a pending invitation only by declining it; DELETE on the share is for accepted shares."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-ITEMS, SHARE (2 hops)

# ITEM-09 [behavior]: An unaccepted invitation puts the item in no list

{
  "expectation": "When a user (not a superuser) has a pending or lapsed invitation on an item, GET /items/ without scope, with scope=shared and with scope=all neither returns that item nor counts it.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_unaccepted_invitation_not_listed",
      "asserts": [
        "pending and lapsed invitations next to one accepted share and one own item: data and count of all three scopes leave both out",
        "a superuser with a pending invitation does not get the item in scope=shared or scope=all"
      ]
    }
  ],
  "constraints": [
    "Superusers still see every item without scope, from their role; their `shared` and `all` scopes follow accepted shares only."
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

# MANAGE-01 [behavior]: Owner invites a person to an item by email

{
  "expectation": "When the owner or a superuser sends POST /items/{id}/shares with `email` and `permission` for an active user who has no share or invitation on the item, a pending invitation lasting 14 days is stored and returned with 200 as {item_id, user_id, email, permission, status: \"pending\", expires_at}.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_create_share tests/api/routes/test_item_shares.py::test_create_share_as_superuser tests/api/routes/test_item_shares.py::test_create_share_invalid_body",
      "asserts": [
        "response has status pending and expires_at 14 days after the request (within the time the request took)",
        "the row has that expires_at and invited_by_id = the caller, also when the caller is a superuser who is not the owner",
        "the recipient gets 403 on the item before accepting",
        "bad permission or bad email gives 422"
      ]
    }
  ],
  "constraints": [
    "Request model ItemShareCreate: email EmailStr (max 255), permission SharePermission, both required. Response model ItemSharePublic gets `status: ShareStatus` (StrEnum: pending, accepted; in app/models.py) and `expires_at: datetime | None`, both always present; expires_at is timezone aware and null exactly when accepted. `email` is the recipient's current email from the user table.",
    "Decision: the recipient is found with crud.get_user_by_email (exact match, as login does).",
    "Routes go in a new module app/api/routes/item_shares.py (router prefix /items, tags ['items']), registered in app/api/main.py.",
    "A superuser may create a share for any non-owner, including themselves."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DEC-MAIL [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-MANAGE, SHARE (2 hops)

# MANAGE-02 [behavior]: Sharing again changes only the permission

{
  "expectation": "When POST /items/{id}/shares names a user who has an accepted share or an open invitation on the item, only the permission is set to the given value and 200 is returned with the unchanged status and expires_at; no second row and no new invitation is created.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_create_share_again_updates_permission tests/api/routes/test_item_shares.py::test_update_pending_invitation tests/api/routes/test_item_shares.py::test_concurrent_first_shares_insert_once",
      "asserts": [
        "accepted share, view then edit then edit: one row, edit, status accepted, expires_at null, recipient can change the item at once",
        "pending invitation: permission changes, expires_at and invited_by_id stay (also when a different caller posts), status pending, list count 1",
        "concurrent first invitations, and concurrent invitations over one lapsed row, create exactly one new invitation"
      ]
    }
  ],
  "constraints": [
    "Decision: posting again while an invitation is open does not extend it, resend the email or change who invited; to send a fresh one the owner withdraws it (DELETE) and invites again.",
    "Simultaneous requests must not produce a 500, and only the request that created the invitation (inserted the row, or replaced a lapsed one) counts as a new invitation: decide this atomically in the database (e.g. ON CONFLICT DO UPDATE ... WHERE expires_at <= now, or a conditional UPDATE after ON CONFLICT DO NOTHING). A core insert skips SQLModel default_factory, so pass created_at explicitly.",
    "The permission update writes the permission column only, so it cannot undo an acceptance that happens at the same time.",
    "crud.set_item_share additionally takes the sender's id and reports whether it created a new invitation and the stored expires_at; adapt the call in test_concurrent_first_shares_insert_once."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DEC-MAIL [inherited], DOM-INVITE [inherited]
Depends on: MANAGE-01, DM-SHARE (2 hops)
Within: SHARE-MANAGE, SHARE (2 hops)

# MANAGE-04 [behavior]: List an item's shares and open invitations

{
  "expectation": "When the owner or a superuser calls GET /items/{id}/shares, they get {data, count} with one {item_id, user_id, email, permission, status, expires_at} per accepted share and per open invitation of that item; lapsed invitations are neither listed nor counted.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_read_shares tests/api/routes/test_item_shares.py::test_read_shares_paging",
      "asserts": [
        "only this item's rows, accepted with status accepted and expires_at null, pending with status pending and its expires_at",
        "a lapsed invitation is in neither data nor count",
        "count is the total while skip/limit page the data"
      ]
    }
  ],
  "constraints": [
    "Decision: skip (default 0) and limit (default 100) like other lists, ordered created_at desc then user_id. Response model ItemSharesPublic. Shares of deactivated users are still listed."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DEC-MAIL [inherited], DOM-INVITE [inherited]
Depends on: MANAGE-01, DM-SHARE (2 hops)
Within: SHARE-MANAGE, SHARE (2 hops)

# MANAGE-05 [behavior]: Owner ends a share or withdraws an invitation

{
  "expectation": "When the owner or a superuser calls DELETE /items/{id}/shares/{user_id} for an accepted share or an open invitation, it is removed with 200 and the person has neither access nor an invitation; if there is neither, or only a lapsed invitation, the response is 404.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_delete_share tests/api/routes/test_item_shares.py::test_delete_share_not_found tests/api/routes/test_item_shares.py::test_withdraw_invitation",
      "asserts": [
        "after ending an accepted share the recipient gets 403 on the item",
        "after withdrawing a pending one it is gone from GET /invitations/ and accept gets 404",
        "a lapsed invitation gets 404 `Share not found`"
      ]
    }
  ],
  "constraints": [
    "Response is the existing Message model, `Share removed successfully`; 404 detail `Share not found`."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DEC-MAIL [inherited], DOM-INVITE [inherited]
Depends on: INVITE-01, INVITE-02, MANAGE-01, DM-SHARE (2 hops)
Within: SHARE-MANAGE, SHARE (2 hops)

# MANAGE-06 [behavior]: Recipients can remove themselves

{
  "expectation": "When a user with a view or edit share calls DELETE /items/{id}/shares/{their own user_id}, their share is removed with 200; other shares stay.",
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

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DEC-MAIL [inherited], DOM-INVITE [inherited]
Depends on: MANAGE-05, INVITE-01 (2 hops), INVITE-02 (2 hops), MANAGE-01 (2 hops), DM-SHARE (3 hops)
Within: SHARE-MANAGE, SHARE (2 hops)

# MANAGE-07 [behavior]: Others cannot manage shares

{
  "expectation": "When anyone other than the owner or a superuser (a view or edit recipient, or a stranger) calls POST or GET /items/{id}/shares, or DELETE on a share that is not their own existing share, they get 403 and nothing changes.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_manage_shares_forbidden tests/api/routes/test_item_shares.py::test_manage_shares_item_not_found",
      "asserts": [
        "forbidden: view, edit and stranger on all three calls, incl. a stranger deleting their own non-existent share (403) and POST with an unknown email (403, not 404). not_found: all three give 404 `Item not found`"
      ]
    }
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DEC-MAIL [inherited], DOM-INVITE [inherited]
Depends on: MANAGE-04, MANAGE-05, INVITE-01 (2 hops), INVITE-02 (2 hops), MANAGE-01 (2 hops), DM-SHARE (3 hops)
Within: SHARE-MANAGE, SHARE (2 hops)

# MANAGE-08 [behavior]: A lapsed, declined or withdrawn person can be invited again

{
  "expectation": "When POST /items/{id}/shares names a user whose earlier invitation lapsed, was declined or was withdrawn, a new pending invitation is created as for a first one, with a new 14 days, and a new email is sent.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_invite_again",
      "asserts": [
        "for each of the three ways: 200, status pending, expires_at 14 days from now, send_email called once for the new invitation",
        "over a lapsed row: permission, created_at, invited_by_id and expires_at are the new ones, one row, and the person can accept it"
      ]
    }
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DEC-MAIL [inherited], DOM-INVITE [inherited]
Depends on: INVITE-03, MANAGE-05, DM-SHARE (2 hops), INVITE-01 (2 hops), INVITE-02 (2 hops), MANAGE-01 (2 hops)
Within: SHARE-MANAGE, SHARE (2 hops)

# MAIL-01 [behavior]: Each new invitation emails the invited person once

{
  "expectation": "When a new invitation is created, one email goes to the invited person saying that it is an invitation, naming the item title and who invited them, and until when it can be accepted; a POST that only changes a permission sends nothing.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html",
      "asserts": [
        "one call to the recipient; subject is exactly the given form",
        "html contains title, sharer, the word invitation and the expiry of the stored row in the given format",
        "none after a permission change on a pending or an accepted share",
        "a second call for a new invitation after withdrawal",
        "a title and full_name containing <b> and & appear escaped in html"
      ]
    }
  ],
  "constraints": [
    "`Who shared it` is the caller (also when a superuser shares another's item): `Full Name (email)`, or just the email without a full name.",
    "Decision: inviting again after a withdrawal, decline, lapse or ended share is a new invitation and emails again. A POST during an open invitation never emails, even if the first email failed.",
    "app/utils.py generate_item_shared_email(*, email_to, item_title, shared_by, expires_at) -> EmailData. Subject `{PROJECT_NAME} - {shared_by} invited you to \"{item_title}\"`, with runs of whitespace/newlines collapsed to one space. Decision: the body says the deadline as `expires_at` in UTC formatted `%Y-%m-%d %H:%M UTC`. The body says it is an invitation and that the item is accessible only after accepting; it no longer says access has been given. It links to settings.FRONTEND_HOST (there is no accept page or one-click accept link; accepting is done through the API).",
    "render_email_template does not autoescape and title and name are user input: pass html.escape()d item_title and shared_by to the template (not to the subject).",
    "Template source packages/react-email/emails/item_shared.tsx (placeholders project_name, item_title, shared_by, expires_at, link; title, preview, heading and text reworded as an invitation), exported to backend/app/email-templates/item_shared.html with `bun run email:export` (run `bun install` first). Keep only the changed item_shared.html; revert changes export makes to other templates. If bun cannot install packages, edit the html by hand and say so in the commit message."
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

# INVITE-01 [behavior]: Invited person lists their open invitations

{
  "expectation": "When a user calls GET /invitations/, they get {data, count} with one {item_id, item_title, permission, invited_by, expires_at} for each of their own open invitations, where invited_by is the email of whoever sent it.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_read_invitations tests/api/routes/test_invitations.py::test_read_invitations_paging",
      "asserts": [
        "accepted shares, lapsed invitations and other users' invitations are in neither data nor count, also for a superuser caller",
        "invited_by is the sender's email, not the owner's, when a superuser invited",
        "count is the total while skip/limit page the data, newest invitation first"
      ]
    }
  ],
  "constraints": [
    "Models `InvitationPublic` and `InvitationsPublic` in app/models.py; routes in a new module app/api/routes/invitations.py (router prefix /invitations, tags ['invitations']), registered in app/api/main.py.",
    "item_title, permission and the sender's email are the current values.",
    "Decision: skip (default 0) and limit (default 100) like other lists, ordered created_at desc then item_id."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-INVITE, SHARE (2 hops)

# INVITE-02 [behavior]: Invited person accepts an invitation

{
  "expectation": "When a user with an open invitation calls POST /invitations/{item_id}/accept, they get 200 and the share is accepted: they have the invitation's current permission on the item from then on, with no expiry.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_accept_invitation",
      "asserts": [
        "for view and edit: 200, expires_at NULL, GET item and scope=shared show it with that access, edit can PUT, view cannot",
        "it is gone from GET /invitations/ and the owner's list says accepted with expires_at null"
      ]
    }
  ],
  "constraints": [
    "Response is the Message model, `Invitation accepted` (decision).",
    "Accept with one conditional update (the row is still pending and expires_at > now), so a withdrawn or lapsed invitation can never be accepted."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-INVITE, SHARE (2 hops)

# INVITE-03 [behavior]: Invited person declines an invitation

{
  "expectation": "When a user with an open invitation calls POST /invitations/{item_id}/decline, they get 200 and the invitation is removed; they get no access and other people's shares stay.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_decline_invitation",
      "asserts": [
        "200, the row is gone, GET item gets 403, another invitee's row remains"
      ]
    }
  ],
  "constraints": [
    "Response is the Message model, `Invitation declined` (decision). The row is deleted; no record of the decline is kept."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: DM-SHARE
Within: SHARE-INVITE, SHARE (2 hops)

# INVITE-04 [behavior]: Answering without an open invitation gives 404

{
  "expectation": "When a user calls POST /invitations/{item_id}/accept or /decline without an open invitation of their own for that item, they get 404 `Invitation not found` and nothing changes.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_invitations.py::test_answer_without_open_invitation",
      "asserts": [
        "both calls for: unknown item, only someone else's invitation, lapsed, already accepted share, declined, withdrawn, and a superuser who was not invited",
        "rows are unchanged, in particular an accepted share survives decline"
      ]
    }
  ],
  "constraints": [
    "Decision: the same 404 for every case, never `Item not found` or 403, so the endpoints reveal nothing about items."
  ]
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [inherited], DOM-INVITE [inherited]
Depends on: INVITE-02, INVITE-03, DM-SHARE (2 hops)
Within: SHARE-INVITE, SHARE (2 hops)

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## POL-BACKEND [policy]: Backend conventions for the sharing work

{
  "severity": "hard",
  "statement": "All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only (the frontend gets no invitation screens in this work): do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers for any user). The `db` fixture is one session for the whole run: call db.expire_all() before re-reading rows that the API changed. Existing tests keep passing. Change an existing test only where it asserts behaviour that a node now states differently (for example the fields of a share response, or access right after POST /shares). `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.",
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
  "statement": "A user's access to an item is exactly one of: `owner` (the user is the item's owner OR is a superuser, whether or not a share also exists), `edit` or `view` (the permission of the user's share on that item), or none. Only an accepted share gives access: a pending or lapsed invitation counts as no share, and wherever a rule about access to items speaks of a user's share, or of a view or edit recipient, it means an accepted one. Superusers have `owner` from their role, whether or not they were invited. owner may read, change, delete and manage shares. edit may read and change. view may only read. Neither edit nor view may delete the item or share it on (manage shares), with one exception: any user may remove their own accepted share. Error order on every endpoint under /items that takes an item id (the /invitations endpoints are not access checks and answer only `Invitation not found`): unknown item -> 404 `Item not found`; then existing item but insufficient access -> 403 `Not enough permissions` (the codes and texts the item routes already use); only then anything else (share lookup, user lookup by email), so people without the right cannot probe emails or shares. Decision: superusers report `owner` on items they do not own, because `access` says what the caller may do and they may do everything.",
  "verification": [
    {
      "kind": "command",
      "command": "pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py tests/api/routes/test_invitations.py",
      "cwd": "backend"
    }
  ]
}

## DOM-INVITE [domain]: Invitation lifecycle

{
  "statement": "Sharing is an invitation. A share of an item with a person is in exactly one state. `pending`: an invitation that has not been answered and has not lapsed; it gives no access. `accepted`: the invited person accepted it (or it already existed before invitations); it has no expiry and stays until removed. An invitation is created pending with expires_at = the moment of creation + 14 days. It is open while now < expires_at and lapsed from expires_at on. A lapsed, declined or withdrawn invitation is treated as if it had never been sent: it cannot be accepted or declined, appears in no response, and the same person can be invited again as a first invitation, with a new 14 days. Only the invited person accepts or declines. Nothing but accepting turns pending into accepted, and nothing turns accepted back into pending: changing the permission of an accepted share needs no new consent.",
  "verification": [
    {
      "kind": "command",
      "command": "pytest tests/api/routes/test_invitations.py tests/api/routes/test_item_shares.py",
      "cwd": "backend"
    }
  ],
  "constraints": [
    "Lapsing needs no job: every reader compares expires_at with the current UTC time (get_datetime_utc). Lapsed rows may stay in the table until replaced by a new invitation or removed with the item or an account.",
    "The 14 days are one constant in app/models.py, `INVITATION_LIFETIME = timedelta(days=14)`; not a setting."
  ]
}

## DEC-ACCESS [decision]: One function decides item access

{
  "category": "architecture",
  "statement": "Access is computed in one place, `get_item_access(*, session, user, item) -> ItemAccess | None` in backend/app/crud.py. Read, update, delete and share-management routes all decide from its result instead of comparing owner_id inline. `ItemAccess` (StrEnum: owner, edit, view) is in app/models.py. A share gives access only when accepted (`ItemShare.expires_at IS NULL`). get_item_access, get_item_accesses and the `scope=shared` / `scope=all` list filters in app/api/routes/items.py all apply that condition; the list filters do not go through get_item_access, so they need it themselves.",
  "verification": [
    {
      "kind": "observation",
      "description": "app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items; every query that grants access or lists shared items excludes rows whose expires_at is set."
    }
  ],
  "metadata": {
    "rationale": "Permission checks are currently repeated inline in three item routes; adding two more levels and three share routes would let them drift apart."
  }
}

## DEC-MAIL [decision]: Share email is sent in the background and may fail silently

{
  "category": "pattern",
  "statement": "After the invitation is committed, the POST route schedules the mail with FastAPI BackgroundTasks, only when settings.emails_enabled. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. The route module imports send_email from app.utils by name, so tests patch `app.api.routes.item_shares.send_email`. Tests of sharing must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.",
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

## DM-SHARE [data_model]: ItemShare table (shares and invitations)

{
  "statement": "Table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py, one row per accepted share or invitation: item_id UUID (FK item.id, ondelete CASCADE, primary key); user_id UUID (FK user.id, ondelete CASCADE, primary key, indexed); permission `SharePermission` (StrEnum: view, edit) stored as `sa_type=String(4)`, not null; created_at declared like Item.created_at (timezone aware), not null; expires_at datetime | None, `sa_type=DateTime(timezone=True)`, nullable, default None: NULL means accepted, a value means an unaccepted invitation that lapses then (see the invitation lifecycle); invited_by_id UUID | None (FK user.id, ondelete SET NULL, nullable, default None): the user who sent the invitation. At most one row per (item, user). The item's owner never has a row. Shares and invitations exist only as rows here.",
  "constraints": [
    "Define no ORM Relationship between ItemShare and Item or User: rows are removed by the database cascades. (A relationship without passive_deletes would make SQLAlchemy try to null the primary-key columns when an item or user is deleted.)",
    "Decision: there is no status column; `pending` / `accepted` is derived from expires_at, so the two cannot disagree. Accepting sets expires_at to NULL.",
    "Creating a new invitation over a lapsed row overwrites permission, created_at, expires_at and invited_by_id."
  ]
}

# Groups these nodes are in

## SHARE-DATA [feature]: Share storage

{
  "description": "The share table (accepted shares and invitations), its migrations and its lifetime."
}

Also contains, not part of this brief: DATA-01 (Migration adds the share table and is reversible), DATA-02 (Shares disappear with the item or either account)

## SHARE [feature]: Share items with other users

{
  "description": "Owners invite other users to single items as view or edit; a share takes effect when the invited person accepts. Backend only (backend/); all paths are below /api/v1."
}

## SHARE-ITEMS [feature]: Item endpoints for shared users

{
  "description": "What the existing /items endpoints do once items can be shared."
}

Also contains, not part of this brief: ITEM-01 (Shared users can read the item), ITEM-02 (Edit permission allows changing the item), ITEM-03 (Shared users cannot delete the item), ITEM-04 (Every returned item says what the caller may do), ITEM-05 (Listing without scope is unchanged)

## SHARE-MANAGE [feature]: Share management endpoints

{
  "description": "Endpoints under /items/{id}/shares, where the owner invites, lists, and ends or withdraws shares."
}

Also contains, not part of this brief: MANAGE-03 (Sharing with the owner or an unknown person is refused)

## SHARE-MAIL [feature]: Share notification email

{
  "description": "The invitation email a person gets when an invitation is created for them."
}

## SHARE-INVITE [feature]: Answering invitations

{
  "description": "Endpoints under /invitations where the invited person sees, accepts and declines invitations."
}


