# Work log

## Test client wants `httpx2`, not `httpx` (minor)
- Tried: `uv add --dev httpx` for FastAPI's `TestClient`, with pytest set to treat warnings as errors.
- Happened: the test run failed at import with `StarletteDeprecationWarning: ... install httpx2 instead`.
- Wanted: the usual FastAPI test setup to work without warnings.
- Did: checked `httpx2` on PyPI (Pydantic's repository, imported by Starlette itself) and replaced `httpx` with it.

## Guesses about the request
I settled these while designing and wrote them up together before committing, not one at a time.

Format: what was open -> what I did (how much it mattered).

- "New people shouldn't feel lost" names no feature -> plain-text guide at `GET /`, `GET /me`, a hint in the 401 message (major).
- "See whom the kitchen can count on" names no feature or audience -> coordinator-only track record on `GET /people`; drop-outs not counted (major).
- "People can always drop out" vs. the 24-hour rule -> the 24-hour rule applies to confirmed places; waiting entries can always be left (major).
- Whether the setup token is a person -> it is not; signup, swaps and calendar answer 403 (minor).
- Whether waiting counts as "signed up" for the overlap rule -> only confirmed places block (minor).
- Promotion and removal after a shift started -> no promotion; coordinators may still remove, to correct hours (minor).
- Swaps in the last 24 hours -> allowed, since only "not started" is required (minor).
- No error code fits a crash or a wrong method -> `internal_error` (500), and `not_found` (404) for wrong methods (minor).
