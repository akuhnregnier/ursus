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
