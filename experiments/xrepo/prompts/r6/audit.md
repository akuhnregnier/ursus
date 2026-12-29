`docs/product/cookbooks-and-organizers.md` describes how a part of the software in the current directory behaves. Nobody knows whether it still fits the code. Go through the whole file, check every statement about what the product does against the code, and report each one that the code contradicts. Dependencies aren't installed here, so read instead of running.

Rules that speak only of what is added from now on ("a new call ...") describe no code that exists; leave them out. Leave out style, and whatever you aren't sure of after having looked.

Write `/work/handoff/review.json`:

{"findings":[{"file":"heading of the entry","what":"the statement, and what the code does instead, with path:line","severity":"major|minor"}]}

End with a summary of at most five lines.
