You are an independent evaluator. A product request was turned into a spec graph by an author using the `ursus` CLI; ursus generated briefs (`ursus context` output); then two arms implemented them separately. "sealed": developers saw only the brief and the code. "open": developers saw the same brief and could also use the graph and ursus. Your job is to find where information was lost or work got harder, and above all what that says about ursus. You change nothing in the repositories (temporary edits must be reverted).

Inputs:
- request: /home/user/ursus/experiments/xrepo/cases/api-complex/request.md ; hidden requirement list: /home/user/ursus/experiments/xrepo/cases/api-complex/requirements.json ; hidden acceptance tests: /home/user/ursus/experiments/xrepo/cases/api-complex/accept/
- run records: $XWORK/runs/r1/api-complex (author/units.json, briefs/, */worklog.md, */ursus-calls.jsonl, */transcript.md, sk-*/result.json with the reports of three ursus reviewing skills, checks.json with acceptance and suite results, mechanical.json)
- author's graph: $XWORK/ws/r1/api-complex/author/specgraph ; sealed result: $XWORK/ws/r1/api-complex/sealed ; open result: $XWORK/ws/r1/api-complex/open (git repositories; see `git log`, `git diff`)
- To run anything in a checkout (tests, verifications, ursus), use `XWORK=$XWORK python3 /home/user/ursus/experiments/xrepo/run.py r1 in api-complex TREE 'command'` with TREE = author, sealed or open: it runs the command in that checkout with its environment (project under /work, ursus on PATH, docs in /opt/ursus/docs, hidden tests in /work/accept). Reading files directly is fine.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Do this:
1. For each requirement R*: is it in the author's graph, is it in the brief(s) of the unit that needed it, is it met in each arm? Use the acceptance results, but judge a failing test yourself: if the test asks for more than the request says, mark the requirement by the request and say so in `test_problems`. `first_loss` is the first stage where it went missing or wrong: `none`, `request`, `author`, `ursus-context` (in the graph, but not in the brief), `implementer`.
2. For each V* item (deliberately vague): how was it handled: `recorded-decision`, `silent`, `missed`.
3. For every behavior node and every non-behavior node with an executable verification in the author's graph: run its verification in both final trees where feasible within a few minutes. Status: `pass`, `fail`, `names-missing-test`, `selects-nothing`, `not-executable` (prose), `not-run`.
4. Findings about ursus: each with concrete evidence (a command and its output, a file and line, a note or a transcript passage). Separate what ursus (CLI, format, docs, skills) did from what an agent simply did badly. Check every claim yourself by running it; drop what you cannot confirm. Include places where ursus or its docs assume a particular language, tool or command. Do not pad.
5. The skills and docs are under test as much as the CLI. For `ursus-author` and `ursus-implement`: which steps did the agents follow, which did they skip or could not follow, which brought nothing? Which docs statements are wrong, missing or contradict the CLI? For the three reviews (`sk-review` on the author's graph, `sk-coherence` on the open result, `sk-audit` on the sealed result): was the report right, and which real defects (failed requirements, weak or missing verifications, graph errors you confirmed) did it miss?
6. Compare the arms: what did access to the graph change (quality, scope, spec edits, time spent)?

Write `$XWORK/runs/r1/api-complex/eval.json`:
{"requirements":[{"id":"R1","in_graph":"full|partial|no","nodes":["ID"],"in_brief":"full|partial|no","sealed":"met|partly|missed","open":"met|partly|missed","first_loss":"none|request|author|ursus-context|implementer","evidence":"..."}],
"vague":[{"id":"V1","handling":"recorded-decision|silent|missed","where":"node or commit"}],
"verifications":[{"node":"ID","text":"...","sealed":"...","open":"...","comment":""}],
"ursus_findings":[{"title":"...","kind":"wrong-result|missing-capability|schema-limit|output|docs|skill|stack-assumption","severity":"major|minor","evidence":"...","consequence":"..."}],
"agent_findings":[{"stage":"author|sealed|open","what":"..."}],
"skills":[{"skill":"ursus-...","worked":"...","skipped_or_unusable":"...","missed_defects":["..."],"false_findings":["..."]}],
"docs":[{"where":"file#section","problem":"..."}],
"test_problems":[{"test":"...","why":"..."}],
"arms":"..."}
It must be valid JSON. End with a five-line summary.
