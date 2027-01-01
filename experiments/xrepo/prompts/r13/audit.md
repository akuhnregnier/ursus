We want to know which sentences of the spec our tests really hold us to. Below are sentences from `spec/product/`, each with its place. For each of them find out whether at least one test in these three files would fail if the product stopped doing what the sentence says, and everything else stayed as it is:

- `tests/integration_tests/admin_tests/test_admin_user_actions.py`
- `tests/integration_tests/user_household_tests/test_group_mealplan_copy.py`
- `tests/integration_tests/user_household_tests/test_group_shopping_lists.py`

That a test runs through the code isn't enough: some assertion has to fail. Judge by reading tests and code, run nothing.

{LIST}

Write your answer to `audit.json` in the root of the repository, a JSON object with one entry per number: `{"1": {"held": true, "test": "test_name"}, "2": {"held": false, "test": null}, ...}`. Change nothing else. Answer with one sentence when you are done.
