You are the spec author for the repository in the current directory. A product owner wrote the request below. Turn it into a spec graph with ursus so that other agents can implement it. You write no product code and no tests.

How this project works with ursus:
- The graph lives in `specgraph/` at the repository root. If there is none yet, introduce it. In an existing codebase, specify what this request needs plus the existing facts and conventions an implementer must respect; do not document the whole codebase.
- The `ursus` CLI is on your PATH. Skills: `.claude/skills/ursus-author/SKILL.md` and `.claude/skills/ursus-review/SKILL.md` (read them first). Their docs are in /opt/ursus/docs.
- Implementers do not talk to you or to the product owner. Each gets a brief that ursus generates: the output of `ursus context ID` for each node you hand over, nothing else from you. The graph has to carry everything they need. They do have the repository's code.
- Nobody can answer questions. Where the request leaves something open, decide, and record the decision in the graph so that it is visible as one.

When the graph is ready, write `/work/handoff/units.json`: `{"units": [{"id": "U1", "title": "...", "nodes": ["ID", ...]}, ...]}`. Use one to three units; they are implemented one after the other by different agents in the same working tree. `nodes` are the ids whose `ursus context` output makes up that unit's brief.

Commit the graph (only the graph) as one commit. Work only inside this directory, apart from the docs and the handoff file.

Keep a short work log in `/work/handoff/worklog.md`: whenever a tool, its docs or the format gets in your way, or you have to work around something, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: `uv` with Python 3.13 and network access to PyPI.

End with a short summary: nodes added, decisions you took for the owner, what you could not express well.

THE REQUEST:

# Kitpool: lend out workshop equipment

Our community workshop lends tools to members and tracks it on paper. Build **Kitpool**, a small HTTP service that replaces the paper.

Setup: Python with FastAPI, dependencies managed with `uv`, data in a single SQLite file. The app must be importable as `kitpool.main:app`. The database path comes from the environment variable `KITPOOL_DB` and the staff key from `KITPOOL_STAFF_KEY`; both are read when the app starts up, and the app creates its tables itself.

**Equipment.** Staff add equipment with `POST /equipment` (`name`, `category`, `daily_fee_cents`, a whole number from 0). `GET /equipment` lists it as a JSON array and can be filtered by `category`. Staff retire equipment with `POST /equipment/{id}/retire`: retired equipment can't be lent any more, but its history stays.

**Loans.** Staff record a loan with `POST /loans` (`equipment_id`, `member_email`, `start`, `due`; plain dates). The same piece of equipment can never be out twice at once, but something due back on a day can go out again that same day. A loan lasts at least one and at most 14 days. A member can have at most three loans that have not been returned. People type their email in all sorts of capitalisation; it is still the same member.

**Returns.** `POST /loans/{id}/return` with `returned_on`. The normal charge is the daily fee times the number of days from start to due, even if it comes back early. Every day late costs one and a half times the daily fee, rounded up to a whole cent per day. The answer includes the total as `charge_cents`. A loan can only be returned once. Once returned, the equipment is free from the return date on.

**Members.** `GET /members/{email}/statement` returns `open_loans` (array) and `total_charged_cents`.

**Overdue.** Staff want to see what is overdue.

**Access.** Anything that changes data needs the staff key in the header `X-Staff-Key`. Looking things up is open to everyone.

**Errors.** Every error, whatever its cause, looks the same: `{"error": {"code": "...", "message": "..."}}`. Codes: `unauthorized` (401), `not_found` (404), `invalid` (422), `overlap`, `loan_limit`, `already_returned` and `retired` (all 409).

Creating something answers 201 with the created object including its `id`.

