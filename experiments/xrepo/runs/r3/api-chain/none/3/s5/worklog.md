# Work log

- **Full test suite outruns the default command timeout** (minor). Ran `pytest -q`; it passed 120 s and moved to the background (baseline took 3 min, the final run 5 min). Wanted a result in the foreground. Waited, and used a 10 min timeout afterwards.
- **`send_email` hides delivery failures** (major). `emails` sends with `fail_silently`, so a rejected address raises nothing and `sent` would have counted it. `send_email` now returns whether the server accepted the mail.
- **Guess: whom the handover mail names** (minor). "From whom" is the person who did the handing over; this differs from the previous owner only when a superuser does it.
- **Guess: what `may_notify` means for reminders** (minor). The rule "nobody is mailed about what they did themselves" would have skipped the scheduler's own account. It now accepts `actor_id=None`.
- **Frontend client not regenerated** (minor). The pre-commit config regenerates `frontend/` from backend changes, but the request is backend only. Left `frontend/` alone; its client lacks the new endpoints and the `transferred` history action.
- **`ruff check` on the whole repository is not clean** (minor). Two findings in `hooks/post_gen_project.py` and `scripts/prepare_release.py`, neither touched. Left them; `backend/scripts/lint.sh` passes.
