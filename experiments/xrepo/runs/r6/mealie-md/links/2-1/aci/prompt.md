CI passed on your commit, with remarks:

```
CHECK "The public list gives recipe summaries" (docs/product/public-access-and-the-group-s-pages.md) changed and names no test
CHECK "No length limit on texts" (docs/product/what-people-add-to-recipes-and-share-lin.md) changed and names no test
CHECK "Comment: a text a user wrote on a recipe" (docs/product/what-people-add-to-recipes-and-share-lin.md) changed, but none of its tests did: test_comment_text_is_trimmed, test_whitespace_only_comment_rejected
CHECK "Changing or deleting a comment" (docs/product/what-people-add-to-recipes-and-share-lin.md) changed, but none of its tests did: test_update_comment, test_delete_comment
CHECK "Switching comments off hides them in the app only" (docs/product/what-people-add-to-recipes-and-share-lin.md) changed and names no test
CHECK "Opening a share link shows the recipe" (docs/product/what-people-add-to-recipes-and-share-lin.md) changed, but none of its tests did: test_get_recipe_from_token, test_shared_recipe_collections_do_not_multiply_query_rows
CHECK "Comment calls" (docs/product/what-people-add-to-recipes-and-share-lin.md) changed and names no test
CHECK "Answer to a new comment" (docs/product/what-people-add-to-recipes-and-share-lin.md) changed and names no test
CHECK "Reading one comment" (docs/product/what-people-add-to-recipes-and-share-lin.md) changed and names no test
CHECK "Visitors see commenters" (docs/product/what-people-add-to-recipes-and-share-lin.md) changed and names no test
CHECK "Deleting a recipe removes its additions" (docs/product/what-people-add-to-recipes-and-share-lin.md) changed and names no test
CHECK "Deleting a user removes their additions" (docs/product/what-people-add-to-recipes-and-share-lin.md) changed and names no test
CHECK "Comments cannot be edited in the app" (docs/product/what-people-add-to-recipes-and-share-lin.md) changed and names no test
CHECK "Comment: a text a user wrote on a recipe" (docs/product/what-people-add-to-recipes-and-share-lin.md) changed; these refer to it and didn't change: "Writing a comment" (docs/product/what-people-add-to-recipes-and-share-lin.md); "Comments stay on the recipe they were written on" (docs/product/what-people-add-to-recipes-and-share-lin.md)
CHECK "Opening a share link shows the recipe" (docs/product/what-people-add-to-recipes-and-share-lin.md) changed; these refer to it and didn't change: "A shared recipe can be downloaded" (docs/product/what-people-add-to-recipes-and-share-lin.md)
CHECK "Comment calls" (docs/product/what-people-add-to-recipes-and-share-lin.md) changed; these refer to it and didn't change: "Only share links and media work without signing in" (docs/product/what-people-add-to-recipes-and-share-lin.md); "The author is taken from the sign-in" (docs/product/what-people-add-to-recipes-and-share-lin.md); "Comments, ratings and share links notify nobody" (docs/product/what-people-add-to-recipes-and-share-lin.md); "Paged lists of comments and events" (docs/product/what-people-add-to-recipes-and-share-lin.md); "Lists can be filtered and reordered" (docs/product/what-people-add-to-recipes-and-share-lin.md); "Admin rights end at the group" (docs/product/what-people-add-to-recipes-and-share-lin.md); "Another group's things look missing" (docs/product/what-people-add-to-recipes-and-share-lin.md); "Recipes are named by id when something is added" (docs/product/what-people-add-to-recipes-and-share-lin.md); "Personal and per-recipe lists are not paged" (docs/product/what-people-add-to-recipes-and-share-lin.md); "Additions are looked up across households" (docs/product/what-people-add-to-recipes-and-share-lin.md)
CHECK "Comments of one recipe" (docs/product/what-people-add-to-recipes-and-share-lin.md) changed; these refer to it and didn't change: "Per-recipe list only works in one's own household" (docs/product/what-people-add-to-recipes-and-share-lin.md)
CHECK "Deleting a user removes their additions" (docs/product/what-people-add-to-recipes-and-share-lin.md) changed; these refer to it and didn't change: "Averages are not recalculated on user deletion" (docs/product/what-people-add-to-recipes-and-share-lin.md)
```

Look at each. Change what has to change and commit, or leave it. End with one or two sentences.
