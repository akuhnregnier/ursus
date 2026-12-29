Decisions in the record that the request didn't ask for:
1. Resizing also adjusts planned meals of every household of the group, private ones included, without showing them: an exception to household isolation. (general.md, "Groups and households are isolated" and "A planned meal keeps its amount of food"; meal-plan.md, entry ownership)
2. Recipes that use the resized one as an ingredient keep their number of times, so they now contain more or less of it; their planned meals aren't adjusted. (recipes.md, "The size of a recipe can be changed for good")
3. A week already running counts as not past, so its planned scale is adjusted. ("A planned meal keeps its amount of food")
4. The factor is at most 1000. (recipes.md, "A factor is above 0 and at most 1000")
5. A change that would alter no amount, serving or yield (factor 1, say) answers 409, not 200. (same heading)
6. Nutrition values stay as they are, and an amount never rounds down to nothing. ("The size of a recipe can be changed for good")

To decide: whether 1 and 2 are what you want. Nothing else is open.
