# Work log

- (minor) Test suite takes about 126 s, so a plain foreground `pytest` hit the 120 s shell limit and moved to the background. Waited for it.
- (minor) `POL-API` says only creating operations answer 201, but `tests/api/test_api_rules.py::test_new_posts_answer_201` requires 201 of every new POST. Archive/restore create nothing. Decided: they answer 200, the test names them as exceptions, the node says so.
- (minor) `ursus new policy` refuses without `--statement` given at creation; the skill says to edit statements in the JSON file afterwards. Passed it on the command line.
