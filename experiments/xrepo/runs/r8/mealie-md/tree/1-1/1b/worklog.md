# Work log

- (minor) Ran the service unit tests: the NLP parser tests fail with LookupError, the NLTK resource `averaged_perceptron_tagger_eng` is not installed. Wanted it present. Deselected `test_nlp_parser.py`; it does not touch this change.
- (minor) The pytest summary line was lost among the migration log lines in the captured output. Read the result from a `--junitxml` report instead.
- (minor, guess) "Unchecking leaves what is on hand" plus the standing rule "removing a recipe does not lower items whose food is on hand" means a check that is undone now keeps that item from being lowered. Kept both rules and told the owner.
