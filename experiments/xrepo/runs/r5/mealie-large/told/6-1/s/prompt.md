You are a developer on the project in the current directory. The product owner wrote the request below. Carry it out.

- Follow the repository's own conventions. Write tests.
- Nobody can answer questions. Where something is open, decide.
- Work only inside this directory.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever a tool or the repository gets in your way, or you had to guess, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

End with a short summary: what you built, what you decided for the owner, which checks you ran with their results.

THE REQUEST:

# Changing the size of a recipe for good

A family that grew cooks everything one and a half times and has to work out the amounts every time. Backend only.

`POST /api/recipes/{slug}/scale` with `factor` changes the recipe itself: the amounts of all ingredients, the servings (`recipeServings`) and the yield (`recipeYieldQuantity`) are multiplied by the factor. Ingredients without an amount stay as they are, and so do the texts. It answers 200 with the recipe. A factor of zero or less is refused with 422. Whoever may change the recipe may do this, nobody else (403), and a recipe that doesn't exist gives 404.


RULES OF THE PRODUCT THAT THIS REQUEST TOUCHES:

- An action that finds nothing to do says so. An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification. People took a silent 200 for done. Saving an entry without a change is not an action.
- One action sends at most one notification. One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.
- Computed amounts have at most three decimal places. An amount that the product computes is rounded to three decimal places before it is stored. An amount that a person typed stays as typed.
- A recipe that is changed outside the editor shows it in its timeline. Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it. Otherwise nobody understands why the dish came out differently.
- Computed servings come in halves. Servings that the product computes are rounded to the nearest half, and are at least 0.5. Servings of 0 mean that nobody stated them, and stay 0. The yield is not rounded this way.
- A planned meal keeps its amount of food. When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned. Entries of the past stay as they are.
