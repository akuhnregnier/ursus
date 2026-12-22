# Work log: U1 meal plan copy and undo

- **DEC-MPCOPY-UNDO-RESTORE** (implementing the placement). The node matches predecessors "by id and created_at" but does not say whether a predecessor that this undo restored under a new id still counts. Read literally, two removed neighbours could swap, against MPCOPY-12. Source: own assumption (it counts under its recorded key). Recorded in the node and tested. Minor.
- **DEC-MPCOPY-UNDO-STATUS** (controller). The node gives the statuses but not the response bodies for 409 and 410. Source: code (`PUT /reorder` uses a plain English `detail`). Followed that and recorded it in the node. Minor.
- **Full test run** (`pytest tests/unit_tests ...`). 20 tests in `test_nlp_parser.py` fail: the NLTK resource `averaged_perceptron_tagger_eng` is not installed on this workstation. Unrelated to the change; left as is. Minor.
- **`ursus sync`** (final check). The skill writes `ursus sync --code PATH...`, but `--code mealie tests` took `tests` as a git revision and failed with a `git rev-list` usage error. Source: trial. `--code mealie --code tests` works. Minor.
