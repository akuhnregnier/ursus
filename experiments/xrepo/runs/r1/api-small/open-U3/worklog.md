# U3 worklog

- DOM-MEMBER / MEM-01: valid emails may contain "/" and are stripped of surrounding whitespace (incl. newlines), but neither node says how the path segment is matched. A plain `{email}` route 404s on "/", `{email:path}` 404s on a newline. Source: own reading of Starlette's behaviour. Did: registered a small match-anything path convertor in kitpool/members.py, with a test.
- Repository lint/type checks: the brief and skill refer to them, but none are configured (no ruff or type checker in pyproject.toml; only a .ruff_cache hints at ruff). Did: ran `uvx ruff check` / `ruff format --check`; no type check. ruff 0.16 without a config reports DTZ011 on `date.today()`, which DOM-OCCUPANCY requires, so ran with `--ignore DTZ011`. Minor.
