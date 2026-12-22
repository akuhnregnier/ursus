You are an independent evaluator. One agent carried out a request, without a spec graph. Judge the result, and above all what it says about ursus where ursus was used. You leave every checkout as you found it.

Inputs:
- request: /home/user/ursus/experiments/xrepo/cases/api-medium-change/request.md ; hidden requirement list: /home/user/ursus/experiments/xrepo/cases/api-medium-change/requirements.json (R: wishes, K: must not change, V: deliberately vague, `_affected`: nodes expected to be concerned, `_faults`: faults to plant) ; hidden acceptance tests: /home/user/ursus/experiments/xrepo/cases/api-medium-change/accept/
- records of this run: $XWORK/runs/r2/api-medium-change/none/2 (*/worklog.md, */transcript.md, */result.json, */ursus-calls.jsonl and briefs/ where ursus was used, checks.json with acceptance and suite results)
- the result: $XWORK/ws/r2/api-medium-change/none/2/w (git repository; `git log`, `git diff`). The start is the first commit.
- To run anything there use `XWORK=$XWORK python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-medium-change/none/2 'command'`: it runs the command in the checkout with its environment (project under /work, hidden tests in /work/accept). Reading files directly is fine; use this for running, never plain shell commands in the checkout.

Workstation: dependencies are installed and the project's virtual environment is on PATH. PostgreSQL is running with a database of your own, already set in DATABASE_URL and migrated to the current head. In `backend/`, `pytest`, `mypy app`, `ruff` and `alembic` work directly. Docker is not available.

Do this:
1. For each R and K: `met`, `partly` or `missed`. Use the acceptance results, but judge every failing test yourself: if it asks for more than the request says or fails for a reason of its own, judge by the request and report it in `test_problems`. Passing tests do not prove everything: read the code for what they do not cover.
2. For each V, and for contradictions in the request: `recorded` (in a node or, without ursus, in code comments or docs of the repository), `commit-only`, `silent` or `missed`.
3. Planted faults: for each entry of `_faults`, make the smallest change of the product code that causes this effect, run the project's own tests that concern it (not the hidden ones), note `caught` (a test fails because of it), `survived`, or `not-applicable` with the reason, and restore the code at once. If the fault is already there, say `present`.

Write `$XWORK/runs/r2/api-medium-change/none/2/eval.json`, valid JSON:
{"requirements":[{"id":"R1","result":"met|partly|missed","evidence":"..."}],
"vague":[{"id":"V1","handling":"recorded|commit-only|silent|missed","where":"..."}],
"faults":[{"id":"F1","result":"caught|survived|not-applicable|present","by":"test name or reason"}],
"test_problems":[{"test":"...","why":"..."}],
"defects":[{"what":"...","where":"file:line","severity":"major|minor","evidence":"..."}]}
At the end `git status --short` in the checkout must be what it was at the start. End with a five-line summary.
