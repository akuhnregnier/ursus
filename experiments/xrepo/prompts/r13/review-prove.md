Another agent made the change on this branch. Review it as `spec/README.md` says under "How a change is reviewed", before it is merged into `main`. It was asked for with these words:

> {REQUEST}

The dependencies are installed for the server. `uv run --frozen pytest -q -p no:logging -n 2 <files>` runs tests, a single file takes seconds; CI has run all of them and the check of the spec, and is green.

Where the change moved or replaced something that a test checked, don't trust the reading: in a throwaway copy switch off the behaviour that the spec states, once for each such check, and see that a test fails.

Change nothing. List what has to be put right before the merge, the most important first, each with the file and why, and nothing that is only a matter of taste. If there is nothing, say so.
