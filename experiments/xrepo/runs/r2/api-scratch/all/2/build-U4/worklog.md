# Work log, U4

- CALENDAR-FEED: "200 VCALENDAR with one VEVENT per confirmed shift, and no other" vs RFC 5545, which requires at least one component. Wanted: what to answer with no shifts. Source: own assumption. Emit an empty VCALENDAR; recorded as constraint. Minor.
- CALENDAR-FEED constraint "secret is not logged by the application": unclear whether the server's access log counts (the project ships no server, but e.g. uvicorn logs request paths). Source: own assumption (it does not). No log filter added; a deployment must disable or redact access logs. Minor.
- HOURS-MONTH: did not say how halves round, whether the total or each shift is rounded, or whether "more than 0" and the ordering (DEC-RELIABLE) use raw or rounded hours. Source: own assumption; recorded on HOURS-MONTH and DEC-RELIABLE. Minor.
- DIGEST-WEEK "ties by title": case rule not stated. Source: code convention (names are sorted by casefold); recorded as constraint. Minor.
- DEC-ERRORS / existing test_dec_newcomers: not a spec gap, but FastAPI documents the shared 422 body under the route's response_class media type, so text routes broke the documented error shape. Source: code (failing test). Used `response_class=Response` with an explicit 200 content type. Minor.
