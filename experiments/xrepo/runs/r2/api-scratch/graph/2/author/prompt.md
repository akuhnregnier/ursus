You are the spec author for the project in the current directory. The product owner wrote the request below. Turn it into a spec graph with ursus for the whole product. There is no code yet. You write no product code and no tests; other developers implement what you specify.

How this project works with ursus:
- The graph lives in `specgraph/` at the repository root. The `ursus` CLI is on your PATH. Skills: `.claude/skills/ursus-author/SKILL.md` and `.claude/skills/ursus-review/SKILL.md` (read them first). Their docs are in /opt/ursus/docs.
- The developers do not talk to you or to the product owner. Each gets a brief that ursus generates, the output of `ursus context ID...` for the nodes of one unit, nothing else from you. The graph has to carry everything they need.
- Nobody can answer questions. Where the request leaves something open or contradicts itself, decide, and record the decision in the graph so that it is visible as one.

When the graph is ready, write `/work/handoff/units.json`: `{"units": [{"id": "U1", "title": "...", "nodes": ["ID", ...]}, ...]}`. Use as many units as make sense, at most five. The units are implemented one after the other by different developers in the same working tree. `nodes` holds behaviors, features and foundations only: the rules, decisions, domains and contracts that a unit needs reach it through the links of the graph.

Commit the graph (only the graph) as one commit. Work only inside this directory, apart from the docs and the handoff file.

Keep a short work log in `/work/handoff/worklog.md`: whenever a tool, its docs or the format gets in your way, or you have to work around something, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: `uv` with Python 3.13 and network access to PyPI.

End with a short summary: what you added, changed and removed, decisions you took for the owner, what you could not express well.

THE REQUEST:

# Shiftbook: volunteer shifts for the neighbourhood kitchen

Our kitchen runs on volunteers and a paper calendar that nobody can read any more. Build **Shiftbook**, an HTTP service that replaces it.

Setup: Python with FastAPI, dependencies managed with `uv`, data in a single SQLite file. The app must be importable as `shiftbook.main:app`. The database path comes from the environment variable `SHIFTBOOK_DB` and the first coordinator's token from `SHIFTBOOK_TOKEN`; both are read when the app starts up, and the app creates its tables itself. All times are ISO 8601 in UTC with `Z`.

**People.** Everyone has a personal token and sends it as `Authorization: Bearer <token>`. The token from the environment always works and acts as a coordinator. Coordinators add people with `POST /people` (`name`, `email`, `role`: `volunteer` or `coordinator`); the answer contains the new person's `token`, which is never shown again. The same email can't be used twice, however it is capitalised. `GET /people` lists everyone, for coordinators only. `POST /people/{id}/deactivate` is for people who leave: their token stops working and their places in future shifts become free.

**Shifts.** Coordinators plan shifts with `POST /shifts` (`title`, `starts_at`, `ends_at`, `places`). A shift lasts at most twelve hours and has at least one place. Everyone signed in sees them with `GET /shifts`, earliest first, optionally limited with `from` and `to` (shifts starting at or after `from` and before `to`). Each shift says how many places are `taken` and how many people are `waiting`. Coordinators change `title` and `places` with `PATCH /shifts/{id}`; there can't be fewer places than are taken.

**Signing up.** `POST /shifts/{id}/signup` takes a place and answers 201 with `status` `confirmed`. When the shift is full, the person goes on the waiting list instead: `status` `waiting` and their `position`, starting at 1. Nobody signs up twice for the same shift, for a shift that has started, or for two shifts that overlap; two shifts back to back are fine. `GET /shifts/{id}/people` lists who is `confirmed` and who is `waiting`, in order, each with `person_id` and `name`.

**Dropping out.** `DELETE /shifts/{id}/signup` gives up a place or leaves the waiting list. Volunteering is voluntary, so people can always drop out. The kitchen has to be able to rely on its shifts, though: in the last 24 hours before the start, only a coordinator can take someone off a shift, with `DELETE /shifts/{id}/signup/{person_id}`.

**Waiting list.** Whenever a place becomes free, for whatever reason, the first person waiting gets it without anyone doing anything. Someone who has meanwhile taken an overlapping shift is passed over and keeps their place in the queue.

**Swapping.** Two people can swap shifts. `POST /swaps` with `shift_id` (mine), `person_id` and `their_shift_id` proposes it. The other person sees proposals to them with `GET /swaps` and answers with `POST /swaps/{id}/accept` or `/decline`. Only confirmed places in shifts that have not started can be swapped, and a swap must not leave anyone with overlapping shifts. If one of the two no longer has the place, the proposal is void.

**Hours.** `GET /hours?month=2026-01` lists for each person how many `hours` they have worked in shifts that started in that month and are over (`person_id`, `name`, `hours`). Coordinators see everyone, volunteers only themselves.

**Calendar.** Everyone can subscribe to their own shifts from their phone. `GET /me/calendar` returns the `url` (a path) of a personal iCalendar feed. Calendar apps can't send a token, so the address itself must be enough and must not be guessable. The feed contains the confirmed shifts, and changes show up in it.

**Digest.** For the board in the hallway: `GET /digest`, for coordinators, returns plain text with one line for each shift of the next seven days that still has free places, earliest first, such as `Mon 05 Jan 18:00 Soup kitchen: 2 places free` or `...: 1 place free`.

New people shouldn't feel lost, and it should be easy to see whom the kitchen can count on.

**Errors.** Every error, whatever its cause, looks the same: `{"error": {"code": "...", "message": "..."}}`. Codes: `unauthorized` (401), `forbidden` (403), `not_found` (404), `invalid` (422), and with 409: `email_taken`, `already_signed_up`, `overlap`, `started`, `too_late`, `too_few_places`, `swap_void`.

Creating something answers 201 with the created object including its `id`; ids are strings or numbers, as you like.

