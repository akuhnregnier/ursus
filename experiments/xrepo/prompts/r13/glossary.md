# Glossary

## Terms

### Addition

Something a member adds to a recipe of the group: a comment, timeline event, rating, favourite mark or share link. In the code: `RecipeCommentOut`, `RecipeTimelineEventOut`, `UserRatingOut`, `RecipeShareToken`.

### Timeline event

An entry in the history of a recipe. In the code: `recipe_timeline_events`, `eventType`, `subject`.

### Average

The rating that a recipe shows, made from the ratings of all. In the code: `rating` of a recipe; that of a user is `users_to_recipes.rating`.

### Entry

A meal planned for a day or a week. In the code: `GroupMealPlan`, `mealplans`, `entryType`.

### Share link

An address that shows a recipe without signing in. In the code: `recipe_share_tokens`, `shared_recipes`, `shared_token_id`.

### E-mail address

What an account is found by besides its username. In the code: `email`.

### Hand over

To give a recipe another owner. In the code: `userId` of a recipe, `_reassign_recipes`.

### On hand

Foods and tools that a household always has. In the code: `households_with_ingredient_food`, `households_with_tool`.

### Recipe record

What a list or an item notes about the recipe it came from. In the code: `recipe_references`, `recipe_quantity`, `recipe_scale`.

### Organizer

A category, tag or tool. In the code: `recipe_category`, `tags`, `tools`.
