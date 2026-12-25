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

## Public lists come in pages of at most 100

Every public listing added from now on returns at most 100 entries per page; perPage above 100 or -1 is refused with 422. A single crawler that asks for everything at once slows the server for the whole family.

## New public pages stay out of search engines

Every page or answer without sign-in that is added from now on sends the header X-Robots-Tag: noindex. Families who opened their recipes to friends did not expect to find them in a search engine.

## Making something private works at once

An answer without sign-in that is added from now on and depends on a privacy or public setting sends Cache-Control: no-cache. People switched something to private and others still saw the stored copy.

## Link previews load nothing from elsewhere

A link preview added from now on takes its image from the installation's own address, the product's icon included when there is no picture. Outside addresses break on home networks and tell a stranger who was sharing what.

## A group preference that is left out stays

A group preference added from now on keeps its stored value when a change leaves it out. An older app that did not know a setting silently reset it.

## Storage figures come as bytes and as text

Every storage figure added to the group's pages has an integer field ending in Bytes and a readable one ending in Str, like usedStorageBytes and usedStorageStr. A readable text alone cannot be added up or compared.

## A secret link does not travel on

Every new page or answer opened by a secret token without sign-in sends Referrer-Policy: no-referrer. Otherwise a click on a source address hands the token to that other site.

Applies to: What people add to recipes, and share links.

## A replaced picture gets a new address

Wherever the product hands out the address of an image from now on, the address carries a version that changes when the image is replaced. People uploaded a new profile picture and kept seeing the old one.

Applies to: Users and signing in.

## Visitors count only what they can open

A number of recipes shown to visitors, for example beside a category, tag or cookbook, counts only publicly visible recipes. A category that promised 40 recipes and showed 3 looked broken.

Applies to: Cookbooks and organizers.

## Opening up says how much becomes visible

A new control that makes a group or household public first shows the number of recipes that anyone will then be able to read, and changes nothing until the person confirms. People flipped the switch without knowing how much it opened.

Applies to: Recipes.

## Addresses that leave the app use BASE_URL

Every absolute address that the product puts into a page, preview, mail, file or notification from now on starts with the configured BASE_URL, never with the request's Host header. Links behind a reverse proxy pointed to an internal name nobody could open.

Applies to: the whole product.

## Uploaded photos lose their hidden data

Every new way of storing an uploaded photo removes its EXIF data, the GPS position included, after applying the orientation. Pictures that are served without sign-in would otherwise tell where the family lives.

Applies to: Recipes, What people add to recipes, and share links, Users and signing in.

## An update changes nobody's setting

A setting added from now on starts, for existing groups, households and users, at the value that behaves as before the update. People dislike finding that an update changed what their installation does.

Applies to: the whole product.

## Lists by name ignore case and accents

A new list that is ordered by name ignores upper and lower case and accents, so that apple, Éclair and Zucchini come in this order. Entries at the very end because of a small letter or an accent were taken for missing.

Applies to: Recipes, Cookbooks and organizers, Foods, units and labels, Households.

## Outside one's own group a signed-in user is a visitor

On pages addressed by a group, a signed-in user of another group is treated like a visitor: the lists hold public data only, and Create, favorite, edit and the card menus are absent. Pages without a group in their address count every signed-in user as being in their own group.

Applies to: Finding the way in the web app, A group's recipe page, Reading a recipe as a visitor, Public cookbooks and the recipe finder.

## Last made is not offered as a sort to visitors

For visitors the sort menus have no Last made entry. A remembered choice of sorting by last made is replaced by sorting by creation date while they browse.

Applies to: A group's recipe page, Public cookbooks and the recipe finder.

## Member pages send visitors to sign in and back

Opening a page that needs an account while signed out leads to the login page, which after signing in returns to the address that was asked for.

Applies to: Finding the way in the web app, Group settings in the web app.

## Viewing choices are remembered in the browser

Sort order, the compact card view and the last recipe search are stored in the browser, not in the account, so they also apply to visitors and do not follow a user to another device.

Applies to: A group's recipe page, Public cookbooks and the recipe finder.

## Organizing pages of a group are for its members

The category, tag and tool pages, the cookbook list, the timeline and the create-recipe pages under /g/{group} need a sign-in, and a member of another group who opens them is sent to the start page.

Applies to: Finding the way in the web app, Public cookbooks and the recipe finder.

## More recipes load on scrolling

Recipe lists first load up to 64 recipes and then 32 more each time the end is reached. Coming back to a list restores the scroll position.

Applies to: A group's recipe page, Public cookbooks and the recipe finder.

## Recipes without a total time sort last

When sorted by total time, recipes that have none come at the end in either direction.

Applies to: A group's recipe page, Public cookbooks and the recipe finder.

## Random opens one of the listed recipes

The Random button above a recipe list opens one recipe picked from those matching the current search and filters. It is disabled while the list is empty.

Applies to: A group's recipe page, Public cookbooks and the recipe finder.

## An unexplorable group leads to the login page

If the public recipe list answers 404, as for a private or unknown group, the web app goes to the login page instead of showing an empty list.

Applies to: A group's recipe page, Public cookbooks and the recipe finder, Reading a recipe as a visitor.

## Visitors filter with the group's public lists

The choices in a visitor's filters for categories, tags, tools, foods, labels and households come from the public lists, so private households are not among them.

Applies to: A group's recipe page, Public cookbooks and the recipe finder.

## Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data. They are never added to the query filter text of the request, and no filter a visitor sends widens what is listed.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.

Applies to: Explore a public group.

## Organizers, foods and labels are public with their group

Categories, tags, tools, foods and labels belong to the group, not to a household: in a public group visitors see all of them, whatever the privacy of households and recipes.

Why: They are shared by all households of a group, so household privacy does not apply to them.

Applies to: Visitors list and read organizers, foods and labels.

## A share link opens its recipe whatever the privacy settings

Whoever holds a share link that has not expired reads that one recipe without signing in, also if the recipe is not public or its group is private.

Why: A member makes the link on purpose for one recipe; the link itself is the permission, and it runs out.

Applies to: Shared recipes and link previews.

## What a visitor cannot use is left out

Controls that need membership, such as Create, favorite, edit and the card menus, are not shown to visitors at all instead of being shown disabled. The star rating is the exception: it stays visible but cannot be changed.

Why: A recipe card's menu would hold no items for someone who is not signed in, so it is hidden.

Applies to: Finding the way in the web app, A group's recipe page, Reading a recipe as a visitor, Public cookbooks and the recipe finder.

## The web app shows visitors no members

Visitors get no recipe owner on a recipe page and no filters by owner or by who favorited a recipe.

Why: Users are private: group members are not visible outside the group, so there is no public list of them to show or filter by.

Applies to: A group's recipe page, Reading a recipe as a visitor, Public cookbooks and the recipe finder.

## A public recipe is shared by its own address

If the group and the recipe's own household are not private and the recipe is public, Share passes its address to the device's share sheet, or copies it and says whether that worked. No share link is made.

Why: The check mirrors what the server requires to serve a recipe to someone without an account, so only then does the plain address work for anyone.

Applies to: Sharing a recipe from the web app.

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

## Paging, ordering and searching public lists

The lists under /api/explore take paging, ordering, filtering and search parameters, and their entries can be read one at a time.

### Lists are paged with page and perPage

Public and group self-service lists give page 1 with 50 entries unless asked otherwise, together with the total number of entries and pages. perPage=-1 returns everything, page=-1 the last page, and a page below 1 counts as 1. There is no upper bound on perPage.

Applies to: Paging, ordering and searching public lists, Filtering the public recipe list, A member's calls about their group.

### Lists are newest first by default

Without orderBy and without a search, a list is ordered by creation time, newest first. This also holds for public cookbooks, which are not listed by their position unless that order is asked for.

Applies to: Paging, ordering and searching public lists, Filtering the public recipe list, A member's calls about their group.

### Search relevance outranks the requested order

With a search, results are ordered by how well they match, and an orderBy only decides between equally ranked ones.

Applies to: Paging, ordering and searching public lists, Filtering the public recipe list.

### A search matches any of its words

A search is split at spaces and punctuation and an entry matching any one word is found; words in quotes stay together as one phrase. On PostgreSQL an unquoted search matches near spellings instead, and a quoted one does not.

Applies to: Paging, ordering and searching public lists, Filtering the public recipe list.

### Organizers, foods and labels are read by id only

A single public category, tag, tool, food or label is addressed by its id; anything that is not a UUID, a slug included, answers 422.

Applies to: Paging, ordering and searching public lists.

### Groups, households and cookbooks take slug or id

The group in an explore address, a household read by a visitor or a member, and a public cookbook can each be named by slug or by id.

Applies to: Paging, ordering and searching public lists, Filtering the public recipe list, A member's calls about their group.

### Explore answers members like visitors

The explore addresses do not look at who is signed in: a member of the group gets exactly what a visitor gets, and nothing at all from a private group.

Why: The explore addresses are the public view; members read their group through the signed-in addresses.

Applies to: Paging, ordering and searching public lists, Filtering the public recipe list, Recipe suggestions for visitors.

### Several order fields can be given

orderBy takes a comma-separated list, and each field may carry its own direction as field:asc or field:desc; the others take orderDirection, which is descending by default. An unknown or unsortable field answers 400.

### A random order without a seed is refused

On the explore lists, orderBy=random without paginationSeed answers 422. The same seed gives the same order, so pages of one random order do not overlap.

### What the public searches look at

The public search of categories, tags, tools and labels looks in the name only. The search of foods looks in name and plural name and ignores accents.

Builds on: A search matches any of its words.

### Searching public cookbooks fails

The public cookbook list accepts a search parameter, but cookbooks have no searchable field: a non-empty search ends in a server error instead of a result.

### Next and previous links carry unset parameters as None

Outside the recipe list, the next and previous links of public lists, and of the member and household lists, write parameters that were not given as the text None, such as orderByNullPosition=None. Following such a link unchanged is refused with 422.

### Next and previous links drop the search

The next and previous links of the public food, label, organizer and cookbook lists do not repeat the search term. The links of the public recipe list repeat every parameter of the request.

### Paging links start below /api

The next and previous links are paths such as /explore/groups/{group slug}/recipes or /groups/members, without host and without the /api prefix. The explore links name the group by its slug, also when the request named it by id.

### Category paging links point to tags

The next and previous links of the public category list lead to the public tag list.

### Public households come with their preferences

A visitor who lists or reads public households gets each one's id, name, slug, group id and all of its preferences. Members and webhooks are not included, and the list has no search.

## Filtering the public recipe list

The parameters with which a visitor narrows the recipes of a public group.

### A public recipe is read by its slug

GET /api/explore/groups/{group}/recipes/{slug} finds a recipe by slug only; its id answers 404.

### Filtering by organizers, foods and households

The public recipe list takes categories, tags, tools and households as ids or slugs and foods as ids, each repeatable. Different kinds must all be met.

### One of several values is enough by default

Of several categories, tags, tools or foods a recipe needs only one, unless requireAllCategories, requireAllTags, requireAllTools or requireAllFoods is set to true.

Builds on: Filtering by organizers, foods and households.

### Unknown slugs are ignored

A category, tag, tool or household slug that matches nothing is dropped from the filter. If no value of that kind is left, the list is not narrowed by that kind at all instead of being empty.

Builds on: Filtering by organizers, foods and households.

### The food filter includes substitutes

Filtering by a food also finds recipes whose ingredients name it only as a substitute.

Builds on: Filtering by organizers, foods and households.

### A cookbook parameter replaces the organizer filters

With cookbook={id or slug} the public recipe list applies the cookbook's filter and ignores the category, tag, tool, food and household parameters; queryFilter and search still narrow it. A cookbook that is unknown or not public answers 404.

### The public list gives recipe summaries

The public recipe list leaves out ingredients and steps; reading one recipe gives it in full, with ingredients, steps and comments.

## Recipe suggestions for visitors

GET /api/explore/groups/{group}/recipes/suggestions ranks public recipes by the foods and tools a visitor names.

### Defaults and limits of suggestions

Suggestions return at most limit recipes, 10 by default, in one answer without pages. maxMissingFoods and maxMissingTools are both 5 by default.

### Named foods must be used

When foods are named, each suggested recipe uses at least one of them, directly or through a substitute, and misses no more foods than allowed. Ingredients that are not linked to a food do not count as missing.

### How suggestions are ranked

When tools are named, recipes missing fewer of them come first. Then come those missing fewer foods, then those using more of the named foods, then more of them through substitutes. The requested order, newest first by default, decides the rest.

Builds on: Named foods must be used.

### Substitutes count unless switched off

With includeSubstitutions, on by default, a food that a named food can replace is not counted as missing and is reported with the substitute. A substitution written on the recipe's ingredient goes before the food's own, and one that is only a note never counts.

Builds on: Named foods must be used.

### Without foods and tools all public recipes qualify

A visitor who names neither foods nor tools gets public recipes in the requested order with nothing listed as missing. There is no household behind a visitor, so the on-hand switches change nothing.

## Pages and files the server gives to anyone

The web app's shell, the recipe pages filled for link previews, and the app manifest.

### Preview addresses come from the configured base URL

The recipe's address and image address in preview data are built from the server's BASE_URL setting, not from the address the request came to.

Applies to: Pages and files the server gives to anyone.

### Members are recognised by cookie or bearer token

A recipe page recognises a member by the Authorization header or the session cookie. An invalid or expired sign-in, or a member of another group, is treated like a visitor rather than refused.

Applies to: Pages and files the server gives to anyone.

### Unknown paths get the app

A path that matches no file gets the web app's page with status 200, so that the app can show its own route. Recipe pages that may not be shown are the exception and answer 404.

### Pages are revalidated, built assets kept a year

The app's HTML is sent with no-cache, so a new version is picked up at once. The hashed build files under _nuxt are marked immutable for one year.

### Ingredient lines in structured data

In the schema.org data an ingredient is its quantity as a plain number, also where the unit is shown in fractions, then unit and food, then the note after a comma. A line with only a note is the note.

### Times that are only text are left out

Preparation, cooking and total time are stated in the structured data only where the recipe has them as a length of time; a time kept only as free text is left empty.

### A share page names the recipe's normal address

The preview data of a share link's page gives /g/{group}/r/{recipe} as the recipe's address, not the share link. Whoever follows it without the right to see the recipe gets nothing of it.

### The group in a share page's address is not checked

The page of a share link is filled whatever group the address names; the token alone decides which recipe it shows.

### A failing recipe page looks like a missing one

If filling a recipe page or share page fails for any reason, the plain app page is answered with status 404.

### The app manifest is public

GET /manifest.webmanifest needs no sign-in and carries the configured app name and theme colour, with start and scope taken from the path of BASE_URL. It registers the app as a share target that opens recipe import by address.

## Reading through a share link

What the signed-out calls for a share token answer.

### A token that is no UUID is refused

The share calls under /api/recipes/shared answer 422 for a token that is not a UUID, and 404 for a well-formed one that is unknown.

### What the shared ZIP holds

The ZIP is named after the recipe's slug and holds {slug}.json and, if present, original.webp; assets and reduced image sizes are not in it. The server removes its temporary file after sending it.

### The ZIP follows the link's expiry

Asking for the ZIP of an expired link answers 404 and deletes the link, as reading it does.

### The share page does not delete expired links

Opening the web page of an expired link answers 404 but leaves the link stored, until it is read through the API or the daily clean-up runs.

## Media addresses

How files under /api/media are looked up, answered and refused.

### Media is looked up as files, not as records

A media address is answered from the stored file alone: no sign-in, group, privacy setting or recipe record is consulted.

Applies to: Media addresses.

### A file name cannot leave its folder

Where a media address takes a free file name, for assets and user files, a name that resolves outside the owner's folder is refused with 400 before anything is read.

Applies to: Media addresses.

### Recipe images come in three fixed names

Recipe and timeline images are original.webp, min-original.webp and tiny-original.webp, sent as image/webp. Any other name, or an id that is not a UUID, answers 422.

### User files are always labelled WebP

Whatever file of a user's folder is asked for is sent with the type image/webp.

### An asset downloads under its file name

A recipe asset is sent as an attachment carrying its stored file name, whatever its type, images and PDFs included.

### The Docker validation file

GET /api/media/docker/validate.txt returns, without sign-in, the validation file from the data folder that the admin pages use to check the installation, and 404 when there is none.

## A member's calls about their group

Parameters, answers and limits of the self-service calls under /api/groups.

### Group calls need a sign-in

The self-service and household calls under /api/groups answer 401 without a valid sign-in, taken from the Authorization header or the session cookie.

Applies to: A member's calls about their group.

### The group is never named in the request

Self-service calls always act on the signed-in user's own group; no parameter chooses another one, an administrator's requests included.

Applies to: A member's calls about their group.

### The own group includes its AI settings

GET /api/groups/self gives id, name, slug, preferences and AI provider settings, to every member; it does not list the group's users or households.

### Looking up a member by name

GET /api/groups/members/{value} treats a UUID as a user id and anything else as a username, which must match exactly, upper and lower case included.

### Members cannot be filtered by private fields

A queryFilter on the member list works on fields such as id, username, full name and household; one naming the e-mail address or administrator flag answers 400, so hidden fields cannot be probed.

### Household list for members

GET /api/groups/households gives each household's name, slug and preferences without members or webhooks, 50 to a page, newest first.

### Group privacy leaves other settings alone

Changing whether the group is private changes no household or recipe setting. Making it public again shows whatever households and recipes were set to show.

### What counts as used storage

Used storage is the size of the recipe folders of the group, with images, assets and timeline images. User pictures and other files of the group are not counted, and it is measured anew on each request.

### Storage is given in bytes and as text

The answer has used and total size both in bytes and as text in units of 1024 with up to two decimals; the total is always 524288000 bytes.

## Finding the way in the web app

The start page, header and sidebar adapt to who is looking: a visitor without an account gets a reduced app around a group's public recipes, a member of the group gets the full one.

### The start page takes visitors to the default group

A signed-out visitor at / is sent to the recipe page of the installation's default group if that group is public, and to the login page otherwise.

### The start page takes members to their chosen place

A signed-in user at / is sent to the default activity remembered in this browser, else to their group's recipes. An administrator on a first start of a non-demo installation is sent to the setup instead.

### A visitor's sidebar has recipes, finder and cookbooks

For a visitor the sidebar links only to the recipes, the recipe finder and the public cookbooks. Meal planner, shopping lists, timeline, organizers and the Create button are absent.

Builds on: Outside one's own group a signed-in user is a visitor.

### Visitors can still choose language and theme

The sidebar's Settings menu offers language and light or dark mode to everyone. User settings appear only when signed in, data management only with the permission to organize, admin settings only for administrators.

### The header offers Login or Logout

The header shows Login to visitors and Logout to signed-in users, except on a share link's page; its logo and title lead to the recipe page of the group in the address, else of the user's group.

### The slash key opens the search

The header has a search box that opens a search dialog, also by pressing / while no text field is focused. On small screens the box is an icon.

### Cookbooks in the sidebar are grouped by household

The user's own household's cookbooks stand directly in the sidebar, those of other households in a folder per household, folders in alphabetical order and cookbooks by their position. A visitor, having no household, sees every cookbook in a household folder.

### Members can hide other households' cookbooks

A signed-in user who chose to hide other households' cookbooks sees only their own household's in the sidebar. The choice does nothing for visitors.

Builds on: Cookbooks in the sidebar are grouped by household.

## A group's recipe page

The page at /g/{group} lists the group's recipes with a search field, filter chips, a sort menu and a reset button. Visitors and members use the same page.

### The recipe search applies as one types

Search text, filters and sort choices on the recipe page apply by themselves after a pause of half a second.

### Search and filters are part of the address

The search text and the filters are written into the page's address, so it can be bookmarked or passed on. The sort order is not part of it.

### The last search comes back

Opening the recipe page without anything after the address restores the search text and filters used last in this browser.

Builds on: Search and filters are part of the address, Viewing choices are remembered in the browser.

### Old filter addresses still work

Addresses with the older separate parameters for categories, tags, tools, foods and households, including their require-all switches, are turned into the current filter form when opened.

Builds on: Search and filters are part of the address.

### Newest recipes first by default

The recipe page sorts by creation date, newest first, until something else is chosen. It offers name, created, last made (members only), rating, total time, updated and random; the direction is switched separately and kept when the field changes.

### Reset clears search, filters and sort

The Reset button empties the search and the filters and returns the sort to newest first.

Builds on: Newest recipes first by default.

### Clicking a tag on a card filters by it

Clicking an organizer on a recipe card sets it as the filter for its kind, replacing an earlier choice of that kind. If the current filter is an advanced one, the clicked organizer replaces the whole filter.

### Visitors are still offered a Last made filter

The filter chip menu leaves out owner and favorites for visitors but not Last made, although the public listing refuses to filter by it.

Builds on: The web app shows visitors no members.

### A compact card view can be switched on

On larger screens a menu toggles between large and compact recipe cards, and the choice is remembered. Small screens always show compact cards.

Builds on: Viewing choices are remembered in the browser.

### Favorites are the recipe page with a filter

The Favorite Recipes link in the sidebar, shown in one's own group, opens the recipe page filtered to what the user favorited. The former favorites address of a user redirects there and needs a sign-in.

## Reading a recipe as a visitor

The recipe page at /g/{group}/r/{recipe} works for people without an account, with the controls for changing things taken away.

### A recipe a visitor may not see leads to the group page

If the public recipe cannot be loaded, the visitor is sent to the group's recipe page without a message, with the recipe's address kept as a redirect. If the group cannot be explored either, this leads on to the login page, which returns to the recipe after signing in.

Builds on: An unexplorable group leads to the login page.

### A visitor's recipe menu only prints

On a recipe page a visitor has no favorite, timeline or edit buttons, and the menu offers only Print and Print preferences: no download, PDF, duplicate, meal plan, shopping list or share.

Builds on: Outside one's own group a signed-in user is a visitor.

### Visitors see neither owner nor last made

The head of a recipe page shows visitors the description, yield and times, but not who owns the recipe and not when it was last made.

Builds on: The web app shows visitors no members.

### Edit and parse links do nothing for visitors

An address asking to open a recipe in edit or ingredient-parsing mode is honoured only in one's own group. A scale given in the address applies to anyone, if it is a positive number.

Builds on: Outside one's own group a signed-in user is a visitor.

### Visitors read comments but cannot write

A visitor sees a recipe's comments without a box to write one. Comments are hidden for them when the recipe has comments disabled.

### The household comment switch follows the viewer

The household preference that disables recipe comments is read from the viewer's own household, not the recipe's, so it never hides comments from a visitor without an account.

Builds on: Visitors read comments but cannot write.

## Public cookbooks and the recipe finder

Besides the recipe list, visitors can open a public cookbook and use the recipe finder and the header search of a public group.

### A public cookbook page is read-only for visitors

It shows the cookbook's name, description and recipes, with no button to edit it or to download it as PDF.

Builds on: Outside one's own group a signed-in user is a visitor.

### Cookbook buttons depend on group and household

Any member of the group can download a cookbook as PDF, with a message that it is being prepared; the Edit button is shown only to users of the cookbook's household.

### Cookbook recipes follow the shared sort choice

A cookbook's recipes are sorted with a Sort menu whose choice is remembered in the browser. Picking a new field starts with names A to Z, shortest total time, or highest and newest first for the others; picking it again reverses it.

Builds on: Viewing choices are remembered in the browser.

### The search dialog searches public recipes for visitors

The header's search dialog looks up recipes half a second after typing stops and shows at most 20; outside one's own group it searches only the public ones. Closing it clears the search.

Builds on: Outside one's own group a signed-in user is a visitor.

### The finder has no on-hand options for visitors

Visitors of the recipe finder pick from the group's public foods and tools; the options to include what is on hand are hidden and switched off for them, while the substitution option stays.

## Sharing a recipe from the web app

The share entry of a recipe's menu gives out either the recipe's own address or a share link, and a share link opens a page of its own.

### A non-public recipe opens the share dialog

For any other recipe, Share opens a dialog that lists the recipe's share links with their expiry dates and makes new ones.

Builds on: A public recipe is shared by its own address.

### A new share link is proposed for 30 days

The dialog's expiry date starts at 30 days from today and can be changed with a date picker, whose weeks begin on the household's first day of the week, before pressing New.

Builds on: A non-public recipe opens the share dialog.

### A share link can be sent, copied or deleted

Clicking a link in the dialog opens the device's share sheet, or copies it where there is none; separate buttons copy or delete it. Deleting happens at once, without a confirmation.

Builds on: A non-public recipe opens the share dialog.

### A share link can be shown as a QR code

The dialog shows a link as a QR code to scan, with Back and a Download button that saves it as a PNG of 1024 by 1024 pixels named after the recipe.

Builds on: A non-public recipe opens the share dialog.

### The shared recipe page is bare

The page of a share link has a header with only the logo and title: no sidebar, no search box and no Login or Logout button. It takes its title from the recipe.

### A dead share link leads to the group page

If the shared recipe cannot be loaded, the web app goes to the group's recipe page without saying that the link is unknown or expired.

Builds on: The shared recipe page is bare.

## Group settings in the web app

The page /group holds what is set for the whole group, and other pages of the app show or link to what belongs to the group.

### Group settings need the manage permission

The group settings page needs a sign-in; a user without permission to manage the group is sent to the start page. The profile page links to it only for those who have the permission.

### Two checkboxes for the group

The settings ask whether the group is private, explaining that this overrides all individual public settings and linking to the documentation, and whether announcements from Mealie are shown.

### Preferences are saved with Update

Ticking a box changes nothing until Update is pressed, which sends both preferences and answers with Settings updated or Settings update failed. Entering the page reloads the group first.

Builds on: Two checkboxes for the group.

### The group can switch announcements off for everyone

The Announcements entry in the sidebar is shown only if the group, the user's household and the user all have announcements on.

### The profile page gathers the group's pages

The Group section of the profile page links to group settings for managers, to data management for those who may organize, and to data migrations for users with advanced features; it is absent for users with none of the three.

### The web app does not show the group's storage use

No page for members displays how much storage the group's recipes use; that figure is only available through the API.
