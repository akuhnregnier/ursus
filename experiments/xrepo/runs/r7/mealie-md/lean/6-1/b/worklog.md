# Work log

- **NLP parser tests fail on this workstation** (minor). Ran the services unit tests; `test_nlp_parser.py` fails with `LookupError: Resource 'averaged_perceptron_tagger_eng' not found` (NLTK data missing). On the unchanged code the same file gives 20 failed, 1 passed. Wanted the data preinstalled. Deselected the file and ran the rest.
- **pytest `-q` hid the result line** (minor). With `-n 3 -q` the captured output ended in migration logs with no pass/fail count. Wanted the usual summary. Reran without `-q`.
- **Guess: what "computed" covers** (major). The request doesn't list the places. Took it as the permanent resize and the calendar feed placeholder; typed and imported servings are not computed.
- **Guess: web app computations** (major). "Backend only", yet the web app computes servings itself (reading view, recipe action address). Left them and said so in the rule in `general.md`; did not check how each rounds.
