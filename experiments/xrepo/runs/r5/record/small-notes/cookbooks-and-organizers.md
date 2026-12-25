# Cookbooks and organizers

Categories, tags and tools sort a group's recipes; cookbooks are saved views of them. Both rest on the query filter, the language that lists are filtered with.

## A visitor's query filter cannot widen what is public

What limits anonymous visitors to public data is applied apart from the queryFilter they send, never as part of that string: no quotes, brackets or operators in it reach anything that is not public.

## A new cookbook that the product makes goes to the end

When the product makes a cookbook, its position is one more than the highest position in the household. The app sorts by position, and with equal ones the order jumps.

## A household has at most 30 cookbooks

A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people. The app loads them all at every start. The older call for creating one doesn't check it yet.

## Organizers belong to the group

Categories, tags and tools belong to the whole group. Only whether a tool is on hand differs from household to household.

## Categories, tags and tools

Keeping the organizers of a group and putting them on recipes.

### Managing organizers needs the organize permission

Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403. Reading them does not. Cookbooks do not need this permission.

Applies to: Categories, tags and tools.

### Organizer: a category, tag or tool of a group

A category, tag or tool belongs to one group, has a name and a slug made from it, and can be on any number of the group's recipes. The slug is unique within the group for its kind; other groups may use the same names. A tool also lists the households that own it.

### Creating and renaming an organizer

Under /api/organizers/categories, tags and tools a name creates an organizer with a slug made from it, answering 201. A name whose slug the group already has for that kind gets 409. Renaming changes the slug with the name.

Follows: Organizer: a category, tag or tool of a group.

### Looking up organizers and their recipes

The lists of categories, tags and tools are paged, searchable by name and give each entry its number of recipes. /empty lists those on no recipe. /slug/{slug} answers with the organizer and its recipes, from all households of the group.

Follows: Organizer: a category, tag or tool of a group.

### Deleting an organizer keeps the recipes

Deleting a category, tag or tool takes it off every recipe; the recipes stay.

Follows: Organizer: a category, tag or tool of a group.

### Merging one organizer into another

POST .../merge with fromId and toId puts every recipe of the first on the second, once, and deletes the first. The same id twice gets 400, an id the group does not have 404. Saved query filters that name the deleted one are not rewritten.

Follows: Organizer: a category, tag or tool of a group.

### Saving a recipe finds or creates its organizers in the group

When a recipe is saved, an organizer given by an id of the group is used. Otherwise it is found by name ignoring case, then by slug, within the group, and created if neither matches. An id or entry of another group is never attached.

Follows: Organizer: a category, tag or tool of a group.

### Import matches organizer names closely before creating them

When the AI-assisted import names categories, tags or tools, each is matched against the group's existing ones, allowing only very close variants; a near miss such as Vegan for Vegetarian is not a match. Unmatched names are created only when that was requested, and are otherwise dropped.

Follows: Organizer: a category, tag or tool of a group.

### A tool records which households own it

householdsWithTool of a tool holds the slugs of the group's households that own it. Writing a tool replaces that list, so leaving it out empties it; slugs that are no household of the group are ignored.

Follows: Organizer: a category, tag or tool of a group.

### Visitors can read the organizers of a public group

Under /api/explore/groups/{group}/organizers anyone can list and open the categories, tags and tools of a group that is not private, whether or not a public recipe uses them. For a private group the answer is 404.

Follows: Organizer: a category, tag or tool of a group.

## Cookbooks

Saved views of the group's recipes.

Builds on: Query filters.

### The group reads a cookbook, only its household changes it

Every member of the group can list and open the cookbooks of all its households and see their recipes. Only members of the cookbook's household can change, reorder or delete it; for others the answer is 404. Nobody of another group can read it.

Applies to: Cookbooks.

### A cookbook stores a query filter, not recipes

A cookbook holds no list of recipes: its recipes are whatever matches its query filter when it is read. What a cookbook selects is expressed only in that filter, not in separate category, tag or tool fields.

Applies to: Cookbooks.

### Cookbook: a named query filter over the group's recipes

A cookbook has a name, slug, description, position, a public flag (off by default) and a query filter. It belongs to the household that made it, within its group; its slug is unique within the group.

### Saving a cookbook checks name and filter and sets the slug

Under /api/households/cookbooks a cookbook needs a name that yields a slug and a query filter that works on recipes, or the answer is 422. The slug follows the name, whatever slug is sent; a taken one gets a number appended.

Follows: Cookbook: a named query filter over the group's recipes.

### Several cookbooks are updated at once to reorder them

PUT /api/households/cookbooks takes a list of cookbooks and stores each with its position.

Follows: Cookbook: a named query filter over the group's recipes.

### A cookbook shows the matching recipes of all households

GET /api/recipes?cookbook={id or slug} returns the recipes of every household of the group that match the cookbook's filter; an empty filter matches all. A queryFilter of the request narrows them further; its category, tag, tool, food and household parameters are ignored. An unknown cookbook gets 404.

Follows: Cookbook: a named query filter over the group's recipes.

Builds on: Conditions on related entries count each record once.

### Visitors see public cookbooks and only public recipes in them

Under /api/explore/groups/{group} anyone sees a cookbook only if the group is not private, its household is not private and the cookbook is public; otherwise it is 404 or not listed. Its recipes are limited to public recipes of households that are not private.

Follows: Cookbook: a named query filter over the group's recipes.

### A cookbook can be downloaded as a PDF

GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook with the group's recipes that match it, also when there are none; images can be left out with include_images=false.

Follows: Cookbook: a named query filter over the group's recipes.

## Query filters

The queryFilter that list requests accept and that cookbooks store.

### Only fields declared filterable can be filtered or sorted on

A query filter or orderBy reaches only fields that are declared filterable, also through relations. Every field, including any added later, is closed until declared; secrets such as passwords, e-mail addresses and tokens of users are never declared. A request naming another field gets 400.

Applies to: the whole product.

### Query filter: conditions joined by AND, OR and parentheses

A query filter is a string of conditions 'field operator value', joined by AND and OR and grouped by parentheses. A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case. Operators: =, <>, >, <, >=, <=, IS, IS NOT, IN, NOT IN, CONTAINS ALL, LIKE, NOT LIKE; the list operators take [a, b]. Quoted values may contain commas, brackets, parentheses and keywords.

### How filter values are compared

Text is compared ignoring case. NULL is matched with IS and IS NOT. Dates and booleans are read from their text. $NOW stands for the current time, optionally shifted by a whole number of y, m, d, H, M or S, as in $NOW-30d.

Follows: Query filter: conditions joined by AND, OR and parentheses.

### Conditions on related entries count each record once

On a relation such as tags, IN matches a record with any of the values, NOT IN one with none of them and CONTAINS ALL one with each of them. Each condition may be met by a different entry. A record appears once, so pages are full and totals right.

Follows: Query filter: conditions joined by AND, OR and parentheses.

### A broken filter is refused, not ignored

A list request whose queryFilter cannot be applied (unbalanced parentheses, unknown field, value unfit for the field, LIKE on a non-text field) gets 400. A cookbook whose stored filter cannot be read is still returned, with an empty parsed queryFilter.

Follows: Query filter: conditions joined by AND, OR and parentheses.

### lastMade and rating in recipe filters depend on who asks

For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the recipe's. An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.

Follows: Query filter: conditions joined by AND, OR and parentheses.

## Changes to categories, tags and cookbooks are announced

Creating, changing and deleting a category, tag or cookbook publishes an event to subscribers. Tools and merges publish none.
