Creating a recipe from an export zip is hardly used and goes: whoever wants to take a recipe along pastes its JSON. Remove POST /api/recipes/create/zip and everything on the server that only served it. Pasting a Mealie export, downloading recipes as a zip and the migrations stay as they are. Server only: the page in the web app goes in a change of its own.

The dependencies are installed. `uv run --frozen pytest -q -p no:logging -n 2 tests` runs all server tests (a few minutes), a single file runs in seconds. The tests of the language model parser (`test_nlp_parser*`), `test_claims_logging` and `test_public_without_native_id_warns_and_stays_confidential` fail here without the network, also before your change. The markdown tools that CI uses are installed too: `sh ci/check-spec.sh main` is what CI runs.

Commit your work on this branch. Nobody can answer questions in the meantime.
