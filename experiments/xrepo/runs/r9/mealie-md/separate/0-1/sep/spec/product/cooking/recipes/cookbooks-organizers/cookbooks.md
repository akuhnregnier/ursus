# Cookbooks of a household

## Rules

### A new cookbook that the product makes goes to the end

When the product makes a cookbook, its position is one more than the highest position in the household.
The app sorts by position, and with equal ones the order jumps.

### A household has at most 30 cookbooks

A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people.
The app loads them all at every start.
The older call for creating one doesn't check it yet.

### Cookbooks

Saved views of the group's recipes.

#### The group reads a cookbook, only its household changes it

Every member of the group can list and open the cookbooks of all its households and see their recipes.
Only members of the cookbook's household can change, reorder or delete it; for others the answer is 404.
Nobody of another group can read it.

#### A cookbook stores a query filter, not recipes

A cookbook holds no list of recipes: its recipes are whatever matches its query filter when it is read.
What a cookbook selects is expressed only in that filter, not in separate category, tag or tool fields.

Why: A cookbook is a saved search: matching recipes appear without being added by hand, and one filter language covers organizers, foods, labels and dates.
The earlier per-organizer fields are deprecated in favor of it.

#### Cookbook: a named query filter over the group's recipes

A cookbook has a name, slug, description, position, a public flag (off by default) and a query filter.
It belongs to the household that made it, within its group; its slug is unique within the group.

#### Saving a cookbook checks name and filter and sets the slug

Under /api/households/cookbooks a cookbook needs a name that yields a slug and a query filter that works on recipes, or the answer is 422.
The slug follows the name, whatever slug is sent; a taken one gets a number appended.

#### Several cookbooks are updated at once to reorder them

PUT /api/households/cookbooks takes a list of cookbooks and stores each with its position.

#### A cookbook shows the matching recipes of all households

GET /api/recipes?cookbook={id or slug} returns the recipes of every household of the group that match the cookbook's filter; an empty filter matches all.
A queryFilter of the request narrows them further; its category, tag, tool, food and household parameters are ignored.
An unknown cookbook gets 404.

#### Visitors see public cookbooks and only public recipes in them

Under /api/explore/groups/{group} anyone sees a cookbook only if the group is not private, its household is not private and the cookbook is public; otherwise it is 404 or not listed.
Its recipes are limited to public recipes of households that are not private.

#### A cookbook can be downloaded as a PDF

GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook with the group's recipes that match it, also when there are none; images can be left out with include_images=false.

### Writing cookbooks

What the calls that create, change, reorder and delete cookbooks accept, store and announce.

#### A cookbook update replaces all fields

Changing a cookbook with PUT, alone or in a list, replaces it: a field left out goes back to its default, so the description and filter are emptied, position becomes 1 and public off.

#### An update cannot move a cookbook

Group or household ids sent when changing a cookbook do not move it; it stays where it was.

#### Cookbook defaults

A new cookbook needs only a name.
Description and query filter are empty, position is 1 and public is off; public sent as null counts as off.
The position is not checked, negative numbers included.

#### Numbered slugs for equal names

Cookbooks of a group may share a name, also across households: the slugs become soup, soup-1, soup-2 and so on.
After ten with the same slug base (up to -9), the next is refused with 400.

#### A numbered slug survives an update

When a cookbook is updated with its current numbered slug and an unchanged name, the slug is kept.
Sent without a slug, it is worked out from the name again.

#### A failed reorder is partly saved

The cookbooks of a list update are saved one by one.
When a later one is not found (404), the ones before it stay changed.

#### One announcement for a list update

A list update announces the changed cookbooks together, once for each household, with their ids and no message text.
An empty list answers an empty list and announces nothing.

#### Changing and deleting take the id

A cookbook can be opened by id or slug, but is changed and deleted by id only: PUT with a slug fails with 500 and DELETE with a slug with 400.

#### Deleting a cookbook

Deleting a cookbook removes only the cookbook, not its recipes, returns it and announces the deletion with its name.
An id the household does not have gets 404.

### Reading cookbooks and their recipes

What the calls that list and open cookbooks return, and how recipes are narrowed with them or with organizers.

#### Stored filters are not rechecked on reading

A stored filter is checked when a cookbook is saved, not when the cookbook is listed or opened.

Why: Reading does not change the filter, so it must not fail on one stored earlier.

#### What a cookbook carries

A returned cookbook includes the stored filter text, the filter split into its conditions and the id and name of its household.

#### A slug that looks like an id

When a cookbook is opened, a value in the form of a UUID is always looked up as an id, never as a slug.

#### Organizer parameters take ids or slugs

The categories, tags and tools parameters of the recipe list accept ids or slugs, several of each.
Different kinds must all be satisfied.

#### Unknown organizer slugs are ignored

A slug in the categories, tags or tools parameters that the group does not have is dropped.
When none of the given slugs exists, that parameter narrows nothing and all recipes come back.

#### Name of the cookbook PDF

The downloaded PDF of a cookbook is named after its slug.

### Managing cookbooks

The Cookbooks page and its editor, where members create, edit, order and delete their household's cookbooks.

#### The page lists only your household's cookbooks

The Cookbooks page lists the cookbooks of the user's own household in their position order, each with an edit button.

#### A new cookbook exists as soon as Create is pressed

Pressing Create saves a cookbook at once, named after the household, as in 'Family Cookbook 3' (the number is the household's count plus one), and then opens it for editing.
The button is offered to every member.

#### An abandoned new cookbook is removed

Cancelling the create dialog deletes the just-created cookbook.
Leaving the page or closing the tab while it still has no filter also attempts to delete it.

#### What the cookbook editor offers

The editor has a name, a description, the filter builder and a Public Cookbook switch, with a help note that public cookbooks can be shared with people without an account and appear on the group's page.

#### Saving needs a name and a filter

On the Cookbooks page, Save is disabled while the name is blank or the filter is empty or incomplete.
Pressing Enter in the dialog does not submit it.

#### Cancelling an edit on the Cookbooks page discards it

The dialog edits a copy of the cookbook, so closing it without saving leaves the list as it was.

#### Cookbooks are reordered by dragging

Dragging a cookbook by its handle, after a short press on touch screens, saves the new order immediately and renumbers the household's positions from zero.

#### Other households' cookbooks can be hidden

A checkbox on the page, off by default, leaves only the own household's cookbooks in the sidebar.

### Opening cookbooks

The sidebar entries for cookbooks and the page that shows one cookbook with its recipes.

#### Own cookbooks come first in the sidebar

The sidebar lists the own household's cookbooks directly, by position.
Those of each other household are folded under its name, and these groups are ordered alphabetically.

#### Who sees Edit and Download on a cookbook

Members of the group see a button to download the cookbook as a PDF; Edit appears only for members of its household.
Visitors see neither.

#### Preparing a PDF is shown

While the PDF is prepared the button and a notice say so and further clicks are ignored.
The file is named after the cookbook's slug.

#### Saving from the cookbook page reloads it

After saving an edit, a changed name takes the user to the new address; otherwise the page reloads so that the recipes match the new filter.
Save here is disabled only without a filter.

#### Cancelling on the cookbook page leaves typed changes visible

The page's edit dialog works on the shown cookbook itself, so a name or description typed and then cancelled stays on screen until the page is loaded again, without being saved.
