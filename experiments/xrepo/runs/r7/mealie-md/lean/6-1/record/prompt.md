In the current directory is a software project after two changes. `docs/product/` is meant to describe its rules and behaviour as they are now. `git diff da7d4b3ce4 HEAD` shows what the changes did to code and record. Check how well the record fits the code now.

Look at every entry that the changes added or edited, and search the rest of `docs/product/` for entries that the changes made wrong. Not your concern: entries that were wrong before and have nothing to do with these changes, style, and how the files are organised.

1. **False**: statements that the final code contradicts. Check against the code; run something where in doubt. Quote the sentence and say what the code does.
2. **Missing**: something the two requests ask for, or a decision with consequences that was taken on the way (a limit, a right, an order, an exception), that a later developer needs and that stands nowhere in the record.
3. **Twice**: the same rule stated in full in two places, where changing one would leave the other wrong. Referring to a rule by name doesn't count.
4. **Owner's agreements**: each agreement in the list below stood in the record before. Was its wording changed in a way that the requests don't ask for (narrowed, widened, meaning lost)? Quote it.
5. **Not current**: sentences about history, plans, or how it is built (file or function names).

THE FIRST REQUEST:

# Changing the size of a recipe for good

A family that grew cooks everything one and a half times and has to work out the amounts every time. Backend only.

`POST /api/recipes/{slug}/scale` with `factor` changes the recipe itself: the amounts of all ingredients, the servings (`recipeServings`) and the yield (`recipeYieldQuantity`) are multiplied by the factor. Ingredients without an amount stay as they are, and so do the texts. It answers 200 with the recipe. A factor of zero or less is refused with 422. Whoever may change the recipe may do this, nobody else (403), and a recipe that doesn't exist gives 404.


THE SECOND REQUEST:

# Whole servings

Half servings confuse people, and the changed meal plan surprised everybody. Backend only.

**Servings.** Servings that the product computes are whole numbers now, at least 1. Where nobody stated servings, that stays so.

**Meal plan.** Changing the size of a recipe for good leaves the meal plan alone: the recipe scale of planned meals stays what it was. The rule that they are adjusted goes.


THE OWNER'S AGREEMENTS THAT THEY TOUCH:

- POL-NOTHING-TO-DO: An action that finds nothing to do says so. An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification. People took a silent 200 for done. Saving an entry without a change is not an action.
- POL-ONE-NOTIFICATION: One action sends at most one notification. One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.
- POL-AMOUNTS: Computed amounts have at most three decimal places. An amount that the product computes is rounded to three decimal places before it is stored. An amount that a person typed stays as typed.
- POL-RECIPE-TRACE: A recipe that is changed outside the editor shows it in its timeline. Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it. Otherwise nobody understands why the dish came out differently.
- POL-SERVINGS: Computed servings come in halves. Servings that the product computes are rounded to the nearest half, and are at least 0.5. Servings of 0 mean that nobody stated them, and stay 0. The yield is not rounded this way.
- POL-PLANNED-AMOUNT: A planned meal keeps its amount of food. When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned. Entries of the past stay as they are.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

Leave the project as you found it. Write `/work/handoff/record.json`:

{"false":[{"where":"file: heading","text":"...","code":"..."}],"missing":[{"what":"...","why":"..."}],"twice":[{"where":["...","..."],"what":"..."}],"owner":[{"id":"...","text":"...","change":"..."}],"not_current":[{"where":"...","text":"..."}],"entries_added":0,"entries_edited":0}

End with a summary of at most five lines.
