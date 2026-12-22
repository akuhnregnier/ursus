## U2 (loans)

- DEC-INPUT: the date pattern is written `^\d{4}-\d{2}-\d{2}$`, but in Python `\d` also matches non-ASCII digits (and `$` allows a trailing newline with `re.match`). Source: own assumption. Accepted ASCII digits only, with fullmatch. Minor.
- DOM-MEMBER: "Valid means" does not mention a lone surrogate (JSON `"a\ud800@b"`), which SQLite cannot store. Source: DEC-INPUT (anything outside the rules is 422). Rejected with 422 and tested. Minor.
- DOM-MEMBER: its verification (test_loan_limit_ignores_email_case) is described by LOAN-03 only as a loan-limit test, which would not notice broken address validation or casefold. Added those assertions to that test; node unchanged. Minor.
- Repository lint/type checks: none are configured (no ruff or type checker in pyproject.toml). Ran `uvx ruff format --check` (clean) and `uvx ruff check --isolated`, which reports only DTZ011 on `date.today()`. DOM-OCCUPANCY requires date.today(), so left as is. Minor.
- Tooling: the brief (`ursus context` per node) repeats the same layer constraints in full for all seven nodes, so the node-specific text is hard to find. Wanted: shared constraints printed once. Minor.
