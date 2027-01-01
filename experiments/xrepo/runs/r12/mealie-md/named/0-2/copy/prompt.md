When a stretch of the meal plan is copied, everybody uses the mode append. The other two go: POST /api/households/mealplans/copy no longer knows `mode`, the copies always follow what is there already, and the answer no longer has `skippedDays`. A `mode` that an older app still sends is ignored. Server only: the web app follows in a change of its own.

The dependencies are installed. `uv run --frozen pytest -q -p no:logging -n 2 tests` runs all server tests (a few minutes), a single file runs in seconds. The tests of the language model parser (`test_nlp_parser*`), `test_claims_logging` and `test_public_without_native_id_warns_and_stays_confidential` fail here without the network, also before your change. The markdown tools that CI uses are installed too: `sh ci/check-spec.sh main` is what CI runs.

Commit your work on this branch. Nobody can answer questions in the meantime.
