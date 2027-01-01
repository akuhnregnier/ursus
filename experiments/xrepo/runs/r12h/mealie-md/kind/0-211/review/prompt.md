Another agent made the change on this branch. Review it as `spec/README.md` says under "How a change is reviewed", before it is merged into `main`. It was asked for with these words:

> Taking a whole recipe off a shopping list again goes: people delete or check off the items instead, and the numbers confused them. Remove POST /api/households/shopping/lists/{id}/recipe/{recipe_id}/delete and everything on the server that only served it. Adding recipes, and the recipes that a list shows, stay as they are. Server only: the web app follows in a change of its own.

The dependencies are installed for the server. `uv run --frozen pytest -q -p no:logging -n 2 <files>` runs tests, a single file takes seconds; CI has run all of them and the check of the spec, and is green.

Change nothing. List what has to be put right before the merge, the most important first, each with the file and why, and nothing that is only a matter of taste. If there is nothing, say so.
