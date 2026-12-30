You prepare work on the project in the current directory. Somebody else will carry out the product owner's request below and will read nothing of the record but what you name. The project's rules and decisions are written down in `docs/product/` (`README.md` there says how the files work).

Find the rules and decisions that this work has to keep and that the request itself doesn't mention: whatever would make the result wrong if one didn't know it. Change nothing, and don't plan the implementation.

Write `/work/handoff/rules.json`: {"rules":[{"title":"heading of the entry, exactly as it stands there","why":"what it means for this work, in one sentence"}]}, the ones that matter most first, at most 25.

THE REQUEST:

# Changing the size of a recipe for good

A family that grew cooks everything one and a half times and has to work out the amounts every time. Backend only.

`POST /api/recipes/{slug}/scale` with `factor` changes the recipe itself: the amounts of all ingredients, the servings (`recipeServings`) and the yield (`recipeYieldQuantity`) are multiplied by the factor. Ingredients without an amount stay as they are, and so do the texts. It answers 200 with the recipe. A factor of zero or less is refused with 422. Whoever may change the recipe may do this, nobody else (403), and a recipe that doesn't exist gives 404.

