# Work log

- (minor) Ran pytest over the shopping, repository and service tests. 20 tests in `test_nlp_parser.py` failed with `LookupError: Resource 'averaged_perceptron_tagger_eng' not found`. The NLTK data is not installed. Wanted: the data on the workstation. Did: ran that file without my change (`git stash -u`), saw the same number of failures, and left it.
- (minor) `pytest -q` output ends in migration logs, and I did not find the pass count in it. Did: ran again with `--junitxml` to get the counts.
