# Visitors in the web app

## Rules

### Last made is not offered as a sort to visitors

For visitors the sort menus have no Last made entry.
A remembered choice of sorting by last made is replaced by sorting by creation date while they browse.

### Member pages send visitors to sign in and back

Opening a page that needs an account while signed out leads to the login page, which after signing in returns to the address that was asked for.

### Viewing choices are remembered in the browser

Sort order, the compact card view and the last recipe search are stored in the browser, not in the account, so they also apply to visitors and do not follow a user to another device.

### Organizing pages of a group are for its members

The category, tag and tool pages, the cookbook list, the timeline and the create-recipe pages under /g/{group} need a sign-in, and a member of another group who opens them is sent to the start page.

### More recipes load on scrolling

Recipe lists first load up to 64 recipes and then 32 more each time the end is reached.
Coming back to a list restores the scroll position.

### Recipes without a total time sort last

When sorted by total time, recipes that have none come at the end in either direction.

### Random opens one of the listed recipes

The Random button above a recipe list opens one recipe picked from those matching the current search and filters.
It is disabled while the list is empty.

### An unexplorable group leads to the login page

If the public recipe list answers 404, as for a private or unknown group, the web app goes to the login page instead of showing an empty list.

### Visitors filter with the group's public lists

The choices in a visitor's filters for categories, tags, tools, foods, labels and households come from the public lists, so private households are not among them.

### What a visitor cannot use is left out

Controls that need membership, such as Create, favorite, edit and the card menus, are not shown to visitors at all instead of being shown disabled.
The star rating is the exception: it stays visible but cannot be changed.

Why: A recipe card's menu would hold no items for someone who is not signed in, so it is hidden.

### The web app shows visitors no members

Visitors get no recipe owner on a recipe page and no filters by owner or by who favorited a recipe.

Why: Users are private: group members are not visible outside the group, so there is no public list of them to show or filter by.

### Finding the way in the web app

The start page, header and sidebar adapt to who is looking: a visitor without an account gets a reduced app around a group's public recipes, a member of the group gets the full one.

#### The start page takes visitors to the default group

A signed-out visitor at / is sent to the recipe page of the installation's default group if that group is public, and to the login page otherwise.

#### The start page takes members to their chosen place

A signed-in user at / is sent to the default activity remembered in this browser, else to their group's recipes.
An administrator on a first start of a non-demo installation is sent to the setup instead.

#### A visitor's sidebar has recipes, finder and cookbooks

For a visitor the sidebar links only to the recipes, the recipe finder and the public cookbooks.
Meal planner, shopping lists, timeline, organizers and the Create button are absent.

#### Visitors can still choose language and theme

The sidebar's Settings menu offers language and light or dark mode to everyone.
User settings appear only when signed in, data management only with the permission to organize, admin settings only for administrators.

#### The header offers Login or Logout

The header shows Login to visitors and Logout to signed-in users, except on a share link's page; its logo and title lead to the recipe page of the group in the address, else of the user's group.

#### The slash key opens the search

The header has a search box that opens a search dialog, also by pressing / while no text field is focused.
On small screens the box is an icon.

#### Cookbooks in the sidebar are grouped by household

The user's own household's cookbooks stand directly in the sidebar, those of other households in a folder per household, folders in alphabetical order and cookbooks by their position.
A visitor, having no household, sees every cookbook in a household folder.

#### Members can hide other households' cookbooks

A signed-in user who chose to hide other households' cookbooks sees only their own household's in the sidebar.
The choice does nothing for visitors.

### A group's recipe page

The page at /g/{group} lists the group's recipes with a search field, filter chips, a sort menu and a reset button.
Visitors and members use the same page.

#### The recipe search applies as one types

Search text, filters and sort choices on the recipe page apply by themselves after a pause of half a second.

#### Search and filters are part of the address

The search text and the filters are written into the page's address, so it can be bookmarked or passed on.
The sort order is not part of it.

#### The last search comes back

Opening the recipe page without anything after the address restores the search text and filters used last in this browser.

#### Old filter addresses still work

Addresses with the older separate parameters for categories, tags, tools, foods and households, including their require-all switches, are turned into the current filter form when opened.

#### Newest recipes first by default

The recipe page sorts by creation date, newest first, until something else is chosen.
It offers name, created, last made (members only), rating, total time, updated and random; the direction is switched separately and kept when the field changes.

#### Reset clears search, filters and sort

The Reset button empties the search and the filters and returns the sort to newest first.

#### Clicking a tag on a card filters by it

Clicking an organizer on a recipe card sets it as the filter for its kind, replacing an earlier choice of that kind.
If the current filter is an advanced one, the clicked organizer replaces the whole filter.

#### Visitors are still offered a Last made filter

The filter chip menu leaves out owner and favorites for visitors but not Last made, although the public listing refuses to filter by it.

#### A compact card view can be switched on

On larger screens a menu toggles between large and compact recipe cards, and the choice is remembered.
Small screens always show compact cards.

#### Favorites are the recipe page with a filter

The Favorite Recipes link in the sidebar, shown in one's own group, opens the recipe page filtered to what the user favorited.
The former favorites address of a user redirects there and needs a sign-in.

### Reading a recipe as a visitor

The recipe page at /g/{group}/r/{recipe} works for people without an account, with the controls for changing things taken away.

#### A recipe a visitor may not see leads to the group page

If the public recipe cannot be loaded, the visitor is sent to the group's recipe page without a message, with the recipe's address kept as a redirect.
If the group cannot be explored either, this leads on to the login page, which returns to the recipe after signing in.

#### A visitor's recipe menu only prints

On a recipe page a visitor has no favorite, timeline or edit buttons, and the menu offers only Print and Print preferences: no download, PDF, duplicate, meal plan, shopping list or share.

#### Visitors see neither owner nor last made

The head of a recipe page shows visitors the description, yield and times, but not who owns the recipe and not when it was last made.

#### Edit and parse links do nothing for visitors

An address asking to open a recipe in edit or ingredient-parsing mode is honoured only in one's own group.
A scale given in the address applies to anyone, if it is a positive number.

#### Visitors read comments but cannot write

A visitor sees a recipe's comments without a box to write one.
Comments are hidden for them when the recipe has comments disabled.

#### The household comment switch follows the viewer

The household preference that disables recipe comments is read from the viewer's own household, not the recipe's, so it never hides comments from a visitor without an account.

### Public cookbooks and the recipe finder

Besides the recipe list, visitors can open a public cookbook and use the recipe finder and the header search of a public group.

#### A public cookbook page is read-only for visitors

It shows the cookbook's name, description and recipes, with no button to edit it or to download it as PDF.

#### Cookbook buttons depend on group and household

Any member of the group can download a cookbook as PDF, with a message that it is being prepared; the Edit button is shown only to users of the cookbook's household.

#### Cookbook recipes follow the shared sort choice

A cookbook's recipes are sorted with a Sort menu whose choice is remembered in the browser.
Picking a new field starts with names A to Z, shortest total time, or highest and newest first for the others; picking it again reverses it.

#### The search dialog searches public recipes for visitors

The header's search dialog looks up recipes half a second after typing stops and shows at most 20; outside one's own group it searches only the public ones.
Closing it clears the search.

#### The finder has no on-hand options for visitors

Visitors of the recipe finder pick from the group's public foods and tools; the options to include what is on hand are hidden and switched off for them, while the substitution option stays.
