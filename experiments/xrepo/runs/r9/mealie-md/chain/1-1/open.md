# Open questions

## Should setting a rating keep the favourite mark?

Entry: "Rating a recipe" (Stars and hearts) says that whichever of rating and favourite a request leaves out stays as it was.
"Rating by clicking stars" says the same of the mark.

The code now removes the favourite mark when a request leaves it out, for a recipe already rated or marked.
So clicking stars on a favourite recipe in the app takes its heart away.
The commit only says that new and existing entries are now treated the same.

- **Keep the mark** (the entries stand): the code is changed back, and nothing changes for users.
- **Remove the mark** (the code stands): both entries are rewritten, and people lose favourites by rating them or changing a rating.
