**Please decide**
1. Scaling a recipe also rescales other households' planned meals, so their amounts of food stay the same. This needed a new exception to household isolation. Without it, their planned meals silently grow or shrink. Headings: "Groups and households are isolated", "An entry belongs to the household of its user".
2. Recipes that use the scaled one as an ingredient still ask for the same number of batches, so they now get more (or less) food. Heading: "The size of a recipe can be changed for good".

**Also decided, not asked for**
3. A week in the meal plan that is still running is rescaled too. Heading: "A planned meal keeps its amount of food".
4. The factor is capped at 1000. Heading: "A factor is above 0 and at most 1000".
5. Nutrition values stay as they are, and an amount never rounds down to nothing. Heading: "The size of a recipe can be changed for good".
6. Before merging: the review fixes are staged but **not committed**, because commit signing fails (its program `/tmp/code-sign` is missing). Commit them once signing works, or allow an unsigned commit.
