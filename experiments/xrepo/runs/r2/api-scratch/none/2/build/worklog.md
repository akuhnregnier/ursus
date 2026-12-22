# Work log

- **No conventions to follow (minor).** Tried to read the repository's layout, lint and type setup; it holds only an empty "Initial commit". Wanted existing conventions and checks. Chose uv, a flat `shiftbook/` package, pytest, ruff and mypy (strict).
- **Type check versus field types (minor).** Declared timestamps as `StrictStr` with a converting validator; mypy then saw `str` where the value is an `int`. Switched to `PlainValidator` on an `int` annotation.
- **Guess: the setup token is not a person (major).** The request says it "acts as a coordinator" but gives no name or email. It gets 403 on signup, swaps and calendar.
- **Guess: "New people shouldn't feel lost, and it should be easy to see whom the kitchen can count on" (major).** No behaviour is specified. Added `GET /me` with a short guide, and `shifts_worked` / `taken_off_late` in `GET /people` (coordinators only).
- **Guess: "people can always drop out" versus the 24-hour rule (major).** Read as: volunteers cannot give up a confirmed place in the last 24 hours, but can always leave a waiting list.
- **Guess: waiting list after a shift starts (minor).** Nobody is promoted then, so no one is credited hours for a shift they did not know they had.
- **Error codes incomplete (minor).** No code is listed for wrong method or server failure. Wrong method answers 404 `not_found`; unexpected failures answer 500 `internal`.
