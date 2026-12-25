# Public access and the group's pages

What can be reached without signing in (the public explore pages, shared recipes, link previews and media files), and what a member reads and sets about their own group. The calendar feed belongs to the meal plan.

## What a visitor may not see looks as if it did not exist

Whatever is asked for without the right to see it is answered like something that does not exist: not found, never forbidden.

Applies to: Explore a public group, Shared recipes and link previews.

## Recipe text in a link preview stays text

Whatever a recipe contributes to the page that the server sends is escaped: it adds no element, script or attribute, and reads back unchanged.

Applies to: Shared recipes and link previews.

## Nothing becomes public by itself

Something new starts not public, also when it is made from something public. Only a person makes it public, by changing it afterwards.

Applies to: Cookbooks and organizers, Recipes, Shopping lists.

## What people write to each other stays behind the sign-in

What members write to each other never appears in what can be read without signing in: the public pages, share links, link previews. Comments that stand directly under a recipe are the one exception, they are meant for its readers.

Applies to: What people add to recipes, and share links, Households.

## Public pages say nothing about what is missing

On every public page that is added, there is no difference between something that doesn't exist and something that isn't public.

## Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data. They are never added to the query filter text of the request, and no filter a visitor sends widens what is listed.

Applies to: Explore a public group.

## Organizers, foods and labels are public with their group

Categories, tags, tools, foods and labels belong to the group, not to a household: in a public group visitors see all of them, whatever the privacy of households and recipes.

Applies to: Visitors list and read organizers, foods and labels.

## A share link opens its recipe whatever the privacy settings

Whoever holds a share link that has not expired reads that one recipe without signing in, also if the recipe is not public or its group is private.

Applies to: Shared recipes and link previews.

## Public visibility: what an anonymous visitor may see

A group, a household and a cookbook each carry their own privacy setting, a recipe a public setting. Nothing of a private group is publicly visible. In a group that is not private, a household is visible if it is not private; a recipe if it is set public and the household of its user is not private; a cookbook if it is set public and its household is not private.

## Explore a public group

Read-only addresses under /api/explore/groups/{group} that need no sign-in.

### A private or unknown group cannot be explored

Every explore address takes the group by slug or id. For a group that is private or does not exist the answer is 404.

Follows: Public visibility: what an anonymous visitor may see.

### Visitors see the public households

A visitor lists the households of a public group that are not private, and reads one by its slug. A private household is not listed and answers 404.

Follows: Public visibility: what an anonymous visitor may see.

### Visitors see the public recipes of all public households

A visitor lists, searches and filters the publicly visible recipes of all households of the group together, and reads one by its slug. Any other recipe is left out of lists and answers 404.

Follows: Public visibility: what an anonymous visitor may see.

### Suggestions for visitors use only public recipes

A visitor who names foods and tools gets recipe suggestions from the publicly visible recipes only.

Follows: Public visibility: what an anonymous visitor may see.

Builds on: Visitors see the public recipes of all public households.

### Visitors cannot sort or filter by when a recipe was last made

A public recipe list or suggestion whose own sort or filter uses lastMade answers 400, since it is a household's knowledge. A public cookbook whose filter uses it still works, judged by the cookbook's household.

Builds on: Visitors see the public recipes of all public households.

### Visitors see the public cookbooks

A visitor lists the publicly visible cookbooks of the group and reads one by id or slug. Any other cookbook answers 404.

Follows: Public visibility: what an anonymous visitor may see.

### A public cookbook shows visitors only public recipes

Asked for the recipes of a publicly visible cookbook, a visitor gets the recipes that match the cookbook's filter and are publicly visible, from any household of the group. A cookbook that is not publicly visible answers 404.

Follows: Public visibility: what an anonymous visitor may see.

Builds on: Visitors see the public cookbooks, Visitors see the public recipes of all public households.

### Visitors list and read organizers, foods and labels

A visitor lists and searches the categories, tags, tools, foods and labels of a public group and reads one by id. Those of another group are neither listed nor found.

## Shared recipes and link previews

Share links that open one recipe without signing in, and the metadata that recipe pages carry for link previews.

### A share link returns its recipe until it expires

GET /api/recipes/shared/{token} returns the recipe without signing in. A token lasts 30 days unless it was made with another expiry. An unknown token answers 404; so does an expired one, which is then deleted.

### A shared recipe can be downloaded as a ZIP

GET /api/recipes/shared/{token}/zip returns, without signing in, a ZIP with the recipe as JSON and its original image if it has one.

Builds on: A share link returns its recipe until it expires.

### A recipe page carries preview and schema.org metadata

A recipe page that the server fills carries Open Graph and Twitter tags with the recipe's title, description, image and address, and the recipe as schema.org JSON-LD with ISO 8601 durations. A recipe without an image shows the product's icon.

### A recipe's address previews it only if it is public

Without a signed-in member of the group, /g/{group}/r/{recipe} carries the recipe's metadata only if the recipe is publicly visible; otherwise the app page comes with status 404 and nothing of the recipe.

Follows: Public visibility: what an anonymous visitor may see.

Builds on: A recipe page carries preview and schema.org metadata.

### Signed-in members get the metadata of any recipe of their group

For a signed-in member of the group, /g/{group}/r/{recipe} carries the metadata of any recipe of that group, whether it is publicly visible or not.

Builds on: A recipe page carries preview and schema.org metadata.

### A share link's page previews the shared recipe

/g/{group}/shared/r/{token} carries the metadata of the shared recipe without signing in. An unknown or expired token gives the app page with status 404 and nothing of the recipe.

Builds on: A recipe page carries preview and schema.org metadata, A share link returns its recipe until it expires.

## Media files

Recipe images, recipe assets and user images, served under /api/media.

### Recipe and timeline images need no sign-in

The images of a recipe and of its timeline events, in original and reduced sizes, are served to whoever knows the address, whatever the privacy settings of group, household and recipe. A missing image answers 404.

### Recipe assets are served as downloads, without sign-in

A recipe asset is served to whoever knows its address, whatever the privacy settings, always as a download with content sniffing off, so that an upload never runs as a page of Mealie. A name that leads outside the recipe's assets answers 400, a missing file 404.

### User images need no sign-in

A user's image is served to whoever knows the address. A name that leads outside that user's folder answers 400, a missing file 404.

## The group's own pages

What a signed-in member reads and sets about their own group under /api/groups: the group itself, its members and households, its preferences and its storage.

### A member reads their own group

GET /api/groups/self returns the signed-in user's group with its preferences.

### Members see who else is in the group

Every signed-in user lists the users of their group, of all its households, and reads one by id or username. Only ids, username and full name are given. Anyone else is not found.

### Members see the households of their group

Every signed-in user lists the households of their group, private ones included, and reads one by slug. Households of other groups are not among them.

### Group preferences: read by members, changed by group managers

Every member reads the group's preferences: whether the group is private and whether announcements show. Only a user who may manage the group changes them; others get 403. A change replaces both, and one that is left out becomes on, so an omitted privacy setting makes the group private.

Builds on: Public visibility: what an anonymous visitor may see.

### Members see how much storage the group's recipes use

GET /api/groups/storage gives the size of the stored files of all recipes of the group, of every household, against a total of 500 MB. The total is only reported: the endpoint limits nothing.
