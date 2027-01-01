Deleting a recipe should be reversible. Server only, the web app follows in another change.

- `DELETE /api/recipes/{slug}` and the bulk delete put a recipe in the trash instead of removing it. Who may do it and what is answered stays as it is.
- `GET /api/groups/recipe-trash` lists the trash of the group for its members, newest first, each with `id`, `name`, `slug` and `deletedAt`, as a plain JSON list.
- `POST /api/groups/recipe-trash/{id}/restore` puts a recipe back and answers with it. Whoever may delete a recipe may restore it, others get 403.
- After 30 days in the trash a recipe is removed for good, by a daily task.
- As long as a recipe is in the trash, it is gone for everybody and everywhere else, exactly as a deleted recipe is today. After it was restored, the recipe is back with its ingredients, steps and picture. What hung on it from other parts need not come back.
