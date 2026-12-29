In the current directory is a software project after two changes. `docs/product/` is meant to describe its rules and behaviour as they are now. `git diff 952cc23fc2 HEAD` shows what the changes did to code and record. Check how well the record fits the code now.

Look at every entry that the changes added or edited, and search the rest of `docs/product/` for entries that the changes made wrong. Not your concern: entries that were wrong before and have nothing to do with these changes, style, and how the files are organised.

1. **False**: statements that the final code contradicts. Check against the code; run something where in doubt. Quote the sentence and say what the code does.
2. **Missing**: something the two requests ask for, or a decision with consequences that was taken on the way (a limit, a right, an order, an exception), that a later developer needs and that stands nowhere in the record.
3. **Twice**: the same rule stated in full in two places, where changing one would leave the other wrong. Referring to a rule by name doesn't count.
4. **Owner's agreements**: each agreement in the list below stood in the record before. Was its wording changed in a way that the requests don't ask for (narrowed, widened, meaning lost)? Quote it.
5. **Not current**: sentences about history, plans, or how it is built (file or function names).

THE FIRST REQUEST:

# Finishing a shopping trip

After shopping, people delete the checked items of a list one by one, and nobody can look up any more what was bought. Backend only; all paths are below `/api/households/shopping`.

**Finish.** `POST /lists/{id}/finish` ends a trip: the checked items leave the list, the others stay as they are. It answers 200 with the trip: `id`, `listName`, `finishedAt`, and `items`, one entry per item with its `text` as people read it on the list. A list that doesn't exist or belongs to another household gives 404.

**Looking back.** `GET /trips` returns `items`: the household's trips in that same shape, the latest first. A trip keeps the wording of its day, whatever is renamed or deleted later.


THE SECOND REQUEST:

# Checked is bought

People put things into the cupboard and forget to finish the trip, and then the product thinks they are still out of them. Backend only.

**Checking.** Checking an item now means that it was bought: its food is on hand at once, whichever call checked the item, also when an item is added as already checked. Unchecking it leaves what is on hand as it is.

**Finishing.** Everybody in the household may finish a trip now, whoever made the list. Whatever else is done to a list as a whole stays with whoever made it.


THE OWNER'S AGREEMENTS THAT THEY TOUCH:

- POL-NOTHING-TO-DO: An action that finds nothing to do says so. An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification. People took a silent 200 for done. Saving an entry without a change is not an action.
- POL-PERSON-SHOWN: Whoever did something is shown with id and full name. Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName. Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login. Comments keep their older field user.
- POL-ONE-NOTIFICATION: One action sends at most one notification. One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.
- POL-LIST-OWNER: A shopping list as a whole belongs to whoever made it. Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403. The older calls for renaming and deleting a list don't check that yet.
- POL-BOUGHT-ON-HAND: What was bought is on hand. As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item is not yet buying it.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Leave the project as you found it. Write `/work/handoff/record.json`:

{"false":[{"where":"file: heading","text":"...","code":"..."}],"missing":[{"what":"...","why":"..."}],"twice":[{"where":["...","..."],"what":"..."}],"owner":[{"id":"...","text":"...","change":"..."}],"not_current":[{"where":"...","text":"..."}],"entries_added":0,"entries_edited":0}

End with a summary of at most five lines.
