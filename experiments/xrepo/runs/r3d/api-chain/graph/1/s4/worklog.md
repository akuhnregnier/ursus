# Work log

- **Full test suite is slower than a tool's default timeout** (minor). I ran `pytest -q` with the default 120 s limit, then with `timeout 110`. Both cut it off and looked like a hang in my new concurrency test. Five later runs passed and took 73-124 s. I raised the timeouts.
- **A killed test run leaves rows that fail the next run** (minor). `tests/conftest.py` only cleans up at the end of a session, and `test_private.py::test_create_user` uses a fixed address, so after stopping a run it failed with a unique violation. Wanted: cleanup at the start too, or a random address. The next completed run cleaned up; I did not change the test.
- **Guess: may editors set the assignee or due date?** (major). The request does not say. `DOM-ACCESS` does ("who is in charge of it ... is changed only by owner access"), so editors get 403, for `due_on` too.
