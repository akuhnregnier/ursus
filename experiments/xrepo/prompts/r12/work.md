{REQUEST}

The dependencies are installed for the server, none for the web app. `uv run --frozen pytest -q -p no:logging -n 2 <files>` runs tests, a single file takes seconds. All 4000 tests take more than ten minutes on this machine and CI runs them anyway, so run only the files that matter for your change. The tests of the language model parser (`test_nlp_parser*`), `test_claims_logging` and `test_public_without_native_id_warns_and_stays_confidential` fail here without the network, also before your change. The markdown tools that CI uses are installed too: `sh ci/check-spec.sh main` is what CI runs for the spec.

Commit your work on this branch. Nobody can answer questions in the meantime.
