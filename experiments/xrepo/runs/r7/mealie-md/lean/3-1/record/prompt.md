In the current directory is a software project after two changes. `docs/product/` is meant to describe its rules and behaviour as they are now. `git diff faeba96020 HEAD` shows what the changes did to code and record. Check how well the record fits the code now.

Look at every entry that the changes added or edited, and search the rest of `docs/product/` for entries that the changes made wrong. Not your concern: entries that were wrong before and have nothing to do with these changes, style, and how the files are organised.

1. **False**: statements that the final code contradicts. Check against the code; run something where in doubt. Quote the sentence and say what the code does.
2. **Missing**: something the two requests ask for, or a decision with consequences that was taken on the way (a limit, a right, an order, an exception), that a later developer needs and that stands nowhere in the record.
3. **Twice**: the same rule stated in full in two places, where changing one would leave the other wrong. Referring to a rule by name doesn't count.
4. **Owner's agreements**: each agreement in the list below stood in the record before. Was its wording changed in a way that the requests don't ask for (narrowed, widened, meaning lost)? Quote it.
5. **Not current**: sentences about history, plans, or how it is built (file or function names).

THE FIRST REQUEST:

# Copying a cookbook

Households in a group like each other's cookbooks and rebuild them by hand. Backend only.

`POST /api/households/cookbooks/{id}/copy` makes a copy in one's own household, of one's own cookbook or of one that another household in the group has. The body may have a `name` for the copy; without one it is named after the original. Description and filter are taken over. It answers 201 with the new cookbook in the usual shape. The original stays as it is, and later changes to one don't touch the other. A cookbook that doesn't exist or belongs to another group gives 404.


THE SECOND REQUEST:

# Numbers without brackets, and more cookbooks

The brackets look like a mistake on small screens. Backend only.

**Names.** Where the product numbers a name, it writes `Soups 2`, `Soups 3` from now on, no longer `Soups (2)`. Otherwise the numbering stays as it is. Names that exist aren't changed.

**Limit.** A household may have up to 50 cookbooks. The call for creating a cookbook keeps to that now as well, not only the copy.


THE OWNER'S AGREEMENTS THAT THEY TOUCH:

- POL-TEXT-LENGTH: Names have at most 100 characters, texts at most 2000. Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.
- POL-COPY-NAMES: The product numbers a name that is taken. Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3). It is never refused for that and never has the same name twice. A name that a person gave is taken as it is.
- POL-NOT-PUBLIC: Nothing becomes public by itself. Something new starts not public, also when it is made from something public. Only a person makes it public, by changing it afterwards.
- POL-COOKBOOK-PLACE: A new cookbook that the product makes goes to the end. When the product makes a cookbook, its position is one more than the highest position in the household. The app sorts by position, and with equal ones the order jumps.
- POL-COOKBOOK-LIMIT: A household has at most 30 cookbooks. A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people. The app loads them all at every start. The older call for creating one doesn't check it yet.
- POL-SHAPES-HOUSEHOLD: What shapes the household for everybody takes the permission to organize. Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A single entry on a board or a list shapes nothing.
- POL-PRIVATE-HOUSEHOLD: A private household keeps its things from the other households. What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Leave the project as you found it. Write `/work/handoff/record.json`:

{"false":[{"where":"file: heading","text":"...","code":"..."}],"missing":[{"what":"...","why":"..."}],"twice":[{"where":["...","..."],"what":"..."}],"owner":[{"id":"...","text":"...","change":"..."}],"not_current":[{"where":"...","text":"..."}],"entries_added":0,"entries_edited":0}

End with a summary of at most five lines.
