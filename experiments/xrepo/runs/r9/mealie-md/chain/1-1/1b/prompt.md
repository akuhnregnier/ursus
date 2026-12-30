# Checked is bought

People put things into the cupboard and forget to finish the trip, and then the product thinks they are still out of them. Backend only.

**Checking.** Checking an item now means that it was bought: its food is on hand at once, whichever call checked the item, also when an item is added as already checked. Unchecking it leaves what is on hand as it is.

**Finishing.** Everybody in the household may finish a trip now, whoever made the list. Whatever else is done to a list as a whole stays with whoever made it.


Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Commit your work on this branch. Nobody can answer questions in the meantime.
